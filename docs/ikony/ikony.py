"""Ikony Pieniążka na każdy miesiąc: python3 docs/ikony/ikony.py  → site/icons/p/MM-{192,512,mask,180}.png
Wersja „poważna”: złota moneta z dyskretną miną, ciemne tło, mały znak miesiąca.
Który miesiąc widać, decyduje worker.js (adresy manifestu i ikon się nie zmieniają)."""
import asyncio,os,math
from playwright.async_api import async_playwright
from PIL import Image
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../site/icons/p');K='#5a3503'
S=f'stroke="{K}" stroke-linecap="round" stroke-linejoin="round" fill="none"'
def eye(x,t):
    h={'calm':f'<ellipse rx="13.5" ry="18" fill="{K}"/><circle cx="4.5" cy="-7" r="4.6" fill="#fff" opacity=".92"/>',
       'soft':f'<path d="M-17 5Q0 -15 17 5" {S} stroke-width="10"/>',
       'half':f'<path d="M-13.5 -3A13.5 18 0 0 0 13.5 -3Z" fill="{K}"/><path d="M-19 -5H19" {S} stroke-width="9"/>',
       'left':f'<ellipse rx="13.5" ry="18" fill="{K}"/><circle cx="-4.5" cy="-7" r="4.6" fill="#fff" opacity=".92"/>'}[t]
    return f'<g transform="translate({x} -22)">{h}</g>'
MO={'smile':f'<path d="M-36 40Q0 72 36 40" {S} stroke-width="10"/>','small':f'<path d="M-24 46Q0 62 24 46" {S} stroke-width="10"/>','smirk':f'<path d="M-26 50Q12 60 34 36" {S} stroke-width="10"/>','firm':f'<path d="M-27 50Q0 56 27 48" {S} stroke-width="10"/>'}
def br(l,r):return f'<path d="M-74 {-66+l[0]}Q-52 {-78+sum(l)/2} -32 {-66+l[1]}M74 {-66+r[0]}Q52 {-78+sum(r)/2} 32 {-66+r[1]}" {S} stroke-width="9"/>'
GL=f'<g {S} stroke-width="9"><circle cx="-52" cy="-20" r="39"/><circle cx="52" cy="-20" r="39"/><path d="M-13 -24Q0 -32 13 -24M-91 -26L-122 -36M91 -26L122 -36"/></g>'
W='stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none"'
# znak miesiąca (biały, w kółku 104 px)
B={'cel':f'<g {W}><circle r="29"/><circle r="13"/></g><circle r="4.5" fill="#fff"/>',
 'serce':'<path d="M0 29C-43 -2 -33 -32 -14 -32C-5 -32 0 -25 0 -20C0 -25 5 -32 14 -32C33 -32 43 -2 0 29Z" fill="#fff"/>',
 'lisc':f'<path d="M-25 25C-32 -13 -4 -32 30 -30C32 6 12 31 -25 25Z" fill="#fff"/><path d="M-32 33L8 -8" stroke="var(--b)" stroke-width="6" stroke-linecap="round"/>',
 'pit':f'<path d="M-22 -32H9L24 -17V32H-22Z" {W}/><path d="M-9 -4H11M-9 13H11" {W}/>',
 'wzrost':f'<path d="M-31 22L-9 -1L6 12L31 -19M12 -21H32V-1" {W}/>',
 'slonce':f'<circle r="14" fill="#fff"/>'+''.join(f'<path d="M0 -25V-34" transform="rotate({a})" {W}/>' for a in range(0,360,45)),
 'walizka':f'<rect x="-31" y="-15" width="62" height="42" rx="8" {W}/><path d="M-12 -15V-25Q-12 -30 -7 -30H7Q12 -30 12 -25V-15M-31 4H31" {W}/>',
 'parasol':f'<path d="M-34 0A34 32 0 0 1 34 0Z" fill="#fff"/><path d="M0 0V23Q0 33 10 33Q18 33 18 25" {W}/>',
 'ksiazka':f'<path d="M0 -17Q-14 -28 -33 -24V21Q-14 17 0 28Q14 17 33 21V-24Q14 -28 0 -17ZM0 -17V28" {W}/>',
 'tarcza':f'<path d="M0 -34L28 -23V-1Q28 23 0 35Q-28 23 -28 -1V-23Z" {W}/><path d="M-12 0L-3 10L13 -9" {W}/>',
 'procent':f'<path d="M20 -26L-20 26" {W}/><circle cx="-17" cy="-17" r="9" {W}/><circle cx="17" cy="17" r="9" {W}/>',
 'snieg':''.join(f'<path d="M0 0V-33M-9 -29L0 -20L9 -29" transform="rotate({a})" stroke="#fff" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>' for a in range(0,360,60))}
