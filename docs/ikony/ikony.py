"""Ikony Pieniążka na każdy miesiąc: python3 docs/ikony/ikony.py  → site/icons/m/MM-{192,512,mask,180}.png
Który miesiąc widać, decyduje worker.js (adresy manifestu i ikon się nie zmieniają)."""
import asyncio,os,math
from playwright.async_api import async_playwright
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site/icons/m');K='#4a2800';ST=f'stroke="{K}" stroke-linejoin="round" stroke-linecap="round"'
def g(x,y,s=1,r=0,c='',f=1):return f'<g transform="translate({x} {y}) rotate({r}) scale({s*f} {s})">{c}</g>'
def cap(x1,y1,x2,y2,w):  # palec: obrys + wypełnienie
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{K}" stroke-width="{w+16}" stroke-linecap="round"/>',f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#fff" stroke-width="{w}" stroke-linecap="round"/>'
def hand(kind):
    F={'open':[(-20,-8,-34,-50),(-3,-12,-6,-62),(14,-10,20,-56),(26,2,46,-34),(-26,12,-54,-2)],'point':[(-12,-8,-16,-74)],'up':[(-8,-12,-16,-66)],'peace':[(-12,-10,-30,-68),(8,-10,22,-70)],'fist':[]}[kind]
    a=[cap(*f,24) for f in F];o=''.join(x[0] for x in a);i=''.join(x[1] for x in a)
    palm=f'<rect x="-36" y="-26" width="72" height="66" rx="28" fill="#fff" {ST} stroke-width="8"/>'
    lines='' if kind=='open' else f'<path d="M-4 -4h26M-2 12h26M0 27h18" {ST} stroke-width="5" fill="none"/>'
    if kind=='fist':lines+=f'<path d="M-30 14q14 -14 26 0" {ST} stroke-width="6" fill="none"/>'
    return o+palm+i+lines
def star(n,r1,r2):return ' '.join(f'{(r1 if k%2==0 else r2)*math.sin(math.pi*k/n):.1f},{-(r1 if k%2==0 else r2)*math.cos(math.pi*k/n):.1f}' for k in range(2*n))
HEART='M0 30C-46 -4 -40 -44 -16 -44C-6 -44 0 -36 0 -28C0 -36 6 -44 16 -44C40 -44 46 -4 0 30Z'
def eyes(t):
    e=lambda x,h='':f'<g transform="translate({x} -26)">{h}</g>'
    dot='<ellipse rx="23" ry="30" fill="#3a1f00"/><circle cx="8" cy="-11" r="9" fill="#fff"/><circle cx="-7" cy="11" r="4.5" fill="#fff"/>'
    big='<ellipse rx="34" ry="38" fill="#fff" stroke="#3a1f00" stroke-width="7"/><circle cy="3" r="15" fill="#3a1f00"/><circle cx="6" cy="-4" r="5.5" fill="#fff"/>'
    arc=f'<path d="M-26 9Q0 -30 26 9" {ST} stroke-width="13" fill="none"/>'
    hrt=f'<path d="{HEART}" transform="translate(0 6) scale(.92)" fill="#ff3b5f" {ST} stroke-width="7"/>'
    lid=f'<path d="M-26 -4Q0 20 26 -4" {ST} stroke-width="13" fill="none"/>'
    D={'dot':(dot,dot),'big':(big,big),'joy':(arc,arc),'heart':(hrt,hrt),'wink':(dot,f'<path d="M-24 -10L16 2L-24 14" {ST} stroke-width="12" fill="none"/>'),'sleep':(lid,lid)}[t]
    return e(-58,D[0])+e(58,D[1])
