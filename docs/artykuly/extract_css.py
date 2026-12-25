"""Wyciąga z aplikacji (site/index.html) style potrzebne stałym stronom artykułów:
nagłówek, czytnik (kropki rozdziałów, pasek czytania, boczne kolumny), stopka, motywy i dekoracje Halloween.
Zapisuje site/assets/reader.css. Uruchamiaj po zmianach wyglądu czytnika:  python3 docs/artykuly/extract_css.py
Wymaga Playwright + Chromium."""
import os,sys
from playwright.sync_api import sync_playwright
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT=os.path.join(ROOT,'site','assets','reader.css')
JS=r"""()=>{
  const scope=new Set([document.documentElement,document.body]);
  for(const sel of ['.page','.hero','#view-reader','footer.site','#spooky','#spookyHero'])
    document.querySelectorAll(sel).forEach(r=>{scope.add(r);r.querySelectorAll('*').forEach(e=>scope.add(e));});
  // .page i rodzic czytnika
  const simp=s=>{let x=s.replace(/::?[a-zA-Z-]+(\([^)]*\))?/g,m=>/^:(not|is|where)\(/.test(m)?'':'')
     .replace(/\[data-theme=[^\]]+\]/g,'').replace(/html\.[\w-]+/g,'html').replace(/html\[[^\]]+\]/g,'html').trim();
     x=x.replace(/\s+>/g,' >').replace(/>\s*$/,'').trim();return x||':root';};
  const used=sel=>sel.split(',').some(p=>{const s=simp(p);if(s===':root'||s==='html'||s==='*'||s==='body')return true;
     try{for(const e of document.querySelectorAll(s))if(scope.has(e))return true;}catch(_){return false;}return false;});
  const out=[];
  const walk=(rules,ind)=>{for(const r of rules){
    if(r.type===1){if(used(r.selectorText))out.push(r.cssText);}
    else if(r.type===4){const before=out.length;out.push('@media '+r.conditionText+'{');const n=out.length;walk(r.cssRules);if(out.length===n)out.splice(before,2);else out.push('}');}
    else if(r.type===12){const before=out.length;out.push('@supports '+r.conditionText+'{');const n=out.length;walk(r.cssRules);if(out.length===n)out.splice(before,2);else out.push('}');}
    else if(r.type===7){out.push(r.cssText);}
  }};
  for(const sh of document.styleSheets){try{walk(sh.cssRules);}catch(_){}}
  return out.join('\n');
}"""
EXTRA="""
/* --- dodatki stałych stron artykułów --- */
a.sug{color:inherit;text-decoration:none}a.sug:hover b{color:var(--blue)}
.rd-top a.btn-small{text-decoration:none;color:inherit;display:inline-block}
.hero h1 a{color:inherit;text-decoration:none}
.hero-right a.ibtn{color:var(--text)}
.cta-card a.cbtn{display:block;text-align:center;text-decoration:none}
.rd-crumbs{font-size:13px;color:var(--muted);margin:0 0 6px}.rd-crumbs a{color:var(--muted)}
.ls-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:18px;margin-top:22px}
.ls-card{display:block;background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;text-decoration:none;color:var(--text);transition:transform .2s,border-color .2s}
.ls-card:hover{transform:translateY(-3px);border-color:var(--blue)}
.ls-card img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:var(--panel2)}
.ls-card div{padding:14px 16px}.ls-card small{color:var(--muted);font-size:12.5px}.ls-card b{display:block;font-size:17px;line-height:1.3;margin:4px 0}
.ls-card p{margin:0;color:var(--muted);font-size:14px;line-height:1.5}
.ls-wrap{max-width:1180px;margin:0 auto}.ls-wrap h1{font-size:clamp(30px,4.5vw,44px);letter-spacing:-.02em;margin:6px 0 8px}.ls-lead{color:var(--muted);font-size:17px;max-width:760px;line-height:1.6}
.about{max-width:760px;margin:0 auto;font-size:17px;line-height:1.75}.about h1{font-size:clamp(30px,4.5vw,42px)}.about h2{margin-top:1.6em}.about a{color:var(--blue)}/* v0.25: motyw świąteczny na stronach statycznych (bez animacji) */
[data-theme="swieta"]{--bg:#07141a;--panel:#0e2028;--panel2:#132a33;--panel-hover:#19343f;--line:#1d3843;--line-light:#2b4e5b;--text:#f2f7f4;--muted:#9fb6b0;--input:#0a1a20;--other:#09171c;--green:#5fd38a;--green-bg:rgba(95,211,138,.12);--red:#ff5d5d;--red-bg:rgba(255,93,93,.12);--gold:#f4c75a;--gold-bg:rgba(244,199,90,.13)}
[data-theme="swieta"] body{background:radial-gradient(ellipse 55% 42% at 0% 60%,rgba(190,40,48,.16),transparent 70%),radial-gradient(ellipse 55% 40% at 100% 28%,rgba(40,150,95,.16),transparent 70%),radial-gradient(ellipse at 50% -10%,#123a46 0%,#0b2029 45%,var(--bg) 75%);background-attachment:fixed}
[data-theme="swieta"] .hero h1 span{color:#f4c75a}
/* v0.25: kalkulatory */
.kc-wrap{max-width:980px;margin:0 auto;padding:8px 4px 30px}
.kc-wrap>h1{font-size:clamp(28px,4.4vw,40px);line-height:1.15;margin:.3em 0 .25em}
.kc{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:18px;margin:20px 0 8px}
.kc-form,.kc-res{background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:18px}
.kc-res{position:sticky;top:12px;align-self:start}
.kc-f{display:flex;flex-direction:column;gap:6px;margin-bottom:14px;font-size:14px;color:var(--muted);font-weight:600}
.kc-f[hidden],.f-once[hidden],.f-inst[hidden]{display:none}
.kc-in{display:flex;align-items:center;background:var(--input,var(--panel2));border:1px solid var(--line-light);border-radius:12px;overflow:hidden}
.kc-in:focus-within{border-color:var(--blue)}
.kc-in input{flex:1;min-width:0;border:0;background:transparent;color:var(--text);font:inherit;font-size:18px;font-weight:700;padding:11px 12px;outline:0}
.kc-in em{font-style:normal;padding:0 12px;color:var(--muted);font-weight:700}
.kc-hint{font-size:12px;font-weight:500;opacity:.8}
.kc-seg{display:flex;flex-wrap:wrap;gap:6px}
.kc-seg button{flex:1;min-width:max-content;padding:10px 12px;border-radius:11px;border:1px solid var(--line-light);background:var(--panel2);color:var(--text);font:inherit;font-weight:700;cursor:pointer}
.kc-seg button.on{background:var(--blue);border-color:var(--blue);color:#fff}
.kc-chk{display:flex;gap:8px;align-items:center;font-size:14px;color:var(--muted);cursor:pointer}
.kc-chk input{width:18px;height:18px;accent-color:var(--blue)}
.kc-big{text-align:center;padding:14px 10px 16px;border-radius:14px;background:var(--blue-bg);margin-bottom:12px}
.kc-big small{display:block;color:var(--muted);font-weight:600;font-size:13px}
.kc-big b{display:block;font-size:clamp(30px,5vw,42px);line-height:1.15;margin:4px 0;color:var(--text);letter-spacing:-.5px}
.kc-big.ok{background:var(--green-bg)}.kc-big.bad{background:var(--red-bg)}.kc-big.bad b{color:var(--red)}
.kc-row{display:flex;justify-content:space-between;gap:12px;padding:9px 2px;border-bottom:1px solid var(--line);font-size:15px}
.kc-row span{color:var(--muted)}.kc-row.neg b{color:var(--red)}.kc-row.pos b{color:var(--green)}
.kc-total{border:0;padding:4px 2px 14px}.kc-total b{font-size:18px}
.kc-bar{display:flex;height:12px;border-radius:8px;overflow:hidden;margin:14px 0 6px;background:var(--panel2)}
.kc-bar i{display:block;height:100%}
.b-cap{background:var(--blue)}.b-int{background:var(--red)}.b-bal{background:var(--green)}.b-dep{background:var(--muted)}
.kc-legend{display:flex;flex-wrap:wrap;gap:12px;font-size:12px;color:var(--muted);margin-bottom:6px}
.kc-legend i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:5px;vertical-align:-1px}
.kc-chart{width:100%;height:150px;margin-top:12px;display:block}
.kc-chart .l-bal{fill:none;stroke:var(--green);stroke-width:2.5;vector-effect:non-scaling-stroke}
.kc-chart .l-bal-f{fill:var(--green-bg);stroke:none}
.kc-chart .l-dep{fill:none;stroke:var(--muted);stroke-width:2;stroke-dasharray:5 4;vector-effect:non-scaling-stroke}
.kc-note{font-size:13.5px;color:var(--muted);margin:12px 0 0;line-height:1.5}.kc-note b{color:var(--text)}
.kc-note.ok{color:var(--green)}
.kc-warn{color:var(--muted);text-align:center;padding:30px 6px}
.kc-alert{margin-top:12px;padding:12px 14px;border-radius:12px;background:var(--red-bg);border:1px solid var(--red);font-size:14px;line-height:1.5}
.kc-prog{height:14px;border-radius:8px;background:var(--panel2);overflow:hidden}.kc-prog i{display:block;height:100%;background:var(--green);border-radius:8px}
.kc-progl{font-size:13px;color:var(--muted);margin:6px 0 8px;text-align:right}
.kc-sched{grid-column:1/-1;background:var(--panel);border:1px solid var(--line);border-radius:18px;padding:14px 18px}
.kc-sched summary{cursor:pointer;font-weight:700}
.kc-table{overflow-x:auto}.kc-table table{width:100%;border-collapse:collapse;margin-top:12px;font-size:14px}
.kc-table th,.kc-table td{text-align:right;padding:7px 8px;border-bottom:1px solid var(--line);white-space:nowrap}
.kc-table th:first-child,.kc-table td:first-child{text-align:left}.kc-table th{color:var(--muted);font-weight:600}
.kc-text{max-width:760px;margin:28px auto 0;font-size:17px;line-height:1.75}
.kc-text h2{margin-top:1.6em;font-size:24px}.kc-text a{color:var(--blue)}.kc-text li{margin:.35em 0}
.kc-faq details{border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:8px 0;background:var(--panel)}
.kc-faq summary{cursor:pointer;font-weight:700}.kc-faq p{margin:.6em 0 0;font-size:16px}
.kc-src{font-size:14px}
.kc-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px;margin:20px 0}
.kc-card{display:flex;gap:14px;align-items:flex-start;padding:18px;border-radius:18px;background:var(--panel);border:1px solid var(--line);color:var(--text);text-decoration:none;transition:transform .15s,border-color .15s}
.kc-card:hover{transform:translateY(-2px);border-color:var(--blue)}
.kc-card b{display:block;font-size:18px;margin-bottom:4px}.kc-card p{margin:0;color:var(--muted);font-size:14px;line-height:1.5}
.kc-emo{font-size:30px;line-height:1}
.kc-promo{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center;margin:4px 0 18px;padding:14px 16px;border-radius:14px;background:var(--blue-bg);border:1px solid var(--blue);color:var(--text);text-decoration:none}
.kc-promo span{color:var(--muted);font-size:14px}
@media(max-width:760px){.kc{grid-template-columns:1fr}.kc-res{position:static}.kc-text{font-size:16px}}
.foot-links{flex-wrap:wrap;row-gap:8px}
@media(max-width:760px){.foot-links{margin:0}}
/* v1.0: ładniejsza karta zaproszenia do trackera – gradient + Pieniążek w tle */
.cta-card{position:relative;overflow:hidden;isolation:isolate;padding:20px 20px 18px;border-radius:18px;color:#fff;background:radial-gradient(120% 90% at 0% 0%,rgba(255,255,255,.20),transparent 55%),linear-gradient(135deg,#2f7bf6 0%,#7c3aed 55%,#d9468f 100%);box-shadow:0 12px 30px rgba(76,29,149,.32);border:1px solid rgba(255,255,255,.14)}
.cta-card::after{content:"";position:absolute;right:-24px;bottom:-30px;width:118px;height:118px;z-index:-1;opacity:.62;transform:rotate(-14deg);background:no-repeat center/contain url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='29' fill='%23e9a915' stroke='%23b8800c' stroke-width='2'/%3E%3Ccircle cx='32' cy='32' r='24' fill='%23ffd24a' stroke='%23e9a915' stroke-width='2'/%3E%3Cpath d='M14 22 A21 21 0 0 1 30 10' fill='none' stroke='%23fff3c2' stroke-width='3' stroke-linecap='round' opacity='.8'/%3E%3Cg fill='%233a2a06'%3E%3Cellipse cx='25' cy='29' rx='3' ry='3.6'/%3E%3Cellipse cx='39' cy='29' rx='3' ry='3.6'/%3E%3C/g%3E%3Ccircle cx='19' cy='37' r='3' fill='%23ff8a8a' opacity='.45'/%3E%3Ccircle cx='45' cy='37' r='3' fill='%23ff8a8a' opacity='.45'/%3E%3Cpath d='M22 37 Q32 46 42 37' fill='none' stroke='%233a2a06' stroke-width='2.6' stroke-linecap='round'/%3E%3C/svg%3E");filter:drop-shadow(0 6px 14px rgba(0,0,0,.25))}
.cta-card b{font-size:17px;display:block;margin-bottom:6px;letter-spacing:-.01em}.cta-card p{font-size:13.5px;opacity:.95;margin-bottom:14px;line-height:1.55;max-width:88%}
.cta-card button{background:#fff;color:#4c1d95;border-radius:999px;padding:9px 18px;font-weight:800;font-size:13.5px;box-shadow:0 6px 16px rgba(0,0,0,.18);transition:transform .15s,box-shadow .15s}
.cta-card button:hover{transform:translateY(-1px);box-shadow:0 8px 20px rgba(0,0,0,.24)}
/* v1.1: kalkulator OKI/IKE/IKZE i płynne przejścia między stronami */
@view-transition{navigation:auto}
.kc-cmp{padding:10px 0;border-bottom:1px solid var(--line)}.kc-cmp>div:first-child{display:flex;justify-content:space-between;font-size:15px;margin-bottom:6px}
.kc-cmp span{font-weight:800;font-variant-numeric:tabular-nums}.kc-cmp .kc-prog{height:9px}.kc-cmp .kc-prog i{background:var(--muted);transition:width .5s cubic-bezier(.22,.8,.24,1)}
.kc-cmp.top .kc-prog i{background:var(--green)}.kc-cmp.top b,.kc-cmp.top span{color:var(--green)}
.kc-cmp small{color:var(--muted);font-size:12.5px}.kc-cmp.off{opacity:.5}
.kc-seg button,.kc-card,.cta-card button{transition:transform .16s cubic-bezier(.22,.8,.24,1),background-color .2s,border-color .2s}.kc-seg button:active{transform:scale(.97)}
@media(prefers-reduced-motion:reduce){@view-transition{navigation:none}}
/* podpis i ramka autora */
.rd-by{display:flex;gap:12px;align-items:center;margin:0 0 20px;color:var(--text)}
.rd-av{flex:none;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;font-weight:800;font-size:16px;letter-spacing:-.02em;color:#fff;background:linear-gradient(135deg,#2f7bff,#7a3ce0 60%,#c9457f)}
.rd-by a{color:inherit;text-decoration:none;font-weight:750;font-size:15px}.rd-by a:hover{color:var(--blue);text-decoration:underline}
.rd-by div>span{font-weight:500;color:var(--muted);font-size:13.5px}.rd-by small{display:block;color:var(--muted);font-size:13px;margin-top:2px}
.rd-au{display:flex;gap:16px;margin:28px 0 18px;padding:20px;border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.rd-au .rd-av{width:62px;height:62px;font-size:21px}
.rd-au b{font-size:16.5px;display:block}.rd-au em{font-style:normal;color:var(--muted);font-size:13.5px}.rd-au p{font-size:14.5px;line-height:1.6;margin:8px 0 10px}
.rd-au nav{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13.5px;font-weight:650}.rd-au nav a{color:var(--blue);text-decoration:none}.rd-au nav a:hover{text-decoration:underline}
/* v1.3.3: kropki list nie uciekają poza ekran */
.about ul,.about ol{padding-left:22px;margin:.4em 0 1em}.about li{margin:.35em 0}.about h1{line-height:1.2}
"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1366,'height':900})
    pg.goto('file://'+os.path.join(ROOT,'site','index.html'));pg.wait_for_timeout(1000)
    pg.evaluate("document.querySelectorAll('.modal-overlay.open').forEach(m=>m.classList.remove('open'));S.theme='halloween';applyTheme();go('news');document.querySelector('.feat').click()")
    pg.wait_for_timeout(700)
    css=pg.evaluate(JS)
    b.close()
os.makedirs(os.path.dirname(OUT),exist_ok=True)
import re
css=re.sub(r'\.(brand|hero) h1',r'.\1 .bh',css) # v1.3.3: logo na stałych stronach to div.bh, żeby H1 był jeden
open(OUT,'w',encoding='utf-8').write('/* wygenerowane z aplikacji przez docs/artykuly/extract_css.py – nie edytuj ręcznie */\n'+css+EXTRA)
print('reader.css',len(css)//1024,'KB')
