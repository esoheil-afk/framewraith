-- Runs the side panel without conky or a screen, three times, and prints every word it draws.
-- arg[1] is the panel's folder. With a second word, the first card breaks on purpose.
local made, gone = 0, 0
package.preload['cairo'] = function() return true end
package.preload['cairo_xlib'] = function() return true end
setmetatable(_G, { __index = function(_, name)
  if name:match('^CAIRO_') then return 0 end
  if name:match('^cairo_') then return function() return 1 end end
end })
cairo_text_extents_t = { create = function() return { x_advance = 10 } end }
function cairo_create() made = made + 1; return made end
function cairo_destroy() gone = gone + 1 end
function cairo_show_text(_, words)
  if arg[2] == 'yes' and (words == 'Processor' or words == 'Storage') then error('broken on purpose') end
  print(words)
end
conky_window = { width = 370, height = 960 }
function conky_parse(what)
  if what:match('top name 1}') then return 'firefox' end
  if what:match('top cpu') then return '1.5' end
  return what:match('top name') and '' or '7'
end
-- Two seconds go by at every look, and a drive reads 100 MB and writes 1 MB in them.
local real_lines, real_time, looks = io.lines, os.time, 0
os.time = function(...) return ... and real_time(...) or 1000000 + 2 * looks end
io.lines = function(path, ...)
  if path ~= '/proc/diskstats' then return real_lines(path, ...) end
  looks = looks + 1
  local rows = { string.format('   8  0 sda 9 0 %d 5 9 0 %d 5 0 40 40', 204800 * looks, 2048 * looks), '   8  1 sda1 9 0 999999999 5 9 0 999999999 5 0 40 40', ' 252 0 zram0 9 0 999999999 5 9 0 9 5 0 4 4' }
  local at = 0
  return function() at = at + 1; return rows[at] end
end
dofile(arg[1] .. '/net.lua')
dofile(arg[1] .. '/draw.lua')
for _ = 1, 3 do conky_room(); conky_draw() end
print('made ' .. made .. ' gone ' .. gone)