# miesiąc: tło jasne, tło ciemne, kolor znaku, oczy, usta, brwi, znak
F=(0,0)
MS={1:('#24509c','#0c1c40','#2f7bff','calm','smirk',br((-2,3),(-2,3)),'cel'),2:('#7a2a4c','#2a0d1c','#e0487c','soft','smile','','serce'),
 3:('#1f6b4c','#08261b','#2fae74','calm','smile',br(F,F),'lisc'),4:('#38507a','#111a2e','#5f86c9','calm','small',br((2,0),(-8,-8)),'pit'),
 5:('#1d6a72','#082529','#22a5a0','calm','smirk',br((4,2),(-10,-10)),'wzrost'),6:('#8a5a1c','#2e1c06','#e39a1c','soft','smile','','slonce'),
 7:('#1b6391','#082234','#2a9bdc','calm','smile',br(F,F),'walizka'),8:('#8a3f2a','#2f130b','#e0674a','soft','small','','parasol'),
 9:('#3c3f8f','#131433','#6468e0','calm','small',GL,'ksiazka'),10:('#5a3488','#1c0f30','#8f5bd0','left','smirk',br((-8,-8),(4,2)),'tarcza'),
 11:('#3d4c5e','#121821','#6f8aa6','calm','firm',br((2,0),(2,0)),'procent'),12:('#8c1f30','#2f080f','#d63a4e','soft','smile','','snieg')}
def coin():
    t=''.join(f'<path d="M0 -196V-183" transform="rotate({a})" stroke="#8a5606" stroke-width="5"/>' for a in range(0,360,5))
    return ('<ellipse cx="0" cy="14" rx="196" ry="196" fill="#000" opacity=".28"/><circle r="198" fill="url(#rim)"/>'+t+'<circle r="180" fill="url(#rim2)"/><circle r="160" fill="url(#f)"/>'
      '<circle r="160" stroke="#a86d0c" stroke-width="4" fill="none"/><circle r="153" stroke="#fff3c4" stroke-opacity=".55" stroke-width="3" fill="none"/>'
      '<path d="M-128 -54A139 139 0 0 1 -38 -134" stroke="#fff" stroke-width="11" stroke-linecap="round" fill="none" opacity=".6"/>')
def svg(m,mask=False):
    a,b,c,ey,mo,ex,zn=MS[m];s=.80 if mask else 1
    e2={'left':'left'}.get(ey,ey)
    face=eye(-52,ey)+eye(52,e2)+MO[mo]+ex
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" fill="none" style="--b:{c}"><defs>
<radialGradient id="b" cx=".5" cy=".32" r=".85"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#ffe9a6"/><stop offset=".45" stop-color="#d9971f"/><stop offset="1" stop-color="#8f5a07"/></linearGradient>
<linearGradient id="rim2" x1="1" y1="1" x2="0" y2="0"><stop stop-color="#ffe29a"/><stop offset=".5" stop-color="#e0a029"/><stop offset="1" stop-color="#b87911"/></linearGradient>
<radialGradient id="f" cx=".38" cy=".28" r=".95"><stop stop-color="#ffe695"/><stop offset=".55" stop-color="#f6bd3a"/><stop offset="1" stop-color="#dc9420"/></radialGradient></defs>
<rect width="512" height="512" fill="url(#b)"/><g transform="translate({256*(1-s)} {256*(1-s)}) scale({s})"><g transform="translate(250 250) scale(1.02)">{coin()}<g transform="scale(1.14)">{face}</g></g>
<g transform="translate(404 404)"><circle r="74" fill="{b}"/><circle r="63" fill="{c}"/><g transform="scale(1.06)">{B[zn]}</g></g></g></svg>'''
async def main():
    os.makedirs(OUT,exist_ok=True)
    async with async_playwright() as pw:
        b=await pw.chromium.launch();p=await b.new_page()
        for m in MS:
            for n,sz,mk in(('192',192,0),('512',512,0),('mask',512,1),('180',180,0)):
                f=f'{OUT}/{m:02d}-{n}.png';await p.set_viewport_size({'width':sz,'height':sz});await p.set_content('<style>*{margin:0}svg{display:block;width:100vw;height:100vh}</style>'+svg(m,mk));await p.screenshot(path=f)
                Image.open(f).convert('RGB').quantize(230,dither=Image.Dither.FLOYDSTEINBERG).save(f,optimize=True)
        await b.close()
if __name__=='__main__':asyncio.run(main())
