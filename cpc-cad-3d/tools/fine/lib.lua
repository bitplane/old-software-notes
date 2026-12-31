function ret() tap('return', 8, 10) end
function key(k, s) tap(k, 20, 5) sec(s or 3) end
function pos() sec(.5) return sw(0xb697)-3, sw(0xb699)-5 end
function goto_(x, y, rd)
  rd = rd or pos
  for i=1,80 do
    local cx, cy = rd()
    if cx==x and cy==y then return end
    local d, k
    if cx~=x then d=math.abs(x-cx); k = x>cx and "right" or "left" else d=math.abs(y-cy); k = y>cy and "up" or "down" end
    tap(k, d<=1 and 1 or math.floor((d-1)*2), 1)
  end
  error("goto " .. x .. "," .. y .. " failed")
end
function boot() sec(4) typ('run"dim\n') sec(25) tap('space',20) sec(3) tap('2',20) sec(45) end
function create() key('c', 8) end
-- points {{x,y},...}: F on the first, U on the others; entries {x,y,h} are an arc of height h ending there
function draw(p)
  goto_(p[1][1], p[1][2]) key('f', 3)
  for i=2,#p do
    goto_(p[i][1], p[i][2])
    if p[i][3] then key('a', 4) typ(p[i][3] .. "\n") sec(25) else key('u', 3) end
  end
end
function close() key('e', 8) end                                -- E: join to the first point, end of plane
function plane(p) draw(p) close() end
function answers(t)
  for i,v in ipairs(t) do v=tostring(v); if #v>=5 then typ(v) else typ(v .. "\n") end sec(2) end
end
-- treat{factor, alfa, beta, gamma, incx, incy, incz}
function treat(t) tap("t", 30, 5) sec(5) answers(t) sec(40) end
function at(z) treat{0,0,0,0,0,0,z} end
function keep() tap('e', 40, 5) sec(6) end                       -- leave rectify mode
function newplane() key('n', 8) keep() end
-- points of the plane in work, as the program holds them: &72A8, four bytes a point, Y then X
function tab(i) return sw(0x72a8+i*4+2), sw(0x72a8+i*4) end
-- rectify mode: moves = {[point number from 0] = {x,y}}; Return steps, C takes the change, E leaves
function rectify(moves, last)
  local done = 0
  for i=1,last do
    if moves[i] then
      local want = i==1 and 0 or i
      while done < want do tap('return', 1, 10) sec(3) done = done + 1 end
      goto_(moves[i][1], moves[i][2], function() sec(.5) return tab(i) end)
      tap('c', 20, 5) sec(3)
    end
  end
  keep()
end
function save(name, date, time, pass)
  key("s", 70)
  typ(name .. "\n") sec(3) typ((date or "01/01/86") .. "\n") sec(3) typ((time or "12.00") .. "\n") sec(3) typ((pass or "CAD") .. "\n") sec(40)
end
function load_(name) key('l', 10) typ(name .. "\n") sec(30) end
function cubeobj() plane{{-30,30},{30,30},{30,-30},{-30,-30}} at(40) newplane() at(-40) end
SQ = {{-30,30},{30,30},{30,-30},{-30,-30}}
function loaded() local s="" for i=0,11 do s=s..string.char(rb(0x841f+i)) end return (s:gsub("%s+$","")) end
function angle(a) return sw(0x7ce0 + 2*a) end
-- in Proyec, turning mode: bring ALFA (0), BETA (1), GAMMA (2) to the wanted value with f7/f8/f9
function turn(a, v)
  local k = ({ "f7", "f8", "f9" })[a+1]
  for i=1,60 do if angle(a)==v then return end tap(k, 12, 8) sec(3) say("angle", a, angle(a)) end
end
function dumptab() local s="" for i=0,30 do local x,y=tab(i) if x>32767 then x=x-65536 end if y>32767 then y=y-65536 end s=s..x..","..y..";" end return s end
function newobject() key('o', 10) end
function rectify_old(o, p, back, moves, last, t)
  key('r', 30) typ(o .. "\n") sec(2) typ(p .. "\n") sec(5) answers(back) sec(20) snap("rect.png")
  rectify(moves, last) treat(t)
end
function turn_and_move()
  key('p', 40) key('p', 10) turn(1, 20) turn(2, 30) key('copy', 10) sec(5)
  key('d', 10) tap('right', 60, 20) tap('up', 60, 20) sec(3) key('copy', 10) sec(5) snap("moved.png")
  key('e', 20) sec(10)
end
function ramfile() local n = rw(0x8418) - 34800 local t={} for i=0,n-1 do t[#t+1]=string.format("%02x", rb(34800+i)) end return n .. " " .. table.concat(t) end
function view(name, cota)
  load_(name) say("loaded", "[" .. loaded() .. "]") say("ram", ramfile()) snap("l.png")
  key('p', 40) snap("f.png") key('p', 10) turn(1, 20) turn(2, 30) key('copy', 10) sec(8) snap("u.png")
  if cota then key('e', 20) sec(10) key('c', 20) sec(40) snap("c0.png") key('c', 20) sec(15) key('c', 20) sec(25) snap("c2.png") key('c', 20) sec(25) snap("c3.png") end
end
