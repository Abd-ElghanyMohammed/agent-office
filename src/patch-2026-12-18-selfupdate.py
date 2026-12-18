#!/usr/bin/env python3
"""Add a self-update check to a built index.html, plus a build stamp.

Usage: make.py <base.html> <out.html> <stamp> [badge]
  stamp   short hash written into the page and into version.json
  badge   "1" to add a visible build badge (test builds only)
"""
import hashlib, sys

base, out = sys.argv[1], sys.argv[2]
badge = len(sys.argv) > 4 and sys.argv[4] == "1"
stamp = sys.argv[3] if len(sys.argv) > 3 else hashlib.sha256(open(base, "rb").read()).hexdigest()[:12]

html = open(base, encoding="utf-8").read()
anchor = '<script type="module" crossorigin>'
assert html.count(anchor) == 1, "script anchor not unique"

UPDATER = (
    '<script>(function(){var B="%s";var K="fe.build.reload";var busy=false;'
    'document.documentElement.setAttribute("data-build",B);'
    'function go(s){if(sessionStorage.getItem(K)===s)return;sessionStorage.setItem(K,s);'
    'try{var u=new URL(location.href);u.searchParams.set("v",s);location.replace(u.toString())}'
    'catch(e){location.reload()}}'
    'function check(){if(busy||document.visibilityState==="hidden")return;busy=true;'
    'fetch("version.json?t="+Date.now(),{cache:"no-store"}).then(function(r){return r.ok?r.json():null})'
    '.then(function(j){var s=j&&j.build;if(s&&s!==B)go(s)})'
    '.catch(function(){}).then(function(){busy=false})}'
    'setTimeout(check,1500);'
    'document.addEventListener("visibilitychange",function(){if(!document.hidden)check()});'
    'window.addEventListener("focus",check);'
    'setInterval(check,180000)})();</script>'
) % stamp

BADGE = (
    '<div id="build-badge" style="position:fixed;left:8px;bottom:8px;z-index:99999;'
    'background:#c2185b;color:#fff;font:12px/1.4 system-ui;padding:4px 8px;border-radius:6px">'
    'build %s</div>' % stamp
)

html = html.replace(anchor, UPDATER + anchor, 1)
if badge:
    html = html.replace("</body>", BADGE + "</body>", 1)
open(out, "w", encoding="utf-8").write(html)
print("stamp", stamp, "written", out, len(html))
