# The optional "Explore the full system" explorer (Sophie's World page). No libraries.
# One part at a time: what feeds it on the left, the part in the middle, what it reaches on the right.
import json, html
import sysdata as S

E = lambda s: html.escape(str(s), quote=True)

CSS = '''
/* full-system explorer */
:root{--e-calls:var(--a);--e-writes:light-dark(#8a4b08,#e3a75e);--e-gates:light-dark(#6a3d9a,#c6a6f0);--e-tests:light-dark(#a3123a,#f08ca5)}
.sysopen{margin:22px 0 0}
.sys{margin:18px 0 0;scroll-margin-top:84px}
.sys[hidden]{display:none}
.sys h2{margin:0 0 6px}
.sxtours{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:16px 0 0}
.sxtours .lbl{font-size:15px;color:var(--mute);margin-right:4px}
.sxbtn{font:600 15px/1.2 Inter,system-ui,sans-serif;min-height:44px;padding:8px 14px;border:1.5px solid var(--a);border-radius:2px;background:var(--nbg);color:var(--a);cursor:pointer;text-align:left}
.sxbtn[aria-pressed=true]{background:var(--a);color:var(--aink)}
.sxbtn:disabled{color:var(--mute);border-color:var(--line);cursor:default}
.sxplayer{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:12px 0 0;padding:12px 16px;border:1px solid var(--line);border-left:3px solid var(--a);background:var(--soft)}
.sxplayer[hidden]{display:none}
.sxplayer .ctl{display:flex;gap:6px}
.sxplayer .ctl .sxbtn{min-width:44px;padding:0 12px;text-align:center}
.sxplayer .cnt{font-weight:600;font-size:15px}
.sxplayer .say{flex:1 1 100%;margin:0;font-size:17px}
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
.sxlines .calls{stroke:var(--e-calls)} .sxlines .writes{stroke:var(--e-writes);stroke-dasharray:8 5}
.sxlines .gates{stroke:var(--e-gates);stroke-dasharray:2 5;stroke-linecap:round;stroke-width:2.5} .sxlines .tests{stroke:var(--e-tests);stroke-dasharray:12 4 3 4}
.sxlines .mk-calls{fill:var(--e-calls)} .sxlines .mk-writes{fill:var(--e-writes)} .sxlines .mk-gates{fill:var(--e-gates)} .sxlines .mk-tests{fill:var(--e-tests)}
.sxego{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.25fr) minmax(0,1fr);gap:16px 72px;align-items:center;position:relative}
.sxcol h4{font:600 14px Inter,system-ui,sans-serif;color:var(--mute);margin:0 0 8px;text-transform:uppercase;letter-spacing:.06em}
.sxcol ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.sxcol .none{font-size:15px;color:var(--mute);margin:0}
.sxn{display:block;width:100%;text-align:left;background:var(--nbg);border:1.5px solid var(--a);border-radius:2px;padding:8px 12px;cursor:pointer;color:var(--ink);font:600 15px/1.3 Inter,system-ui,sans-serif}
.sxn:hover{background:var(--soft)}
.sxn .t{display:block;font:400 14px/1.35 Inter,system-ui,sans-serif;color:var(--mute);margin-top:2px}
.sxn .t b{font-weight:600}
.sxn .t .k-calls{color:var(--e-calls)} .sxn .t .k-writes{color:var(--e-writes)} .sxn .t .k-gates{color:var(--e-gates)} .sxn .t .k-tests{color:var(--e-tests)}
.sxc{background:var(--nbg);border:2.5px solid var(--a);border-radius:2px;padding:14px 16px}
.sxc .grp{font-size:14px;color:var(--mute);margin:0 0 4px}
.sxc h3{margin:0 0 4px;font-size:22px}
.sxc .sh{margin:0 0 8px;font-size:16px}
.sxc ul{margin:0;padding-left:18px;font-size:15px}
.sxc li{margin:3px 0}
.sxlegend{display:flex;flex-wrap:wrap;gap:6px 18px;margin:16px 0 0;padding:12px 0 0;border-top:1px solid var(--line);list-style:none;font-size:14px;color:var(--mute)}
.sxlegend li{display:flex;align-items:center;gap:8px}
.sysstamp{font-size:15px;color:var(--mute);margin:10px 0 0;max-width:80ch}
@media(min-width:900px){.sxparts{max-height:min(78vh,700px);overflow:auto;position:sticky;top:76px}.sxparts summary{pointer-events:none;list-style:none}.sxparts summary::-webkit-details-marker{display:none}}
@media(max-width:1100px){.sxego{gap:16px 48px}}
@media(max-width:899px){.sxwrap{grid-template-columns:minmax(0,1fr)}}
@media(max-width:759px){.sxego{grid-template-columns:minmax(0,1fr);gap:18px}.sxego .sxc{order:-1}.sxlines{display:none}}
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
    dash = {"calls": "", "writes": "8 5", "gates": "2 5", "tests": "12 4 3 4"}
    li = []
    for t, lab in S.TYPES:
        li.append(f'<li><svg width="40" height="10" aria-hidden="true"><line x1="2" y1="5" x2="38" y2="5" stroke="var(--e-{t})" stroke-width="2.5" stroke-dasharray="{dash[t]}" stroke-linecap="{"round" if t=="gates" else "butt"}"/></svg>{E(lab)}</li>')
    return '<ul class="sxlegend" aria-label="Line styles">' + ''.join(li) + '</ul>'


def block():
    data = {"rows": S.ROWS, "nodes": [list(n) for n in S.N], "edges": S.E, "tours": S.TOURS}
    n, m = len(S.N), len(S.E)
    tours = ''.join(f'<button type="button" class="sxbtn" data-tour="{i}" aria-pressed="false">{E(t[0])}</button>' for i, t in enumerate(S.TOURS))
    return f'''<p class="sysopen"><button type="button" class="expand" id="sysopen" aria-expanded="false" aria-controls="sys">Explore the full system ({n} parts)</button></p>
