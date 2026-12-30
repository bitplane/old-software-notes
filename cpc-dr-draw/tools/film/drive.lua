-- drive 3D Studio in MAME from a step list (steps.txt), recording every changed screen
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
local frame, i, wait, last = 0, 1, 0, nil
local q = {}
local function press(names, hold, gap)
  q[#q+1] = function() for _, n in ipairs(names) do assert(keys[n], "no key "..n):set_value(1) end return hold end
  q[#q+1] = function() for _, n in ipairs(names) do keys[n]:set_value(0) end return gap end
end
SUB = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if frame % ((wait > 200 or idle) and 25 or 2) ~= 0 and not (wait <= 0 and #q == 0 and not idle) then else
  local px = scr:pixels()
  if px ~= last then
    last = px
    rec:write(string.format("F %d %d %d %d\n", frame, scr.width, scr.height, #px)); rec:write(px)
  end
  end
  if quiet then
    if frame % 10 == 0 then local h = scr:pixels()
      if h == quiet.h then quiet.n = quiet.n + 10 else quiet.h = h; quiet.n = 0 end end
    quiet.t = quiet.t + 1
    if quiet.n < quiet.need and quiet.t < 4000 then return end
    log:write(frame, "\tquiet after ", quiet.t - quiet.n, "\n"); quiet = nil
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
  if op == "Q" then quiet = {need = math.floor(tonumber(arg) * 50), n = 0, t = 0, h = ""}
  elseif op == "W" then wait = math.floor(tonumber(arg) * 50)
  elseif op == "T" then manager.machine.natkeyboard:post(arg); wait = 25 + #arg * 12
  elseif op == "K" then
    local n = {} for k in arg:gmatch("[^+]+") do n[#n+1] = k end
    if arg:match("[←→↑↓]") then press(n, 4, 4) else press(n, 6, 6) end
  elseif op == "S" then scr:snapshot(arg..".png")
  elseif op == "DISK2" then
    local img; for tag, d in pairs(manager.machine.images) do if tag:match("upd765:1") then img = d end end
    img:unload(); log:write("unloaded b\n")
  elseif op == "RESET" then manager.machine:soft_reset(); wait = 150
  elseif op == "DISK" then
    local img; for tag, d in pairs(manager.machine.images) do if tag:match("upd765:0") then img = d end end
    img:unload(); local e = img:load(W.."/"..arg); log:write("load ", arg, " ", tostring(e), "\n")
  elseif op == "M" then
    if arg == "done" then rec:write("E "..frame.."\n"); rec:close(); log:close(); manager.machine:exit() end
  end
end)
