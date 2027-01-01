-- step engine in emulated time. Reads W/cfg/q.txt (one step per line), writes W/cfg/done.txt when finished.
local W = os.getenv("W"); local mach = manager.machine
local OX, OY, SY = 32, 20, 1
local mem, fr, co, logf = nil, 0, nil, nil
local function rd(a) mem = mem or mach.devices[":maincpu"].spaces["program"]; return mem:read_u8(a) end
local function say(s) local f=io.open(W.."/cfg/ack.txt","a"); f:write(s,"\n"); f:close() end
local function field(pat, name) for t,p in pairs(mach.ioport.ports) do if t:match(pat) then for n,f in pairs(p.fields) do if n==name then return f end end end end end
local MX,MY,MB
local ax, ay, cur = 0, 0, {x=0,y=0}
local function sx() return (rd(0xe19d64)&0x80)~=0 and 1 or 2 end
local function pos() return rd(0xe10190)+256*rd(0xe10192), rd(0xe10191)+256*rd(0xe10193) end
local function wait(n) for i=1,n do coroutine.yield() end end
local function feed(dx,dy) ax=(ax+dx)&0xff; ay=(ay+dy)&0xff; MX:set_value(ax); MY:set_value(ay) end
local function clamp(v,l) return math.max(-l,math.min(l,v)) end
local function r(v) return math.floor(v+0.5) end
local function move(px,py,sec)
  local s=sx(); local tx,ty=math.max(0,math.min(640//s-1,(px-OX)/s)), math.max(0,math.min(199,(py-OY)/SY))
  local x0,y0=pos(); local d=math.sqrt(((tx-x0)*s)^2+((ty-y0)*2.2)^2)
  local n=math.max(6, r((sec and sec*60) or (14+d*0.11)))
  local fx,fy=0,0   -- fed so far
  local gx,gy=0,0
  for i=1,n do local t=i/n; t=t*t*(3-2*t)
    gx=(tx-x0)*t; gy=(ty-y0)*t
    local a,b=clamp(r(gx-fx),40),clamp(r(gy-fy),40); feed(a,b); fx=fx+a; fy=fy+b; wait(1) end
  for i=1,60 do wait(4); local x,y=pos(); local a,b=tx-x,ty-y
    if math.abs(a)<1 and math.abs(b)<1 then return end
    feed(clamp(r(a),12),clamp(r(b),12)) end
  local x,y=pos(); say("stuck at "..x..","..y.." wanted "..tx..","..ty) end
local keys={}
local function key(name,v) local f=keys[name]; if not f then for t,p in pairs(mach.ioport.ports) do for n,g in pairs(p.fields) do if n==name and not g.is_analog then f=g end end end; keys[name]=f end
  if not f then say("no key "..name) else f:set_value(v) end end
local steps={}
function steps.m(a) move(tonumber(a[1]),tonumber(a[2]),tonumber(a[3])) end
function steps.down() MB:set_value(1); wait(9) end
function steps.up() MB:set_value(0); wait(9) end
function steps.c(a) move(tonumber(a[1]),tonumber(a[2]),tonumber(a[3])); wait(8); steps.down(); steps.up() end
function steps.dc(a) move(tonumber(a[1]),tonumber(a[2]),tonumber(a[3])); wait(8); for i=1,2 do MB:set_value(1); wait(5); MB:set_value(0); wait(5) end end
function steps.p(a) move(tonumber(a[1]),tonumber(a[2]),tonumber(a[3])); wait(8); steps.down() end
function steps.r(a) move(tonumber(a[1]),tonumber(a[2]),tonumber(a[3])); wait(12); steps.up() end
function steps.d(a) move(tonumber(a[1]),tonumber(a[2])); wait(8); steps.down(); wait(6); move(tonumber(a[3]),tonumber(a[4]),tonumber(a[5])); wait(12); steps.up() end
function steps.dq(a) move(tonumber(a[1]),tonumber(a[2])); wait(20); for i=1,2 do MB:set_value(1); wait(2); MB:set_value(0); wait(2) end wait(20) end
function steps.w(a) wait(r(tonumber(a[1])*60)) end
function steps.oa(a,rest) key("Command / Open Apple",1); wait(5); local l=rest:lower(); local D={["0"]="0  )",["1"]="1  !",["2"]="2  @",["3"]="3  #",["4"]="4  $",["5"]="5  %",["6"]="6  ^"}; local n=D[l] or l.."  "..l:upper(); key(n,1); wait(6); key(n,0); wait(4); key("Command / Open Apple",0); wait(6) end
function steps.k(a,rest) key(rest,1); wait(6); key(rest,0); wait(6) end
function steps.kd(a,rest) key(rest,1); wait(3) end
function steps.ku(a,rest) key(rest,0); wait(3) end
function steps.t(a,rest) for i=1,#rest do mach.natkeyboard:post(rest:sub(i,i)); wait(tonumber(TP or 11)) end wait(10) end
function steps.s(a,rest) mach.screens[":screen"]:snapshot(W.."/shots/"..rest..".png") end
function steps.rec(a,rest) mach.video:begin_recording(rest,"avi"); if logf then logf:close() end logf=io.open(rest:gsub("%.avi$",".log"),"w"); fr=0; mk=0 end
function steps.stop() mach.video:end_recording(); if logf then logf:close(); logf=nil end end
steps["until"]=function(a) local n=(mk or fr)+r(tonumber(a[1])*60)-fr; if n>0 then wait(n) end end
function steps.mark(a,rest) mk=fr; if logf then logf:write("MARK ",fr," ",rest,"\n") end end
function steps.save(a,rest) mach:save(rest); wait(4) end
function steps.load(a,rest) mach:load(rest); wait(4) end
function steps.img(a,rest) for t,i in pairs(mach.images) do say(t.." "..tostring(i.filename)) end end
function steps.fields() for t,p in pairs(mach.ioport.ports) do for n,f in pairs(p.fields) do say(t.." | "..n.." | "..tostring(f.is_analog)) end end end
function steps.exit() mach:exit() end
local function runq(txt) for line in txt:gmatch("[^\n]+") do local c,rest=line:match("^(%S+)%s*(.*)$"); local a={}; for w in rest:gmatch("%S+") do a[#a+1]=w end
  if steps[c] then steps[c](a,rest) else say("unknown "..line) end end end
local function init() MX=field("mouse","Mouse X") ; MY=field("mouse","Mouse Y"); MB=field("mouse","Mouse Button")
 if not MX then for t,p in pairs(mach.ioport.ports) do for n,f in pairs(p.fields) do if n:match("Mouse X") then MX=f elseif n:match("Mouse Y") then MY=f elseif n=="Mouse Button 0" then MB=f end end end end end
sub = emu.add_machine_frame_notifier(function()
  if logf then local x,y=pos(); logf:write(fr," ",x*sx()," ",y," ",sx(),"\n") end
  fr=fr+1
  if co then local ok,e=coroutine.resume(co); if not ok then say("ERR "..tostring(e)); end
    if coroutine.status(co)=="dead" then co=nil; local f=io.open(W.."/cfg/done.txt","w"); f:write("done ",tostring(mach.time:as_double()),"\n"); f:close() end return end
  if fr%6==0 then local f=io.open(W.."/cfg/q.txt","r"); if f then local b=f:read("a"); f:close(); os.remove(W.."/cfg/q.txt"); init(); co=coroutine.create(function() runq(b) end) end end
end)
