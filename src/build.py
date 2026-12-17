import json,re,html,os,sys
SRC=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,SRC)
from importlib.machinery import SourceFileLoader
AD=SourceFileLoader('archdata',os.path.join(SRC,'archdata.py')).load_module().A
import archblock
src=open(os.path.join(SRC,'base.html')).read()
P=json.load(open(os.path.join(SRC,'projects.json')))
out=os.path.join(SRC,'..','site'); os.makedirs(out,exist_ok=True)
E=lambda s:html.escape(str(s),quote=True)
def cut(start,end='</section>'):
    i=src.index(start); j=src.index(end,i)+len(end); return src[i:j]
css=src[src.index('<style>')+7:src.index('</style>')]
css+=archblock.CSS+'''
.pbr{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border:1.5px solid var(--a);border-radius:2px;margin:6px 0 22px}
.pbr div{padding:14px 16px}.pbr div+div{border-left:1px solid var(--line)}
.pbr dt{font:700 14px/1.3 Inter,system-ui,sans-serif;color:var(--a);text-transform:uppercase;letter-spacing:.06em;margin:0 0 6px}
.pbr dd{margin:0;font-size:16.5px;line-height:1.5}
.proofs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;border-block:1px solid var(--line);margin:0}
.proofs a{display:block;padding:16px 18px;text-decoration:none;color:var(--ink)}.proofs a+a{border-left:1px solid var(--line)}
.proofs a:hover{background:var(--soft)}
.proofs b{display:block;font:400 clamp(26px,2.6vw,34px)/1.1 "Libre Caslon Text",Georgia,serif;color:var(--a)}
.proofs span{display:block;font-size:15px;margin-top:6px}.proofs em{display:block;font-style:normal;font-size:14px;color:var(--mute);margin-top:4px}
.hireif{list-style:none;padding:0;margin:18px 0 0;display:grid;gap:14px;max-width:80ch}
.hireif li{border-left:2px solid var(--a);padding:4px 0 4px 16px;font-size:18px}
.hireif li small{display:block;font-size:15px;color:var(--mute);margin-top:4px}
.kicker{font:700 14px/1.3 Inter,system-ui,sans-serif;color:var(--a);text-transform:uppercase;letter-spacing:.06em;margin:0 0 8px}
@media(max-width:900px){.pbr{grid-template-columns:minmax(0,1fr)}.pbr div+div{border-left:0;border-top:1px solid var(--line)}.proofs{grid-template-columns:repeat(2,minmax(0,1fr))}.proofs a:nth-child(3){border-left:0}.proofs a:nth-child(n+3){border-top:1px solid var(--line)}}
.nav a[aria-current=page]{color:var(--a);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:6px}
.wlist{list-style:none;padding:0;margin:18px 0 0;border-top:1px solid var(--line)}
.wrow{display:grid;grid-template-columns:minmax(0,18rem) minmax(0,1fr) auto;gap:8px 32px;align-items:baseline;padding:22px 0;border-bottom:1px solid var(--line)}
.wrow h3{margin:0;font-size:clamp(24px,2.4vw,30px)}.wrow h3 a{color:var(--ink);text-decoration:none}.wrow h3 a:hover{color:var(--a);text-decoration:underline}
.wrow p{margin:0;max-width:60ch}
.wl{display:flex;flex-direction:column;align-items:flex-end;gap:2px;font-weight:600;white-space:nowrap}.wl a{display:inline-flex;align-items:center;min-height:44px}
@media(max-width:900px){.wrow{grid-template-columns:minmax(0,1fr)}.wl{flex-direction:row;flex-wrap:wrap;align-items:center;gap:4px 20px;white-space:normal}}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px;margin-top:8px}
.mini .row{flex-direction:column;align-items:stretch}.mini .n{flex:none}.mini .har{flex:0 0 18px;width:2px;height:18px;align-self:center}.mini .har::after{right:auto;top:auto;bottom:-1px;left:-4px;border:5px solid transparent;border-top:7px solid var(--a);border-bottom:0}.mini .har i{left:-2px}
.card{display:flex;flex-direction:column;gap:12px;padding:clamp(18px,2.4vw,26px);border:1px solid var(--line);border-radius:2px;background:var(--bg)}
.card h3{font-size:clamp(24px,2.4vw,30px);margin:0}
.card p{margin:0}
.card .chip{margin:0;align-self:flex-start}
.cardlinks{margin-top:auto;display:flex;flex-direction:column;gap:0}.cardlinks .more{margin-top:0}
.mini{padding:14px}
.mini .n{flex:none;font-size:14.5px;padding:8px 10px}
.card.wide{grid-column:1/-1}.card.wide .bars{max-width:620px}
.alsoh{font-size:22px;margin:36px 0 0}
.alsoline{margin:28px 0 0;font-size:17px}
.more{margin-top:auto;font-weight:600;display:inline-flex;align-items:center;min-height:44px}
.crumb{font-size:15px;margin:0 0 18px}
a.nlink{display:block;color:var(--ink);text-decoration:none;cursor:pointer;transition:background-color .2s}a.nlink small{color:var(--mute)}a.nlink:hover{background:var(--soft);box-shadow:inset 0 0 0 1px var(--a)}a.nlink:focus-visible{outline:2px solid var(--a);outline-offset:2px}a.nlink{position:relative;padding-right:34px}a.nlink::after{content:"→";position:absolute;right:12px;top:50%;transform:translateY(-50%);color:var(--a);font-weight:600}
.intro{max-width:76ch}
.crumb a{display:inline-flex;align-items:center;min-height:44px}
.next{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-weight:600}
.next a{display:inline-flex;align-items:center;min-height:44px}
.strip{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.strip h2{font-size:clamp(26px,3vw,36px);margin:0}
@media(prefers-reduced-motion:no-preference){.mini.live .har i{animation:runy 1.8s linear 3}}
@media(max-width:620px){.live.mini .har i{animation-name:runy}.mini .n{flex:none}}
'''
open(f'{out}/site.css','w').write(css.strip()+'\n')
pages=[('delphi.html',"Delphi's Vision",'delphi'),('huginn.html',"Huginn's Message",'huginn'),('lokiswand.html',"Loki's Wand",'lokiswand'),('index.html#sophiesworld',"Sophie's World",'home'),('index.html#contact','Contact','contact')]
GOATCOUNTER=os.environ.get('GOATCOUNTER','rlin25')  # https://rlin25.goatcounter.com; set GOATCOUNTER= (empty) to build without counting
def head(title,desc,search):
    return f'''<!DOCTYPE html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search)}">
<meta name="description" content="{E(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Libre+Caslon+Text:wght@400;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">'''+(f'\n<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>' if GOATCOUNTER else '')+'''
</head><body>'''
def nav(cur):
    items=''.join(f'<li><a href="{h}"'+(' aria-current="page"' if k==cur else '')+f'>{E(t)}</a></li>' for h,t,k in pages)
    return f'''<header class="bar"><div class="wrap">
<strong><a href="index.html">Richard Lin</a></strong>
<nav aria-label="Sections"><ul class="scroll nav">{items}</ul></nav></div></header>'''
footer=cut('<footer','</footer>')
footer=footer.replace('Built AI-directed, like the projects above. ','')
assert 'AI-directed' not in footer
script='''<script>
{
const set=i=>document.querySelectorAll('#sophiesworld [data-i]').forEach(e=>e.classList.toggle('on',e.dataset.i==i));
if(document.getElementById('sophiesworld')){set(0);const stepObs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)set(e.target.dataset.i)}),{rootMargin:'-45% 0px -45% 0px'});document.querySelectorAll('#sophiesworld .copy').forEach(c=>stepObs.observe(c));}
const liveObs=new IntersectionObserver(es=>es.forEach(e=>e.target.classList.toggle('live',e.isIntersecting)),{threshold:.15});
document.querySelectorAll('.flow,#iso,.mini').forEach(f=>liveObs.observe(f));
}
</script>'''+archblock.SCRIPT+'''
</body></html>'''
def pbr(t):
    return '<dl class="pbr">'+''.join(f'<div><dt>{k}</dt><dd>{E(v)}</dd></div>' for k,v in zip(['Problem','What I built','Result'],t))+'</dl>'