M={'smile':f'<path d="M-44 34Q0 84 44 34" {ST} stroke-width="12" fill="none"/>',
 'open':f'<path d="M-52 30H52Q48 98 0 98T-52 30Z" fill="#7a1f1f" {ST} stroke-width="9"/><path d="M-30 78Q0 54 30 78Q18 94 0 94T-30 78Z" fill="#ff7f8a"/><path d="M-40 34H40V46H-40Z" fill="#fff"/>',
 'tongue':f'<path d="M-46 32Q0 62 46 32" {ST} stroke-width="12" fill="none"/><path d="M4 50Q6 98 28 94T40 42Z" fill="#ff7f8a" {ST} stroke-width="8"/>',
 'grit':f'<rect x="-48" y="34" width="96" height="42" rx="18" fill="#fff" {ST} stroke-width="9"/><path d="M-24 36V74M0 36V74M24 36V74M-46 55H46" stroke="{K}" stroke-width="5"/>',
 'smirk':f'<path d="M-34 52Q14 66 44 34" {ST} stroke-width="12" fill="none"/>','o':f'<ellipse cy="60" rx="21" ry="25" fill="#7a1f1f" {ST} stroke-width="9"/>',
 'fang':f'<path d="M-52 34Q0 60 52 34Q40 90 0 90T-52 34Z" fill="#7a1f1f" {ST} stroke-width="9"/><path d="M-34 42L-24 66L-13 48Z M34 42L24 66L13 48Z" fill="#fff"/>',
 'wave':f'<path d="M-44 58q11 -18 22 0t22 0t22 0t22 0" {ST} stroke-width="11" fill="none"/>'}
def brow(a,y=-84):return f'<path d="M-88 {y+a}L-36 {y-a}M88 {y+a}L36 {y-a}" {ST} stroke-width="13" fill="none"/>'
SUN=f'<path d="M-112 -62H112L104 -18Q96 16 58 16Q24 16 12 -22H-12Q-24 16 -58 16Q-96 16 -104 -18Z" fill="#161a26" {ST} stroke-width="8"/><path d="M-92 -46L-66 -46L-88 -6Z M26 -46L52 -46L32 -8Z" fill="#fff" opacity=".35"/>'
GLASS=f'<g fill="#fff" fill-opacity=".35" {ST} stroke-width="11"><circle cx="-58" cy="-26" r="48"/><circle cx="58" cy="-26" r="48"/><path d="M-10 -30Q0 -40 10 -30" fill="none"/></g>'
HEAD={'santa':f'<g transform="translate(0 -142) rotate(-8)"><path d="M-112 20Q-90 -120 40 -112Q120 -104 146 -20Q118 -44 92 -40Q104 -10 108 20Z" fill="#e8313c" {ST} stroke-width="9"/><rect x="-128" y="4" width="252" height="46" rx="23" fill="#fff" {ST} stroke-width="9"/><circle cx="146" cy="-6" r="27" fill="#fff" {ST} stroke-width="9"/></g>',
 'band':f'<path d="M-150 -92Q0 -142 150 -92L143 -54Q0 -102 -143 -54Z" fill="#ff4d5e" {ST} stroke-width="9"/><path d="M-146 -74Q0 -122 146 -74" stroke="#fff" stroke-width="9" fill="none"/>',
 'flower':''.join(g(x,y,s,r,''.join(f'<ellipse cy="-24" rx="15" ry="22" transform="rotate({k*72})" fill="{c}" {ST} stroke-width="6"/>' for k in range(5))+f'<circle r="13" fill="#ffd93b" {ST} stroke-width="6"/>') for x,y,s,r,c in((-84,-136,1,0,'#fff'),(-12,-160,1.25,20,'#ff8fc0'),(70,-142,1,40,'#fff'))),
 'straw':f'<ellipse cy="-112" rx="184" ry="42" fill="#f3d08a" {ST} stroke-width="9"/><path d="M-98 -118Q-92 -212 0 -212T98 -118Q0 -92 -98 -118Z" fill="#f8dfa6" {ST} stroke-width="9"/><path d="M-98 -140Q0 -112 98 -140L98 -118Q0 -92 -98 -118Z" fill="#ff5a5f"/>',
 'grad':f'<path d="M-86 -128V-92Q0 -58 86 -92V-128Z" fill="#26304d" {ST} stroke-width="9"/><path d="M0 -214L168 -150L0 -92L-168 -150Z" fill="#34416a" {ST} stroke-width="9"/><path d="M0 -152L132 -138V-78" stroke="#ffd34d" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="132" cy="-70" r="13" fill="#ffd34d" {ST} stroke-width="6"/>',
 'witch':f'<ellipse cy="-116" rx="176" ry="36" fill="#3a2566" {ST} stroke-width="9"/><path d="M-90 -122Q-40 -190 10 -250Q30 -262 62 -236Q40 -232 48 -200Q66 -160 90 -122Q0 -96 -90 -122Z" fill="#4b3183" {ST} stroke-width="9"/><path d="M-76 -140Q0 -116 78 -140L90 -122Q0 -96 -90 -122Z" fill="#ff8a1f"/>',
 'beanie':f'<path d="M-142 -84Q-130 -206 0 -206T142 -84Z" fill="#4d90fe" {ST} stroke-width="9"/><path d="M-60 -196Q-76 -140 -72 -96M0 -204V-96M60 -196Q76 -140 72 -96" stroke="#2f6fe0" stroke-width="10" fill="none"/><rect x="-156" y="-112" width="312" height="48" rx="24" fill="#fff" {ST} stroke-width="9"/><circle cy="-216" r="28" fill="#fff" {ST} stroke-width="9"/>',
 'party':f'<g transform="translate(14 -128) rotate(8)"><path d="M-62 12L0 -128L62 12Q0 34 -62 12Z" fill="#aa66ff" {ST} stroke-width="9"/><path d="M-46 -18L30 -54M-24 14L46 -20" stroke="#ffd34d" stroke-width="13"/><circle cy="-128" r="20" fill="#ff5fa2" {ST} stroke-width="8"/></g>'}
