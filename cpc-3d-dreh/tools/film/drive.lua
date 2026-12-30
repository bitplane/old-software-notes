-- drive 3D-Dreh in MAME from a step list (steps.txt), recording every changed screen
local W = os.getenv("W")
local scr = manager.machine.screens[":screen"]
local ports = manager.machine.ioport.ports
local keys = {}
for tag, port in pairs(ports) do for name, f in pairs(port.fields) do keys[name] = f end end
if os.getenv("LISTKEYS") then
  local o = io.open(W.."/keys.txt","w"); for tag, port in pairs(ports) do for name in pairs(port.fields) do o:write(tag,"\t",name,"\n") end end; o:close()
end
local steps = {}
for line in io.lines(W.."/"..(os.getenv("STEPS") or "steps.txt")) do if line:match("%S") and not line:match("^#") then steps[#steps+1] = line end end
local rec = io.open(W.."/rec.fifo","wb")
local log = io.open(W.."/events.log","w")
local frame, i, wait, last, idle = 0, 1, 0, nil, false
local q = {}
local function press(names, hold, gap)
  q[#q+1] = function() for _, n in ipairs(names) do assert(keys[n], "no key "..n):set_value(1) end return hold end
  q[#q+1] = function() for _, n in ipairs(names) do keys[n]:set_value(0) end return gap end
end
-- the editor's cursor is the only red (pen 3) thing on the screen
local mv = io.open(W.."/moves.log","w")
local function cursor()
  local px = scr:pixels()
  local i = 1
  while true do
    local a = px:find("\0\0\255", i, true)
    if not a then return end
    if (a-1) % 4 == 0 then
      local n = (a-1)//4; local col, row = n % 768, n // 768
      return (col - 64)//2*2 - 320, (136 - row)*2
    end
    i = a + 1
  end
end
local lasth, lastc = "", ""
local function note(h, x, y)
  local c = x.." "..y
  if h ~= lasth or c ~= lastc then mv:write(frame, " ", c, " ", h, "\n"); mv:flush(); lasth, lastc = h, c end
end
-- one axis at a time, one tap a step (held keys pile up in the CPC's key buffer)
local function goto_axis(ax, target)
  local tries = 0
  local function f()
    local x, y = cursor()
    if not x then table.insert(q, 1, f) return 0 end
    local cur = ax == "x" and x or y
    local d = target - cur
    if d == 0 then note("", x, y); log:write(frame, "\tat ", x, " ", y, "\n"); return 8 end
    tries = tries + 1
    if tries > 6 then log:write(frame, "\tGAVEUP ", x, " ", y, "\n"); return 8 end
    local arrow = ax == "x" and (d > 0 and "→" or "←") or (d > 0 and "↑" or "↓")
    local n = math.abs(d) // 2
    local function tap()
      keys[arrow]:set_value(1); local cx, cy = cursor(); if cx then note(arrow, cx, cy) end
      table.insert(q, 1, function()
        keys[arrow]:set_value(0); n = n - 1
        if n > 0 then table.insert(q, 1, tap) return 2 end
        table.insert(q, 1, f) return 15
      end)
      return 2
    end
    table.insert(q, 1, tap) return 0
  end
  q[#q+1] = f
end
SUB = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if frame % ((wait > 200 or idle) and 25 or 1) ~= 0 and not (wait <= 0 and #q == 0 and not idle) then else
  local px = scr:pixels()
  if px ~= last then
    last = px
    rec:write(string.format("F %d %d %d %d\n", frame, scr.width, scr.height, #px)); rec:write(px)
  end
  end
  if wait > 0 then wait = wait - 1; return end
  if #q > 0 then wait = table.remove(q, 1)() or 0; return end
  local s = steps[i]
  if not s then -- wait for more steps from more.txt
    local m = io.open(W.."/more.txt")
    if m then for line in m:lines() do if line:match("%S") then steps[#steps+1] = line end end; m:close(); os.remove(W.."/more.txt")
    else wait = 49; idle = true end
    return end
  idle = false
  i = i + 1
  local op, arg = s:match("^(%S+)%s?(.*)$")
  log:write(frame, "\t", s, "\n"); log:flush()
  if op == "W" then wait = math.floor(tonumber(arg) * 50)
  elseif op == "T" then manager.machine.natkeyboard:post(arg); wait = 25 + #arg * 12
  elseif op == "K" then
    local n = {} for k in arg:gmatch("[^+]+") do n[#n+1] = k end
    press(n, 6, 6)
  elseif op == "S" then scr:snapshot(arg..".png")
  elseif op == "DISK" then
    local img; for tag, d in pairs(manager.machine.images) do if tag:match("upd765:0") then img = d end end
    img:unload(); local e = img:load(W.."/"..arg); log:write("load ", arg, " ", tostring(e), "\n")
  elseif op == "G" then local a, b = arg:match("(%a) (%-?%d+)"); goto_axis(a, tonumber(b))
  elseif op == "M" then
    if arg == "done" then rec:write("E "..frame.."\n"); rec:close(); log:close(); manager.machine:exit() end
  end
end)