def node(n):
    if n.get('href'): return f'<a class="n nlink" href="{E(n["href"])}">{E(n["t"])}<small>{E(n["d"])}</small></a>'
    return f'<span class="n">{E(n["t"])}<small>{E(n["d"])}</small></span>'
def flow(f):
    o=''
    for i,s in enumerate(f):
        if i: o+='<span aria-hidden="true" class="ar"><i></i></span>'
        if 'par' in s: o+=f'<p class="side" style="margin:0 0 8px">{E(s["lab"])}</p><div class="par">'+''.join(map(node,s['par']))+'</div>'
        else:
            o+=node(s)
            if s.get('side'): o+=f'<p class="side">{E(s["side"])}</p>'
    return o
def mini(steps,label):
    o=''.join(('<span aria-hidden="true" class="har"><i></i></span>' if i else '')+f'<span class="n">{E(t)}</span>' for i,t in enumerate(steps))
    return f'<div class="grid mini" role="group" aria-label="{E(label)}"><div class="row">{o}</div></div>'
MINI={'delphi':['Message','Classify','Approve','Graph updates'],
 'huginn':['Trade break','Rule lookup','Score','Auto or escalate'],
 'prismforge':['Data room','Pick lenses','Parallel workers','Report'],
 'lokiswand':['Job post','Fit vs risk','Verdict','Airtable']}
