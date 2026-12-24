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

-- Plain names for the system's own programs. Apps keep theirs.
local plain = {
  kwin_wayland = 'Windows on screen', plasmashell = 'Desktop and taskbar', conky = 'This panel',
  Xwayland = 'Older apps', pipewire = 'Sound', wireplumber = 'Sound', baloo_file = 'File search',
  packagekitd = 'Updates', uupd = 'Updates', bootc = 'Updates', ['rpm-ostreed'] = 'Updates', systemd = 'System',
  vmtoolsd = 'VMware tools', ksystemstats = 'Hardware readings', dolphin = 'Files', konsole = 'Terminal',
}
function conky_top_name(i)
  local name = conky_parse('${top name ' .. i .. '}'):gsub('^%s+', ''):gsub('%s+$', '')
  if name:match('^kworker') or name:match('^ksoftirqd') or name:match('^irq/') then return 'System' end
  return plain[name] or name
end
