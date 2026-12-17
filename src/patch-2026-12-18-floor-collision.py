#!/usr/bin/env python3
"""Solid furniture on the office floor, and a way in to every cubicle.

Applied to index.html at commit a2670a55 (17 Dec 2026, 23:55) to make the
shipped file at 47279292 (18 Dec 2026, 01:47).

  1  seat layout      publishes the seat positions and one solid-geometry test
                      (window.__solid) that every walking path uses
  2  peer avatars     other people cannot stand in desks or partitions either
  3  your avatar      a step into a desk, a side partition or a cubicle front
                      wall is refused, axis by axis, so you slide along it
  4  anti-stuck snap  the safety snap that used to teleport a stuck avatar to
                      its target now only fires when the straight line is clear,
                      so it can no longer pull you through furniture
  5  walking route    a step through the cubicle entrance is inserted when the
                      destination is a seat
  6  debug hooks      ?trace=1 only: window.__goto, __walk, __livePos, __clear

Usage: python3 patch-2026-12-18-floor-collision.py base.html index.html
"""
import sys
html = open(sys.argv[1] if len(sys.argv) > 1 else 'base.html', encoding='utf-8').read()
out_path = sys.argv[2] if len(sys.argv) > 2 else 'index.html'
edits = [
 [
  "(()=>{try{window.__seats=j}catch(E){}})()",
  "(()=>{try{window.__seats=j,window.__solid=function(px,pz){const R=.32;for(const k in j){const s=j[k];if(!s||!Number.isFinite(s.x)||!Number.isFinite(s.z))continue;const bx=s.x,bz=s.z;if(px>bx-1.62-R&&px<bx+1.62+R&&pz>bz-2.13-R&&pz<bz-2.05+R)return!0;if(px>bx-1.63-R&&px<bx-1.55+R&&pz>bz-2.12-R&&pz<bz+R)return!0;if(px>bx+1.55-R&&px<bx+1.63+R&&pz>bz-2.12-R&&pz<bz+R)return!0;if(px>bx-1.3-R&&px<bx+1.3+R&&pz>bz-1.75-R&&pz<bz-.25+R)return!0}return!1},window.__clear=function(x1,z1,x2,z2){const d=Math.hypot(x2-x1,z2-z1),n=Math.max(2,Math.ceil(d/.12));for(let i=1;i<=n;i++){const t=i/n;if(window.__solid(x1+(x2-x1)*t,z1+(z2-z1)*t))return!1}return!0}}catch(E){}})()"
 ],
 [
  "(()=>{try{const S=window.__seats;if(!S)return;const R=.4,prev=ye&&ye.current?ye.current:{x:Ee.x,z:Ee.z};const hit=(px,pz)=>{for(const k in S){const s2=S[k];if(!s2||!Number.isFinite(s2.x)||!Number.isFinite(s2.z))continue;if(px>s2.x-1.66-R&&px<s2.x+1.66+R&&pz>s2.z-2.1-R&&pz<s2.z-.15+R)return!0}return!1};if(hit(Ee.x,Ee.z)){if(!hit(prev.x,Ee.z)){Ee.z=prev.z}else if(!hit(Ee.x,prev.z)){Ee.x=prev.x}else{Ee.x=prev.x;Ee.z=prev.z}}}catch(E){}})(),",
  "(()=>{try{const H=window.__solid;if(!H)return;const prev=ye&&ye.current?ye.current:{x:Ee.x,z:Ee.z};if(H(Ee.x,Ee.z)){try{window.__blk=(window.__blk||0)+1}catch(E){}if(!H(prev.x,Ee.z)){Ee.z=prev.z}else if(!H(Ee.x,prev.z)){Ee.x=prev.x}else{Ee.x=prev.x;Ee.z=prev.z}}}catch(E){}})(),"
 ],
 [
  "Ee.moving=Math.max(0,Ee.moving-_t*6);Ee.x=Math.min(Math.max(Ee.x,Mi.x0+1.5),Mi.x1-1.5),Ee.z=Math.min(Math.max(Ee.z,Mi.z0+1.5),Mi.z1-1.5);",
  "Ee.moving=Math.max(0,Ee.moving-_t*6);Ee.x=Math.min(Math.max(Ee.x,Mi.x0+1.5),Mi.x1-1.5),Ee.z=Math.min(Math.max(Ee.z,Mi.z0+1.5),Mi.z1-1.5);(()=>{try{const H=window.__solid;if(!H)return;const prev=ye&&ye.current?ye.current:{x:Ee.x,z:Ee.z};if(H(Ee.x,Ee.z)){try{window.__blk=(window.__blk||0)+1}catch(E){}if(!H(prev.x,Ee.z)){Ee.z=prev.z}else if(!H(Ee.x,prev.z)){Ee.x=prev.x}else{Ee.x=prev.x;Ee.z=prev.z}}}catch(E){}})(),ku&&(window.__livePos={x:Ee.x,z:Ee.z,t:performance.now()});"
 ],
 [
  "Ee.moving>.05&&Ee.watchAt&&performance.now()-Ee.watchAt>900&&(Ee.x=ze,Ee.z=Pe,Ee.route=null,Ee.leg=0,Ee.watchAt=0)",
  "Ee.moving>.05&&Ee.watchAt&&performance.now()-Ee.watchAt>900&&(()=>{try{return!window.__clear||window.__clear(Ee.x,Ee.z,ze,Pe)}catch(E){return!0}})()&&(Ee.x=ze,Ee.z=Pe,Ee.route=null,Ee.leg=0,Ee.watchAt=0)"
 ],
 [
  "Ee.destKey!==At&&(Ee.destKey=At,Ee.route=cYe({x:Ee.x,z:Ee.z},{x:ze,z:Pe},oYe),Ee.leg=0);",
  "Ee.destKey!==At&&(Ee.destKey=At,Ee.route=cYe({x:Ee.x,z:Ee.z},{x:ze,z:Pe},oYe),Ee.leg=0,(()=>{try{const S2=window.__seats;if(!S2||!Ee.route)return;for(const k in S2){const s2=S2[k];if(!s2)continue;if(Math.abs(ze-s2.x)<.8&&Math.abs(Pe-s2.z)<.9){Ee.route.unshift({x:s2.x,z:s2.z+1.95});break}}}catch(E){}})());"
 ],
 [
  "window.__placeSelf=(at,Qt)=>{bV({x:at,z:Qt}),on(iV=>({x:at,z:Qt,hold:!1,n:(iV?iV.n:0)+1}))}",
  "window.__placeSelf=(at,Qt)=>{bV({x:at,z:Qt}),on(iV=>({x:at,z:Qt,hold:!1,n:(iV?iV.n:0)+1}))},window.__goto=(at,Qt)=>{bV({x:at,z:Qt})},window.__walk=(at,Qt)=>{on(iV=>iV&&iV.hold?null:iV),bV({x:at,z:Qt}),aV(!1)}"
 ],
 [
  "kn.current={x:xe.x,z:xe.z,heading:oc(xe.yaw||0)}",
  "kn.current={x:xe.x,z:xe.z,heading:oc(xe.yaw||0)},ku&&(window.__self={x:xe.x,z:xe.z,t:performance.now()})"
 ]
]
for i, (a, b) in enumerate(edits, 1):
    n = html.count(a)
    print('edit %d count=%d' % (i, n))
    if n != 1:
        sys.exit('ABORT: anchor %d not unique' % i)
    html = html.replace(a, b)
open(out_path, 'w', encoding='utf-8').write(html)
print('written', out_path, len(html))
