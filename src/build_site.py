import os
import os.path as _p
_B=_p.join(_p.dirname(_p.abspath(__file__)),'build.py')
ns={'__file__':_B}; exec(compile(open(_B).read(),_B,'exec'),ns)
E=ns['E']; out=ns['out']; AD=ns['AD']; ab=ns['archblock']
a=AD['sophiesworld']
import sys as _s; _s.path.insert(0,_p.dirname(_p.abspath(__file__))); import sysgraph as sg
body=f'''<main><section class="band archsec" id="arch-sec"><div class="wrap">
<p class="crumb"><a href="index.html#sophiesworld">← Back to Sophie's World</a></p>
<span class="chip">In progress · version 2 is in verification and not yet running</span><h1 style="margin-bottom:14px">How Sophie's World works</h1>{ns['pbr'](["An AI meant to persist for months needs privacy and safety that nobody can quietly switch off.","A runtime that holds no keys. Every outside capability is a separate program, and a gated build harness keeps code honest against its specs.","About 200,000 lines of Python, roughly 160,000 of them tests, plus a two-day soak harness with scheduled faults. Version 2 is in verification, not yet running."])}
{ab.block(a,show_heading=False)}
<style>{sg.CSS}</style>{sg.block()}
</div></section><section class="band" id="sophiesworld"><div class="wrap"><h2>Three ideas that hold it together</h2><div style="max-width:76ch">{ns['SOPHIE_P2']}</div>{ns['STAGES']}</div></section></main>'''
open(f'{out}/sophiesworld.html','w').write(ns['head']("Sophie's World architecture, Richard Lin",a['intro'],"Architecture page for Sophie's World in an AI engineer's portfolio: a simple layered diagram on a faint teal grid that expands to every component, a media-style playback bar, and a planned AWS hosting view.")+ns['nav']('home')+body+ns['footer']+ns['script']+sg.SCRIPT)
# Sophie's World full map: one printable page of every part, plus a standalone SVG
import sysmap as sm
open(f'{out}/sophiesworld-map.svg','w').write(sm.standalone())
body=f'''<main><section class="band mapsec"><div class="wrap">
<p class="crumb"><a href="sophiesworld.html#system">← Back to the explorer</a></p>
<h1 style="margin-bottom:10px">Sophie's World, the full map</h1>
<p class="lead" style="max-width:76ch">All {len(sm.S.N)} parts and {len(sm.S.E)} connections on one sheet, laid out by where each part runs. Select a part to open it in the explorer, or point at a line to read what it carries.</p>
<div class="btns maptools"><a class="btn p" href="sophiesworld-map.svg" download>Download the map (SVG)</a><button type="button" class="btn" onclick="window.print()">Print it</button></div>
<div class="mapzoom" role="group" aria-label="Zoom"><button type="button" class="btn" id="zout" aria-label="Zoom out">−</button><output id="zval" aria-live="polite">100%</output><button type="button" class="btn" id="zin" aria-label="Zoom in">+</button><button type="button" class="btn" id="zfit">Fit</button><button type="button" class="btn" id="z100">Actual size</button></div>
<style>{sg.CSS}{sm.CSS}
.mapscroll{{overflow:auto;max-height:80vh;border:1px solid var(--line);background:var(--nbg);margin-top:10px;cursor:grab;overscroll-behavior:contain}}
.mapscroll.drag{{cursor:grabbing;user-select:none}}
.mapscroll .smap{{width:2400px;max-width:none;height:auto;user-select:none;-webkit-user-select:none}}
.maptools button.btn,.mapzoom button.btn{{font:inherit;font-weight:600;cursor:pointer}}
.mapzoom{{position:sticky;top:64px;z-index:3;display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:18px;padding:8px 0;background:var(--bg)}}
.mapzoom #zout,.mapzoom #zin{{min-width:46px;justify-content:center;font-size:22px;padding:0}}
.smtip{{position:fixed;z-index:20;max-width:340px;padding:12px 14px;background:var(--nbg);color:var(--ink);border:1.5px solid var(--a);border-radius:2px;box-shadow:0 6px 20px rgba(0,0,0,.14);font-size:15px;line-height:1.45;pointer-events:none}}
.smtip b{{display:block;font-size:16px}}.smtip p{{margin:4px 0 0}}.smtip ul{{margin:6px 0 0;padding-left:18px;color:var(--mute)}}.smtip .hint{{margin-top:6px;color:var(--mute);font-size:14px}}
.mapzoom output{{min-width:4.5ch;text-align:center;font-weight:600;font-size:16px}}
.mapsec .sysstamp{{margin-top:14px}}
@media print{{@page{{size:landscape;margin:8mm}}.bar,.crumb,.maptools,.mapzoom,.maphint,.mapsec .sysstamp,footer,.lead{{display:none!important}}.mapsec{{padding:0!important}}.mapsec h1{{font-size:28px}}.mapscroll{{overflow:visible;max-height:none;border:0}}.mapscroll .smap{{width:100%}}.sxlegend li{{color:#16222a}}}}
</style>
<p class="mute maphint" style="margin:14px 0 0;font-size:15px">Zoom with the buttons, Ctrl and the scroll wheel, or a pinch. Drag the map to move around it.</p>
<div class="mapscroll" id="mapscroll" tabindex="0" role="region" aria-label="Full map. Drag or scroll to move around it; plus and minus keys zoom">{sm.svg()}</div>
{sg._legend()}
<script>(function(){{var s=document.getElementById('mapscroll'),m=s.querySelector('svg'),out=document.getElementById('zval'),W={sm.W},z=1;
function set(nz,cx,cy){{nz=Math.max(.25,Math.min(3,nz));var r=s.getBoundingClientRect();if(cx==null){{cx=r.width/2;cy=r.height/2}}var mx=(s.scrollLeft+cx)/z,my=(s.scrollTop+cy)/z;z=nz;m.style.width=(W*z)+'px';s.scrollLeft=mx*z-cx;s.scrollTop=my*z-cy;out.textContent=Math.round(z*100)+'%';}}
function fit(){{set(s.clientWidth/W);}}
document.getElementById('zin').onclick=function(){{set(z*1.25)}};document.getElementById('zout').onclick=function(){{set(z/1.25)}};
document.getElementById('zfit').onclick=fit;document.getElementById('z100').onclick=function(){{set(1)}};
s.addEventListener('wheel',function(e){{if(!e.ctrlKey&&!e.metaKey)return;e.preventDefault();var r=s.getBoundingClientRect();set(z*Math.exp(-e.deltaY*.0025),e.clientX-r.left,e.clientY-r.top);}},{{passive:false}});
s.addEventListener('keydown',function(e){{if(e.key=='+'||e.key=='='){{set(z*1.25);e.preventDefault()}}else if(e.key=='-'){{set(z/1.25);e.preventDefault()}}else if(e.key=='0'){{fit();e.preventDefault()}}}});
var d=null,moved=false;s.addEventListener('pointerdown',function(e){{if(e.pointerType!='mouse'||e.button)return;d={{x:e.clientX,y:e.clientY,l:s.scrollLeft,t:s.scrollTop}};moved=false;}});
window.addEventListener('pointermove',function(e){{if(!d)return;var dx=e.clientX-d.x,dy=e.clientY-d.y;if(!moved&&Math.abs(dx)+Math.abs(dy)>5){{moved=true;s.classList.add('drag')}}if(moved){{s.scrollLeft=d.l-dx;s.scrollTop=d.t-dy}}}});
window.addEventListener('pointerup',function(){{d=null;setTimeout(function(){{s.classList.remove('drag')}},0)}});
s.addEventListener('click',function(e){{if(moved){{e.preventDefault();e.stopPropagation();moved=false}}}},true);
m.addEventListener('dragstart',function(e){{e.preventDefault()}});
m.querySelectorAll('path.e title').forEach(function(t){{t.parentNode.dataset.t=t.textContent;t.remove()}});
var T={sm.tipdata()},tip=document.createElement('div');tip.className='smtip';tip.hidden=true;tip.setAttribute('role','tooltip');document.body.appendChild(tip);
function esc(x){{return String(x).replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function place(x,y){{var w=tip.offsetWidth,h=tip.offsetHeight,X=x+16,Y=y+16;if(X+w>innerWidth-8)X=x-w-16;if(Y+h>innerHeight-8)Y=y-h-16;tip.style.left=Math.max(8,X)+'px';tip.style.top=Math.max(8,Y)+'px';}}
function show(el,x,y){{if(d&&moved)return;var a=el.closest('a.nd'),p=el.closest('path.e'),h='';if(a){{var t=T[a.dataset.id];h='<b>'+esc(t[0])+'</b><p>'+esc(t[1])+'</p>'+(t[2].length?'<ul>'+t[2].map(function(l){{return '<li>'+esc(l)+'</li>'}}).join('')+'</ul>':'')+'<p class="hint">Select to open it in the explorer.</p>';}}else if(p){{h='<p>'+esc(p.dataset.t||'')+'</p>';}}else{{tip.hidden=true;return}}tip.innerHTML=h;tip.hidden=false;place(x,y);}}
m.addEventListener('mousemove',function(e){{show(e.target,e.clientX,e.clientY)}});m.addEventListener('mouseleave',function(){{tip.hidden=true}});s.addEventListener('scroll',function(){{tip.hidden=true}});
m.querySelectorAll('a.nd').forEach(function(a){{a.addEventListener('focus',function(){{var r=a.getBoundingClientRect();show(a,r.left,r.bottom-8)}});a.addEventListener('blur',function(){{tip.hidden=true}});}});
document.addEventListener('keydown',function(e){{if(e.key=='Escape')tip.hidden=true}});
var pts={{}},pd0=0,pz=1;s.addEventListener('touchstart',function(e){{if(e.touches.length==2){{pd0=Math.hypot(e.touches[0].clientX-e.touches[1].clientX,e.touches[0].clientY-e.touches[1].clientY);pz=z}}}},{{passive:true}});
s.addEventListener('touchmove',function(e){{if(e.touches.length==2&&pd0){{e.preventDefault();var a=e.touches[0],b=e.touches[1],r=s.getBoundingClientRect();set(pz*Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)/pd0,(a.clientX+b.clientX)/2-r.left,(a.clientY+b.clientY)/2-r.top)}}}},{{passive:false}});
s.addEventListener('touchend',function(e){{if(e.touches.length<2)pd0=0}});
}})();</script>
<p class="sysstamp">Plain names are used throughout; no file names, hosts or account details are shown. Version 2 is in verification and not yet running, so this is the design as built in the repository, {E(sm.S.STAMP)}.</p>
</div></section></main>'''
open(f'{out}/sophiesworld-map.html','w').write(ns['head']("Sophie's World full map, Richard Lin","Every part of Sophie's World and how they connect, on one printable sheet.","A printable full-system map of Sophie's World in an AI engineer's portfolio: every part drawn as a box in its zone, with typed connection lines in the drafting style.")+ns['nav']('home')+body+ns['footer'])
# Frizzle's Rubric: its own page, reachable directly only
a=AD['frizzle']
body=f'''<main><section class="band archsec" id="arch-sec"><div class="wrap">
<p class="crumb"><a href="index.html">← Back to home</a></p>
<span class="chip">Hackathon build · May 2025 · no longer running</span><h1 style="margin-bottom:14px">{E(a["title"])}</h1>
{ab.block(a,show_heading=False)}
</div></section></main>'''
search="Project page for Frizzle's Rubric, a 2025 hackathon prompt grader, in an AI engineer's portfolio: a full architecture diagram of clickable boxes on a faint teal grid with a media-style playback bar, plus an AWS hosting view."
open(f'{out}/frizzle.html','w').write(ns['head']("Frizzle's Rubric, Richard Lin",a['intro'],search)+ns['nav'](None)+body+ns['footer']+ns['script'])
# old standalone architecture pages now forward to the merged views
for pid in AD:
    dest={'sophiesworld':'sophiesworld.html#arch','frizzle':'frizzle.html#arch'}.get(pid,f'{pid}.html#arch')
    open(f'{out}/{pid}-architecture.html','w').write(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><meta http-equiv="refresh" content="0; url={dest}"><link rel="canonical" href="{dest}"></head><body><p>This page moved to <a href="{dest}">{dest}</a>.</p></body></html>')
print(sorted(os.listdir(out)))
# Shown by Caddy at /delphisvision when the sandbox containers are down (5xx). Absolute links: the URL is under /delphisvision/.
import re as _re
body='''<main><section class="band"><div class="wrap" style="max-width:820px">
<span class="chip">Delphi's Vision · sandbox offline</span><h1 style="margin-bottom:14px">The live sandbox is resting.</h1>
<p class="lead">The sandbox runs on a single small server, and it is down for a moment, either for an update or a restart. It usually comes back within minutes.</p>
<p>In the meantime, you can see how it works:</p>
<ul class="hireif" style="margin:12px 0 24px">
<li><a href="delphi.html">The write-up and full architecture</a><small>Problem, what I built, results, and a step-by-step trace of one message.</small></li>
<li><a href="https://github.com/rlin25/DelphisVision">The code on GitHub</a><small>761 tests run in CI on every change.</small></li>
</ul>
<div class="btns"><a class="btn p" href="delphisvision">Try the sandbox again</a><a class="btn" href="index.html#contact">Contact me</a></div>
</div></section></main>'''
page=ns['head']("Delphi's Vision sandbox is resting, Richard Lin","The Delphi's Vision sandbox is briefly offline.","A short holding page in an AI engineer's portfolio, shown while a live demo is offline, with links to the write-up and code.")+ns['nav']('delphi')+body+ns['footer']
page=_re.sub(r'(href|src)="(?!https?:|mailto:|#|/)([^"]*)"',r'\1="/\2"',page)
open(f'{out}/sandbox-resting.html','w').write(page)
