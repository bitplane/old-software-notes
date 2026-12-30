-- Zicon in MAME (headless, emulated time), driven by a step list; every changed screen goes to rec.fifo
local W = os.getenv("W")
local scr = manager.machine.screens[":screen"]
local ports = manager.machine.ioport.ports
local mem = manager.machine.devices[":maincpu"].spaces["program"]
local keys = {}
local klog = io.open(W.."/keys.txt","w")
for tag, port in pairs(ports) do for name, f in pairs(port.fields) do keys[name] = f; klog:write(tag,"\t",name,"\n") end end
klog:close()
for d = 0, 9 do for n, f in pairs(keys) do if n:match("^"..d.."%s") then keys["d"..d] = f end end end
local ct = ports[":controller_type"].fields["Joystick port device"]
local info = io.open(W.."/ct.txt","w"); for v, n in pairs(ct.settings) do info:write(v, " ", n, "\n") end
if (os.getenv("CT") or "") ~= "" then ct.user_value = tonumber(os.getenv("CT")) end
info:write("now ", ct.user_value, "\n"); info:close()
local ram = manager.machine.devices[":ram"]
local function peek(a) return mem:read_u8(a) end
local function s16(a) local v = peek(a) + 256*peek(a+1); if v > 32767 then v = v - 65536 end return v end
local PX, PY = tonumber(os.getenv("PXA") or "0") or 0, tonumber(os.getenv("PYA") or "0") or 0
local J = {L="P1 Left",R="P1 Right",U="P1 Up",D="P1 Down",x="P1 Button 2",z="P1 Button 1",m="Middle mouse button"}
local steps = {}
for line in io.lines(W.."/steps.txt") do if line:match("%S") and not line:match("^#") then steps[#steps+1] = line end end
local norec = (os.getenv("NOREC") or "") ~= ""
local rec = not norec and io.open(W.."/rec.fifo","wb")
local log = io.open(W.."/events.log","w")
local plog = io.open(W.."/pointer.log","w")
local frame, last = 0, nil
local function K(n) return assert(keys[n], "no key "..tostring(n)) end
local sp, ft, ft0 = 1, 0, 0           -- speed of the film just now, film time, film time at the start of the cue
local function yield(n) for i=1,n do coroutine.yield(); ft = ft + 1/sp end end
local function press(k, h, g) K(k):set_value(1); yield(h); K(k):clear_value(); yield(g) end
local function dir(d, on) if on then K(J[d]):set_value(1) else K(J[d]):clear_value() end end
-- The program keeps its mouse position at &869B (y, screen lines) and &869C (x); the AMX mouse adds to it 300 times a second.
-- The hand on the mouse is played here: an eased path, a little curved, slower for short and careful moves.
local function put(x, y) x = math.floor(x + .5); y = math.floor(y / 2 + .5)
  mem:write_u8(0x869B, y); mem:write_u8(0x869C, x & 255); mem:write_u8(0x869D, x >> 8); mem:write_u8(0x869E, (2*y) & 255); mem:write_u8(0x869F, (2*y) >> 8) end
local side = 1
local function steer(tx, ty, sec)
  local x0, y0 = s16(PX), 2 * peek(0x869B); local dx, dy = tx - x0, ty - y0; local d = math.sqrt(dx*dx + dy*dy)
  if d < 1 then return end
  local n = math.max(6, math.floor(50 * (sec or (0.30 + d / 520)))); side = -side; local bow = side * math.min(9, d * .035)
  for i = 1, n do local t = i / n; local e = t*t*t*(10 - 15*t + 6*t*t); local h = math.sin(math.pi * e) * bow
    put(x0 + dx*e - dy/d*h, y0 + dy*e + dx/d*h); yield(1) end
  yield(3)
end
local function idle()      -- until the program draws the arrow at the place where the mouse is
  local t0, old, x = frame, s16(0x8D36), s16(PX); if x == old then x = x + 1; put(x, 2 * peek(0x869B)) end
  while frame - t0 < 6000 and s16(0x8D36) ~= x do yield(2) end
  yield(3)
  log:write("  idle after ", frame - t0, "\n")
end
local function flush()   -- as KM FLUSH: forget characters that the fire buttons and the stick have typed
  for i, v in ipairs{0x15,0,1,0,0} do mem:write_u8(0xB685+i, v) end
end
local function unstick()   -- in Sketch: after a press the program waits for a character; give it spaces until the arrow follows the mouse again
  local x0 = s16(PX); local x = x0
  for try = 1, 12 do
    x = (x == x0) and x0 + 1 or x0; put(x, 2 * peek(0x869B)); local ok = false
    for i = 1, 14 do yield(1); if s16(0x8D36) == x then ok = true break end end
    if ok then break end
    press("Space", 3, 3)
  end
  flush(); put(x0, 2 * peek(0x869B)); yield(8)
end
local function dump(n) local f = io.open(W.."/"..n, "wb"); local t = {}; for a=0,65535 do t[#t+1] = string.char(peek(a)) end; f:write(table.concat(t)); f:close() end
local co = coroutine.create(function()
  for _, s in ipairs(steps) do
    local op, arg = s:match("^(%S+)%s?(.*)$")
    log:write(frame, "\t", s, "\n"); log:flush()
    if op == "W" then yield(math.max(1, math.floor(tonumber(arg) * 50)))
    elseif op == "T" then for c in arg:gmatch(".") do
        local k = c:upper(); local sh = c == '"'
        if c:match("%d") then k = "d"..c elseif c == " " then k = "Space" elseif sh then k = "2  \"" end
        if keys[k] then press(k, 4, 7) else manager.machine.natkeyboard:post(c); yield(12) end end
    elseif op == "N" then manager.machine.natkeyboard:post(arg); yield(#arg * 8 + 10)
    elseif op == "K" then press(arg, 5, 8)
    elseif op == "B" then local b, h = arg:match("(%S+)%s*(%S*)"); log:write("  at ", s16(PX), " ", s16(PY), "\n")
      if b == "m" then ct.user_value = 2 end press(J[b], tonumber(h) or 6, 2); ct.user_value = 1; yield(4)
    elseif op == "H" then local b, h = arg:match("(%S+)%s*(%S*)"); dir(b, true); yield(tonumber(h)); dir(b, false); yield(4)
    elseif op == "P" then local x, y, t = arg:match("(%S+)%s+(%S+)%s*(%S*)"); steer(tonumber(x), tonumber(y), tonumber(t))
    elseif op == "S" then scr:snapshot(arg..".png"); yield(2)
    elseif op == "KEYS" then -- line 9 as the firmware sees it
      for _, a in ipairs{0xB635,0xB63F,0xB649} do log:write("  ") for i=0,9 do log:write(string.format("%02x ", peek(a+i))) end end log:write("\n")
    elseif op == "X" then         -- Execute (or Cancel) in Sketch, counted once: its character is taken away while the button is down, so the program
      local b = J[arg] or J.x; unstick(); K(b):set_value(1)      -- draws the line and then waits; a space after the release lets it go on
      for i = 1, 9 do yield(1); flush() end
      K(b):clear_value(); for i = 1, 4 do yield(1); flush() end
      if arg == "z" then press("Space", 4, 10) else unstick() end
    elseif op == "EJECT" then
      for tag, d in pairs(manager.machine.images) do if d.exists then log:write("  eject ", tag, " ", tostring(d.filename), " readonly ", tostring(d.is_readonly), "\n"); if tag:match("upd765") then d:unload() end end end
    elseif op == "SP" then sp = tonumber(arg)
    elseif op == "M" then ft0 = ft
    elseif op == "AT" then local n = math.floor((tonumber(arg) * 50) - (ft - ft0)); if n < 0 then log:write("  late ", -n/50, "\n") else yield(n) end
    elseif op == "FLUSH" then flush()
    elseif op == "IDLE" then idle()
    elseif op == "DUMP" then dump(arg)
    end
  end
end)
local ended = false
SUB = emu.add_machine_frame_notifier(function()
  if ended then return end
  frame = frame + 1
  if rec and frame >= (tonumber(os.getenv("RECFROM")) or 0) then
    local px = scr:pixels()
    if px ~= last then last = px; rec:write(string.format("F %d %d %d %d\n", frame, scr.width, scr.height, #px)); rec:write(px) end
  end
  if PX > 0 then plog:write(frame, " ", s16(PX), " ", s16(PY), "\n") end
  local ok, e = coroutine.resume(co)
  if not ok then log:write("ERROR ", tostring(e), "\n") end
  if not ok or coroutine.status(co) == "dead" then
    ended = true; if rec then rec:write("E "..frame.."\n"); rec:close() end; log:write(frame, "\tEND\n"); log:close(); plog:close(); manager.machine:exit()
  end
end)
