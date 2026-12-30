-- polls cmd.lua and runs it, answers to out.txt; helpers for keys, pictures and lossless recording
B = "~/work/cpc-model-universe/mame/"
M = manager.machine
SC = nil
FN = 0
function fld(tag, name) return M.ioport.ports[tag].fields[name] end
Q, W8 = {}, 0
REC = nil
function q(f) Q[#Q+1] = f end
SUB = emu.add_machine_frame_notifier(function()
  FN = FN + 1
  if not SC then SC = M.screens[":screen"] end
  if frame then frame() end
  if W8 > 0 then W8 = W8 - 1 else
    while true do
      local a = table.remove(Q, 1); if not a then break end
      local ok, r = pcall(a); if not ok then LOGE = r; print("ERR", r) r = 0 end
      if r and r > 0 then W8 = r - 1 break end
    end
  end
  if FN % 10 == 0 then
    local f = io.open(B.."cmd.lua"); if not f then return end
    local src = f:read("a"); f:close(); os.remove(B.."cmd.lua")
    local c, e = load(src, "cmd", "t", _ENV)
    local ok, res = false, e
    if c then ok, res = pcall(c) end
    local o = io.open(B.."out.txt", "w"); o:write(tostring(ok), " ", tostring(res), "\n"); o:close()
  end
end)
function snap(name) q(function() SC:snapshot(name) return 0 end) end
loadfile(B.."lib.lua", "t", _ENV)()