SW=''.join(f'<path d="M{x} {y}q-15 24 0 31q15 -7 0 -31Z" transform="translate({x} {y}) scale(1.35) translate({-x} {-y})" fill="#7fd4ff" {ST} stroke-width="5"/>' for x,y in((-126,-74),(118,-92)))
SCARF=f'<path d="M-140 96Q0 184 140 96L150 134Q0 226 -150 134Z" fill="#ff5a5f" {ST} stroke-width="9"/><path d="M58 146L104 132L122 224L70 232Z" fill="#ff5a5f" {ST} stroke-width="9"/><path d="M76 190L112 184" stroke="#fff" stroke-width="10"/>'
ICE=f'<path d="M-30 6L0 88L30 6Z" fill="#e2a35a" {ST} stroke-width="8"/><circle cy="-14" r="42" fill="#ff8fc0" {ST} stroke-width="8"/><circle cx="-3" cy="-56" r="32" fill="#fff3d6" {ST} stroke-width="8"/>'
BIGH=f'<path d="{HEART}" transform="scale(1.9)" fill="#ff3b5f" {ST} stroke-width="5"/><path d="M-44 -50Q-52 -30 -40 -12" stroke="#fff" stroke-width="11" fill="none" stroke-linecap="round" opacity=".8"/>'
L,R=(76,372),(436,372)
# miesiąc: tło (2 kolory), oczy, usta, brwi, nakrycie, dodatki na twarzy, za monetą, przed monetą
MS={1:('#8fd3ff','#2f7bff','dot','grit',12,'band','',g(74,310,1.25,-14,hand('fist'))+g(438,310,1.25,14,hand('fist'),-1)),
 2:('#ffb3cf','#ff4f86','heart','smile',None,None,'',g(256,418,.84,0,BIGH)+g(168,424,.95,60,hand('fist'))+g(344,424,.95,-60,hand('fist'),-1)),
 3:('#c9f29b','#3bb273','joy','open',None,'flower','',g(424,250,1.12,18,hand('open'),-1)+g(106,378,1,-30,hand('fist'))),
 4:('#ffe27a','#ff9d2e','wink','tongue',None,'party','',g(426,306,1.2,14,hand('peace'),-1)+g(104,382,1,-24,hand('fist'))),
 5:('#a5e8ff','#23a6d5','dot','smirk',None,None,SUN,g(424,350,1.35,8,hand('up'),-1)+g(104,378,1,-24,hand('fist'))),
 6:('#ffc9a3','#ff6f61','joy','open',None,None,'',g(428,300,1.15,12,ICE)+g(424,372,1.05,0,hand('fist'),-1)+g(94,256,1.08,-18,hand('open'))),
 7:('#8ff0e0','#12a5a0','dot','open',None,'straw',SUN,g(420,318,1.08,20,hand('open'),-1)+g(92,318,1.08,-20,hand('open'))),
 8:('#ffd26e','#ff5a36','big','wave',None,None,SW,g(104,378,1.02,-40,hand('open'))+g(408,378,1.02,40,hand('open'),-1)),
 9:('#b9c6ff','#4353c9','dot','smile',None,'grad',GLASS,g(424,306,1.28,10,hand('point'),-1)+g(106,384,1,-24,hand('fist'))),
 10:('#ff9d3c','#5b2a9d','dot','fang',12,'witch','',g(94,324,1.08,-24,hand('open'))+g(418,324,1.08,24,hand('open'),-1)),
 11:('#c7d6e6','#5c7fa8','big','grit',None,'beanie',SCARF,g(120,418,1,40,hand('fist'))+g(392,418,1,-40,hand('fist'),-1)),
 12:('#ff8d8d','#c4152f','joy','open',None,'santa','',g(92,312,1.08,-20,hand('open'))+g(420,312,1.08,20,hand('open'),-1))}
