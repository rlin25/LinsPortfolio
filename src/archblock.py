import json, html
E = lambda s: html.escape(str(s), quote=True)

CSS = '''
/* in-place architecture with a playback bar */
.archsec h2{margin-bottom:10px}
.archtop{display:flex;justify-content:space-between;align-items:end;gap:16px 24px;flex-wrap:wrap;margin:0 0 14px}
.src{font-size:15px;color:var(--mute);margin:0;max-width:70ch}
.vctl{display:flex;gap:10px;flex-wrap:wrap}
.expand{font:600 15px/1 Inter,system-ui,sans-serif;min-height:44px;padding:0 16px;border:1.5px solid var(--a);border-radius:2px;background:var(--nbg);color:var(--a);cursor:pointer}
.expand[hidden]{display:none}
.views{display:inline-flex;border:1.5px solid var(--a);border-radius:2px}
.views button{font:600 15px/1 Inter,system-ui,sans-serif;min-height:44px;padding:0 16px;border:0;background:var(--nbg);color:var(--a);cursor:pointer}
.views button+button{border-left:1.5px solid var(--a)}
.views button[aria-pressed=true]{background:var(--a);color:var(--aink)}
.archframe{border:1px solid var(--line);border-radius:2px;position:relative}
.arch{display:grid;grid-template-columns:repeat(var(--cols),minmax(0,1fr));gap:34px;padding:clamp(14px,2vw,24px);position:relative;border:0}
.layer{display:flex;flex-direction:column;gap:10px;position:relative}
.layer h3{font:600 15px/1.3 Inter,system-ui,sans-serif;color:var(--mute);margin:0 0 2px}
.layer:not(:last-child)::after{content:"";position:absolute;right:-24px;top:50%;width:12px;height:12px;border-top:2px solid var(--a);border-right:2px solid var(--a);transform:translateY(-50%) rotate(45deg)}
.box{display:block;width:100%;text-align:left;font:600 15px/1.3 Inter,system-ui,sans-serif;color:var(--ink);background:var(--nbg);border:1.5px solid var(--a);border-radius:2px;padding:10px 12px;cursor:pointer;position:relative;transition:background-color .3s,color .3s}
.box small{display:block;font-weight:400;font-size:14px;margin-top:3px;color:var(--mute)}
.box:hover{background:var(--soft)}
.box[aria-pressed=true]{box-shadow:0 0 0 3px var(--bg),0 0 0 5px var(--ink)}
.box.done{border-style:dashed}
.box.on{background:var(--a);color:var(--aink)}
.box.on small{color:var(--aink)}
.box .st{position:absolute;top:-10px;right:8px;font:700 14px/1 Inter,sans-serif;background:var(--a);color:var(--aink);padding:3px 6px;border-radius:2px}
.box.on .st{background:var(--ink);color:var(--bg)}
.player{position:sticky;bottom:0;z-index:3;background:var(--bg);border-top:1.5px solid var(--a);padding:10px clamp(12px,2vw,20px) 12px;display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:6px 14px;align-items:center}
.player .ctl{display:flex;gap:6px}
.player .ctl button{width:44px;height:44px;display:grid;place-items:center;border:1.5px solid var(--a);border-radius:2px;background:var(--nbg);color:var(--a);cursor:pointer;padding:0}
.player .ctl button.pp{background:var(--a);color:var(--aink)}
.player .ctl button:disabled{color:var(--mute);border-color:var(--line);cursor:default}
.player svg{width:18px;height:18px;fill:currentColor}
.scrub{position:relative;height:44px;display:flex;align-items:center}
.scrub input{-webkit-appearance:none;appearance:none;width:100%;height:44px;margin:0;background:transparent;cursor:pointer;position:relative;z-index:1}
.scrub input::-webkit-slider-runnable-track{height:4px;background:linear-gradient(var(--a),var(--a)) 0/var(--fill,0%) 100% no-repeat,var(--line);border-radius:2px}
.scrub input::-moz-range-track{height:4px;background:var(--line);border-radius:2px}
.scrub input::-moz-range-progress{height:4px;background:var(--a)}
.scrub input::-webkit-slider-thumb{-webkit-appearance:none;width:20px;height:20px;margin-top:-8px;border-radius:50%;background:var(--a);border:3px solid var(--bg);box-shadow:0 0 0 1.5px var(--a)}
.scrub input::-moz-range-thumb{width:14px;height:14px;border-radius:50%;background:var(--a);border:3px solid var(--bg);box-shadow:0 0 0 1.5px var(--a)}
.scrub input:focus-visible{outline:2px solid var(--a);outline-offset:2px}
.ticks{position:absolute;left:10px;right:10px;top:50%;height:0;pointer-events:none}
.ticks i{position:absolute;top:-5px;width:2px;height:10px;margin-left:-1px;background:var(--a)}
.player .cnt{font-size:15px;font-weight:600;color:var(--mute);white-space:nowrap}
.player .say{grid-column:1/-1;margin:0;font-size:16px;max-width:none}
.detail{border-top:1px solid var(--line);padding:16px clamp(14px,2vw,24px);min-height:96px;background:var(--bg)}
.detail h4{font-size:22px;margin:0 0 6px}
.detail ul{margin:6px 0 0;padding-left:20px}
.detail p{margin:0}
.hostnote{margin:18px 0 0;padding:14px 16px;border-left:2px solid var(--a);background:var(--soft);max-width:80ch}
@media(max-width:900px){.arch{grid-template-columns:minmax(0,1fr);gap:30px}.layer:not(:last-child)::after{right:auto;left:50%;top:auto;bottom:-22px;transform:translateX(-50%) rotate(135deg)}
 .player{grid-template-columns:auto minmax(0,1fr)}.player .cnt{grid-column:1/-1;order:3}.player .say{order:4}}
@keyframes sayin{from{opacity:0;transform:translateY(3px)}}
.fadein{animation:sayin .2s ease-out}
@keyframes sayfade{from{opacity:0}}
@media(prefers-reduced-motion:reduce){.fadein{animation-name:sayfade}}
.arch[hidden],.player[hidden]{display:none}
'''