<section class="sys" id="sys" hidden aria-labelledby="sysh">
<h2 id="sysh">The full system, one part at a time</h2>
<p class="src">{n} parts and {m} connections, curated by hand from the private repository {E(S.STAMP)}. Pick a part to see what feeds it and what it reaches, or take a short tour.</p>
<div class="sxtours" role="group" aria-label="Tours"><span class="lbl">Tours:</span>{tours}</div>
<div class="sxplayer" id="sxplayer" hidden><div class="ctl"><button type="button" class="sxbtn" id="sxprev" aria-label="Previous step">&#9664;&#xFE0E;</button><button type="button" class="sxbtn" id="sxplay" aria-label="Play">&#9654;&#xFE0E;</button><button type="button" class="sxbtn" id="sxnext" aria-label="Next step">&#9654;&#xFE0E;&#9654;&#xFE0E;</button></div><span class="cnt" id="sxcnt"></span><button type="button" class="sxbtn" id="sxend">End tour</button><p class="say" id="sxsay" aria-live="polite"></p></div>
<div class="sxwrap">{_parts()}
<div class="sxview" id="sxview"><svg class="sxlines" id="sxlines" aria-hidden="true"></svg><div class="sxego" id="sxego" aria-live="polite"></div>{_legend()}</div></div>
<p class="sysstamp">Plain names are used throughout; no file names, hosts or account details are shown. Version 2 is in verification and not yet running, so this is the design as built in the repository, {E(S.STAMP)}.</p>
<script type="application/json" id="sysdata">{json.dumps(data).replace("</", "<\\/")}</script>
</section>'''


SCRIPT = r'''<script>
(()=>{const D=JSON.parse(document.getElementById('sysdata')?.textContent||'null');if(!D)return;
const $=id=>document.getElementById(id),sec=$('sys'),open=$('sysopen'),ego=$('sxego'),view=$('sxview'),svg=$('sxlines');
const rowT={};D.rows.forEach(r=>rowT[r[0]]=r[1]);const N={};D.nodes.forEach(n=>N[n[0]]={id:n[0],row:n[1],label:n[3],short:n[4],lines:n[5]});
const tx=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
let cur='faculties',tour=-1,step=0,timer=null;
function nb(o,t,l,side){return `<li><button type="button" class="sxn" data-go="${o}" data-side="${side}" data-k="${t}">${tx(N[o].label)}<span class="t"><b class="k-${t}">${t}</b>${l&&l!==t?' · '+tx(l):''}</span></button></li>`}
function col(title,items,side){return `<div class="sxcol sx-${side}"><h4>${title}</h4>${items.length?`<ul>${items.join('')}</ul>`:'<p class="none">Nothing</p>'}</div>`}
function render(id){cur=id;const n=N[id];
 const ins=D.edges.filter(e=>e[1]===id).map(e=>nb(e[0],e[2],e[3],'in')),outs=D.edges.filter(e=>e[0]===id).map(e=>nb(e[1],e[2],e[3],'out'));
 ego.innerHTML=col('Receives from',ins,'in')+`<div class="sxc" id="sxc"><p class="grp">${tx(rowT[n.row])}</p><h3>${tx(n.label)}</h3><p class="sh">${tx(n.short[0].toUpperCase()+n.short.slice(1))}</p><ul>${n.lines.map(l=>`<li>${tx(l)}</li>`).join('')}</ul></div>`+col('Sends to',outs,'out');
 ego.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>{endTour();go(b.dataset.go,true);if(innerWidth<760)view.scrollIntoView({block:'start'})}));
 document.querySelectorAll('#sxparts [data-id]').forEach(b=>b.setAttribute('aria-current',b.dataset.id===id));
 lines()}
