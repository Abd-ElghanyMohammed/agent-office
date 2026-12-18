#!/usr/bin/env python3
"""Sign out for real, and drop the cached roster when a member is removed.

  1  sign out     the button only cleared local storage, so the token stayed
                  valid for its full seven days. It now calls
                  POST /api/auth/logout (which bumps the member's token
                  version) and clears local storage either way, silently.
  2  member cache the roster was cached in localStorage and repainted on the
                  next load, so a removed member could still show up in the
                  team count and on the map. Removing a member now drops that
                  cache entry before the roster is refetched.

Usage: python3 patch-2026-12-18-logout.py base.html index.html
"""
import sys

src = sys.argv[1] if len(sys.argv) > 1 else "base.html"
out_path = sys.argv[2] if len(sys.argv) > 2 else "index.html"

html = open(src, encoding="utf-8").read()

LOGOUT_OLD = 'logout(){M0("")}'
LOGOUT_NEW = (
    'logout(){try{const _t=kA();if(_t)try{fetch((IN()||location.origin)+"/api/auth/logout",'
    '{method:"POST",headers:{authorization:"Bearer "+_t},keepalive:!0}).catch(()=>{})}catch{}}'
    'catch{}M0("")}'
)

DELETE_OLD = "await r.deleteMember(W.id),b(null),u(ee=>ee.filter(se=>se.id!==W.id)),s&&s()"
DELETE_NEW = (
    "await r.deleteMember(W.id),b(null),u(ee=>ee.filter(se=>se.id!==W.id)),"
    '(()=>{try{localStorage.removeItem("fe.cache.v2")}catch{}})(),s&&s()'
)

for i, (a, b) in enumerate([(LOGOUT_OLD, LOGOUT_NEW), (DELETE_OLD, DELETE_NEW)], 1):
    n = html.count(a)
    print("edit %d count=%d" % (i, n))
    if n != 1:
        sys.exit("ABORT: anchor %d not unique" % i)
    html = html.replace(a, b)

open(out_path, "w", encoding="utf-8").write(html)
print("written", out_path, len(html))