SHORT={'delphi':'A live decision graph: it spots when a chat message changes a past decision and waits for a person to approve the update.',
 'huginn':'An agent that sorts failed stock trades into fix-it-automatically or send-to-a-person, backed by real FINRA and SEC rules.',
 'prismforge':'Reads a due-diligence data room in parallel and writes a risk report that also flags what it could not cover.',
 'lokiswand':'An n8n pipeline that turns a pasted job description into a scored card on an Airtable board, with Slack alerts on every failure.'}
order=[p['id'] for p in P]+['research']
titles={p['id']:p['title'] for p in P}; titles['research']='Research: MoonBeam'
def nextnav(pid):
    i=order.index(pid); prev=order[i-1] if i else None; nxt=order[i+1] if i+1<len(order) else None
    a=f'<a href="{prev}.html">← {E(titles[prev])}</a>' if prev else '<a href="index.html">← Home</a>'
    b=f'<a href="{nxt}.html">{E(titles[nxt])} →</a>' if nxt else '<a href="index.html">Home →</a>'
    return f'<section class="band" style="padding-block:28px"><div class="wrap next">{a}{b}</div></section>'
hire='''<section class="band" id="hire"><div class="wrap strip"><h2>Need something like this built?</h2><div class="btns" style="margin:0"><a class="btn p" href="https://www.upwork.com/freelancers/~01cc539f3f493d02fb">Hire me on Upwork</a><a class="btn" href="index.html#contact">Other ways to reach me</a></div></div></section>'''
# project pages
for p in P:
    figs=''.join(f'<div><b>{E(a)}</b><span>{E(b)}</span></div>' for a,b in p['figs'])
    links=''.join(f'<a href="{E(u)}">{E(t)}</a>' for t,u in p['links'])+'<a href="#arch">See how it works ↓</a>'
    body=f'''<main><section class="band" id="{p["id"]}"><div class="wrap">
<p class="crumb"><a href="index.html">← All projects</a></p>
<div class="intro"><span class="chip">{E(p["chip"])}</span><h1 style="margin-bottom:14px">{E(p["title"])}</h1>{pbr(p["pbr"])}<p>{E(p["body"])}</p>
<div class="figs">{figs}</div><p class="meta">{E(p["meta"])}</p><div class="links">{links}</div></div>
</div></section><section class="band archsec" id="arch-sec"><div class="wrap">{archblock.block(AD[p["id"]])}</div></section>{hire}{nextnav(p["id"])}</main>'''
    search=f"Project page for {p['title']} in an AI engineer's portfolio. A write-up with key figures, stack and links, then a full architecture diagram of clickable boxes on a faint teal grid with a media-style playback bar that steps a request through the system."
    open(f'{out}/{p["id"]}.html','w').write(head(f'{p["title"]}, Richard Lin',p['lead'],search)+nav(p['id'])+body+footer+script)