ICON = {
 'prev': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2v14H6zM20 5v14L9 12z"/></svg>',
 'next': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 5h2v14h-2zM4 5v14l11-7z"/></svg>',
 'play': '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',
}

def grid(did, layers, hidden=False):
    h = f'<div class="grid arch" style="--cols:{len(layers)}" id="{did}" role="group" aria-label="{ {"host":"Hosting","simple":"System overview","main":"System, every component"}[did] } diagram"' + (' hidden' if hidden else '') + '>'
    for name, boxes in layers:
        h += f'<div class="layer"><h3>{E(name)}</h3>' + ''.join(
            f'<button type="button" class="box" data-d="{did}" data-id="{E(b[0])}" aria-pressed="false" aria-controls="archdetail"><span class="t">{E(b[1])}</span><small>{E(b[2])}</small></button>'
            for b in boxes) + '</div>'
    return h + '</div>'

def block(a, heading='How it works', hlevel='h2', show_intro=True, show_heading=True):
    """The full architecture, in place: optional System/Hosting toggle, diagram, playback bar, detail panel."""
    boxes = {'main': {b[0]: [b[1], b[2], b[3]] for _, bs in a['layers'] for b in bs}}
    simple_layers, lmap = [], {}
    for li, (name, bs) in enumerate(a['layers']):
        lid = f'L{li}'
        for b in bs: lmap[b[0]] = lid
        if len(bs) == 1:
            b = bs[0]; sb = (lid, b[1], b[2], b[3])
        else:
            names = [b[1] for b in bs]
            summ = ', '.join(names[:3]) + (f' and {len(names)-3} more' if len(names) > 3 else '')
            sb = (lid, f'{len(bs)} parts', summ, [f'{b[1]}: {b[2]}' for b in bs])
        simple_layers.append((name, [sb]))
    boxes['simple'] = {b[0]: [(name if len(a['layers'][i][1]) > 1 else b[1]), b[2], b[3]] for i, (name, bs) in enumerate(simple_layers) for b in bs}
    hs = a.get('hosting')
    if hs:
        boxes['host'] = {b[0]: [b[1], b[2], b[3]] for _, bs in hs['layers'] for b in bs}
    data = json.dumps({'boxes': boxes, 'trace': {'name': a['trace'][0], 'steps': a['trace'][1]},
                       'hostnote': (hs['title']+'. '+hs['note']) if hs else '', 'lmap': lmap}).replace('</', '<\\/')
    n = len(a['trace'][1])
    nb = sum(len(bs) for _, bs in a['layers'])
    ticks = ''.join(f'<i style="left:{i/n*100:.3f}%"></i>' for i in range(1, n + 1))
    expand = f'<button type="button" class="expand" id="texpand" aria-expanded="false" aria-controls="main">Show all {nb} components</button>'
    views = (f'<div class="views" role="group" aria-label="Diagram view"><button type="button" data-v="main" aria-pressed="true">System</button>'
             f'<button type="button" data-v="host" aria-pressed="false">{E(hs["tab"] if hs and hs.get("tab") else "Hosting")}</button></div>') if hs else ''
    h = ''
    if show_heading:
        h += f'<{hlevel}>{E(heading)}</{hlevel}>'
    if show_intro:
        h += f'<p class="lead">{E(a["intro"])}</p>'
    h += f'<div class="archtop"><p class="src" id="archsrc">{E(a["source"])} Select a box to open it, or press play to step through the traced path.</p><div class="vctl">{expand}{views}</div></div>'
    h += '<div class="archframe grid">'
    h += grid('simple', simple_layers)
    h += grid('main', a['layers'], hidden=True)
    if hs:
        h += grid('host', hs['layers'], hidden=True)
    h += f'''<div class="player" id="player" role="group" aria-label="Trace player: {E(a["trace"][0])}">
<div class="ctl"><button type="button" id="tprev" aria-label="Previous step">{ICON["prev"]}</button><button type="button" class="pp" id="tplay" aria-label="Play trace">{ICON["play"]}</button><button type="button" id="tnext" aria-label="Next step">{ICON["next"]}</button></div>
<div class="scrub"><div class="ticks" aria-hidden="true">{ticks}</div><input type="range" id="tscrub" min="0" max="{n}" step="any" value="0" aria-label="Trace step"></div>
<span class="cnt" id="tcnt">{n} steps</span>
<p class="say" id="tsay" aria-live="polite"></p></div>'''
    h += '<div class="detail" id="archdetail" aria-live="polite"><p class="mute">Select any box to see what is inside it.</p></div></div>'
    if not hs and a.get('hostnote'):
        h += f'<p class="hostnote"><strong>Where it runs.</strong> {E(a["hostnote"])}</p>'
    h += f'<script type="application/json" id="archdata">{data}</script>'
    return h

