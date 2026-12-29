-- MAME autoboot script: plays the take in $TAKE (see README), logs what happens and when to $OUT/log.tsv
local OUT, TAKE = os.getenv("OUT"), os.getenv("TAKE")
local M = manager.machine
-- REC=1 records every piece, REC=p12,p14 only those (the same take plays the same way every time)
local recording
local function REC(n) local r = os.getenv("REC") or "0"; recording = r == "1" or ("," .. r .. ","):find("," .. n .. ",", 1, true) ~= nil; return recording end
local fields = {}
for _, port in pairs(M.ioport.ports) do for n, f in pairs(port.fields) do fields[n] = f end end
local vram
for tag, d in pairs(M.devices) do
  if tag:find("vdp") or tag:find("video") then for _, s in pairs(d.spaces) do vram = s end end
end
local special = {ENTER="Enter", SPACE="Space", SHIFT="Shift", FCTN="FCTN", CTRL="CTRL"}
local function find(k)
  local want = special[k] or k
  if fields[want] then return fields[want] end
  for n, f in pairs(fields) do
    if n:match("^(%S+)"):lower() == want:lower() and not n:find("^P[12] ") then return f end
  end
  error("no key " .. k)
end
local log = io.open(OUT .. "/log.tsv", "w")
local len, phrase0, phrase_end = {}, 0, 0
for l in io.lines(os.getenv("VOICE")) do local k, v = l:match("^(%S+)%s+(%S+)"); len[k] = tonumber(v) end
local fr, seg0, cue0, cuelen = 0, 0, 0, 0
local function say(...) log:write(table.concat({fr - seg0, ...}, "\t"), "\n"); log:flush() end
local function frames(n) for i = 1, n do coroutine.yield() end end
local function down(k) find(k):set_value(1) end
local function up(k) find(k):set_value(0) end
local function press(spec, hold, gap, quiet)
  local ks = {}
  for k in spec:gmatch("[^+]+") do ks[#ks+1] = k end
  if not quiet then say("down", spec) end
  for i = 1, #ks - 1 do down(ks[i]); frames(3) end
  down(ks[#ks]); frames(hold)
  for i = #ks, 1, -1 do up(ks[i]) end
  if not quiet then say("up", spec) end
  frames(gap)
end
local SAT = 0x1F00
local function sprite(n) return vram:read_u8(SAT + 4*n + 1), (vram:read_u8(SAT + 4*n) + 1) % 256 end
local dirs = {["1,0"]="D", ["-1,0"]="S", ["0,1"]="X", ["0,-1"]="E", ["-1,-1"]="W", ["1,1"]="C", ["-1,1"]="Z"}
local function sgn(a) return a > 0 and 1 or a < 0 and -1 or 0 end
-- hold the right keys until sprite n stands on x,y
local function go(n, x, y, tapat)
  local cur, last, still = nil, "", 0
  for i = 1, 6000 do
    local cx, cy = sprite(n)
    local dx, dy = x - cx, y - cy
    if dx == 0 and dy == 0 then break end
    local sx, sy = sgn(dx), sgn(dy)
    if n > 0 and sx ~= 0 then sy = 0 end
    local k = dirs[sx .. "," .. sy] or "D"
    if n == 0 and sx == 1 and sy == -1 then k = math.abs(dx) >= math.abs(dy) and "D" or "E" end
    local near = math.max(math.abs(dx), math.abs(dy)) <= tapat or (sx ~= 0 and sy ~= 0 and math.min(math.abs(dx), math.abs(dy)) <= tapat)
    if near then
      if cur then up(cur); say("up", cur); cur = nil; frames(6)
      else
        down(k); frames(2 + i % 2); up(k); say("tap", k); frames(9)
      end
    else
      if cur ~= k then if cur then up(cur); say("up", cur) end; down(k); say("down", k); cur = k end
      coroutine.yield()
    end
  end
  if cur then up(cur); say("up", cur) end
  frames(6)
  local cx, cy = sprite(n); say("at", n, cx, cy)
  if cx ~= x or cy ~= y then say("MISSED", x, y) end
end
-- box mode: bring the four marks to x0,y0 - x1,y1.  Mode 3 moves the box, 1 pushes a side out, 2 pulls one in.
local mode = 1
local function setmode(m) if mode ~= m then press(tostring(m), 18, 16); mode = m end end
local function slide(get, want, kplus, kminus, guard)
  local cur
  local g0 = guard and guard()
  for i = 1, 600 do
    local d = want - get()
    if d == 0 then break end
    if guard and guard() ~= g0 then   -- the mode key was not seen: the opposite side moves
      if cur then up(cur); cur = nil end
      say("MODE AGAIN"); local m = mode; mode = 0; frames(6); setmode(m); break
    end
    local k = d > 0 and kplus or kminus
    if not k then break end
    if math.abs(d) <= 4 then
      if cur then up(cur); say("up", cur); cur = nil; frames(6)
      else down(k); frames(math.abs(d) == 1 and 1 or 2); up(k); say("tap", k); frames(8 + i % 2) end
    else if cur ~= k then if cur then up(cur) end; down(k); say("down", k); cur = k end; coroutine.yield() end
  end
  if cur then up(cur); say("up", cur) end
  frames(4)
end
local function box(x0, y0, x1, y1)
  local L = function() return (sprite(1)) end
  local R = function() return (sprite(4)) end
  local T = function() local _, y = sprite(1); return y end
  local B = function() local _, y = sprite(4); return y end
  if L() ~= x0 or T() ~= y0 then
    local inside = x0 >= L() and y0 >= T() and x1 <= R() and y1 <= B()
    if not inside then setmode(3); slide(L, x0, "D", "S"); slide(T, y0, "X", "E") end
  end
  for i = 1, 6 do
    if L() == x0 and T() == y0 and R() == x1 and B() == y1 then break end
    if R() < x1 or B() < y1 or L() > x0 or T() > y0 then
      setmode(1)
      if R() < x1 then slide(R, x1, "D", nil, L) end
      if B() < y1 then slide(B, y1, "X", nil, T) end
      if L() > x0 then slide(L, x0, nil, "S", R) end
      if T() > y0 then slide(T, y0, nil, "E", B) end
    end
    if R() > x1 or B() > y1 or L() < x0 or T() < y0 then
      setmode(2)
      if L() < x0 then slide(L, x0, "D", nil, R) end
      if T() < y0 then slide(T, y0, "X", nil, B) end
      if R() > x1 then slide(R, x1, nil, "S", L) end
      if B() > y1 then slide(B, y1, nil, "E", T) end
    end
  end
  say("box", L(), T(), R(), B())
  if L() ~= x0 or T() ~= y0 or R() ~= x1 or B() ~= y1 then say("MISSED box", x0, y0, x1, y1) end
end
local shifted = {["-"]="/", ["'"]="O", ['"']="P"}
local function typ(s)
  for c in s:gmatch(".") do
    if c == " " then press("SPACE", 6, 9)
    elseif c == "-" then press("SHIFT+/", 6, 9) 
    elseif shifted[c] then press("FCTN+" .. shifted[c], 6, 9)
    else press(c, 6, 9) end
  end
end
local function run(line)
  local a = {}
  for w in line:gmatch("%S+") do a[#a+1] = w end
  local op = a[1]
  if not op or op:sub(1,1) == "#" then return end
  local n2, n3, n4 = tonumber(a[2]), tonumber(a[3]), tonumber(a[4])
  if op == "k" then press(a[2], n3 or 14, n4 or 30)
  elseif op == "go" then go(0, n2, n3, n4 or 3)
  elseif op == "spr" then go(n2, n3, n4, 9)
  elseif op == "type" then typ(line:match("^%S+%s+(.*)$"))
  elseif op == "wait" then frames(n2)
  elseif op == "lock" then fields["Alpha Lock"]:set_value(1); frames(5)
  elseif op == "rec" then           -- rec NAME: a new piece of film; every number in the log counts from here
    say("rec", a[2]); seg0 = fr; phrase_end = fr
    if REC(a[2]) then M.video:begin_recording(OUT .. "/" .. a[2] .. ".avi", "avi") end
    log:write("0\tREC\t" .. a[2] .. "\n")
  elseif op == "stop" then
    say("STOP"); if recording then M.video:end_recording() end
  elseif op == "say" then           -- say ID [gap]: waits until the last phrase is over, then starts this one
    while fr < phrase_end + (n3 or 18) do coroutine.yield() end
    phrase0 = fr; phrase_end = fr + math.ceil((len[a[2]] or error("no voice " .. a[2])) * 60); say("SAY", a[2])
  elseif op == "hush" then while fr < phrase_end + (n2 or 0) do coroutine.yield() end
  elseif op == "on" then            -- on SECONDS after the phrase began
    if fr > phrase0 + n2 * 60 + 12 then say("LATE", a[2], string.format("%.1f", (fr - phrase0) / 60)) end
    while fr < phrase0 + n2 * 60 do coroutine.yield() end
  elseif op == "cam" then say("CAM", a[2], a[3], a[4], a[5] or "1.2")
  elseif op == "hold" then press(a[2], n3, n4 or 8)
  elseif op == "cue" then
    say("cue", a[2]); seg0 = fr; cue0 = fr; cuelen = tonumber(a[3]) * 60
    if os.getenv("REC") == "1" then M.video:begin_recording(OUT .. "/cue" .. a[2] .. ".avi", "avi") end
    log:write("0\tCUE\t" .. a[2] .. "\t" .. a[3] .. "\n")
  elseif op == "at" then            -- at SECONDS into the cue
    local t = n2 * 60; if fr - cue0 > t then say("LATE", a[2], string.format("%.2f", (fr - cue0) / 60)) end
    while fr - cue0 < t do coroutine.yield() end
  elseif op == "end" then
    if fr - cue0 > cuelen then say("OVER", string.format("%.2f", (fr - cue0 - cuelen) / 60)) end
    while fr - cue0 < cuelen do coroutine.yield() end
    say("END", a[2] or "")
    if os.getenv("REC") == "1" then M.video:end_recording() end
  elseif op == "png" then for _, s in pairs(M.screens) do s:snapshot(a[2]) end
  elseif op == "dump" then
    local t = {}; for i = 0, 0x3FFF do t[#t+1] = string.char(vram:read_u8(i)) end
    local f = io.open(OUT .. "/" .. a[2], "wb"); f:write(table.concat(t)); f:close()
  elseif op == "box" then box(n2, n3, n4, tonumber(a[5]))
  elseif op == "boxon" then press("CTRL+B", 14, 40); mode = 1
  elseif op == "boxoff" then press("CTRL+B", 14, 40)
  elseif op == "raw" then
    local t = {}; for i = 0, 27 do t[#t+1] = string.format("%02x", vram:read_u8(SAT + i)) end; say("raw", table.concat(t, " "))
  elseif op == "trace" then   -- trace KEY FRAMES: position at every frame
    down(a[2]); local s = {}
    for i = 1, n3 + 25 do if i == n3 then up(a[2]); s[#s+1] = "UP" end; coroutine.yield(); local x, y = sprite(0); s[#s+1] = x .. "," .. y end
    say("trace", a[2], table.concat(s, " "))
  elseif op == "sprites" then local s = {}; for i = 0, 5 do local x, y = sprite(i); s[#s+1] = x .. "," .. y end; say("sprites", table.concat(s, " "))
  elseif op == "quit" then M:exit(); frames(100000)
  else error("unknown " .. op) end
end
local lines = {}
for l in io.lines(TAKE) do lines[#lines+1] = l end
local co = coroutine.create(function() for _, l in ipairs(lines) do run(l) end end)
_G.sub = emu.add_machine_frame_notifier(function()
  fr = fr + 1
  if coroutine.status(co) == "dead" then return end
  local ok, err = coroutine.resume(co)
  if not ok then say("ERROR", tostring(err)); M:exit() end
end)
