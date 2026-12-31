-- Draws the side panel: cards, bars, two gauges and the network lines.
-- It runs all day and during games. So: one look at the hardware every 5 seconds, one
-- drawing every 2 seconds, and nothing that moves in between.
require 'cairo'
pcall(require, 'cairo_xlib')

local use = os.getenv('SWITCHKIT_USE') or 'light'
local info = os.getenv('SWITCHKIT_INFO') or 'switchkit-info'
local here = os.getenv('SWITCHKIT_PANEL') or '/usr/share/switchkit/panel'
local addresses = os.getenv('SWITCHKIT_ADDRESSES')
local tallest = tonumber(os.getenv('SWITCHKIT_TALLEST') or '') or 960
local WIDTH, EDGE, PAD = 370, 14, 16
local RIGHT = WIDTH - EDGE - PAD
local LEFT = EDGE + PAD

local GREEN, WHITE, GRAY, DARK = { .18, .89, .61 }, { .96, .97, .98 }, { .70, .75, .78 }, { .27, .33, .36 }
local AMBER, RED = { .95, .72, .29 }, { .95, .27, .30 }
local cr
local size = cairo_text_extents_t:create()
pcall(function() tolua.takeownership(size) end)

-- Small tools ---------------------------------------------------------------------------
local function color(c, solid) cairo_set_source_rgba(cr, c[1], c[2], c[3], solid or 1) end

local function box(x, y, w, h, r)
  local a = math.pi / 2
  cairo_new_sub_path(cr)
  cairo_arc(cr, x + w - r, y + r, r, -a, 0)
  cairo_arc(cr, x + w - r, y + h - r, r, 0, a)
  cairo_arc(cr, x + r, y + h - r, r, a, 2 * a)
  cairo_arc(cr, x + r, y + r, r, 2 * a, 3 * a)
  cairo_close_path(cr)
end

local function font(points, bold)
  cairo_select_font_face(cr, bold and 'Inter SemiBold' or 'Inter Medium', CAIRO_FONT_SLANT_NORMAL, CAIRO_FONT_WEIGHT_NORMAL)
  cairo_set_font_size(cr, points)
end

local function width(words)
  cairo_text_extents(cr, words, size)
  return size.x_advance
end

-- side: 0 starts at x, 1 ends there, .5 is centered. "most" cuts what's too long.
local function say(words, x, y, points, c, bold, side, most)
  font(points, bold)
  if most and width(words) > most then
    while #words > 1 and width(words .. '\u{2026}') > most do words = words:gsub('[%z\1-\127\194-\244][\128-\191]*$', '') end
    words = words .. '\u{2026}'
  end
  local wide = width(words)
  color(c)
  cairo_move_to(cr, x - wide * (side or 0), y)
  cairo_show_text(cr, words)
  cairo_new_path(cr)   -- or the next circle starts with a line from here
  return wide
end

local function bar(y, part, c)
  local long = RIGHT - LEFT
  box(LEFT, y, long, 6, 3); color(DARK); cairo_fill(cr)
  part = math.max(0, math.min(1, part or 0))
  if part > 0 then box(LEFT, y, math.max(6, long * part), 6, 3); color(c or GREEN); cairo_fill(cr) end
end

local function gauge(x, y, r, part, c, track)
  local from, to = math.rad(140), math.rad(400)
  local thick = r * .17
  color({ .64, .69, .73 }); cairo_set_line_width(cr, math.max(1.2, r * .03)); cairo_arc(cr, x, y, r, 0, 2 * math.pi); cairo_stroke(cr)
  cairo_set_line_width(cr, thick)
  color(DARK); cairo_arc(cr, x, y, r * .82, from, to); cairo_stroke(cr)
  if track then color(RED); cairo_arc(cr, x, y, r * .82, math.rad(362), to); cairo_stroke(cr) end
  local at = from + (to - from) * math.max(0, math.min(1, part or 0))
  if part and part > 0 then color(c or GREEN); cairo_arc(cr, x, y, r * .82, from, at); cairo_stroke(cr) end
  if part then
    color(WHITE); cairo_set_line_cap(cr, CAIRO_LINE_CAP_ROUND); cairo_set_line_width(cr, r * .1)
    cairo_move_to(cr, x + math.cos(at) * r * .2, y + math.sin(at) * r * .2)
    cairo_line_to(cr, x + math.cos(at) * r * .58, y + math.sin(at) * r * .58); cairo_stroke(cr)
    cairo_set_line_cap(cr, CAIRO_LINE_CAP_BUTT)
  end
  color({ .64, .69, .73 }); cairo_arc(cr, x, y, r * .13, 0, 2 * math.pi); cairo_fill(cr)