SCRIPT = '''<script>
window.fadeIn=window.fadeIn||(e=>{e.classList.remove('fadein');void e.offsetWidth;e.classList.add('fadein')});
window.glide=window.glide||function(scrub,N,interval,arrive){
 const reduce=false; /* a progress bar is not decorative motion: it glides for everyone */let v=+scrub.value||0,k=v,playing=false,held=false,raf=0,last=0;
 const draw=()=>{if(held)return;scrub.value=v;scrub.style.setProperty('--fill',(v/N()*100)+'%')};
 function frame(t){const dt=Math.min(64,last?t-last:16);last=t;
  if(playing){if(v<k-.001)v=Math.min(k,v+Math.max((k-v)*dt/110,dt/interval));else if(k>=N()){v=k;draw();arrive();}else{v=Math.min(k+1,v+dt/interval);if(v>=k+1){draw();arrive()}}}
  else{const d=k-v;v+=Math.abs(d)<.003?d:d*Math.min(1,dt/80)}
  draw();if(playing||Math.abs(k-v)>.001)raf=requestAnimationFrame(frame);else{raf=0;last=0}}
 const kick=()=>{if(reduce){v=k;draw();return}if(!raf){last=0;raf=requestAnimationFrame(frame)}};
 scrub.addEventListener('pointerdown',()=>{held=true});const rel=()=>{if(!held)return;held=false;v=+scrub.value;kick()};
 scrub.addEventListener('pointerup',rel);scrub.addEventListener('change',rel);scrub.addEventListener('pointercancel',rel);
 return {reduce,to(n){k=n;kick()},play(p){playing=!!p&&!reduce;if(playing)kick();else{cancelAnimationFrame(raf);raf=0;last=0}}};
};
{
const el=document.getElementById('archdata');
if(el){
const D=JSON.parse(el.textContent),T=D.trace,N=T.steps.length,L=D.lmap;
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const $=id=>document.getElementById(id);
const tx=s=>{const d=document.createElement('div');d.textContent=s;return d.innerHTML};
const ICON={play:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8z"/></svg>',pause:'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>'};
const detail=$('archdetail'),say=$('tsay'),cnt=$('tcnt'),scrub=$('tscrub'),play=$('tplay'),prev=$('tprev'),next=$('tnext'),player=$('player'),ex=$('texpand');
const G=glide(scrub,()=>N,2800,()=>{if(k>=N){stop();return}k++;paint()});
const HINT='<p class="mute">Select any box to see what is inside it.</p>';
let k=0,view='main',full=false,timer=null;
const g=()=>full?'main':'simple';
const setHash=h=>history.replaceState(null,'',h?'#'+h:location.pathname+location.search);
const boxFor=id=>document.querySelector(`.box[data-d="${g()}"][data-id="${full?id:L[id]}"]`);
function show(btn,quiet){
 const did=btn.dataset.d,id=btn.dataset.id,info=D.boxes[did][id];
 document.querySelectorAll('.box').forEach(b=>b.setAttribute('aria-pressed',b===btn?'true':'false'));
 const steps=did==='host'?[]:T.steps.map((s,i)=>(did==='main'?s[0]:L[s[0]])===id?i+1:0).filter(Boolean);
 detail.innerHTML=`<h4>${tx(info[0])}</h4><p class="mute">${tx(info[1])}</p>`+(info[2].length?`<ul>${info[2].map(x=>`<li>${tx(x)}</li>`).join('')}</ul>`:'')+(steps.length?`<p class="mute" style="margin-top:8px">Step ${steps.join(', ')} of the traced path.</p>`:'');
 if(!quiet)setHash(did==='host'?'hosting/'+id:did==='main'?'arch/'+id:'arch');
}
document.querySelectorAll('.box').forEach(b=>b.addEventListener('click',()=>show(b)));
function paint(){
 document.querySelectorAll('.box[data-d="main"],.box[data-d="simple"]').forEach(b=>{b.classList.remove('on','done');b.querySelector('.st')?.remove()});
 G.to(k);
 prev.disabled=k<=0;next.disabled=k>=N;
 if(k===0){say.innerHTML=`<strong>${tx(T.name)}.</strong> Press play, or drag the slider, to follow it through the system.`;cnt.textContent=N+' steps';scrub.setAttribute('aria-valuetext','Start, before step 1');return}
 T.steps.slice(0,k).forEach((s,i)=>{const b=boxFor(s[0]);b.classList.add('done');let st=b.querySelector('.st');if(!st){st=document.createElement('span');st.className='st';st.setAttribute('aria-hidden','true');b.appendChild(st)}st.textContent=st.textContent?st.textContent+', '+(i+1):String(i+1)});
 const cur=boxFor(T.steps[k-1][0]);cur.classList.remove('done');cur.classList.add('on');
 say.textContent=T.steps[k-1][1];fadeIn(say);cnt.textContent=`Step ${k} of ${N}`;
 scrub.setAttribute('aria-valuetext',`Step ${k} of ${N}: ${T.steps[k-1][1]}`);
 const r=cur.getBoundingClientRect(),pb=player.getBoundingClientRect().height;
 if(r.top<70||r.bottom>innerHeight-pb-12)window.scrollBy({top:r.top-(innerHeight-pb)/2+r.height/2,behavior:reduce?'auto':'smooth'});
}
function stop(){clearInterval(timer);timer=null;G.play(false);play.innerHTML=ICON.play;play.setAttribute('aria-label','Play trace')}
function start(){if(view!=='main')setView('main');if(k>=N)k=0;k++;paint();play.innerHTML=ICON.pause;play.setAttribute('aria-label','Pause trace');
 if(G.reduce)timer=setInterval(()=>{if(k>=N){stop();return}k++;paint();if(k>=N)stop()},2800);else{timer=1;G.play(true)}}
play.addEventListener('click',()=>timer?stop():start());
prev.addEventListener('click',()=>{stop();if(k>0){k--;paint()}});
next.addEventListener('click',()=>{stop();if(k<N){k++;paint()}});
scrub.addEventListener('input',()=>{stop();k=Math.round(+scrub.value);paint()});
function grids(){$('simple').hidden=!(view==='main'&&!full);$('main').hidden=!(view==='main'&&full);const h=$('host');if(h)h.hidden=view!=='host';player.hidden=view!=='main';ex.hidden=view!=='main'}
function setFull(f,quiet){full=f;ex.setAttribute('aria-expanded',f?'true':'false');ex.setAttribute('aria-controls',f?'main':'simple');ex.textContent=f?'Show the simple view':ex.dataset.more;grids();detail.innerHTML=HINT;document.querySelectorAll('.box').forEach(b=>b.setAttribute('aria-pressed','false'));paint();if(!quiet)setHash(f?'arch/all':'arch')}
ex.dataset.more=ex.textContent;
ex.addEventListener('click',()=>setFull(!full));
function setView(v,quiet){
 view=v;document.querySelectorAll('.views button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.v===v?'true':'false'));
 grids();
 if(v==='host'){stop();detail.innerHTML=`<p class="mute">${tx(D.hostnote)} Select any box to see what is inside it.</p>`}else detail.innerHTML=HINT;
 document.querySelectorAll('.box').forEach(b=>b.setAttribute('aria-pressed','false'));
 if(!quiet)setHash(v==='host'?'hosting':'arch');
}
document.querySelectorAll('.views button').forEach(b=>b.addEventListener('click',()=>setView(b.dataset.v)));
paint();
function fromHash(){
 const m=location.hash.slice(1).split('/');
 if(m[0]==='hosting'&&$('host')){setView('host',true);if(m[1]){const b=document.querySelector(`.box[data-d="host"][data-id="${CSS.escape(m[1])}"]`);if(b)show(b,true)}}
 else if(m[0]==='arch'){setView('main',true);
  if(m[1]&&/^step-\\d+$/.test(m[1])){k=Math.min(N,+m[1].slice(5));paint()}
  else if(m[1]==='all')setFull(true,true);
  else if(m[1]){const b=document.querySelector(`.box[data-d="main"][data-id="${CSS.escape(m[1])}"]`);if(b){setFull(true,true);show(b,true)}}}
 else return;
 $('arch-sec')?.scrollIntoView({block:'start'});
}
fromHash();addEventListener('hashchange',fromHash);
}
}
</script>'''
