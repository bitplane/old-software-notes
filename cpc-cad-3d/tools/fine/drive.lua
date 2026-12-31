-- mame/cmd.lua is run as a coroutine; output goes to mame/out.txt when it ends
B = os.getenv("HOME") .. "/../mame/"
local co, n = nil, 0
M = manager.machine
K = {}
for tag, port in pairs(M.ioport.ports) do
  if tag:match("kbrow") then for name, f in pairs(port.fields) do K[name:match("^%S+"):lower()] = f end end
end
function f(n) for i=1,n do coroutine.yield() end end
function sec(s) f(math.floor(s*50)) end
function down(k) K[k]:set_value(1) end
function up(k) K[k]:set_value(0) end
function tap(k, hold, gap) down(k) f(hold or 6) up(k) f(gap or 10) end
function typ(s) M.natkeyboard:post(s) f(5) while M.natkeyboard.is_posting do f(5) end f(10) end
function mem() return M.devices[":maincpu"].spaces["program"] end
function rb(a) return mem():read_u8(a) end
function rw(a) return rb(a) + 256*rb(a+1) end
function sw(a) local v = rw(a) if v >= 32768 then v = v - 65536 end return v end
function snap(name) M.screens[":screen"]:snapshot(name) end
function done(msg) local o = io.open(B .. "out.tmp", "w"); o:write(msg, "\n"); o:close(); os.rename(B .. "out.tmp", B .. "out.txt") end
OUT = {}
function say(...) local t={...} for i=1,#t do t[i]=tostring(t[i]) end OUT[#OUT+1]=table.concat(t," ") end
SUB = emu.add_machine_frame_notifier(function()
  n = n + 1
  if not co then
    if n % 5 ~= 0 then return end
    local fh = io.open(B .. "cmd.lua"); if not fh then return end
    local src = fh:read("a"); fh:close(); os.remove(B .. "cmd.lua")
    local chunk, err = load(src, "cmd", "t", _ENV)
    if not chunk then done("ERR " .. err) return end
    OUT = {}
    co = coroutine.create(chunk)
  end
  local ok, res = coroutine.resume(co)
  if coroutine.status(co) == "dead" then co = nil; done((ok and "OK " or "ERR ") .. table.concat(OUT, "\n") .. (res and (" " .. tostring(res)) or "")) end
end)
for name, fl in pairs(M.ioport.ports[":kbrow.0"].fields) do if name=="↑" then K.up=fl elseif name=="↓" then K.down=fl elseif name=="→" then K.right=fl end end
for name, fl in pairs(M.ioport.ports[":kbrow.1"].fields) do if name=="←" then K.left=fl end end
