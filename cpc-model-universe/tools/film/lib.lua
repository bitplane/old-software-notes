KEYS = {}
for t, p in pairs(M.ioport.ports) do if t:find("kbrow") then for n, f in pairs(p.fields) do
  local k = n:match("^(%S+)"); if not n:find("P1") and k ~= "Keyboard" then KEYS[k] = f end
  if #k == 1 then KEYS[k:lower()] = f end end end end
KEYS[" "] = KEYS.Space
SHIFTED = {['"']="2", ["*"]=":", ["|"]="@", ["("]="8", [")"]="9", ["+"]=";", ["="]="-"}
KEYS["U"], KEYS["D"], KEYS["R"], KEYS["L"] = nil, nil, nil, nil
KEYS["↑"]=fld(":kbrow.0","↑")
A = {up="↑", down="↓", right="→", left="←"}
function K(n) return KEYS[A[n] or n] end
LOG = {}
function log(s) LOG[#LOG+1] = FN .. "\t" .. s end
function press(n, d, after) q(function() log("key "..n) K(n):set_value(1) return d or 5 end) q(function() K(n):set_value(0) return after or 12 end) end
function sh(on) q(function() KEYS.Shift:set_value(on and 1 or 0) return 3 end) end
function wait(s) q(function() return math.ceil(s * 50) end) end
function typ(s, gap) for c in s:gmatch(".") do local b = SHIFTED[c]
  if b then sh(true) press(b, 5, 3) sh(false) q(function() return gap or 8 end) else press(c, 5, gap or 9) end end end
function line(s, w) typ(s) wait(.3) press("Return") wait(w or 1) end
function mark(s) q(function() log("mark "..s) return 0 end) end
RI = emu.item(M.devices[":ram"].items["0/reinterpret_cast<u8 *>(m_pointer.get())"])
function rd(a) return RI:read(a) end
function ram(name) local f = io.open(B..name, "wb") f:write(RI:read_block(0, 65536)) f:close() end
function st() return FN .. " q" .. #Q .. " err=" .. tostring(LOGE) end
function menu(n, w) for i = 1, n do press("down", 5, 20) end wait(.2) press("Return") wait(w or 1.5) end
function ramq(n) q(function() ram(n) return 0 end) end
function save(n) q(function() M:save(n) return 5 end) end
function loadst(n) q(function() M:load(n) return 5 end) end
function cur(i) local a = 0xe8c + 2 * i; local v = rd(a) + 256 * rd(a + 1); if v > 32767 then v = v - 65536 end return v / 2 end
AX = { {"right","left",false}, {"up","down",false}, {"down","up",true} }
BRAKE = {9, 9, 9}
MOVES = {}
function axis(i, t)   -- drive one coordinate to t, looking at the cursor's own numbers
  q(function()
    local d = t - cur(i - 1); local a = AX[i]; if d == 0 then return 0 end
    local key = d > 0 and a[1] or a[2]; local fast = math.abs(d) > 13; local from = cur(i-1)
    local phase, n = "press", 0
    log("cur "..key..(a[3] and " shift" or ""))
    local function step()
      n = n + 1
      local d = t - cur(i - 1)
      if phase == "press" then if a[3] then KEYS.Shift:set_value(1) end K(key):set_value(1); phase = "hold"; table.insert(Q, 1, step) return fast and 3 or 3 end
      if phase == "hold" then
        if fast and math.abs(d) > BRAKE[i] and (d > 0) == (key == a[1]) and n < 600 then table.insert(Q, 1, step) return 1 end
        K(key):set_value(0); phase = "rel"; table.insert(Q, 1, step) return fast and 14 or 7 end
      KEYS.Shift:set_value(0)
      if d ~= 0 then axis(i, t); local f = table.remove(Q) table.insert(Q, 1, f) return 2 end
      return 0
    end
    table.insert(Q, 1, step) return 1
  end)
end
function to(x, y, z) q(function() KEYS.Shift:set_value(0) return 1 end) if x then axis(1, x) end if y then axis(2, y) end if z then axis(3, z) end
  q(function() log(("at %g %g %g"):format(cur(0), cur(1), cur(2))) return 6 end) end
function start() press("f8", 6, 18) end
function draw() q(function() NL = rd(LC or 0) return 0 end) press("f7", 6, 24) end
function dm(n, w) press("Esc") wait(1) menu(n, w) end   -- from design mode, choose DESIGN MENU item n
function ans(s, w) typ(s, 10) wait(.4) press("Return") wait(w or 1.5) end
-- film time: FT counts recorded pictures only; SPEED n keeps every n-th; CUT keeps none
FT, SPEED, CUT, VEND = 0, 1, true, 0
DUR = {}
for l in io.lines(B.."../dur.txt") do local k, v = l:match("(%S+) (%S+)"); DUR[k] = tonumber(v) * 50.080128 end
function log(s) LOG[#LOG+1] = FT .. "\t" .. s end
function frame()
  if CUT or not VID and not DRY then return end
  if FN % SPEED == 0 then FT = FT + 1; if VID then VID:write((SC:pixels())) end end
end
function fin(gap) local function f() if FT < VEND + (gap or 0) * 50 then table.insert(Q, 1, f) return 1 end return 0 end q(f) end
function say(k, gap) fin(gap or .45) q(function() log("say "..k) VEND = FT + DUR[k] return 0 end) end
function cut(on) q(function() CUT = on; log(on and "cut" or "roll") return 0 end) end
function speed(n) q(function() SPEED = n; log("speed "..n) return 0 end) end
function open_video() q(function() VID = io.popen("ffmpeg -v error -y -f rawvideo -pix_fmt bgr0 -s 768x272 -r 50.080128 -i - -c:v libx264rgb -qp 0 -preset ultrafast -threads 4 "..B.."../take.mkv", "w") end) end
function close_video() q(function() CUT = true; if VID then VID:close() VID = nil end
  local f = io.open(B.."../marks.txt", "w") f:write(table.concat(LOG, "\n").."\n") f:close() end) end
function yes() press("y", 6, 20) wait(.3) press("Return", 6, 10) end
