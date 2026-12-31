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
function conky_net_up_number() return speed('upspeedf') end

-- Runs a block of switchkit-info every so often, and right away when one of our
-- switches says something changed. Looking at that note costs nothing.
local info = os.getenv('SWITCHKIT_INFO') or 'switchkit-info'
local note = (os.getenv('XDG_RUNTIME_DIR') or '/tmp') .. '/switchkit-changed'
local kept = {}
function conky_block(name, seconds)
  local f = io.open(note)
  local stamp = f and f:read('*l') or ''
  if f then f:close() end
  local old = kept[name]
  if not old or old.stamp ~= stamp or os.time() - old.at >= tonumber(seconds) then
    local out = io.popen(info .. ' ' .. name)
    local text = out and out:read('*a') or ''
    if out then out:close() end
    old = { stamp = stamp, at = os.time(), text = (text:gsub('%s+$', '')) }
    kept[name] = old
  end
  return old.text
end

-- Plain names for the system's own programs. Apps keep theirs.
local plain = {
  kwin_wayland = 'Windows on screen', plasmashell = 'Desktop and taskbar', conky = 'This panel',
  Xwayland = 'Older apps', pipewire = 'Sound', wireplumber = 'Sound', baloo_file = 'File search',
  packagekitd = 'Updates', uupd = 'Updates', bootc = 'Updates', ['rpm-ostreed'] = 'Updates', ['rpm-ostree'] = 'Updates', systemd = 'System',
  vmtoolsd = 'VMware tools', ksystemstats = 'Hardware readings', dolphin = 'Files', konsole = 'Terminal', steam = 'Steam', steamwebhelper = 'Steam',
}
-- Many programs only say "python3". The file they run says which one it is.
local proc = os.getenv('SWITCHKIT_PROC') or '/proc'
function script_name(pid)
  local f = io.open(proc .. '/' .. pid .. '/cmdline')
  local line = f and f:read('*a') or ''
  if f then f:close() end
  local first = true
  for word in line:gmatch('%Z+') do
    if not first then
      if word:sub(1, 1) == '/' then return ({ ['switchkit-welcome'] = 'The Hub', ['switchkit-pc'] = 'This PC' })[word:match('[^/]+$')] or word:match('[^/]+$') end
      if word == '-c' or word == '-m' then break end
    end
    first = false
  end
end
function conky_top_name(i)
  local name = conky_parse('${top name ' .. i .. '}'):gsub('^%s+', ''):gsub('%s+$', '')
  if name:match('^btrfs%-') then return 'Saving to the disk' end
  if name:match('^kworker') or name:match('^ksoftirqd') or name:match('^irq/') then return 'System' end
  if name:match('^python') then
    local script = script_name(conky_parse('${top pid ' .. i .. '}'):gsub('%s+', ''), nil)
    if script then return script end
  end
  return plain[name] or name
end

-- How busy the whole processor is, counted from the kernel's own numbers. Under 10 it
-- gets a decimal: on 24 threads, one busy app is only 4%, and a quiet PC looked stuck at 0.
local was, busy = nil, 0
local function use()
  local f = io.open('/proc/stat')
  if not f then return busy end
  local all, idle, i = 0, 0, 0
  for n in f:read('*l'):gmatch('%s(%d+)') do
    i = i + 1
    if i <= 8 then all = all + n end
    if i == 4 or i == 5 then idle = idle + n end
  end
  f:close()
  if not was then was = { all = all, idle = idle } end
  if all - was.all >= 50 then
    busy = math.max(0, math.min(100, 100 * (1 - (idle - was.idle) / (all - was.all))))
    was = { all = all, idle = idle }
  end
  return busy
end
function conky_cpu_bar() return use() end
function conky_cpu_use()
  local now = use()
  return string.format(now < 9.95 and '%.1f%%' or '%.0f%%', now)
end

-- The speed of the fastest core right now. A virtual machine only knows /proc/cpuinfo.
function conky_cpu_speed()
  local top, i = 0, 0
  while true do
    local f = io.open('/sys/devices/system/cpu/cpu' .. i .. '/cpufreq/scaling_cur_freq')
    if not f then break end
    top = math.max(top, (tonumber(f:read('*l') or '') or 0) / 1000)
    f:close()
    i = i + 1
  end
  if top == 0 then
    for line in io.lines('/proc/cpuinfo') do top = math.max(top, tonumber(line:match('^cpu MHz%s*:%s*([%d.]+)') or '') or 0) end
  end
  return top > 0 and string.format('%d MHz', math.floor(top + 0.5)) or 'not known'
end

-- The power setting in plain words. Only reads the note the system keeps about it.
local power = os.getenv('SWITCHKIT_POWER_FILE') or '/etc/tuned/active_profile'
function conky_power()
  local f = io.open(power)
  local now = f and f:read('*l') or ''
  if f then f:close() end
  if now:find('^throughput%-performance') then return 'Track' end
  if now:find('^powersave') then return 'Cruise' end
  if now:find('^balanced') then return 'Street' end
  return now ~= '' and now or 'Not known'
end
