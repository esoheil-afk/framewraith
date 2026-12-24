-- Speed of whichever connection is in use right now: cable, Wi-Fi or VPN.
local function card()
  local f = io.open('/proc/net/route')
  if not f then return nil end
  local found
  for line in f:lines() do
    local name, target = line:match('^(%S+)%s+(%x+)')
    if target == '00000000' and not found then found = name end
  end
  f:close()
  return found
end

local function speed(what)
  local name = card()
  return name and tonumber(conky_parse('${' .. what .. ' ' .. name .. '}')) or 0
end

local function words(kib)
  if kib >= 1024 then return string.format('%.1f MB/s', kib / 1024) end
  return string.format('%d KB/s', math.floor(kib + 0.5))
end

function conky_net_down() return words(speed('downspeedf')) end
function conky_net_up() return words(speed('upspeedf')) end
function conky_net_graph() return speed('downspeedf') end
