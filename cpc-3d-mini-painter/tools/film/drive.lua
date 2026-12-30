-- drive 3D Studio in MAME from a step list (steps.txt), recording every changed screen
local W = os.getenv("W")
local scr = manager.machine.screens[":screen"]
local ports = manager.machine.ioport.ports
local keys = {}
for tag, port in pairs(ports) do for name, f in pairs(port.fields) do keys[name] = f end end
if os.getenv("LISTKEYS") then
  local o = io.open(W.."/keys.txt","w"); for tag, port in pairs(ports) do for name in pairs(port.fields) do o:write(tag,"\t",name,"\n") end end; o:close()
end
local steps = {}
for line in io.lines(W.."/"..(os.getenv("STEPS") or "steps.txt")) do if line:match("%S") and not line:match("^#") then steps[#steps+1] = line end end
local rec = io.open(W.."/rec.fifo","wb")
local log = io.open(W.."/events.log","w")
local frame, i, wait, last, idle = 0, 1, 0, nil, false
local q = {}
local function press(names, hold, gap)
  q[#q+1] = function() for _, n in ipairs(names) do assert(keys[n], "no key "..n):set_value(1) end return hold end
  q[#q+1] = function() for _, n in ipairs(names) do keys[n]:set_value(0) end return gap end
end
-- the editor's cursor is the only pen-1 (yellow) pixel inside the box
local mv = io.open(W.."/moves.log","w")
local function cursor()
  local px = scr:pixels()
  for row = 38, 236 do
    local s = px:sub((row*768+224)*4+1, (row*768+547)*4)
    local a = s:find("\0\255\255", 1, true)
    while a do
      if (a-1) % 4 == 0 then return 224 + (a-1)//4 - 64, (236-row)*2 end
      a = s:find("\0\255\255", a+1, true)
    end
  end
end
local held = {}
local function hold(want)
  local txt = ""
  for _, n in ipairs({"←","→","↑","↓"}) do
    if want[n] ~= held[n] then keys[n]:set_value(want[n] and 1 or 0); held[n] = want[n] end
    if held[n] then txt = txt..n end
  end
  return txt
end
local lasth, lastc = "", ""
local function note(h, x, y)
  local c = x.." "..y
  if h ~= lasth or c ~= lastc then mv:write(frame, " ", c, " ", h, "\n"); mv:flush(); lasth, lastc = h, c end
end
local function goto_xy(tx, ty)
  local settle = false
  local function f()
    local x, y = cursor()
    if not x then table.insert(q, 1, f) return 0 end
    local dx, dy = (tx - x)//4, (ty - y)//4
    local want = {}
    if math.abs(dx) > 2 then want[dx > 0 and "→" or "←"] = true end
    if math.abs(dy) > 2 then want[dy > 0 and "↑" or "↓"] = true end
    if next(want) then note(hold(want), x, y); settle = false; table.insert(q, 1, f) return 0 end
    note(hold({}), x, y)
    if not settle then settle = true; table.insert(q, 1, f) return 6 end
    if dx == 0 and dy == 0 then log:write(frame, "\tat ", x, " ", y, "\n"); return 8 end
    if dx ~= 0 then want[dx > 0 and "→" or "←"] = true end
    if dy ~= 0 then want[dy > 0 and "↑" or "↓"] = true end
    note(hold(want), x, y)
    table.insert(q, 1, function() note(hold({}), x, y); table.insert(q, 1, f) return 7 end)
    return 2
  end
  q[#q+1] = f
end
SUB = emu.add_machine_frame_notifier(function()
  frame = frame + 1
  if frame % ((wait > 200 or idle) and 25 or 1) ~= 0 and not (wait <= 0 and #q == 0 and not idle) then else
  local px = scr:pixels()
  if px ~= last then
    last = px
    rec:write(string.format("F %d %d %d %d\n", frame, scr.width, scr.height, #px)); rec:write(px)
  end
  end
  if wait > 0 then wait = wait - 1; return end
  if #q > 0 then wait = table.remove(q, 1)() or 0; return end
  local s = steps[i]
  if not s then -- wait for more steps from more.txt
    local m = io.open(W.."/more.txt")
    if m then for line in m:lines() do if line:match("%S") then steps[#steps+1] = line end end; m:close(); os.remove(W.."/more.txt")
    else wait = 49; idle = true end
    return end
  idle = false
  i = i + 1
  local op, arg = s:match("^(%S+)%s?(.*)$")
  log:write(frame, "\t", s, "\n"); log:flush()
  if op == "W" then wait = math.floor(tonumber(arg) * 50)
  elseif op == "T" then manager.machine.natkeyboard:post(arg); wait = 25 + #arg * 12
  elseif op == "K" then
    local n = {} for k in arg:gmatch("[^+]+") do n[#n+1] = k end
    press(n, 6, 6)
  elseif op == "S" then scr:snapshot(arg..".png")
  elseif op == "DISK" then
    local img; for tag, d in pairs(manager.machine.images) do if tag:match("upd765:0") then img = d end end
    img:unload(); local e = img:load(W.."/"..arg); log:write("load ", arg, " ", tostring(e), "\n")
  elseif op == "G" then local a, b = arg:match("(%d+) (%d+)"); goto_xy(tonumber(a), tonumber(b))
  elseif op == "M" then
    if arg == "done" then rec:write("E "..frame.."\n"); rec:close(); log:close(); manager.machine:exit() end
  end
end)
