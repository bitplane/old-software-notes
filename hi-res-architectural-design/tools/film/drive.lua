-- drive Hi Res Architectural Design in MAME apple2ee from a step list, in emulated time, keeping every changed screen
local W = os.getenv("W")
local scr = manager.machine.screens[":screen"]
local ports = manager.machine.ioport.ports
local function now() return manager.machine.time:as_double() end
local steps = {}
for line in io.lines(W.."/steps.txt") do if line:match("%S") and not line:match("^#") then steps[#steps+1] = line end end
local padx, pady, mono = {}, {}, nil
local o = io.open(W.."/ports.txt","w")
for tag, p in pairs(ports) do for n, f in pairs(p.fields) do
  o:write(tag,"\t",n,"\t",tostring(f.is_analog),"\n")
  if tag:match("gameio") and f.is_analog then
    if n:match("X$") or n:match("Paddle$") then padx[#padx+1] = f end
    if n:match("Y$") or n:match("Paddle 2$") then pady[#pady+1] = f end
  end
  if n == "Monitor type" then mono = f end
end end
o:close()
local rec = io.open(W.."/rec.fifo","wb")
local log = io.open(W.."/events.log","w")
function say(...) log:write(string.format("%.3f", now()), "\t", table.concat({...},"\t"), "\n"); log:flush() end
local frame, i, last, lasttext = 0, 1, nil, ""
local X, Y = 127, 127
local function setpad() if say then say('pad', math.floor(X+.5), math.floor(Y+.5)) end for _, f in ipairs(padx) do f:set_value(math.floor(X+.5)) end for _, f in ipairs(pady) do f:set_value(math.floor(Y+.5)) end end
local busy = nil          -- function returning true when the step is over
local cueend = 0
local function waituntil(t) return function() return now() >= t end end
local function pad(px, k) return math.min(255, math.ceil(px / k - 1e-9)) end
local function text()
  local m = manager.machine.devices[":maincpu"].spaces["program"]
  local rows = {}
  for _, a in ipairs({0x650, 0x6d0, 0x750, 0x7d0}) do
    local t = {}
    for k = 0, 39 do local c = m:read_u8(a+k) % 128; if c < 32 then c = c + 64 end; t[#t+1] = string.char(c) end
    rows[#rows+1] = table.concat(t)
  end
  return table.concat(rows, "|")
end
local function start(s)
  local op, arg = s:match("^(%S+)%s?(.*)$")
  if op == "C" then
    local id, dur = arg:match("(%S+) (%S+)")
    busy = function()
      if now() < cueend then return false end
      cueend = now() + tonumber(dur); say("cue", id); return true end
  elseif op == "P" then
    local a = {} for v in arg:gmatch("%S+") do a[#a+1] = tonumber(v) end
    local tx, ty = pad(a[1], 1.094), pad(a[2], .749)
    local x0, y0, t0 = X, Y, now()
    local dur = a[3] or math.max(.6, math.max(math.abs(tx-x0), math.abs(ty-y0)) / 110)
    local settle = a[4] or 1.1
    busy = function()
      local k = math.min(1, (now()-t0)/dur); local e = k*k*(3-2*k)
      X, Y = x0 + (tx-x0)*e, y0 + (ty-y0)*e; setpad()
      return now() >= t0 + dur + settle end
  elseif op == "K" then
    local key, label = arg:match("^(%S+)%s*(.*)$")
    say("key", key, label)
    local nk = manager.machine.natkeyboard
    if key == "RET" then nk:post_coded("{ENTER}") elseif key == "ESC" then nk:post_coded("{ESC}")
    elseif key == "SPC" then nk:post(" ") else nk:post(key) end
    busy = waituntil(now() + .7)
  elseif op == "T" then
    local n, t0 = 0, now()
    busy = function()
      if n < #arg then
        if now() >= t0 + n*.22 then n = n + 1; local c = arg:sub(n,n); manager.machine.natkeyboard:post(c); say("type", arg:sub(1,n)) end
        return false end
      return now() >= t0 + n*.22 + .4 end
  elseif op == "W" then busy = waituntil(now() + tonumber(arg))
  elseif op == "SKIP" then say("skip", arg); busy = waituntil(now())
  elseif op == "S" then scr:snapshot(arg..".png"); say("snap", arg); busy = waituntil(now())
  elseif op == "M" then
    busy = function()
      if now() < cueend then return false end
      say("end"); rec:write("E "..frame.."\n"); rec:close(); log:close(); manager.machine:exit(); return false end
  end
end
setpad()
SUB = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if frame % 2 == 0 then
    local px = scr:pixels()
    if px ~= last then
      last = px
      rec:write(string.format("F %d %d %d %d\n", math.floor(now()*1000), scr.width, scr.height, #px)); rec:write(px)
    end
    local t = text()
    if t ~= lasttext then lasttext = t; say("text", t) end
  end
  if busy and not busy() then return end
  busy = nil
  local s = steps[i]; if not s then return end
  i = i + 1; start(s)
end)