end

-- What there is to show -------------------------------------------------------------------
local kept = {}
local function every(seconds, name, get)
  local one = kept[name]
  if not one or os.time() - one.at >= seconds then one = { at = os.time(), is = get(one and one.is) }; kept[name] = one end
  return one.is
end

local function lines_of(command)
  local out, found = io.popen(command), {}
  if out then for line in out:lines() do found[#found + 1] = line end; out:close() end
  return found
end

-- Where the sensors are is asked once. After that this reads the files itself: no helper
-- program has to start. Only Nvidia's driver has no files, and gets asked every 5 seconds.
local places
local function numbers()
  if not places then
    places = {}
    for _, line in ipairs(lines_of(info .. ' places')) do
      local name, value = line:match('^(%S+) (.+)$')
      if name then places[name] = value end
    end
  end
  local found = { why = places.why }
  if places.ask then
    for name, value in pairs(every(5, 'numbers', function()
      local said = {}
      for _, line in ipairs(lines_of(info .. ' numbers')) do
        local name, value = line:match('^(%S+) (.+)$')
        if name then said[name] = tonumber(value) or value end
      end
      return said
    end)) do found[name] = value end
    return found
  end
  local scale = { cpuheat = 1000, gpuheat = 1000, vram_used = 1073741824, vram_total = 1073741824 }
  for name, place in pairs(places) do
    if name ~= 'why' then
      local f = io.open(place)
      local value = f and tonumber(f:read('*l') or '')
      if f then f:close() end
      if value then found[name] = value / (scale[name] or 1) end
    end
  end
  return found
end

local function memory()
  local all, free = 1, 0
  for line in io.lines('/proc/meminfo') do
    all = tonumber(line:match('^MemTotal:%s+(%d+)')) or all
    free = tonumber(line:match('^MemAvailable:%s+(%d+)')) or free
    if free > 0 then break end
  end
  return (all - free) / 1048576, all / 1048576
end

local function in_the_pc(all)   -- 62.7 GB for programs is 64 GB in the PC, like About this PC says
  local whole = math.ceil(all / 4) * 4
  return all >= .92 * whole and whole or all
end

local function disk()   -- GB in tens, like on the box the drive came in
  return every(30, 'disk', function()
    local all, free = (lines_of('LC_ALL=C df -B1 --output=size,avail /var/home 2>/dev/null || LC_ALL=C df -B1 --output=size,avail /')[2] or ''):match('(%d+)%s+(%d+)')
    return { all = (tonumber(all) or 0) / 1e9, free = (tonumber(free) or 0) / 1e9 }
  end)
end

local ticks = {}
local function disk_speed()   -- KB/s read and written, all drives together. The system counts this anyway, looking costs nothing
  local now, sums = os.time(), { 0, 0 }
  for line in io.lines('/proc/diskstats') do
    local name, rest = line:match('^%s*%d+%s+%d+%s+(%S+)%s+(.*)$')
    if name and (name:match('^nvme%d+n%d+$') or name:match('^sd%a+$') or name:match('^vd%a+$') or name:match('^mmcblk%d+$')) then
      local seen = {}
      for n in rest:gmatch('%d+') do seen[#seen + 1] = tonumber(n) end
      local fresh, old = { at = now, seen[3], seen[7], speed = { 0, 0 } }, ticks[name]   -- in pieces of 512 bytes
      if old and now <= old.at then fresh = old
      elseif old then
        for k = 1, 2 do fresh.speed[k] = math.max(0, fresh[k] - old[k]) / 2 / (now - old.at) end
      end
      ticks[name] = fresh
      for k = 1, 2 do sums[k] = sums[k] + fresh.speed[k] end
    end
  end
  return sums[1], sums[2]
end

-- Browsers run as many programs with odd names. People know one name, so it shows once.
local same = { ['firefox-bin'] = 'Firefox', firefox = 'Firefox', ['Isolated Web Co'] = 'Firefox', ['Isolated Servic'] = 'Firefox', ['Web Content'] = 'Firefox',
  ['WebExtensions'] = 'Firefox', ['Privileged Cont'] = 'Firefox', ['RDD Process'] = 'Firefox', ['Socket Process'] = 'Firefox', ['Utility Process'] = 'Firefox',
  brave = 'Brave', chrome = 'Chrome', chromium = 'Chromium', ['claude-desktop'] = 'Claude', Discord = 'Discord', spotify = 'Spotify', ['AppRun.wrapped'] = 'An AppImage' }
local function most()
  local sums, order = {}, {}
  for i = 1, 10 do
    local raw = conky_parse('${top name ' .. i .. '}'):gsub('^%s+', ''):gsub('%s+$', '')
    local name = same[raw] or conky_top_name(i)
    if name ~= '' then
      if not sums[name] then sums[name] = 0; order[#order + 1] = name end
      sums[name] = sums[name] + (tonumber(conky_parse('${top cpu ' .. i .. '}')) or 0)
    end
  end
  table.sort(order, function(a, b) return sums[a] > sums[b] end)
  local out = {}
  for i = 1, 3 do
    out[i] = { '', '' }   -- always three lines, or the panel would jump
    if order[i] and (sums[order[i]] >= .05 or i == 1) then out[i] = { order[i], string.format(sums[order[i]] < 9.95 and '%.1f%%' or '%.0f%%', sums[order[i]]) } end
  end
  return out
end

local down, up, got, put = {}, {}, {}, {}
for i = 1, 30 do down[i], up[i], got[i], put[i] = 0, 0, 0, 0 end
local function remember(list, value) table.remove(list, 1); list[#list + 1] = value end

local function shield()
  local rows = {}
  for line in (conky_block('shield', 15) .. '\n'):gmatch('(.-)\n') do
    local name, state, words = line:match('^(.-)\t(.-)\t(.*)$')
    if name then rows[#rows + 1] = { name, words, state == 'on' and GREEN or state == 'look' and AMBER or WHITE } end
  end
  return rows
end

-- The text blocks have conky's own marks in them, like ${alignr}.
local function plain_rows(name, seconds)
  local rows = {}
  for line in (conky_block(name, seconds) .. '\n'):gmatch('(.-)\n') do
    local left, right = line:gsub('%${color%d?}', ''):match('^(.-)%${alignr}(.*)$')
    if left then rows[#rows + 1] = { left, right, WHITE } end
  end
  return rows
end

local function heat(c)
  if type(c) ~= 'number' then return nil end
  c = math.floor(c + .5)   -- AMD processors say 51.875, and %d stops at anything that isn't whole
  return string.format('%d °C / %d °F', c, math.floor(c * 9 / 5 + 32.5))
end
local function mood(c, warm, hot)   -- color, and a word for people who don't see it well
  if type(c) ~= 'number' or c < warm then return GREEN, nil end
  if c < hot then return AMBER, 'Warm' end
  return RED, 'Hot'
end
local function gb(n) return n < 9.95 and (string.format('%.1f', n):gsub('%.0$', '')) or string.format('%.0f', n) end

-- The cards: each one is { how tall, how to draw it at y } -----------------------------------
local signs = {}
function signs.network(x, y)
  cairo_set_line_width(cr, 2)
  for _, one in ipairs({ { x + 4, 1 }, { x + 13, -1 } }) do
    local mid, tip = one[1], y - 7 + 7 * one[2]
    cairo_move_to(cr, mid, y - 14); cairo_line_to(cr, mid, y); cairo_move_to(cr, mid - 4, tip - 4 * one[2]); cairo_line_to(cr, mid, tip); cairo_line_to(cr, mid + 4, tip - 4 * one[2])
  end
  cairo_stroke(cr)
end
function signs.most(x, y)
  for i, tall in ipairs({ 8, 14, 11 }) do box(x + (i - 1) * 6.5, y - tall, 4, tall, 1.5) end
  cairo_fill(cr)
end
function signs.storage(x, y)
  cairo_set_line_width(cr, 1.8); box(x + 1, y - 7, 17, 8, 2); cairo_stroke(cr)
  cairo_move_to(cr, x + 1, y - 5); cairo_line_to(cr, x + 4, y - 14); cairo_line_to(cr, x + 15, y - 14); cairo_line_to(cr, x + 18, y - 5); cairo_stroke(cr)
end
function signs.protection(x, y)
  cairo_set_line_width(cr, 1.8); cairo_move_to(cr, x + 9, y - 15); cairo_line_to(cr, x + 16, y - 12); cairo_line_to(cr, x + 16, y - 7)
  cairo_curve_to(cr, x + 16, y - 3, x + 12, y, x + 9, y + 1); cairo_curve_to(cr, x + 6, y, x + 2, y - 3, x + 2, y - 7); cairo_line_to(cr, x + 2, y - 12); cairo_close_path(cr)
  cairo_move_to(cr, x + 6, y - 7); cairo_line_to(cr, x + 8.4, y - 4.6); cairo_line_to(cr, x + 12.4, y - 9.4); cairo_stroke(cr)
end

local function heading(words, sign, y)
  color(GREEN); signs[sign](LEFT, y + 28); say(words, LEFT + 28, y + 28, 16, GREEN, true)
end
local function line(name, value, y, c, bold)
  local wide = say(value, RIGHT, y, 15.5, c or WHITE, bold ~= false, 1, 190)
  say(name, LEFT, y, 15.5, WHITE, false, 0, RIGHT - LEFT - wide - 12)
end

local function rows_card(rows)   -- { name, value, color, part (a bar), color of the bar, sign }
  local tall = 14
  for _, one in ipairs(rows) do tall = tall + (one.part and 49 or 31) end
  return { tall, function(y)
    y = y + 14
    for _, one in ipairs(rows) do
      if one.power then
        say(one[2], RIGHT, y + 16, 15.5, WHITE, true, 1)
        local part = ({ Cruise = .2, Street = .5, Track = .8 })[one[2]]
        gauge(RIGHT - width(one[2]) - 22, y + 10, 12, part, GREEN, one[2] == 'Track')
        say(one[1], LEFT, y + 16, 15.5, WHITE)
      else
        line(one[1], one[2], y + 15, one[3])
        if one.small then
          font(15.5, true)
          local shift = width(one[2]) + 12
          say(one.small, RIGHT - shift, y + 15, 14, GRAY, false, 1)
        end
      end
      if one.part then bar(y + 26, one.part, one.tint); y = y + 49 else y = y + 31 end
    end
  end }
end

local function list_card(title, sign, rows)
  return { 42 + 30 * #rows + 6, function(y)
    heading(title, sign, y)
    for i, one in ipairs(rows) do line(one[1], one[2], y + 28 + 30 * i, one[3]) end
  end }
end

local function wave(values, x, y, w, h, c, calm)
  local top = calm or 64   -- KB/s. A quiet line stays flat
  for _, one in ipairs(values) do top = math.max(top, one) end
  local function to(i) return x + w * (i - 1) / (#values - 1), y + h - (h - 2) * values[i] / top end
  cairo_move_to(cr, x, y + h)
  for i = 1, #values do cairo_line_to(cr, to(i)) end
  cairo_line_to(cr, x + w, y + h); cairo_close_path(cr); color(c, .18); cairo_fill(cr)
  for i = 1, #values do (i == 1 and cairo_move_to or cairo_line_to)(cr, to(i)) end
  color(c); cairo_set_line_width(cr, 1.8); cairo_set_line_join(cr, CAIRO_LINE_JOIN_ROUND); cairo_stroke(cr)
  local lx, ly = to(#values); cairo_arc(cr, lx, ly, 3, 0, 2 * math.pi); cairo_fill(cr)
end

local function network_card()
  local extra = addresses == 'local' and plain_rows('addresses', 10) or addresses == 'public' and plain_rows('alladdresses', 10) or {}
  return { 160 + (#extra > 0 and 30 * #extra + 6 or 0), function(y)
    heading('Network', 'network', y)
    for i, one in ipairs({ { 'Down', down, conky_net_down(), GREEN, 1 }, { 'Up', up, conky_net_up(), WHITE, -1 } }) do
      local at = y + 14 + 57 * i
      local number, unit = one[3]:match('^(%S+) (%S+)$')
      color(one[4]); cairo_set_line_width(cr, 2)
      local tip = at - 6 + 7 * one[5]
      cairo_move_to(cr, LEFT + 6, at - 13); cairo_line_to(cr, LEFT + 6, at + 1); cairo_move_to(cr, LEFT + 1, tip - 5 * one[5]); cairo_line_to(cr, LEFT + 6, tip); cairo_line_to(cr, LEFT + 11, tip - 5 * one[5]); cairo_stroke(cr)
      say(one[1], LEFT + 20, at, 15, one[4])
      local wide = say(number or '0', LEFT + 72, at + 1, 23, WHITE, true)
      say(unit or '', LEFT + 78 + wide, at + 1, 13.5, GRAY)
      wave(one[2], RIGHT - 112, at - 20, 108, 26, one[4])
      if i == 1 then color(DARK); cairo_set_line_width(cr, 1); cairo_move_to(cr, LEFT, at + 21.5); cairo_line_to(cr, RIGHT, at + 21.5); cairo_stroke(cr) end
    end
    for i, one in ipairs(extra) do line(one[1], one[2], y + 146 + 30 * i, WHITE, false) end
  end }
end

local function speed_words(kib)
  if kib >= 1023.5 then return string.format(kib >= 102400 and '%.0f' or '%.1f', kib / 1024), 'MB/s' end
  return string.format('%.0f', kib), 'KB/s'
end
local function drives_card(room)   -- Sam's idea: read and write, like the network
  return { 112, function(y)
    heading('Drives', 'storage', y)
    local low = room.all > 0 and room.free / room.all < .1
    say(string.format('%.0f GB free', room.free), RIGHT, y + 28, 15.5, low and AMBER or WHITE, true, 1)
    for i, one in ipairs({ { 'Read', got, GREEN }, { 'Write', put, WHITE } }) do
      local at = y + 32 + 30 * i
      local number, unit = speed_words(one[2][#one[2]])
      say(one[1], LEFT, at, 15, one[3])
      local wide = say(number, LEFT + 72, at, 15.5, WHITE, true)
      say(unit, LEFT + 78 + wide, at, 13.5, GRAY)
      wave(one[2], RIGHT - 112, at - 15, 108, 18, one[3], 2048)
    end
  end }
end

local function gauges_card(n)
  return { 204, function(y)
    local both = { { 'Processor', n.cpu, n.cpuheat, 85, 95 }, { 'Graphics', n.gpu, n.gpuheat, 80, 90 } }   -- processor first everywhere: Sam's choice
    for i, one in ipairs(both) do
      local x = WIDTH / 2 + (i == 1 and -78 or 78)
      local tint, word = mood(one[3], one[4], one[5])
      say(one[1], x, y + 30, 15.5, WHITE, true, .5)
      gauge(x, y + 104, 58, one[2] and one[2] / 100, tint)
      say(one[2] and string.format('%.0f%%', one[2]) or 'No reading', x, y + 144, one[2] and 25 or 13, WHITE, true, .5)
      say((heat(one[3]) or n.why or '') .. (word and '  ' .. word or ''), x, y + 186, 13.5, word and tint or GRAY, word ~= nil, .5, 148)
    end
    color(DARK); cairo_set_line_width(cr, 1); cairo_move_to(cr, WIDTH / 2, y + 18); cairo_line_to(cr, WIDTH / 2, y + 190); cairo_stroke(cr)
  end }
end

local function cards()
  local n = numbers()
  n.cpu = conky_cpu_bar()
  local used, all = memory()
  local ram = { 'Memory', gb(used) .. ' of ' .. gb(in_the_pc(all)) .. ' GB', part = used / all, tint = used / all > .9 and AMBER or GREEN }
  local room = disk()
  local space = { 'Free space', string.format('%.0f GB', room.free), room.all > 0 and room.free / room.all < .1 and AMBER or WHITE }
  local power = { 'Power mode', conky_power(), power = true }
  local top = list_card('Using the most', 'most', most())
  if use == 'gaming' then
    local first = {}
    first[1] = { 'Processor speed', (conky_cpu_speed():gsub('^(%d+) MHz$', function(m) return string.format('%.1f GHz', m / 1000) end)) }
    first[2] = ram
    if n.vram_total then first[3] = { 'Graphics memory', gb(n.vram_used) .. ' of ' .. gb(n.vram_total) .. ' GB', part = n.vram_used / n.vram_total } end
    first[#first + 1] = power
    return { gauges_card(n), rows_card(first), drives_card(room), network_card(), top }
  end
  if use == 'work' then
    local up_for = math.floor((tonumber((io.lines('/proc/uptime')() or ''):match('^%d+')) or 0) / 60)
    local storage = { 116, function(y)
      heading('Storage', 'storage', y)
      local wide = say(string.format('%.0f GB', room.free), LEFT, y + 68, 25, WHITE, true)
      say(string.format('free of %.0f', room.all), LEFT + wide + 14, y + 68, 14, GRAY)
      local part = room.all > 0 and 1 - room.free / room.all or 0
      say(string.format('%.0f%% used', part * 100), RIGHT, y + 68, 15, WHITE, true, 1)
      bar(y + 88, part, part > .9 and AMBER or GREEN)
    end }
    return { storage, network_card(), list_card('Protection', 'protection', shield()),
      rows_card({ ram, { 'Time on', up_for >= 60 and string.format('%d h %d min', up_for // 60, up_for % 60) or up_for .. ' min' } }), top }
  end
  local wall = 'Not known'
  for _, one in ipairs(shield()) do if one[1] == 'Firewall' then wall = { one[2], one[3] } end end
  local gtint = mood(n.gpuheat, 80, 90); local ctint = mood(n.cpuheat, 85, 95)
  local three = { { 'Processor', conky_cpu_use(), part = n.cpu / 100, small = heat(n.cpuheat), tint = ctint } }
  if n.gpu then three[2] = { 'Graphics', string.format('%.0f%%', n.gpu), part = n.gpu / 100, small = heat(n.gpuheat), tint = gtint } end
  three[#three + 1] = ram; three[#three + 1] = power
  return { rows_card(three), network_card(), top, rows_card({ space, { 'Firewall', type(wall) == 'table' and wall[1] or wall, type(wall) == 'table' and wall[2] or WHITE } }) }
end

-- Every update: what fits, how tall that is, and the drawing ----------------------------------
local now, tall = {}, 0
function conky_room()
  remember(down, tonumber(conky_net_graph()) or 0); remember(up, conky_net_up_number())
  local read, written = disk_speed(); remember(got, read); remember(put, written)
  now, tall = {}, 74
  for _, one in ipairs(cards()) do
    if tall + one[1] + 11 > tallest and #now > 0 then break end   -- a small screen leaves out what's at the bottom
    now[#now + 1] = one
    tall = tall + one[1] + 11
  end
  tall = tall + 3
  return '${voffset ' .. math.max(1, tall - 4) .. '}'
end

local logo
local told = {}
local function careful(what, ...)   -- one bad reading never takes the rest of the panel along
  local fine, why = pcall(...)
  if not fine and not told[what] then told[what] = true; io.stderr:write('side panel, ', what, ': ', tostring(why), '\n') end
end
local function draw_all()
  local shift = tonumber(os.getenv('SWITCHKIT_SHIFT') or '')
  if shift then cairo_translate(cr, shift, 0) end   -- only for pictures of all three
  box(.5, .5, WIDTH - 1, tall - 1, 20); cairo_set_source_rgba(cr, .043, .063, .075, .62); cairo_fill_preserve(cr)
  cairo_set_source_rgba(cr, .6, .68, .72, .38); cairo_set_line_width(cr, 1); cairo_stroke(cr)
  logo = logo or cairo_image_surface_create_from_png(here .. '/logo.png')
  local wide = cairo_image_surface_get_width(logo)
  if wide > 0 then
    cairo_save(cr); cairo_translate(cr, 20, 19); cairo_scale(cr, 34 / wide, 34 / wide); cairo_set_source_surface(cr, logo, 0, 0); cairo_paint(cr); cairo_restore(cr)
  end
  say(every(86400, 'title', function() return lines_of(info .. ' title')[1] or 'Linux' end), 64, 43, 20, WHITE, true)
  say(every(86400, 'version', function() return (lines_of(info .. ' version')[1] or ''):match('^%S*') end), WIDTH - 20, 42, 13, GREEN, true, 1)
  local y = 68
  for i, one in ipairs(now) do
    box(EDGE + .5, y + .5, WIDTH - 2 * EDGE - 1, one[1] - 1, 12); cairo_set_source_rgba(cr, .043, .063, .075, .55); cairo_fill_preserve(cr)
    cairo_set_source_rgba(cr, .6, .68, .72, .22); cairo_set_line_width(cr, 1); cairo_stroke(cr)
    cairo_save(cr); careful('card ' .. i, one[2], y); cairo_restore(cr); cairo_new_path(cr)
    y = y + one[1] + 11
  end
end
function conky_draw()
  if not conky_window or conky_window.width == 0 or #now == 0 then return end
  local face = cairo_xlib_surface_create(conky_window.display, conky_window.drawable, conky_window.visual, conky_window.width, conky_window.height)
  cr = cairo_create(face)
  careful('frame', draw_all)
  cairo_destroy(cr); cairo_surface_destroy(face); cr = nil   -- always, or the memory fills up
end
