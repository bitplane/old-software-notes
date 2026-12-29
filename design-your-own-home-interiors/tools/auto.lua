-- Drives the Apple IIGS in emulated time.  Reads batches of steps from $W/cfg/steps.txt (first line "#seq N"),
-- one step a line, and writes N to $W/cfg/done.txt after each batch.  Coordinates: 640 x 400 (200 lines, counted twice).
--  m X Y [frames]  move        c X Y   click      dc X Y  double click   d X Y X2 Y2 [frames]  drag
--  down / up                   k Name+Name  keys  t TEXT  type           w SEC   wait
--  still SEC [MAX]  wait until the picture has not changed for SEC       s NAME  picture
--  rec FILE / endrec           mark TEXT          at SEC  wait until SEC after rec     exit
local W = os.getenv("W")
local M = manager.machine
local scr = M.screens[":screen"]
local mem = M.devices[":maincpu"].spaces["program"]
local P = M.ioport.ports
local F = {}
for t,p in pairs(P) do if t:match("macadb:KEY") then for fn,fl in pairs(p.fields) do
  F[fn:lower()] = fl; local a,b = fn:match("^(%S)  (%S)$"); if a then F["ch"..a] = {fl}; F["ch"..b] = {fl,true} end end end end
F["ch "] = {F["space"]}
local alias = {oa="command / open apple", opt="option / solid apple", ret="return", bs="backspace", down="down arrow", up="up arrow",
  left="left arrow", right="right arrow", shift="shift", tab="tab", esc="esc", ctrl="control"}
local mx, my, mb = P[":macadb:MOUSE1"].fields["Mouse X"], P[":macadb:MOUSE2"].fields["Mouse Y"], P[":macadb:MOUSE0"].fields["Mouse Button 0"]
local ax, ay = 0, 0
local on, cue = true, 0
local rec, recn, frame, dead, seq = nil, 0, 0, false, ""
local log = io.open(W.."/cfg/auto.log", "w")
local function say(...) log:write(string.format("%d %.3f ", frame, recn/30), string.format(...), "\n"); log:flush() end
local function y() coroutine.yield() end
local function wait(n) for i = 1, n do y() end end
local function pos()
  local x, yy = mem:read_u8(0xe10190) + 256*mem:read_u8(0xe10192), mem:read_u8(0xe10191) + 256*mem:read_u8(0xe10193)
  local wide = mem:read_u8(0xe19d64) & 0x80 ~= 0
  return x, yy, wide and 1 or 2 end
local function nudge(dx, dy)
  ax = (ax + dx) % 256; ay = (ay + dy) % 256; mx:set_value(ax); my:set_value(ay) end
local function clamp(v, m) return math.max(-m, math.min(m, v)) end
local function move(X, Y, n)
  local x0, y0, sx = pos(); local tx, ty = X//sx, Y//2
  local dx, dy = tx-x0, ty-y0
  if n == 0 then n = math.floor(16 + math.sqrt(dx*dx*sx*sx+dy*dy*4)*0.09) end
  n = math.max(n, math.ceil(math.max(math.abs(dx), math.abs(dy))/20))
  local gx, gy = 0, 0
  for i = 1, n do local u = i/n; local e = u*u*u*(10-15*u+6*u*u)
    local wx, wy = math.floor(dx*e+0.5), math.floor(dy*e+0.5)
    local ex, ey = clamp(wx-gx, 60), clamp(wy-gy, 60)
    nudge(ex, ey); gx = gx+ex; gy = gy+ey; y() end
  for try = 1, 40 do wait(5); local cx, cy, s = pos(); local ex, ey = X//s-cx, Y//2-cy
    if ex == 0 and ey == 0 then return end
    nudge(clamp(ex, 20), clamp(ey, 20)) end
  local cx, cy, s = pos(); say("STUCK at %d %d mode %d wanted %d %d", cx, cy, s, X, Y) end
local function btn(v) mb:set_value(v) end
local function click(h) btn(1); wait(h or 6); btn(0); wait(6) end
local function keys(list, h) for _,f in ipairs(list) do f:set_value(1); wait(3) end wait(h or 3)
  for i = #list, 1, -1 do list[i]:set_value(0); wait(2) end wait(4) end
