-- control of a running MAME: reads lines from $W/cfg/cmd.txt, writes $W/cfg/ack.txt
local W = os.getenv("W")
local cmdf, ackf = W.."/cfg/cmd.txt", W.."/cfg/ack.txt"
local n = 0
local function ack(s) local f = io.open(ackf,"a"); f:write(s,"\n"); f:close() end
local function run(line)
  local c, a = line:match("^(%S+)%s*(.*)$")
  if c == "throttle" then manager.machine.video.throttled = (a == "1")
  elseif c == "snap" then manager.machine.video:snapshot()
  elseif c == "type" then manager.machine.natkeyboard:post_coded(a)
  elseif c == "load" then
    local tag, path = a:match("^(%S+)%s+(.+)$")
    for t, img in pairs(manager.machine.images) do if t == tag then ack("load "..tostring(img:load(path))) end end
  elseif c == "unload" then
    for t, img in pairs(manager.machine.images) do if t == a then img:unload() end end
  elseif c == "images" then
    for t, img in pairs(manager.machine.images) do ack(t.." "..tostring(img.filename)) end
  elseif c == "ports" then
    for t, p in pairs(manager.machine.ioport.ports) do for fn, fl in pairs(p.fields) do if t:lower():match("mouse") then ack(t.." | "..fn) end end end
  elseif c == "peek" then
    local m = manager.machine.devices[":maincpu"].spaces["program"]
    local addr, len = a:match("^(%x+)%s+(%d+)$"); addr = tonumber(addr,16)
    local t = {}
    for i = 0, tonumber(len)-1 do t[#t+1] = string.format("%02x", m:read_u8(addr+i)) end
    ack(table.concat(t," "))
  elseif c == "allports" then
    for t, p in pairs(manager.machine.ioport.ports) do for fn, fl in pairs(p.fields) do if t:match(a) then ack(t.." | "..fn.." | analog="..tostring(fl.is_analog)) end end end
  elseif c == "paddle" then
    local x, y = a:match("^(%d+)%s+(%d+)$")
    for t, p in pairs(manager.machine.ioport.ports) do
      if t:match("gameio") then for fn, fl in pairs(p.fields) do
        if fl.is_analog and (fn:match("X$") or fn:match("Paddle$")) then fl:set_value(tonumber(x)) end
        if fl.is_analog and (fn:match("Y$") or fn:match("Paddle 2$")) then fl:set_value(tonumber(y)) end
      end end
    end
  elseif c == "hold" then
    local v, nm = a:match("^(%d) (.+)$")
    for fn, fl in pairs(manager.machine.ioport.ports[":macadb:KEY3"].fields) do if fn:match("^"..nm) then fl:set_value(tonumber(v)); ack("held "..fn.." "..v) end end
  elseif c == "keys" then
    for t, p in pairs(manager.machine.ioport.ports) do for fn, fl in pairs(p.fields) do
      if not fl.is_analog then ack("KEY "..t.." | "..fn.." | "..manager.machine.input:seq_name(fl:input_seq("standard"))) end end end
  elseif c == "exit" then manager.machine:exit()
  end
  ack("ok "..line)
end
local last = ""
emu.register_periodic(function()
  n = n + 1
  pcall(function()
    local m = manager.machine.devices[":maincpu"].spaces["program"]
    local v = string.format("%d %d %d %d %d", m:read_u8(0xe10190), m:read_u8(0xe10191), m:read_u8(0xe10192), m:read_u8(0xe10193), m:read_u8(0xe19d64))
    if v ~= last then local f = io.open(W.."/cfg/mouse.tmp","w"); f:write(v); f:close(); os.rename(W.."/cfg/mouse.tmp", W.."/cfg/mouse.txt"); last = v end
  end)
  local f = io.open(cmdf,"r")
  if f then
    local body = f:read("a"); f:close(); os.remove(cmdf)
    for line in body:gmatch("[^\n]+") do local ok, e = pcall(run, line); if not ok then ack("err "..tostring(e)) end end
  end
end)
