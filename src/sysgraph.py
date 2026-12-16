# The optional "Explore the full system" explorer (Sophie's World page). No libraries.
# One part at a time: what feeds it on the left, the part in the middle, what it reaches on the right.
import json, html
import sysdata as S
import archblock as ab

E = lambda s: html.escape(str(s), quote=True)

CSS = '''
/* full-system explorer */
:root{--e-flow:var(--a);--e-store:light-dark(#8a4b08,#e3a75e);--e-control:light-dark(#6a3d9a,#c6a6f0);--e-tests:light-dark(#a3123a,#f08ca5)}
.sysopen{margin:22px 0 0}
.sys{margin:18px 0 0;scroll-margin-top:84px}
.sys[hidden]{display:none}
.sys h2{margin:0 0 6px}
.sxp{margin-top:16px;border:1px solid var(--line);border-top:1.5px solid var(--a)}
.sxtours{grid-column:1/-1;display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.sxtours .lbl{font-size:15px;color:var(--mute);margin-right:4px}
.sxbtn{font:600 15px/1.2 Inter,system-ui,sans-serif;min-height:40px;padding:6px 12px;border:1.5px solid var(--a);border-radius:2px;background:var(--nbg);color:var(--a);cursor:pointer;text-align:left}
.sxbtn[aria-pressed=true]{background:var(--a);color:var(--aink)}
.sxwrap{display:grid;grid-template-columns:260px minmax(0,1fr);gap:20px;margin:16px 0 0;align-items:start}
.sxparts{border:1px solid var(--line);border-radius:2px;background:var(--nbg)}
.sxparts summary{font:600 16px Inter,system-ui,sans-serif;padding:12px 14px;cursor:pointer;min-height:44px;box-sizing:border-box}
.sxparts h3{font:600 14px Inter,system-ui,sans-serif;color:var(--mute);margin:12px 14px 4px;letter-spacing:.01em}
.sxparts ul{list-style:none;margin:0;padding:0 6px 6px}
.sxparts li button{display:block;width:100%;text-align:left;font:500 15px/1.3 Inter,system-ui,sans-serif;color:var(--ink);background:none;border:0;border-left:3px solid transparent;padding:7px 10px;min-height:36px;cursor:pointer}
.sxparts li button:hover{background:var(--soft)}
.sxparts li button[aria-current=true]{border-left-color:var(--a);background:var(--soft);font-weight:700}
.sxview{border:1px solid var(--line);border-radius:2px;background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:24px 24px;position:relative;padding:20px clamp(14px,2vw,24px)}
.sxlines{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.sxlines path{fill:none;stroke-width:2}
.sxlines .flow{stroke:var(--e-flow)} .sxlines .store{stroke:var(--e-store);stroke-dasharray:8 5}
.sxlines .control{stroke:var(--e-control);stroke-dasharray:2 5;stroke-linecap:round;stroke-width:2.5} .sxlines .tests{stroke:var(--e-tests);stroke-dasharray:12 4 3 4}
.sxlines .mk-flow{fill:var(--e-flow)} .sxlines .mk-store{fill:var(--e-store)} .sxlines .mk-control{fill:var(--e-control)} .sxlines .mk-tests{fill:var(--e-tests)}
.sxego.fadein{animation-duration:.22s}
.sxlines .dr{fill:none;stroke:#fff;stroke-width:16;stroke-linecap:round;animation:sxdraw .45s ease-out forwards}
@keyframes sxdraw{to{stroke-dashoffset:0}}
.sxlines.fadein{animation:sayfade .2s ease-out}
.sxego{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr) minmax(0,1fr);gap:16px 72px;align-items:center;position:relative}
.sxcol h4{font:600 14px Inter,system-ui,sans-serif;color:var(--mute);margin:0 0 8px;text-transform:uppercase;letter-spacing:.06em}
.sxcol ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.sxcol .none{font-size:15px;color:var(--mute);margin:0}
.sxn{display:block;width:100%;text-align:left;background:var(--nbg);border:1.5px solid var(--a);border-radius:2px;padding:8px 12px;cursor:pointer;color:var(--ink);font:600 15px/1.3 Inter,system-ui,sans-serif}
.sxn:hover{background:var(--soft)}
.sxn .t{display:block;font:400 14px/1.35 Inter,system-ui,sans-serif;color:var(--mute);margin-top:2px}
.sxn .t b{font-weight:600}
.sxn .t .k-flow{color:var(--e-flow)} .sxn .t .k-store{color:var(--e-store)} .sxn .t .k-control{color:var(--e-control)} .sxn .t .k-tests{color:var(--e-tests)}
.sxc{background:var(--nbg);border:2.5px solid var(--a);border-radius:2px;padding:14px 16px}
.sxc .grp{font-size:14px;color:var(--mute);margin:0 0 4px}
.sxc h3{margin:0 0 4px;font-size:22px}
.sxc .sh{margin:0 0 8px;font-size:16px}
.sxc ul{margin:0;padding-left:18px;font-size:15px}
.sxc li{margin:3px 0}
.sysmaplink{margin:10px 0 0;font-size:16px}
.sxlegend{display:flex;flex-wrap:wrap;gap:8px 0;margin:16px 0 0;padding:12px 0 0;border-top:1px solid var(--line);list-style:none;font-size:14px;color:var(--ink)}
.sxlegend li{display:flex;align-items:center;gap:8px;padding:2px 16px;border-left:1px solid var(--line)}
.sxlegend li:first-child{padding-left:0;border-left:0}
.sxlegend li.dir{flex-basis:100%;border-left:0;padding:4px 0 0;color:var(--mute)}
.sysstamp{font-size:15px;color:var(--mute);margin:10px 0 0;max-width:80ch}
@media(min-width:900px){.sxparts{max-height:min(78vh,700px);overflow:auto;position:sticky;top:76px}.sxparts summary{pointer-events:none;list-style:none}.sxparts summary::-webkit-details-marker{display:none}}
@media(max-width:1100px){.sxego{gap:16px 48px}}
@media(max-width:899px){.sxwrap{grid-template-columns:minmax(0,1fr)}}
@media(max-width:759px){.sxlegend{flex-direction:column;gap:6px}.sxlegend li{border-left:0;padding:2px 0}.sxtours{flex-wrap:nowrap;overflow-x:auto;padding-bottom:2px}.sxtours .sxbtn{white-space:nowrap;flex:none}.sxtours .lbl{display:none}.sxview{scroll-margin-top:84px}.sxego{grid-template-columns:minmax(0,1fr);gap:18px}.sxego .sxc{order:-1}.sxlines{display:none}}
'''


