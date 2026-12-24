#!/usr/bin/env python3
"""Build a tabbed Court Notes report (HTML + img/ folder) from a data module. See templates/doubles_data.py."""
import json,re,os,html
HERE=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(HERE)
HEAD=open(os.path.join(ROOT,'templates','head.html')).read()

EXTRA_CSS='''
<style>
.tabs{display:flex;gap:4px;list-style:none;margin:0 0 0 auto;padding:0;overflow-x:auto;scrollbar-width:none}
.tabs::-webkit-scrollbar{display:none}
.panel[hidden]{display:none}
.panel{padding-block:28px 8px}
.phead{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:28px;align-items:center;margin-bottom:26px}
.phead h2{font-size:clamp(38px,5.4vw,66px);font-weight:800;text-transform:uppercase;line-height:.95}
.phead h2 .hl{color:var(--court)}
.phead .lede{margin-top:14px;font-size:17px;max-width:60ch}
.sub{font-family:var(--f-display);font-size:30px;font-weight:700;text-transform:uppercase;margin:34px 0 14px}
.board{background:var(--surface);border-radius:20px;box-shadow:var(--shadow),inset 0 0 0 1px var(--line);overflow:hidden}
.board table{width:100%;border-collapse:collapse;font-size:14.5px}
.board th,.board td{padding:12px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:middle}
.board th{font-family:var(--f-display);font-size:14px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:600}
.board td.n{font-family:var(--f-display);font-size:24px;font-weight:700;font-variant-numeric:tabular-nums;text-align:center}
.board td.tot{font-size:30px;color:var(--court)}
.board tr:last-child td{border-bottom:0}
.board .lv{font-size:12.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:4px 9px;border-radius:999px;background:var(--sunk);white-space:nowrap}
.board a{font-weight:700;text-decoration:none;color:var(--ink);border-bottom:2px solid var(--court)}
.wrapx{overflow-x:auto}
.ant{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px}
.ant .panelc{background:var(--surface);border-radius:var(--r);box-shadow:inset 0 0 0 1px var(--line);padding:20px;min-width:0}
.ant table{width:100%;border-collapse:collapse;font-size:14px}
.ant td,.ant th{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left}
.ant th{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.ant td.ms{font-family:var(--f-mono);font-weight:600;white-space:nowrap}
.ok{color:var(--good);font-weight:700}.late{color:var(--warn);font-weight:700}.bad{color:var(--bad);font-weight:700}
.bench{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.bench span{padding:7px 12px;border-radius:10px;background:var(--sunk);font-size:13.5px}
.bench b{font-family:var(--f-mono)}
.sheet{margin:14px 0 0;border-radius:12px;overflow:hidden;box-shadow:inset 0 0 0 1px var(--line);cursor:zoom-in}
.sheet img{display:block;width:100%;height:auto}
.sheet figcaption{padding:10px 14px;font-size:13.5px;color:var(--muted)}
.two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.pairs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start}
.pairs .courtcard{position:static}
.srcs{font-size:13.5px;color:var(--muted);display:flex;flex-direction:column;gap:8px}
.srcs a{color:var(--ink)}
.ribbon{display:inline-flex;gap:8px;align-items:center;font-size:13px;font-weight:600;padding:6px 10px;border-radius:8px;background:var(--warn-soft);color:var(--warn);margin-bottom:10px}
@media (max-width:920px){.phead,.ant,.two,.pairs{grid-template-columns:1fr}}
@media (max-width:560px){
  .nav .wrap{flex-wrap:wrap;gap:6px 12px;padding-block:8px 6px}
  .nav ul.tabs{display:flex!important;margin:0;width:100%;-webkit-overflow-scrolling:touch;mask-image:linear-gradient(90deg,#000 92%,transparent)}
  .nav a{padding:6px 10px;font-size:13.5px}
  .brand{font-size:19px}
}
@media print{.panel[hidden]{display:block!important}section.panel{break-before:page}section.panel:first-of-type{break-before:auto}}
</style>
'''
NAV_SVG='<svg width="26" height="26" viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="24" r="6" fill="var(--court)"/><path d="M11 21 5 5l7 3 4-6 4 6 7-3-6 16z" fill="none" stroke="var(--ink)" stroke-width="2" stroke-linejoin="round"/></svg>'
WARN='<svg width="18" height="18" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="8" fill="none" stroke="var(--warn)" stroke-width="2"/><path d="M10 5.5v5.5M10 13.6v.9" stroke="var(--warn)" stroke-width="2" stroke-linecap="round"/></svg>'

