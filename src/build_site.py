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
