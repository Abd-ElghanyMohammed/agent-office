#!/usr/bin/env python3
"""Walk out of your cubicle, and a camera you can drive with a thumb.

Applied to index.html at commit 47279292 (18 Dec 2026, 01:47) to make the
shipped file at 858fe198.

  1  seat pad      the seat sat inside the solid desk box, so every step from
                   the seat was refused and the character was frozen. A small
                   standing pad at each seat lets you get up and step out.
  2  touch camera  one finger looks around, two fingers pinch to zoom, panning
                   off on touch, zoom clamped so the camera cannot end up inside
                   the character or across the room.
  3  tap tolerance a finger wobbles more than a mouse: 9 px was throwing taps
                   away as drags, 16 px is forgiving without stealing drags.
  4  touch targets on-screen buttons get a 44 px minimum on touch screens.

Usage: python3 patch-2026-12-18-floor.py base.html index.html
"""
import re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'base.html'
out_path = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
html = open(src, encoding='utf-8').read()
CSS = '@media (pointer:coarse){button{min-height:44px;min-width:44px;padding:8px 14px;font-size:15px}.board-btn{min-height:48px;padding:12px 20px;font-size:16px}}'
edits = [
 [
  "if(px>bx-1.62-R&&px<bx+1.62+R&&pz>bz-2.13-R&&pz<bz-2.05+R)return!0;",
  "if(Math.abs(px-bx)<.5&&pz>bz-.2&&pz<bz+.7)continue;if(px>bx-1.62-R&&px<bx+1.62+R&&pz>bz-2.13-R&&pz<bz-2.05+R)return!0;"
 ],
 [
  "enablePan:!0,touches:{ONE:Od.ROTATE,TWO:Od.DOLLY_PAN}",
  "enablePan:!1,minDistance:2.4,maxDistance:34,touches:{ONE:Od.ROTATE,TWO:Od.DOLLY_PAN}"
 ],
 [
  "Math.hypot((s.clientX||0)-c.x,(s.clientY||0)-c.y)>9",
  "Math.hypot((s.clientX||0)-c.x,(s.clientY||0)-c.y)>16"
 ]
]
for i, (a, b) in enumerate(edits, 1):
    n = html.count(a)
    print('edit %d count=%d' % (i, n))
    if n != 1:
        sys.exit('ABORT: anchor %d not unique' % i)
    html = html.replace(a, b)
if CSS not in html:
    i = html.rfind('</style>')
    html = html[:i] + CSS + html[i:]
open(out_path, 'w', encoding='utf-8').write(html)
print('written', out_path, len(html))