W={'ant':.20,'ready':.15,'foot':.20,'over':.15,'rec':.10,'pos':.20}
AREAS=[('ant','Anticipation &amp; reading'),('ready','Ready position &amp; split-step'),('foot','Footwork &amp; lunges'),('over','Overhead &amp; attack'),('rec','Recovery to base'),('pos','Positioning &amp; tactics')]
LEVELS=[(0,'Beginner'),(30,'Improver'),(45,'Intermediate'),(60,'Strong intermediate'),(75,'Advanced club'),(90,'Competitive')]
def total(sc): return round(sum(sc[k]*W[k] for k in W)*10)
def level(t):
    L='';
    for lo,n in LEVELS:
        if t>=lo:L=n
    return L
def ladder(t):
    return ''.join(f'<div class="{"on" if level(t)==n else ""}"><b>{lo}{"+" if i==len(LEVELS)-1 else "–"+str(LEVELS[i+1][0]-1)}</b>{n}</div>' for i,(lo,n) in enumerate(LEVELS))

def scorecard(p):
    sc=p['scores'];t=total(sc);C=2*3.14159*62;off=C*(1-t/100)
    rows=''
    for k,lab in AREAS:
        v=sc[k];segs=''.join(f'<i class="{"f" if j<v else ""}"></i>' for j in range(10))
        rows+=f'<div class="cat"><div class="cl">{lab} <small style="color:var(--muted);font-weight:500">· {int(W[k]*100)}%</small></div><div class="cv">{v}<small>/10</small></div><div class="segs{" hi" if v>=7 else ""}">{segs}</div><div class="cr">{p["why"][k]}</div></div>'
    return f'''<div class="score"><div class="sc-main"><div class="sc-top"><div class="dial" role="img" aria-label="Overall score {t} out of 100"><svg viewBox="0 0 150 150" aria-hidden="true"><circle cx="75" cy="75" r="62" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="12"/><circle cx="75" cy="75" r="62" fill="none" stroke="var(--court)" stroke-width="12" stroke-linecap="round" stroke-dasharray="{C:.1f}" stroke-dashoffset="{off:.1f}"/></svg><div class="num"><b>{t}</b><small>/ 100</small></div></div><div class="sc-level"><div class="eyebrow">Current level</div><h3>{level(t)}</h3><p>{p["levelnote"]}</p></div></div><div class="ladder" aria-label="Level scale">{ladder(t)}</div><p class="sc-note">{p["sample"]}</p></div><div class="sc-cats">{rows}</div></div>'''

def strengths(items):
    return '<div class="strengths">'+''.join(f'<figure class="sfig"><div class="stage"><img src="img/{s}.webp" alt="{html.escape(c)}" data-t="{t}" data-c="{html.escape(c)}"><span class="stamp">{t}</span></div><figcaption><h4>{h}</h4><p>{d}</p></figcaption></figure>' for s,t,h,c,d in items)+'</div>'

def sheet(img,cap): return f'<figure class="sheet"><img src="img/{img}.webp" alt="{html.escape(cap)}" data-t="" data-c="{html.escape(cap)}"><figcaption>{cap}</figcaption></figure>'

def anttable(rows):
    out='<table><thead><tr><th>Time</th><th>Opponent shot</th><th>First move</th><th>Read</th></tr></thead><tbody>'
    for t,shot,ms,cls,read in rows: out+=f'<tr><td class="ms">{t}</td><td>{shot}</td><td class="ms {cls}">{ms}</td><td>{read}</td></tr>'
    return out+'</tbody></table>'

