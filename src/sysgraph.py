# The optional "Explore the full system" graph (Sophie's World page). No libraries.
import json, html
import sysdata as S

E = lambda s: html.escape(str(s), quote=True)

CSS = '''
/* full-system graph */
:root{--e-calls:var(--a);--e-writes:light-dark(#8a4b08,#e3a75e);--e-gates:light-dark(#6a3d9a,#c6a6f0);--e-tests:light-dark(#a3123a,#f08ca5)}
.sysopen{margin:22px 0 0}
.sys{margin:18px 0 0;scroll-margin-top:84px}
.syslist [data-cat][hidden]{display:none}
.sys[hidden]{display:none}
.sys h2{margin:0 0 6px}
.sysbar{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;justify-content:space-between;margin:14px 0 10px}
.chips{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.chips .lbl{font-size:15px;color:var(--mute);margin-right:4px}
.chip2{font:600 15px/1 Inter,system-ui,sans-serif;min-height:44px;padding:0 14px;border:1.5px solid var(--a);border-radius:2px;background:var(--nbg);color:var(--a);cursor:pointer}
.chip2[aria-pressed=true]{background:var(--a);color:var(--aink)}
.chip2[aria-pressed=true]::before{content:"✓ "}
.legend{display:flex;flex-wrap:wrap;gap:6px 18px;margin:0 0 12px;padding:0;list-style:none;font-size:15px}
.legend li{display:flex;align-items:center;gap:8px}
.legend svg{flex:none}
.sysframe{border:1px solid var(--line);border-radius:2px;background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:24px 24px;overflow:hidden}
#sysg{display:block;width:100%;min-width:900px;height:auto}
.sysscroll{overflow-x:auto}
#sysg .rowt{font:600 14px Inter,system-ui,sans-serif;fill:var(--mute);stroke:var(--bg);stroke-width:5px;stroke-linejoin:round;paint-order:stroke}
#sysg .rule{stroke:var(--line);stroke-width:1}
#sysg .nd rect.b{fill:var(--nbg);stroke:var(--a);stroke-width:1.5}
#sysg .nd text{font:600 14px Inter,system-ui,sans-serif;fill:var(--ink);pointer-events:none}
#sysg .nd{cursor:pointer;outline:none}
#sysg .nd rect.f{fill:none;stroke:none}
#sysg .nd:focus-visible rect.f{stroke:var(--ink);stroke-width:2.5}
#sysg .nd.nb rect.b{fill:var(--soft);stroke:var(--ink);stroke-width:2.5}
#sysg .nd.sel rect.b{fill:var(--a);stroke:var(--a);stroke-width:2.5}
#sysg .nd.sel text{fill:var(--aink)}
#sysg path.e{fill:none;stroke-width:1.5}
#sysg path.e.on{stroke-width:3.5}
#sysg .calls{stroke:var(--e-calls)} #sysg .writes{stroke:var(--e-writes);stroke-dasharray:8 5}
#sysg .gates{stroke:var(--e-gates);stroke-dasharray:2 4;stroke-linecap:round} #sysg .tests{stroke:var(--e-tests);stroke-dasharray:12 4 3 4}
#sysg .on.gates{stroke-dasharray:1 6}
#sysg .mk-calls{fill:var(--e-calls)} #sysg .mk-writes{fill:var(--e-writes)} #sysg .mk-gates{fill:var(--e-gates)} #sysg .mk-tests{fill:var(--e-tests)}
.sysdetail{border-top:1px solid var(--line);padding:16px clamp(14px,2vw,24px);min-height:96px;background:var(--bg)}
.sysdetail h3{margin:0 0 4px;font-size:20px}
.sysdetail .grp{font-size:15px;color:var(--mute);margin:0 0 8px}
.sysdetail ul{margin:6px 0 10px;padding-left:20px}
.sysdetail .conn{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:4px 24px}
.sysdetail .conn h4{font:600 15px Inter,system-ui,sans-serif;margin:8px 0 4px}
.sysdetail .conn ul{list-style:none;padding:0;margin:0}
.sysdetail .conn li{margin:2px 0}
.lk{font:inherit;color:var(--a);background:none;border:0;padding:2px 0;text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.tag{display:inline-block;font-size:14px;color:var(--mute);margin-left:6px}
.syslist{margin:0}
.syslist h3{font-size:18px;margin:20px 0 6px;font-family:Inter,system-ui,sans-serif}
.syslist dl{margin:0}
.syslist dt{font-weight:600;margin:12px 0 2px}
.syslist dd{margin:0 0 0 0;color:var(--ink)}
.syslist dd.c{color:var(--mute);font-size:15px}
.sysstamp{font-size:15px;color:var(--mute);margin:10px 0 0;max-width:80ch}
.sys .viewbtn{font:600 15px/1 Inter,system-ui,sans-serif;min-height:44px;padding:0 14px;border:1.5px solid var(--a);border-radius:2px;background:var(--nbg);color:var(--a);cursor:pointer}
.sys.listmode .sysframe,.sys.listmode .legend{display:none}
.sys:not(.listmode) .syslist{display:none}
@media(max-width:599px){.sys .gonly,.sys .sysframe,.sys .legend,.sys .viewbtn{display:none}.sys .syslist{display:block!important}}
'''