function lines(){svg.textContent='';if(getComputedStyle(svg).display==='none')return;const c=$('sxc');if(!c)return;
 const V=view.getBoundingClientRect(),C=c.getBoundingClientRect(),NS='http://www.w3.org/2000/svg';
 svg.setAttribute('viewBox',`0 0 ${V.width} ${V.height}`);
 const defs=document.createElementNS(NS,'defs');svg.appendChild(defs);
 ['calls','writes','gates','tests'].forEach(t=>{const m=document.createElementNS(NS,'marker');Object.entries({id:'sxm-'+t,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:9,markerHeight:9,markerUnits:'userSpaceOnUse',orient:'auto'}).forEach(([k,v])=>m.setAttribute(k,v));const p=document.createElementNS(NS,'path');p.setAttribute('d','M0,0 L10,5 L0,10 z');p.setAttribute('class','mk-'+t);m.appendChild(p);defs.appendChild(m)});
 const bs=[...ego.querySelectorAll('.sxn')],side={in:bs.filter(b=>b.dataset.side==='in'),out:bs.filter(b=>b.dataset.side==='out')};
 for(const s of ['in','out']){const L=side[s];L.forEach((b,i)=>{const r=b.getBoundingClientRect(),f=(i+1)/(L.length+1),cy=C.top+8+f*(C.height-16)-V.top;
  let x1,y1,x2,y2;if(s==='in'){x1=r.right-V.left;y1=r.top+r.height/2-V.top;x2=C.left-V.left-2;y2=cy}else{x1=C.right-V.left;y1=cy;x2=r.left-V.left-2;y2=r.top+r.height/2-V.top}
  const dx=(x2-x1)*.5,p=document.createElementNS(NS,'path');p.setAttribute('d',`M${x1},${y1} C${x1+dx},${y1} ${x2-dx},${y2} ${x2},${y2}`);p.setAttribute('class',b.dataset.k);p.setAttribute('marker-end',`url(#sxm-${b.dataset.k})`);svg.appendChild(p)})}}
function go(id,hash){if(!N[id])return;render(id);if(hash)history.replaceState(null,'','#system/'+id)}
function paintTour(){const T=D.tours[tour],s=T[1][step];go(s[0]);$('sxcnt').textContent=`${T[0]}: step ${step+1} of ${T[1].length}`;$('sxsay').textContent=s[1];
 $('sxprev').disabled=step===0;$('sxnext').disabled=step===T[1].length-1;history.replaceState(null,'',`#system/tour-${tour+1}/step-${step+1}`)}
function stop(){clearInterval(timer);timer=null;$('sxplay').innerHTML='&#9654;&#xFE0E;';$('sxplay').setAttribute('aria-label','Play')}
function startTour(i,s){tour=i;step=s||0;$('sxplayer').hidden=false;document.querySelectorAll('[data-tour]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.tour===i));paintTour()}
function endTour(){if(tour<0)return;stop();tour=-1;$('sxplayer').hidden=true;document.querySelectorAll('[data-tour]').forEach(b=>b.setAttribute('aria-pressed','false'))}
document.querySelectorAll('[data-tour]').forEach(b=>b.addEventListener('click',()=>{stop();+b.dataset.tour===tour?endTour():startTour(+b.dataset.tour)}));
$('sxprev').addEventListener('click',()=>{stop();if(step>0){step--;paintTour()}});
$('sxnext').addEventListener('click',()=>{stop();if(step<D.tours[tour][1].length-1){step++;paintTour()}});
$('sxend').addEventListener('click',()=>{endTour();history.replaceState(null,'','#system/'+cur)});
$('sxplay').addEventListener('click',()=>{if(timer){stop();return}
 if(step>=D.tours[tour][1].length-1){step=0;paintTour()}
 $('sxplay').innerHTML='&#10074;&#10074;';$('sxplay').setAttribute('aria-label','Pause');
 timer=setInterval(()=>{if(step<D.tours[tour][1].length-1){step++;paintTour()}else stop()},5000)});
document.querySelectorAll('#sxparts [data-id]').forEach(b=>b.addEventListener('click',()=>{endTour();go(b.dataset.id,true);if(innerWidth<900){$('sxparts').open=false;view.scrollIntoView({block:'start'})}}));
let shown=false;function show(v){sec.hidden=!v;open.setAttribute('aria-expanded',v);open.textContent=v?'Hide the full system':`Explore the full system (${D.nodes.length} parts)`;if(v){if(innerWidth<900)$('sxparts').open=false;if(!shown){shown=true;render(cur)}else lines()}}
open.addEventListener('click',()=>{const v=sec.hidden;show(v);history.replaceState(null,'',v?'#system':'#arch');if(v)sec.scrollIntoView({block:'start'})});
let rt;addEventListener('resize',()=>{if(sec.hidden)return;clearTimeout(rt);rt=setTimeout(lines,100)});
document.fonts&&document.fonts.ready.then(()=>{if(!sec.hidden)lines()});
function fromHash(){const m=location.hash.slice(1).split('/');if(m[0]!=='system')return;show(true);
 const t=/^tour-(\d+)$/.exec(m[1]||'');if(t&&D.tours[+t[1]-1]){const st=/^step-(\d+)$/.exec(m[2]||'');startTour(+t[1]-1,st?Math.min(+st[1],D.tours[+t[1]-1][1].length)-1:0)}
 else if(m[1]&&N[m[1]]){endTour();go(m[1])}
 sec.scrollIntoView({block:'start'})}
fromHash();addEventListener('hashchange',fromHash);
})();
</script>'''
