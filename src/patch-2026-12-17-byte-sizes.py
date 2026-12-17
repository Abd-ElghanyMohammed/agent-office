#!/usr/bin/env python3
"""Byte sizes in the computer and file lists.

Before: an empty file showed "1 KB" and a computer holding a few hundred bytes
showed "0 KB". After: 0 B, 512 B, 1.4 KB, 3.2 MB.

Usage: python3 patch-2026-12-17-byte-sizes.py base.html index.html
Applies to index.html at commit f87b256f.
"""
import re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'base.html'
out_path = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
html = open(src, encoding='utf-8').read()
FMT = '(b=>(b<1024?(b||0)+" B":b<1048576?(b/1024).toFixed(1)+" KB":(b/1048576).toFixed(1)+" MB"))'
edits = [
    ('Math.round(d.used_bytes/1024)+" KB / "+Math.round(d.quota_bytes/1048576)+" MB"',
     FMT + '(d.used_bytes||0)+" / "+Math.round(d.quota_bytes/1048576)+" MB"'),
    ('Math.max(1,Math.round(f.byte_size/1024))+" KB"', FMT + '(f.byte_size||0)'),
    ('Math.max(1,Math.round((f.byte_size||0)/1024))+" KB"', FMT + '(f.byte_size||0)'),
    ('((dt.used_bytes||0)<1024?(dt.used_bytes||0)+" B":Math.round((dt.used_bytes||0)/1024)+" KB")', FMT + '(dt.used_bytes||0)'),
]
for i, (a, b) in enumerate(edits, 1):
    n = html.count(a)
    print('edit %d count=%d' % (i, n))
    if n != 1:
        sys.exit('ABORT: anchor %d not unique' % i)
    html = html.replace(a, b)
open(out_path, 'w', encoding='utf-8').write(html)
print('written', out_path, len(html))