def _parts():
    out = [f'<details class="sxparts" id="sxparts" open><summary>All {len(S.N)} parts</summary>']
    for rid, rt, _ in S.ROWS:
        out.append(f'<h3>{E(rt)}</h3><ul>')
        for n in [n for n in S.N if n[1] == rid]:
            out.append(f'<li><button type="button" data-id="{n[0]}" aria-current="false">{E(n[3])}</button></li>')
        out.append('</ul>')
    out.append('</details>')
    return ''.join(out)


def _legend():
    dash = {"flow": "", "store": "8 5", "control": "2 5", "tests": "12 4 3 4"}
    li = []
    for t, lab in S.FAMILIES:
        li.append(f'<li><svg width="40" height="10" aria-hidden="true"><line x1="2" y1="5" x2="38" y2="5" stroke="var(--e-{t})" stroke-width="2.5" stroke-dasharray="{dash[t]}" stroke-linecap="{"round" if t=="control" else "butt"}"/></svg>{E(lab)}</li>')
    return '<ul class="sxlegend" aria-label="Line styles">' + ''.join(li) + '<li class="dir">Arrows point from the part that acts.</li></ul>'


def block():
    data = {"rows": S.ROWS, "nodes": [list(n) for n in S.N], "edges": S.E, "tours": S.TOURS, "types": S.TYPES}
    n, m = len(S.N), len(S.E)
    tours = ''.join(f'<button type="button" class="sxbtn" data-tour="{i}" aria-pressed="false">{E(t[0])}</button>' for i, t in enumerate(S.TOURS))
    return f'''<p class="sysopen"><button type="button" class="expand" id="sysopen" aria-expanded="false" aria-controls="sys">Explore the full system ({n} parts)</button></p>
<section class="sys" id="sys" hidden aria-labelledby="sysh">
<h2 id="sysh">The full system, one part at a time</h2>
<p class="src">{n} parts and {m} connections, curated by hand from the private repository {E(S.STAMP)}. Pick a part to see what acts on it and what it acts on, or play a tour from the bar at the bottom.</p>
<div class="sxwrap">{_parts()}
<div class="sxview" id="sxview"><svg class="sxlines" id="sxlines" aria-hidden="true"></svg><div class="sxego" id="sxego" aria-live="polite"></div>{_legend()}</div></div>
<p class="sysstamp">Plain names are used throughout; no file names, hosts or account details are shown. Version 2 is in verification and not yet running, so this is the design as built in the repository, {E(S.STAMP)}.</p>
<p class="sysmaplink"><a href="sophiesworld-map.html">See every part on one page: the full map</a> · <a href="sophiesworld-map.svg" download>Download it (SVG)</a></p>
<div class="player sxp" id="sxplayer" role="group" aria-label="Tour player">
<div class="sxtours" role="group" aria-label="Tours"><span class="lbl">Tour:</span>{tours}</div>
<div class="ctl"><button type="button" id="sxprev" aria-label="Previous step">{ab.ICON["prev"]}</button><button type="button" class="pp" id="sxplay" aria-label="Play tour">{ab.ICON["play"]}</button><button type="button" id="sxnext" aria-label="Next step">{ab.ICON["next"]}</button></div>
<div class="scrub"><div class="ticks" id="sxticks" aria-hidden="true"></div><input type="range" id="sxscrub" min="0" max="1" step="any" value="0" aria-label="Tour step"></div>
<span class="cnt" id="sxcnt"></span>
<p class="say" id="sxsay" aria-live="polite"></p></div>
<script type="application/json" id="sysdata">{json.dumps(data).replace("</", "<\\/")}</script>
</section>'''


