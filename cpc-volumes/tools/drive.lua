-- polls mame/cmd.lua and runs it; output goes to mame/out.txt
local B = "/home/user/tmp/oc-try-cpc-volumes/mame/"
local n = 0
function fields()
  for tag, port in pairs(manager.machine.ioport.ports) do
    for name, f in pairs(port.fields) do print(tag, name) end
  end
end
function fld(tag, name) return manager.machine.ioport.ports[tag].fields[name] end
SUB = emu.add_machine_frame_notifier(function()
  n = n + 1
  if n % 10 ~= 0 then return end
  local f = io.open(B .. "cmd.lua"); if not f then return end
  local src = f:read("a"); f:close(); os.remove(B .. "cmd.lua")
  local ok, res = pcall(load(src, "cmd", "t", _ENV))
  local o = io.open(B .. "out.txt", "w"); o:write(tostring(ok), " ", tostring(res), "\n"); o:close()
end)
-- key sequencer: Q holds functions; each returns how many frames to wait
Q, W8 = {}, 0
SUB2 = emu.add_machine_frame_notifier(function()
  if W8 > 0 then W8 = W8 - 1; return end
  local a = table.remove(Q, 1); if a then W8 = a() or 0 end
end)
function q(f) Q[#Q+1] = f end
function wait(sec) for i = 1, math.ceil(sec) do q(function() return 50 end) end end
function set(tag, name, v, after) q(function() fld(tag, name):set_value(v); return after end) end
local AR = { U = {":kbrow.0", "↑"}, D = {":kbrow.0", "↓"}, R = {":kbrow.0", "→"}, L = {":kbrow.1", "←"} }
function arrow(d, n, shift) for i = 1, n do
  if shift then set(":kbrow.2", "Shift", 1, 3) end
  set(AR[d][1], AR[d][2], 1, 4); set(AR[d][1], AR[d][2], 0, 8)
  if shift then set(":kbrow.2", "Shift", 0, 8) end
end end
function space() set(":kbrow.5", "Space", 1, 5); set(":kbrow.5", "Space", 0, 25) end
function text(s, sec) q(function() manager.machine.natkeyboard:post(s) end); wait(sec or 2) end
function snap(name) q(function() manager.machine.screens[":screen"]:snapshot(name) end) end
function cass() return manager.machine.cassettes[":cassette"] end
function status() return #Q, emu.time(), cass().position end
function load_program() text("run\"\n", 2) q(function() cass():play() end) text(" ", 110) end
function cylinder() arrow("R",9,true) arrow("D",5,true) space() arrow("U",7,true) space() end
function rec(path) q(function() local i=manager.machine.images[":cassette"] i:unload() i:create(path) cass():record() end) end
function stoprec() q(function() cass():stop() manager.machine.images[":cassette"]:unload() end) end
CX, CY = 10, 30
function goto_(x, y) local dx, dy = x - CX, y - CY
  local h, v = dx < 0 and "L" or "R", dy < 0 and "D" or "U"; dx, dy = math.abs(dx), math.abs(dy)
  arrow(h, dx // 10, true) arrow(h, dx % 10) arrow(v, dy // 20, true) arrow(v, (dy % 20) // 2) CX, CY = x, y end
function pt(x, y) goto_(x, y) space() end
function view(angles, an, ar) if angles then text("o",3) text(angles.."\n",2) else text("n",3) end text(an.."\n",2) text(ar.."\n",5) end
function light(fe, la, lu, src, sec) text(fe.."\n",2) text(la.."\n",2) text(lu.."\n",2) text(src.."\n", sec or 150) end