local function still(sec, max)
  local last, n, t = nil, 0, 0
  while n < sec*60 and t < max*60 do local p = scr:pixels(); if p == last then n = n+6 else n = 0; last = p end; wait(6); t = t+6 end
  if t >= max*60 then say("still: gave up") end end
local function step(line)
  local op, r = line:match("^(%S+)%s*(.*)$"); local a = {}
  for w in r:gmatch("%-?[%d.]+") do a[#a+1] = math.tointeger(tonumber(w)) or tonumber(w) end
  if op == "m" then move(a[1], a[2], a[3] or 0)
  elseif op == "c" then move(a[1], a[2], a[3] or 0); wait(6); click()
  elseif op == "dc" then move(a[1], a[2], a[3] or 0); wait(6); btn(1); wait(4); btn(0); wait(5); btn(1); wait(4); btn(0); wait(6)
  elseif op == "d" then move(a[1], a[2], 0); wait(8); btn(1); wait(12); move(a[3], a[4], a[5] or 0); wait(10); btn(0); wait(8)
  elseif op == "mn" then local T = {apple=22, file=90, edit=165, adjust=258, text=352, objects=456, options=580}   -- mn MENU ITEM-NUMBER
    local name = r:match("^%a+"); move(T[name], 16, 0); wait(8); btn(1); wait(20); move(T[name]+(name == "options" and -10 or 12), math.floor(37.5+23.75*(a[1]-1)), 0); wait(14); btn(0); wait(10)
  elseif op == "down" then btn(1); wait(6)
  elseif op == "up" then btn(0); wait(6)
  elseif op == "k" then local l = {}
    for w in r:gmatch("[^+]+") do w = w:lower(); l[#l+1] = F[alias[w] or w] or (F["ch"..w] or {})[1] or error("key "..w) end keys(l)
  elseif op == "t" then for ch in r:gmatch(".") do local q = F["ch"..ch] or error("char "..ch); keys(q[2] and {F["shift"], q[1]} or {q[1]}); wait(4) end
  elseif op == "w" then wait(math.floor(a[1]*60))
  elseif op == "still" then still(a[1], a[2] or 60)
  elseif op == "s" then scr:snapshot(r..".png")
  elseif op == "save" then M:save(r); wait(3)
  elseif op == "load" then M:load(r); wait(3)
  elseif op == "rec" then recn = 0
    rec = io.popen("ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s 704x231 -r 30 -i - -c:v libx264rgb -qp 0 -preset ultrafast -threads 2 "..W.."/take/"..r..".mkv", "w")
  elseif op == "endrec" then rec:close(); rec = nil; recn = 0
  elseif op == "at" then local n = math.floor(a[1]*30)
    if recn > n+3 then say("LATE by %.2f for %s", (recn-n)/30, r) end
    while recn < n do y() end
  elseif op == "off" then on = false                       -- stop writing pictures (a cut), and go on
  elseif op == "on" then on = true
  elseif op == "cue" then cue = recn; local x, yy = pos(); say("cue %s", r)
  elseif op == "hold" then local n = cue + math.floor(a[1]*30)   -- wait until SEC after the last cue
    if recn > n+3 then say("over by %.2f", (recn-n)/30) end
    if rec then while recn < n do y() end else wait(20) end
  elseif op == "mark" then local x, yy = pos(); say("mark %s @%d,%d", r, x, yy)
  elseif op == "exit" then M:exit()
  else error("unknown step "..line) end end
local co = coroutine.create(function()
  while true do
    local f = io.open(W.."/cfg/steps.txt", "r")
    if f then
      local body = f:read("a"); f:close(); local n = body:match("^#seq (%S+)")
      if n and n ~= seq then
        seq = n
        for line in body:gmatch("[^\n]+") do if not line:match("^#") then
          if rec then local x, yy = pos(); say("step %s @%d,%d", line, x, yy) end
          local ok, e = pcall(step, line); if not ok then say("ERR %s: %s", line, tostring(e)) end end end
        local d = io.open(W.."/cfg/done.txt", "w"); d:write(n, "\n"); d:close()
      end
    end
    wait(3) end end)
keepme = emu.add_machine_frame_notifier(function()
  frame = frame+1
  if rec and on and frame % 2 == 0 then rec:write((scr:pixels())); recn = recn+1 end
  local ok, e = coroutine.resume(co); if not ok and not dead then dead = true; say("DEAD %s", tostring(e)) end end)
