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
<div class="btns maptools"><a class="btn p" href="sophiesworld-map.svg" download>Download the map (SVG)</a><button type="button" class="btn" id="mapfit" aria-pressed="false">Fit to screen</button><button type="button" class="btn" onclick="window.print()">Print it</button></div>
<style>{sg.CSS}{sm.CSS}
.mapscroll{{overflow-x:auto;border:1px solid var(--line);background:var(--nbg);margin-top:18px}}
.mapscroll .smap{{width:2400px;max-width:none;height:auto}}
.mapscroll.fit .smap{{width:100%}}
.maptools .btn[aria-pressed="true"]{{background:var(--soft)}}
.maptools button.btn{{font:inherit;font-weight:600;cursor:pointer}}
.mapsec .sysstamp{{margin-top:14px}}
@media print{{@page{{size:landscape;margin:8mm}}.bar,.crumb,.maptools,.maphint,.mapsec .sysstamp,footer,.lead{{display:none!important}}.mapsec{{padding:0!important}}.mapsec h1{{font-size:28px}}.mapscroll{{overflow:visible;border:0}}.mapscroll .smap{{width:100%}}.sxlegend li{{color:#16222a}}}}
</style>
<p class="mute maphint" style="margin:14px 0 0;font-size:15px">Shown at full size; scroll sideways, or use Fit to screen to see it all at once (text gets small).</p>
<div class="mapscroll" id="mapscroll" tabindex="0" role="region" aria-label="Full map, scrolls sideways on small screens">{sm.svg()}</div>
{sg._legend()}
<script>(function(){{var b=document.getElementById('mapfit'),s=document.getElementById('mapscroll');b.addEventListener('click',function(){{var on=s.classList.toggle('fit');b.setAttribute('aria-pressed',on);b.textContent=on?'Full size':'Fit to screen';}});}})();</script>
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