def court(idc,labels,pos,who):
    a,b=labels
    return f'''<div class="courtcard" data-court="{idc}">
<div class="seg" role="group" aria-label="Situation"><button data-sc="smash" aria-pressed="true">{pos["smash"]["title"]}</button><button data-sc="serve" aria-pressed="false">{pos["serve"]["title"]}</button></div>
<div class="toggle" role="group" aria-label="View"><button data-vw="now" class="now" aria-pressed="true">Today</button><button data-vw="tgt" class="tgt" aria-pressed="false">Target</button></div>
<div class="courtwrap"><svg class="court" viewBox="-14 -40 333 402" role="img" aria-label="Top-down view of the court showing player positions">
<rect x="0" y="0" width="305" height="335" rx="2" fill="var(--mat)"/>
<g stroke="var(--mat-line)" stroke-width="2" fill="none" opacity=".95"><rect x="0" y="0" width="305" height="335"/><line x1="23" y1="0" x2="23" y2="335"/><line x1="282" y1="0" x2="282" y2="335"/><line x1="0" y1="99" x2="305" y2="99"/><line x1="0" y1="297" x2="305" y2="297"/><line x1="152.5" y1="99" x2="152.5" y2="335"/></g>
<rect x="-6" y="-5" width="317" height="6" rx="3" fill="var(--ink)" opacity=".85"/>
<text x="152.5" y="-14" text-anchor="middle" font-family="JetBrains Mono, monospace" font-size="11" font-weight="600" fill="var(--muted)">NET · {who}</text>
<g class="z1 zone"><ellipse cx="152.5" cy="60" rx="120" ry="44" fill="var(--shuttle)" opacity=".38"/><text x="152.5" y="64" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="700" font-size="17" fill="var(--ink)">{pos["z1"]}</text></g>
<g class="z2 zone"><rect x="10" y="108" width="135" height="180" rx="10" fill="var(--shuttle)" opacity=".38"/><text x="77" y="200" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="700" font-size="17" fill="var(--ink)">{pos["z2"]}</text></g>
<g class="pB player"><circle r="17" fill="var(--surface)" stroke="var(--ink)" stroke-width="2.5"/><text y="5.5" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="800" font-size="16" fill="var(--ink)">{b}</text></g>
<g class="pA player"><circle r="17" fill="var(--court)" stroke="var(--ink)" stroke-width="2.5"/><text y="5.5" text-anchor="middle" font-family="Barlow Condensed, sans-serif" font-weight="800" font-size="16" fill="#fff">{a}</text></g>
</svg></div>
<div class="legend"><span><i style="background:var(--court)"></i>{pos["nameA"]}</span><span><i style="background:var(--surface);box-shadow:inset 0 0 0 2px var(--ink)"></i>{pos["nameB"]}</span><span><i style="background:var(--shuttle)"></i>Space left open</span></div>
<p class="courtnote" aria-live="polite"></p></div>'''

def page(cfg):
    tabs=''.join(f'<li><a href="#{k}" data-tab="{k}">{v}</a></li>' for k,v in cfg['tabs'])
    panels=''
    for k,v in cfg['tabs']:
        panels+=f'<section class="panel" id="{k}" hidden><div class="wrap">{cfg["panels"][k]}</div></section>\n'
    js=open(os.path.join(HERE,'report.js')).read()
    body=f'''
<nav class="nav" aria-label="Sections"><div class="wrap"><div class="brand">{NAV_SVG} Court Notes</div><ul class="tabs" role="tablist">{tabs}</ul></div></nav>
{panels}
<footer><div class="wrap">{cfg["footer"]}</div></footer>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true" aria-label="Enlarged frame"><button id="lbclose">Close ✕</button><figure><img id="lbimg" alt=""><figcaption><span class="stamp" id="lbt"></span><span id="lbc"></span></figcaption></figure></div>
<script>
const REPORT={json.dumps(cfg["key"])};
const PLAYERS={json.dumps(cfg["players"])};
const COURTS={json.dumps(cfg.get("courts",{}))};
{js}
</script>'''
    out=HEAD.replace('__TITLE__',cfg['title'])+'\n'+EXTRA_CSS+'\n'+body
    os.makedirs(cfg['dir'],exist_ok=True);open(os.path.join(cfg['dir'],'index.html'),'w').write(out)
    print(cfg['dir'],len(out)//1024,'KB')

def overview_table(players,order,anchor=True):
    h='<div class="board wrapx"><table><thead><tr><th>Player</th>'+''.join(f'<th style="text-align:center">{lab}<br><small>{int(W[k]*100)}%</small></th>' for k,lab in AREAS)+'<th style="text-align:center">Score</th><th>Level</th></tr></thead><tbody>'
    for key in order:
        p=players[key];t=total(p['scores'])
        h+=f'<tr><td><a href="#{key}">{p["name"]}</a><br><small style="color:var(--muted)">{p["role"]}</small></td>'+''.join(f'<td class="n">{p["scores"][k]}</td>' for k,_ in AREAS)+f'<td class="n tot">{t}</td><td><span class="lv">{level(t)}</span></td></tr>'
    return h+'</tbody></table></div>'

if __name__=='__main__':
    # usage: 06_build_report.py path/to/session_data.py [more.py ...]
    # each data module defines cfg(G) -> dict(key,dir,title,tabs,panels,players,courts,footer); see templates/*.py
    import sys, importlib.util
    for path in sys.argv[1:]:
        spec=importlib.util.spec_from_file_location('data',path); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        page(mod.cfg(globals()))