ROWT = {r[0]: r[1] for r in S.ROWS}
NAME = {n[0]: n[3] for n in S.N}
VERB = {"calls": ("Calls or sends to", "Called by"), "writes": ("Writes to", "Written to by"),
        "gates": ("Gates or governs", "Gated or governed by"), "tests": ("Tests", "Tested by")}


def _list():
    out = []
    for rid, rt, cat in S.ROWS:
        out.append(f'<div data-cat="{cat}"><h3>{E(rt)}</h3><dl>')
        for n in [n for n in S.N if n[1] == rid]:
            nid = n[0]
            out.append(f'<dt>{E(n[3])}</dt><dd>{E(n[4][0].upper() + n[4][1:])}. {" ".join(E(x) + "." for x in n[5])}</dd>')
            parts = []
            for t, _ in S.TYPES:
                fw = [f'{NAME[b]} ({l})' if l != "tests" else NAME[b] for a, b, tt, l in S.E if a == nid and tt == t]
                bw = [NAME[a] for a, b, tt, l in S.E if b == nid and tt == t]
                if fw: parts.append(f'{VERB[t][0]}: {", ".join(fw)}')
                if bw: parts.append(f'{VERB[t][1]}: {", ".join(bw)}')
            if parts:
                out.append(f'<dd class="c">{E(". ".join(parts))}.</dd>')
        out.append('</dl></div>')
    return ''.join(out)


def _legend():
    dash = {"calls": "", "writes": "8 5", "gates": "2 4", "tests": "12 4 3 4"}
    li = []
    for t, lab in S.TYPES:
        li.append(f'<li><svg width="44" height="12" aria-hidden="true"><line x1="2" y1="6" x2="42" y2="6" stroke="var(--e-{t})" stroke-width="2.5" stroke-dasharray="{dash[t]}" stroke-linecap="{"round" if t=="gates" else "butt"}"/></svg>{E(lab)}</li>')
    return '<ul class="legend" aria-label="Line styles">' + ''.join(li) + '</ul>'


def block():
    data = {"rows": S.ROWS, "nodes": [list(n) for n in S.N], "edges": S.E, "verb": VERB}
    chips = ''.join(f'<button type="button" class="chip2" data-f="{k}" aria-pressed="true">{E(l)}</button>' for k, l in S.FILTERS)
    n, m = len(S.N), len(S.E)
    return f'''<p class="sysopen"><button type="button" class="expand" id="sysopen" aria-expanded="false" aria-controls="sys">Explore the full system ({n} parts)</button></p>
<section class="sys" id="sys" hidden aria-labelledby="sysh">
<h2 id="sysh">The full system</h2>
<p class="src">Every running program, store and build rule, {n} parts and {m} connections, curated by hand from the private repository {E(S.STAMP)}. <span class="gonly">Select a part to see what it connects to.</span></p>
<div class="sysbar"><div class="chips" role="group" aria-label="Show"><span class="lbl">Show:</span>{chips}</div><button type="button" class="viewbtn" id="sysview" aria-pressed="false">Show as a list</button></div>
{_legend()}
<div class="sysframe"><div class="sysscroll" tabindex="-1"><svg id="sysg" role="group" aria-label="Graph of the full system. Each part is a button."></svg></div>
<div class="sysdetail" id="sysdetail" aria-live="polite"><p class="mute" style="margin:0">Select any part. Its direct connections are outlined, and their lines thicken.</p></div></div>
<div class="syslist" id="syslist">{_list()}</div>
<p class="sysstamp">Plain names are used throughout; no file names, hosts or account details are shown. Version 2 is in verification and not yet running, so this is the design as built in the repository, {E(S.STAMP)}.</p>
<script type="application/json" id="sysdata">{json.dumps(data).replace("</", "<\\/")}</script>
</section>'''