# research page
res=cut('<section class="band" id="research">')
also_i=res.index('<div class="also">'); also=res[also_i:res.rindex('</div></section>')]
res_main=res[:also_i]+'</div></section>'
res_main=res_main.replace('<h2>Research: when the contradiction is the model\'s own</h2>','<p class="crumb"><a href="index.html">← All projects</a></p><span class="chip">Research</span><h1 style="margin-bottom:14px">When the contradiction is the model\'s own</h1>')
open(f'{out}/research.html','w').write(head('MoonBeam research, Richard Lin','A pre-registered experiment on how a memory-augmented model handles contradictions in its own memory.',"Research page in an AI engineer's portfolio: a pre-registered experiment on how a language model with editable memory handles contradictions, with the main result shown as three horizontal bars.")+nav('research')+'<main>'+res_main+hire+nextnav('research')+'</main>'+footer+script)
# home
HOME=['delphi','huginn','lokiswand']
DEMO={p['id']:p['links'][0] for p in P if 'github' not in p['links'][0][1]}
cards=''.join(f'''<li class="wrow"><h3><a href="{p["id"]}.html">{E(p["title"])}</a></h3><p>{E(SHORT[p["id"]])}</p><div class="wl">'''+(f'<a href="{E(DEMO[p["id"]][1])}">{E(DEMO[p["id"]][0])} ↗</a>' if p['id'] in DEMO else '')+f'<a href="{p["id"]}.html" aria-label="Read more about {E(p["title"])}">Read more →</a></div></li>' for p in P if p['id'] in HOME)
_unused='''<article class="card wide"><span class="chip">Research</span><h3>MoonBeam</h3><p>A pre-registered experiment: when a contradiction in its memory is about its own past policy, the model arbitrates in 25% of runs, against 85% otherwise.</p><div class="bars" style="margin:4px 0 0"><div><span>Arbitrary fact</span><span class="tr"><span style="width:85%"></span></span><em>85%</em></div><div><span>Self-authored policy</span><span class="tr"><span style="width:25%"></span></span><em>25%</em></div></div><a class="more" href="research.html">Read more about MoonBeam →</a></article>'''
work=f'''<section class="band" id="work"><div class="wrap"><h2>Selected work</h2><p class="lead">Each project has its own page with the write-up and the full architecture.</p><ul class="wlist">{cards}</ul><p class="alsoline">Also: <a href="research.html">a pre-registered research study on how a model handles contradictions in its own memory</a>.</p></div></section>'''
hero=cut('<section class="band"><div class="wrap hero">')
_hf=[{"href":"delphi.html#arch/step-1","t":"Slack or simulated chat","d":"one ingest path"},{"href":"delphi.html#arch/step-5","t":"Memory recall","d":"the 3 likeliest past decisions"},{"href":"delphi.html#arch/step-6","t":"One classifier call","d":"new, revision, cancellation or none"},{"href":"delphi.html#arch/step-9","t":"Ghost proposal","d":"the dashed next version"},{"href":"delphi.html#arch/step-10","t":"Human approves","d":"nothing moves until someone does"},{"href":"delphi.html#arch/step-11","t":"Graph updates live","d":"about a second later"}]
_a=hero.index('<figure class="grid iso"'); _b=hero.index('</figure>',_a)+9
hero=hero[:_a]+'<figure class="grid flow" style="margin:0;position:static" role="group" aria-label="Delphi\'s Vision: the path of one chat message"><p class="cap">Delphi\'s Vision · live · the path of one chat message</p><p class="mute" style="font-size:14px;margin:-6px 0 12px">Select a step to see it in the full diagram.</p>'+flow(_hf)+'<p style="margin:14px 0 0"><a class="more" href="delphi.html">How it works →</a></p></figure>'+hero[_b:]
sophie=cut('<section class="band" id="sophiesworld">')
sophie=sophie.replace('<span class="chip">','<p class="kicker">How I think: my most ambitious build</p><span class="chip">',1)
_sa=sophie.index('<div class="stages">'); _sb=sophie.rindex('</div></section>')
STAGES=sophie[_sa:_sb]
sophie=sophie[:_sa]+sophie[_sb:]
_pa=sophie.index('<p class="lead">'); _pa=sophie.index('</p>',_pa)+4; _pb=sophie.index('</div>',_pa)
SOPHIE_P2=sophie[_pa:_pb]
sophie=sophie[:_pa]+sophie[_pb:]
k_=sophie.rindex('</div></section>'); sophie=sophie[:k_]+'<p style="margin:28px 0 0"><a class="more" href="sophiesworld.html">Read how it works: the full architecture, the build harness and the two-day soak →</a></p>'+sophie[k_:]
contact=cut('<section class="band" id="contact">')
proof='''<section class="band" style="padding-block:0" aria-label="Key figures"><div class="wrap"><div class="proofs">
<a href="delphi.html"><b>761 tests</b><span>run in CI on every change</span><em>Delphi's Vision</em></a>
<a href="sophiesworld.html#system"><b>34 parts</b><span>mapped in an interactive system explorer</span><em>Sophie's World</em></a>
<a href="huginn.html"><b>6</b><span>real FINRA and SEC documents behind every call</span><em>Huginn's Message</em></a>
<a href="lokiswand.html"><b>5 of 5</b><span>failure paths send a Slack alert</span><em>Loki's Wand</em></a>
</div></div></section>'''
_ca=contact.index('<p class="lead">'); _cb=contact.index('</p>',_ca)+4
contact=contact[:_ca]+'''<p class="lead">You should hire me if…</p><ul class="hireif" style="margin:0 0 8px">
<li>You have a repetitive process to automate with n8n or Python, and you need to hear about it when something fails.<small>Like <a href="lokiswand.html">Loki's Wand</a>.</small></li>
<li>You want an LLM feature in your product, such as classification, retrieval or an agent, that behaves predictably.<small>Like <a href="delphi.html">Delphi's Vision</a> and <a href="huginn.html">Huginn's Message</a>.</small></li>
<li>You have an AI system that works in a demo, but you can't yet tell whether it is reliable, and you need tests around it.<small>Like the test and soak harnesses in <a href="sophiesworld.html">Sophie's World</a>.</small></li>
</ul>'''+contact[_cb:]
open(f'{out}/index.html','w').write(head('Richard Lin, AI engineer','I design AI systems before I build them. Architecture, testing and AI-directed development.',"Home page of an AI engineer's portfolio. A large serif headline beside a vertical flow diagram of one chat message moving through Delphi's Vision, a strip of four checkable figures, a list of three projects, each a row with name, one line and links, a short Sophie's World teaser with four figures, and a contact section with a 'hire me if' list, and contact links.")+nav(None)+'<main id="top">'+hero+proof+work+sophie+contact+'</main>'+footer+script)
print(sorted(os.listdir(out)))