def coin():
    return (f'<circle r="172" fill="#e39a0c" {ST} stroke-width="10"/><circle r="148" fill="url(#f)" stroke="#c97f00" stroke-width="7"/>'
            '<path d="M-126 -46A134 134 0 0 1 -40 -128" stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none" opacity=".7"/>'
            '<circle cx="-100" cy="26" r="21" fill="#ff8a5c" opacity=".65"/><circle cx="100" cy="26" r="21" fill="#ff8a5c" opacity=".65"/>')
def svg(m,mask=False):
    a,b,ey,mo,br,hd,ex,hands=MS[m];s=.80 if mask else 1;up=14 if hd in('straw','grad','witch','beanie','santa','party') else 0
    sc=.88 if up else 1
    body=f'<g transform="translate(256 {262+up*2}) scale({sc})">{coin()}{eyes(ey)}{M[mo]}{brow(br) if br else ""}{ex}{HEAD.get(hd,"")}</g>{hands}'
    rays=''.join(f'<path d="M256 256L{256+520*math.cos(t):.0f} {256+520*math.sin(t):.0f}L{256+520*math.cos(t+.2):.0f} {256+520*math.sin(t+.2):.0f}Z" fill="#fff" opacity=".13"/>' for t in [k*math.pi/8 for k in range(16)])
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" fill="none"><defs><radialGradient id="b" cx=".5" cy=".4" r=".8"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient><radialGradient id="f" cx=".4" cy=".3" r=".9"><stop stop-color="#ffe889"/><stop offset=".6" stop-color="#ffc93c"/><stop offset="1" stop-color="#f5a81a"/></radialGradient></defs><rect width="512" height="512" fill="url(#b)"/>{rays}<g transform="translate({256*(1-s)} {256*(1-s)}) scale({s})">{body}</g></svg>'
def pack(f):
    from PIL import Image
    Image.open(f).convert('RGB').quantize(200,dither=Image.Dither.FLOYDSTEINBERG).save(f,optimize=True)
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for m in MS:
            for n,sz,mk in(('192',192,0),('512',512,0),('mask',512,1),('180',180,0)):
                await p.set_viewport_size({'width':sz,'height':sz});await p.set_content('<style>*{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+svg(m,mk));await p.screenshot(path=f'{OUT}/{m:02d}-{n}.png');pack(f'{OUT}/{m:02d}-{n}.png')
        await b.close()
if __name__=='__main__':asyncio.run(main())
