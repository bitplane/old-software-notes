-- run a step list in MAME (cpc6128), no window. W = run folder, steps.txt in it
local W = os.getenv("W")
local scr = manager.machine.screens[":screen"]
local keys = {}
for tag, port in pairs(manager.machine.ioport.ports) do for name, f in pairs(port.fields) do keys[name] = f end end
local steps = {}
for line in io.lines(W.."/steps.txt") do if line:match("%S") then steps[#steps+1] = line end end
local log = io.open(W.."/events.log","w")
local frame, i, wait, quiet = 0, 1, 0, nil
local q = {}
local function press(names, hold, gap)
  q[#q+1] = function() for _, n in ipairs(names) do assert(keys[n], "no key "..n):set_value(1) end return hold end
  q[#q+1] = function() for _, n in ipairs(names) do keys[n]:set_value(0) end return gap end
end
SUB = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if quiet then
    if frame % 10 == 0 then local h = scr:pixels()
      if h == quiet.h then quiet.n = quiet.n + 10 else quiet.h = h; quiet.n = 0 end end
    quiet.t = quiet.t + 1
    if quiet.n < quiet.need and quiet.t < 9000 then return end
    log:write(frame, "\tquiet after ", quiet.t - quiet.n, "\n"); quiet = nil
  end
  if wait > 0 then wait = wait - 1; return end
  if #q > 0 then wait = table.remove(q, 1)() or 0; return end
  local s = steps[i]
  if not s then log:write("end\n"); log:close(); manager.machine:exit(); return end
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
  end
end)
