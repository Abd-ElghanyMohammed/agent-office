# Source of the office front end

`index.html` in the root of this repository is the whole front end: one built
file the browser loads. There is no separate source tree, and changes have been
made by editing that built file directly.

That is why this folder exists. Anything that lives only inside `index.html` is
one careless rebuild away from being lost, and the login screen has already been
through that: the changes made to it on 9-10 Dec were applied to the bundle and
nowhere else.

## What is here

| File | What it is |
| --- | --- |
| `login-screen.recovered.jsx` | The login screen component, copied out of the shipped bundle byte for byte on 17 Dec 2026. This is now the reference copy of that screen. |
| `patch-2026-12-17-byte-sizes.py` | The byte-size change that went live on 17 Dec 2026 (computer and file lists showed `1 KB` for an empty file and `0 KB` for a small one), as anchor and replacement pairs that rebuild the shipped file. |

## What is live right now

Commit `a2670a55` (17 Dec 2026, 23:55): the bundle at `f87b256f` plus the
byte-size edits. Nothing else from that evening is in the live file. A larger
set of office-floor edits (desk and partition collision, walking route, an
anti-stuck change) was prepared and staged the same evening but is not shipped,
because it could not be shown to work from the user's side yet. Until it is
proven it must not go near `index.html`.

## Rebuilding the shipped file

```bash
git show f87b256f:index.html > base.html
python3 src/patch-2026-12-17-byte-sizes.py base.html index.html
```

The script stops if any anchor is missing or appears more than once, so it
cannot half-apply. Then check the bundle parses as a module before shipping:

```bash
python3 - <<'PY'
import re
h = open('index.html', encoding='utf-8').read()
b = sorted(re.findall(r'<script[^>]*>([\s\S]*?)</script>', h), key=len)[-1]
open('/tmp/bundle.mjs', 'w').write(b)
PY
node --check /tmp/bundle.mjs
```

`node --check` on the `.html` file is not enough: the bundle is a module, and a
plain check lets some syntax errors through. Extract the script and check it as
`.mjs`. A missing comma once blanked the whole app this way.

## The rule from here

Every change to the front end lands in this repository the same day it goes
live: either in `index.html` (the build that is served) or as a file in this
folder that describes how the build is made. A change that exists only in a
browser session, or only in a local file, is not done.