SCRIPT = r'''<script>
(()=>{const D=JSON.parse(document.getElementById('sysdata')?.textContent||'null');if(!D)return;
const $=id=>document.getElementById(id),sec=$('sys'),open=$('sysopen'),ego=$('sxego'),view=$('sxview'),svg=$('sxlines');
const rowT={};D.rows.forEach(r=>rowT[r[0]]=r[1]);const N={};D.nodes.forEach(n=>N[n[0]]={id:n[0],row:n[1],label:n[3],short:n[4],lines:n[5]});
const tx=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let cur='faculties',tour=-1,step=0,timer=null;
function nb(o,t,l,side){const T=D.types[t],f=T[0],ph=side==='in'?T[2]:T[1];return `<li><button type="button" class="sxn" data-go="${o}" data-side="${side}" data-k="${f}">${tx(N[o].label)}<span class="t"><b class="k-${f}">${tx(ph)}</b>${l?' · '+tx(l):''}</span></button></li>`}
function col(title,items,side){return `<div class="sxcol sx-${side}"><h4>${title}</h4>${items.length?`<ul>${items.join('')}</ul>`:'<p class="none">Nothing</p>'}</div>`}
function render(id){cur=id;const n=N[id];
 const ins=D.edges.filter(e=>e[1]===id).map(e=>nb(e[0],e[2],e[3],'in')),outs=D.edges.filter(e=>e[0]===id).map(e=>nb(e[1],e[2],e[3],'out'));
 ego.innerHTML=col('Acts on it',ins,'in')+`<div class="sxc" id="sxc"><p class="grp">${tx(rowT[n.row])}</p><h3>${tx(n.label)}</h3><p class="sh">${tx(n.short[0].toUpperCase()+n.short.slice(1))}</p><ul>${n.lines.map(l=>`<li>${tx(l)}</li>`).join('')}</ul></div>`+col('It acts on',outs,'out');
 ego.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>{endTour();go(b.dataset.go,true);if(innerWidth<760)view.scrollIntoView({block:'start'})}));
 document.querySelectorAll('#sxparts [data-id]').forEach(b=>b.setAttribute('aria-current',b.dataset.id===id));
 {svg.textContent='';fadeIn(ego);clearTimeout(lt);lt=setTimeout(()=>lines(true),230)}}
let lt;const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;function lines(draw){svg.textContent='';if(getComputedStyle(svg).display==='none')return;const c=$('sxc');if(!c)return;
 const V=view.getBoundingClientRect(),C=c.getBoundingClientRect(),NS='http://www.w3.org/2000/svg';
 svg.setAttribute('viewBox',`0 0 ${V.width} ${V.height}`);
 const defs=document.createElementNS(NS,'defs');svg.appendChild(defs);
 ['flow','store','control','tests'].forEach(t=>{const m=document.createElementNS(NS,'marker');Object.entries({id:'sxm-'+t,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:9,markerHeight:9,markerUnits:'userSpaceOnUse',orient:'auto'}).forEach(([k,v])=>m.setAttribute(k,v));const p=document.createElementNS(NS,'path');p.setAttribute('d','M0,0 L10,5 L0,10 z');p.setAttribute('class','mk-'+t);m.appendChild(p);defs.appendChild(m)});
 const bs=[...ego.querySelectorAll('.sxn')],side={in:bs.filter(b=>b.dataset.side==='in'),out:bs.filter(b=>b.dataset.side==='out')};
 for(const s of ['in','out']){const L=side[s];L.forEach((b,i)=>{const r=b.getBoundingClientRect(),f=(i+1)/(L.length+1),cy=C.top+8+f*(C.height-16)-V.top;
  let x1,y1,x2,y2;if(s==='in'){x1=r.right-V.left;y1=r.top+r.height/2-V.top;x2=C.left-V.left-2;y2=cy}else{x1=C.right-V.left;y1=cy;x2=r.left-V.left-2;y2=r.top+r.height/2-V.top}
  const dx=(x2-x1)*.5,p=document.createElementNS(NS,'path');p.setAttribute('d',`M${x1},${y1} C${x1+dx},${y1} ${x2-dx},${y2} ${x2},${y2}`);p.setAttribute('class',b.dataset.k);p.setAttribute('marker-end',`url(#sxm-${b.dataset.k})`);svg.appendChild(p);
  if(draw){const id='sxk'+s+i,mk=document.createElementNS(NS,'mask');mk.setAttribute('id',id);mk.setAttribute('maskUnits','userSpaceOnUse');const q=p.cloneNode();q.removeAttribute('marker-end');q.setAttribute('class','dr');mk.appendChild(q);defs.appendChild(mk);
   const L=q.getTotalLength()+12;q.style.strokeDasharray=L;q.style.strokeDashoffset=L;q.style.animationDelay=(s==='in'?0:420)+i*60+'ms';p.setAttribute('mask',`url(#${id})`)}})}}
function go(id,hash){if(!N[id])return;render(id);if(hash)history.replaceState(null,'','#system/'+id)}
const scrub=$('sxscrub'),play=$('sxplay'),prev=$('sxprev'),next=$('sxnext'),ICP=play.innerHTML,ICS='<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="5" width="4" height="14"/><rect x="14" y="5" width="4" height="14"/></svg>';
tour=0;step=0;
const G=glide(scrub,()=>D.tours[tour][1].length,5000,()=>{const n=D.tours[tour][1].length;if(step>=n){stop();return}step++;paintTour()});
function paintTour(drive){const T=D.tours[tour],n=T[1].length;scrub.max=n;G.to(step);
 $('sxticks').innerHTML=T[1].map((_,i)=>`<i style="left:${(i+1)/n*100}%"></i>`).join('');
 document.querySelectorAll('[data-tour]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tour===tour));
 prev.disabled=step===0;next.disabled=step===n;
 if(step===0){$('sxsay').innerHTML=`<strong>${tx(T[0])}.</strong> Press play, or drag the slider, to follow it part by part.`;$('sxcnt').textContent=n+' steps';scrub.setAttribute('aria-valuetext','Start, before step 1');return}
 const s=T[1][step-1];$('sxsay').innerHTML=`<strong>${tx(N[s[0]].label)}.</strong> ${tx(s[1])}`;fadeIn($('sxsay'));$('sxcnt').textContent=`Step ${step} of ${n}`;scrub.setAttribute('aria-valuetext',`Step ${step} of ${n}: ${s[1]}`);
 if(drive!==false){go(s[0]);if(innerWidth<760)view.scrollIntoView({block:'start'});history.replaceState(null,'',`#system/tour-${tour+1}/step-${step}`)}}
function stop(){clearInterval(timer);timer=null;G.play(false);play.innerHTML=ICP;play.setAttribute('aria-label','Play tour')}
function startTour(i,s){stop();const sw=i!==tour;tour=i;step=s||0;if(sw){G.to(step)}paintTour()}
function endTour(){stop();if(step){step=0;paintTour(false)}}
document.querySelectorAll('[data-tour]').forEach(b=>b.addEventListener('click',()=>startTour(+b.dataset.tour,0)));
prev.addEventListener('click',()=>{stop();if(step>0){step--;paintTour()}});
next.addEventListener('click',()=>{stop();if(step<D.tours[tour][1].length){step++;paintTour()}});
scrub.addEventListener('input',()=>{stop();step=Math.round(+scrub.value);paintTour()});
play.addEventListener('click',()=>{if(timer){stop();return}const n=D.tours[tour][1].length;if(step>=n)step=0;step++;paintTour();
 play.innerHTML=ICS;play.setAttribute('aria-label','Pause tour');
 if(G.reduce)timer=setInterval(()=>{if(step<n){step++;paintTour()}if(step>=n)stop()},5000);else{timer=1;G.play(true)}});
document.querySelectorAll('#sxparts [data-id]').forEach(b=>b.addEventListener('click',()=>{endTour();go(b.dataset.id,true);if(innerWidth<900){$('sxparts').open=false;view.scrollIntoView({block:'start'})}}));
let shown=false;function show(v){if(!shown)paintTour(false);sec.hidden=!v;open.setAttribute('aria-expanded',v);open.textContent=v?'Hide the full system':`Explore the full system (${D.nodes.length} parts)`;if(v){if(innerWidth<900)$('sxparts').open=false;if(!shown){shown=true;render(cur)}else lines()}}
open.addEventListener('click',()=>{const v=sec.hidden;show(v);history.replaceState(null,'',v?'#system':'#arch');if(v)sec.scrollIntoView({block:'start'})});
let rt;addEventListener('resize',()=>{if(sec.hidden)return;clearTimeout(rt);rt=setTimeout(lines,100)});
document.fonts&&document.fonts.ready.then(()=>{if(!sec.hidden)lines()});
function fromHash(){const m=location.hash.slice(1).split('/');if(m[0]!=='system')return;show(true);
 const t=/^tour-(\d+)$/.exec(m[1]||'');if(t&&D.tours[+t[1]-1]){const st=/^step-(\d+)$/.exec(m[2]||'');startTour(+t[1]-1,st?Math.min(+st[1],D.tours[+t[1]-1][1].length):1)}
 else if(m[1]&&N[m[1]]){endTour();go(m[1])}
 sec.scrollIntoView({block:'start'})}
fromHash();addEventListener('hashchange',fromHash);
})();
</script>'''