SCRIPT = r'''<script>
(()=>{const D=JSON.parse(document.getElementById('sysdata')?.textContent||'null');if(!D)return;
const NS='http://www.w3.org/2000/svg',svg=document.getElementById('sysg'),sec=document.getElementById('sys'),open=document.getElementById('sysopen'),det=document.getElementById('sysdetail');
const on={runtime:1,build:1,tests:1},rowCat={},rowT={};D.rows.forEach(r=>{rowCat[r[0]]=r[2];rowT[r[0]]=r[1]});
const N={};D.nodes.forEach(n=>N[n[0]]={id:n[0],row:n[1],col:n[2],label:n[3],short:n[4],lines:n[5]});
let sel=null,drawn=false;
const tx=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p&&p.appendChild(e);return e}
const cvs=document.createElement('canvas').getContext('2d');
function wrap(s,w){cvs.font='600 14px Inter,system-ui,sans-serif';const ws=s.split(' '),L=[];let cur='';for(const x of ws){const t=cur?cur+' '+x:x;if(cvs.measureText(t).width>w&&cur){L.push(cur);cur=x}else cur=t}L.push(cur);return L}
function draw(){
 const W=Math.max(900,svg.parentElement.clientWidth),pad=20,span=W-2*pad,step=(span)/7.4,nw=Math.min(150,step*0.86),nh=52,top=30,gap=38;
 svg.textContent='';svg.setAttribute('viewBox',`0 0 ${W} 10`);svg.setAttribute('width',W);
 const defs=el('defs',{},svg);['calls','writes','gates','tests'].forEach(t=>{const m=el('marker',{id:'mk-'+t,viewBox:'0 0 10 10',refX:9,refY:5,markerWidth:9,markerHeight:9,markerUnits:'userSpaceOnUse',orient:'auto-start-reverse'},defs);el('path',{d:'M0,0 L10,5 L0,10 z',class:'mk-'+t},m)});
 const rows=D.rows.filter(r=>on[r[2]]);let y=10;const ry={};
 const gl=el('g',{},svg),ge=el('g',{},svg),gh=el('g',{},svg),gt=el('g',{},svg),gn=el('g',{},svg);
 rows.forEach((r,i)=>{if(i)el('line',{class:'rule',x1:pad,x2:W-pad,y1:y-gap/2+6,y2:y-gap/2+6},gl);el('text',{class:'rowt',x:pad,y:y+14},gt).textContent=r[1];ry[r[0]]=y+top;y+=top+nh+gap});
 const H=y-gap+16;svg.setAttribute('viewBox',`0 0 ${W} ${H}`);svg.setAttribute('height',H);
 const vis=n=>ry[n.row]!==undefined;
 for(const id in N){const n=N[id];if(!vis(n))continue;n.x=pad+nw/2+n.col*(span-nw)/6.5;n.y=ry[n.row];
  const g=el('g',{class:'nd',tabindex:0,role:'button','data-id':id,'aria-label':`${n.label}: ${n.short}`},gn);n.g=g;
  el('rect',{class:'f',x:n.x-nw/2-4,y:n.y-4,width:nw+8,height:nh+8,rx:3},g);el('rect',{class:'b',x:n.x-nw/2,y:n.y,width:nw,height:nh,rx:2},g);
  const L=wrap(n.label,nw-14).slice(0,2),t=el('text',{'text-anchor':'middle',x:n.x,y:n.y+nh/2+(L.length>1?-3:5)},g);
  L.forEach((s,i)=>{const sp=el('tspan',{x:n.x,dy:i?17:0},t);sp.textContent=s});
  g.addEventListener('click',()=>pick(id));g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(id)}})}
 // spread endpoints along each side
 const es=D.edges.filter(e=>vis(N[e[0]])&&vis(N[e[1]])),side={};
 const sideOf=(a,b)=>N[b].y>N[a].y?'b':N[b].y<N[a].y?'t':(N[b].x>N[a].x?'r':'l');
 es.forEach((e,i)=>{const [a,b]=e;[[a,b,'s'],[b,a,'d']].forEach(([p,q,k])=>{const s=sideOf(p,q),key=p+s;(side[key]=side[key]||[]).push({i,k,o:N[q].x})})});
 const pt={};for(const key in side){const L=side[key].sort((u,v)=>u.o-v.o),id=key.slice(0,-1),s=key.slice(-1),n=N[id];
  L.forEach((u,j)=>{const f=(j+1)/(L.length+1);let x,yy;if(s==='b'||s==='t'){x=n.x-nw/2+8+f*(nw-16);yy=s==='b'?n.y+nh:n.y}else{x=s==='r'?n.x+nw/2:n.x-nw/2;yy=n.y+8+f*(nh-16)}pt[u.i+u.k]=[x,yy,s]})}
 es.forEach((e,i)=>{const [x1,y1,s1]=pt[i+'s'],[x2,y2,s2]=pt[i+'d'];let d;
  if(s1==='b'||s1==='t'){const dy=Math.max(30,Math.abs(y2-y1)*0.45)*(s1==='b'?1:-1);d=`M${x1},${y1} C${x1},${y1+dy} ${x2},${y2-dy} ${x2},${y2}`}
  else{const dx=(s1==='r'?1:-1)*Math.max(20,Math.abs(x2-x1)*0.3);d=`M${x1},${y1} C${x1+dx},${y1-26} ${x2-dx},${y2-26} ${x2},${y2}`}
  const p=el('path',{d,class:'e '+e[2],'marker-end':`url(#mk-${e[2]})`,'data-a':e[0],'data-b':e[1]},ge);p.dataset.i=i});
 svg._ge=ge;svg._gh=gh;drawn=true;paint();
}
function paint(){
 const ge=svg._ge,gh=svg._gh;if(!ge)return;gh.textContent='';
 ge.querySelectorAll('path.e').forEach(p=>p.classList.remove('on'));
 svg.querySelectorAll('.nd').forEach(g=>{g.classList.remove('sel','nb');g.setAttribute('aria-pressed','false')});
 if(!sel||!N[sel].g)return;
 N[sel].g.classList.add('sel');N[sel].g.setAttribute('aria-pressed','true');
 ge.querySelectorAll('path.e').forEach(p=>{if(p.dataset.a===sel||p.dataset.b===sel){const o=p.dataset.a===sel?p.dataset.b:p.dataset.a;N[o].g&&N[o].g.classList.add('nb');const c=p.cloneNode();c.classList.add('on');gh.appendChild(c)}});
}
function detail(id){const n=N[id];const grp=[];
 ['calls','writes','gates','tests'].forEach(t=>{const V=D.verb[t];
  const fw=D.edges.filter(e=>e[0]===id&&e[2]===t),bw=D.edges.filter(e=>e[1]===id&&e[2]===t);
  const li=(o,l)=>`<li><button type="button" class="lk" data-go="${o}">${tx(N[o].label)}</button>${l&&l!=='tests'?`<span class="tag">${tx(l)}</span>`:''}${N[o].g?'':'<span class="tag">(hidden by filter)</span>'}</li>`;
  if(fw.length)grp.push(`<div><h4>${V[0]}</h4><ul>${fw.map(e=>li(e[1],e[3])).join('')}</ul></div>`);
  if(bw.length)grp.push(`<div><h4>${V[1]}</h4><ul>${bw.map(e=>li(e[0],e[3])).join('')}</ul></div>`)});
 det.innerHTML=`<h3>${tx(n.label)}</h3><p class="grp">${tx(rowT[n.row])} · ${tx(n.short)}</p><ul>${n.lines.map(l=>`<li>${tx(l)}</li>`).join('')}</ul><div class="conn">${grp.join('')}</div>`;
 det.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>{pick(b.dataset.go);N[b.dataset.go].g?.focus()}))}
function pick(id,quiet){sel=sel===id&&!quiet?null:id;paint();if(sel){detail(sel);if(!quiet)history.replaceState(null,'','#system/'+sel)}else{det.innerHTML='<p class="mute" style="margin:0">Select any part. Its direct connections are outlined, and their lines thicken.</p>';history.replaceState(null,'','#system')}}
function show(v){sec.hidden=!v;open.setAttribute('aria-expanded',v);open.textContent=v?'Hide the full system':`Explore the full system (${D.nodes.length} parts)`;if(v&&!drawn)draw()}
open.addEventListener('click',()=>{const v=sec.hidden;show(v);history.replaceState(null,'',v?'#system':'#arch');if(v)sec.scrollIntoView({block:'start'})});
sec.querySelectorAll('.chip2').forEach(b=>b.addEventListener('click',()=>{const k=b.dataset.f;on[k]=on[k]?0:1;b.setAttribute('aria-pressed',!!on[k]);sec.querySelectorAll('.syslist [data-cat]').forEach(g=>g.hidden=!on[g.dataset.cat]);draw();if(sel&&N[sel].g)detail(sel)}));
const vb=document.getElementById('sysview');vb.addEventListener('click',()=>{const l=!sec.classList.contains('listmode');sec.classList.toggle('listmode',l);vb.setAttribute('aria-pressed',l);vb.textContent=l?'Show as a graph':'Show as a list'});
let rt;addEventListener('resize',()=>{if(sec.hidden)return;clearTimeout(rt);rt=setTimeout(draw,150)});
function fromHash(){const m=location.hash.slice(1).split('/');if(m[0]!=='system')return;show(true);if(m[1]&&N[m[1]])pick(m[1],true);sec.scrollIntoView({block:'start'})}
fromHash();addEventListener('hashchange',fromHash);
})();
</script>'''
