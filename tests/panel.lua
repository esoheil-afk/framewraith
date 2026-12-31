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
dofile(arg[1] .. '/net.lua')
dofile(arg[1] .. '/draw.lua')
for _ = 1, 3 do conky_room(); conky_draw() end
print('made ' .. made .. ' gone ' .. gone)
