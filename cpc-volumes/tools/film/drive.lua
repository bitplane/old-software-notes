-- drive Volumes on MAME's cpc464 from a step list, recording every changed screen
local W = os.getenv("W")
local scr = manager.machine.screens[":screen"]
local keys = {}
for tag, port in pairs(manager.machine.ioport.ports) do for name, f in pairs(port.fields) do keys[name] = f end end
local steps = {}
for line in io.lines(W.."/steps.txt") do if line:match("%S") and not line:match("^#") then steps[#steps+1] = line end end
local rec = io.open(W.."/rec.fifo","wb")
local log = io.open(W.."/events.log","w")
local frame, i, wait, last, poll = 0, 1, 0, nil, nil
local q = {}
local function cass() return manager.machine.cassettes[":cassette"] end
local function image() return manager.machine.images[":cassette"] end
local function note(s) log:write(frame, "\t", s, "\n"); log:flush() end
local ARROW = { U = "↑", D = "↓", L = "←", R = "→" }
local function set(name, v, after) q[#q+1] = function() assert(keys[name], "no key "..name):set_value(v); return after end end
local function arrow(d, shift)
  if shift then set("Shift", 1, 3) end
  q[#q+1] = function() note("P "..d.." "..(shift and 1 or 0)); keys[ARROW[d]]:set_value(1); return 4 end
  set(ARROW[d], 0, 7)
  if shift then set("Shift", 0, 6) end
end
SUB = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if frame % ((wait > 100 or poll) and 25 or 1) == 0 or (wait <= 100 and not poll) then
    local px = scr:pixels()
    if px ~= last then
      last = px
      rec:write(string.format("F %d %d %d %d\n", frame, scr.width, scr.height, #px)); rec:write(px)
    end
  end
  if wait > 0 then wait = wait - 1; return end
  if #q > 0 then wait = table.remove(q, 1)() or 0; return end
  if poll then            -- UNTIL file: wait for the host to say the screen is ready
    local f = io.open(W.."/go_"..poll)
    if f then f:close(); poll = nil else wait = 49 end
    return
  end
  local s = steps[i]
  if not s then return end
  i = i + 1
  local op, arg = s:match("^(%S+)%s?(.*)$")
  note(s)
  if op == "W" then wait = math.floor(tonumber(arg) * 50)
  elseif op == "T" then local t = arg:gsub("\\n", "\n"); manager.machine.natkeyboard:post(t); wait = 25 + #t * 12
  elseif op == "ENTER" then manager.machine.natkeyboard:post("\n"); wait = 30
  elseif op == "SPACE" then set("Space", 1, 6); set("Space", 0, 20)
  elseif op == "A" then            -- A <dir> <0|1 shift> <count> <gap frames>
    local d, sh, n, gap = arg:match("(%a) (%d) (%d+) (%d+)")
    for k = 1, tonumber(n) do arrow(d, sh == "1"); q[#q+1] = function() return tonumber(gap) end end
  elseif op == "PLAY" then cass():play()
  elseif op == "REC" then image():unload(); image():create(W.."/save.wav"); cass():record()
  elseif op == "STOPREC" then cass():stop(); image():unload()
  elseif op == "UNTIL" then poll = arg
  elseif op == "S" then scr:snapshot(arg..".png")
  elseif op == "END" then rec:write("E "..frame.."\n"); rec:close(); log:close(); manager.machine:exit()
  end
end)
