-- MAME autoboot script: runs commands from the file $TI_DIR/cmd, then writes $TI_DIR/done
local dir = os.getenv("TI_DIR")
local fields = {}
for tag, port in pairs(manager.machine.ioport.ports) do
  for name, f in pairs(port.fields) do fields[name] = f end
end
local queue, co = {}, nil
local function frames(n) for i = 1, n do coroutine.yield() end end
local special = {ENTER="Enter", SPACE="Space", SHIFT="Shift", FCTN="FCTN", CTRL="CTRL"}
local function find(k)
  local want = special[k] or k
  if fields[want] then return fields[want] end
  for name, f in pairs(fields) do
    local first = name:match("^(%S+)")
    if first:lower() == want:lower() and not name:find("^P[12] ") then return f end
  end
  error("no key " .. k)
end
local function press(spec, hold, gap)
  local keys = {}
  for k in spec:gmatch("[^+]+") do keys[#keys+1] = find(k) end
  for i = 1, #keys - 1 do keys[i]:set_value(1); frames(2) end
  keys[#keys]:set_value(1); frames(hold)
  for i = #keys, 1, -1 do keys[i]:set_value(0) end
  frames(gap)
end
local shifted = {['!']="1",['@']="2",['#']="3",['$']="4",['%']="5",['^']="6",['&']="7",['*']="8",['(']="9",[')']="0",['+']="=",[':']=";",['<']=",",['>']=".",['-']="/"}
local function typ(s)
  for c in s:gmatch(".") do
    if c == " " then press("SPACE", 4, 4)
    elseif shifted[c] then press("SHIFT+" .. shifted[c], 4, 4)
    elseif c:match("%u") then press("SHIFT+" .. c, 4, 4)
    elseif c == "." or c == "," or c == "/" or c == "=" or c == ";" or c:match("[%l%d]") then press(c, 4, 4)
    else error("cannot type " .. c) end
  end
end
local function run(line)
  local op, rest = line:match("^(%S+)%s*(.*)$")
  if not op then return end
  if op == "key" then
    local k, n, h = rest:match("^(%S+)%s*(%d*)%s*(%d*)")
    press(k, tonumber(h) or 5, tonumber(n) or 12)
  elseif op == "rep" then  -- rep KEY COUNT [gap]
    local k, n, g = rest:match("^(%S+)%s+(%d+)%s*(%d*)")
    for i = 1, tonumber(n) do press(k, 4, tonumber(g) or 6) end
  elseif op == "hold" then
    local k, n = rest:match("^(%S+)%s+(%d+)")
    press(k, tonumber(n), 12)
  elseif op == "menu" then  -- menu N (1 Draw, 2 Exit, 3 Load, 4 Overlay, 5 Save), bar starting on Draw
    for i = 2, tonumber(rest) do press("SHIFT+X", 14, 50) end
    press("ENTER", 14, 12)
  elseif op == "lock" then fields["Alpha Lock"]:set_value(1); frames(5)
  elseif op == "type" then typ(rest)
  elseif op == "wait" then frames(tonumber(rest))
  elseif op == "ports" then
    local f = io.open(dir .. "/ports.txt", "w")
    for name in pairs(fields) do f:write(name, "\n") end
    f:close()
  elseif op == "dump" then  -- dump FILE  (VDP RAM)
    local sp = nil
    for tag, d in pairs(manager.machine.devices) do
      if tag:find("vdp") or tag:find("video") then
        for sn, s in pairs(d.spaces) do sp = s end
      end
    end
    if not sp then error("no vdp space") end
    local t = {}
    for a = 0, 0x3FFF do t[#t+1] = string.char(sp:read_u8(a)) end
    local f = io.open(dir .. "/" .. rest, "wb"); f:write(table.concat(t)); f:close()
  elseif op == "mem" then  -- CPU memory as the program sees it
    local sp = manager.machine.devices[":maincpu"].spaces["program"]
    local t = {}
    for a = 0, 0xFFFF, 2 do local w = sp:read_u16(a); t[#t+1] = string.char(w >> 8, w & 0xFF) end
    local f = io.open(dir .. "/" .. rest, "wb"); f:write(table.concat(t)); f:close()
  elseif op == "png" then
    for tag, s in pairs(manager.machine.screens) do s:snapshot(rest) end
  elseif op == "quit" then manager.machine:exit()
  else error("unknown " .. op) end
end
local n = 0
_G.sub = emu.add_machine_frame_notifier(function()
  if co then
    local ok, err = coroutine.resume(co)
    if not ok then
      local f = io.open(dir .. "/done", "w"); f:write("ERROR " .. tostring(err) .. "\n"); f:close(); co = nil
    elseif coroutine.status(co) == "dead" then
      co = nil
      local f = io.open(dir .. "/done", "w"); f:write("ok\n"); f:close()
    end
    return
  end
  n = n + 1
  if n % 5 ~= 0 then return end
  local f = io.open(dir .. "/cmd", "r")
  if not f then return end
  local lines = {}
  for l in f:lines() do lines[#lines+1] = l end
  f:close(); os.remove(dir .. "/cmd")
  co = coroutine.create(function() for _, l in ipairs(lines) do run(l) end end)
end)
