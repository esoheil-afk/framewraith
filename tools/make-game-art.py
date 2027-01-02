"""Draws the neon pictures for the games list on the website: python3 tools/make-game-art.py site/img

Our own drawings. No logos, covers or characters from real games."""
import random,math,sys
out=sys.argv[1]
W,H=800,240
def doc(body,a,b,glow):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><radialGradient id="g"><stop offset="0" stop-color="{glow}" stop-opacity=".55"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></radialGradient><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#141822" stop-opacity="0"/><stop offset="1" stop-color="#141822"/></linearGradient><filter id="b" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="7"/></filter></defs><rect width="{W}" height="{H}" fill="url(#s)"/>{body}<rect y="{H-46}" width="{W}" height="46" fill="url(#f)"/></svg>'''
def neon(shape,c,w=3.2,core="#fff",tr=""):
    t=f' transform="{tr}"' if tr else ""
    return (f'<g{t} fill="none" stroke-linecap="round" stroke-linejoin="round"><g stroke="{c}" stroke-width="{w*2.6}" opacity=".75" filter="url(#b)">{shape}</g><g stroke="{c}" stroke-width="{w}">{shape}</g><g stroke="{core}" stroke-width="{w*.34:.2f}" opacity=".75">{shape}</g></g>')
def stars(n,seed,ymax,c="#fff"):
    r=random.Random(seed); return "".join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(4,ymax)}" r="{r.choice((.8,1,1.3,1.8))}" fill="{c}" opacity="{r.uniform(.25,.9):.2f}"/>' for _ in range(n))
def glow(x,y,r,o=1): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#g)" opacity="{o}"/>'
def save(n,s): open(f"{out}/games-{n}.svg","w").write(s)

# Online: a city, a headset, a controller and two chat bubbles, joined by light
r=random.Random(5); city=""
for lay,(c,lo,hi) in enumerate((("#2a1246",70,150),("#1a0b2e",40,105))):
    x=0
    while x<W:
        w=r.randint(28,62); h=r.randint(lo,hi); city+=f'<rect x="{x}" y="{H-h}" width="{w}" height="{h}" fill="{c}"/>'
        for wy in range(H-h+9,H-12,13):
            for wx in range(x+7,x+w-7,11):
                if r.random()<.3: city+=f'<rect x="{wx}" y="{wy}" width="4" height="6" fill="{r.choice(("#ff6cf2","#62d8ff","#ffc46b"))}" opacity="{.55 if lay else .28}"/>'
        x+=w+r.randint(0,6)
pad='<path d="M-62-34H62C86-34 96 2 99 30 101 52 76 58 62 40L48 22H-48L-62 40C-76 58-101 52-99 30-96 2-86-34-62-34Z"/><path d="M-56-16V8M-68-4H-44"/><circle cx="46" cy="-15" r="4.5"/><circle cx="60" cy="-3" r="4.5"/><circle cx="46" cy="9" r="4.5"/><circle cx="32" cy="-3" r="4.5"/><path d="M-12-14H-4M6-14H14"/>'
head='<path d="M-44 14V0A44 44 0 0 1 44 0V14"/><rect x="-54" y="8" width="20" height="36" rx="8"/><rect x="34" y="8" width="20" height="36" rx="8"/><path d="M44 44C44 60 28 64 12 64"/><circle cx="6" cy="64" r="5"/>'
bub='<path d="M-44-28H44A10 10 0 0 1 54-18V12A10 10 0 0 1 44 22H-14L-32 38V22H-44A10 10 0 0 1-54 12V-18A10 10 0 0 1-44-28Z"/><path d="M-24-3H-23M0-3H1M24-3H25"/>'
link='<path d="M196 104C240 60 270 66 306 92" stroke-dasharray="2 12"/><path d="M494 92C534 62 560 62 594 92" stroke-dasharray="2 12"/>'
save("online",doc(stars(40,1,110)+city+glow(400,110,230)+neon(link,"#62d8ff",3)+neon(head,"#62d8ff",tr="translate(146 88)")+neon(pad,"#ff4fe6",3.6,tr="translate(400 108)")+neon(bub,"#39e6a0",tr="translate(654 100)"),"#170a2c","#3a1050","#ff4fe6"))

# Stories: moon, mountains, a castle with lit windows, a sword in a stone
def ridge(seed,base,amp,c):
    r=random.Random(seed); p=[(0,H)]; x=-20
    up=True
    while x<W+60: p.append((x,base-(amp*r.uniform(.6,1) if up else amp*r.uniform(0,.25)))); up=not up; x+=r.randint(46,86)
    p.append((W,H)); return '<path d="M'+"L".join(f"{a} {b:.0f}" for a,b in p)+f'Z" fill="{c}"/>'
moon='<circle cx="560" cy="82" r="50" fill="#e7ecff"/><circle cx="542" cy="68" r="9" fill="#c5cff2"/><circle cx="578" cy="96" r="13" fill="#c9d2f4"/><circle cx="570" cy="58" r="5" fill="#c9d2f4"/>'
cas='M0 0V-46H-5V-58H3V-52H9V-58H17V-52H23V-58H31V-46H26V-30H44V-78L57-104 70-78V-30H88V-40H83V-52H91V-46H97V-52H105V-46H111V-52H119V-40H114V0Z'
castle=f'<g transform="translate(300 176)"><path d="{cas}" fill="#0b1130"/>'+"".join(f'<rect x="{x}" y="{y}" width="6" height="10" rx="3" fill="#ffc46b"/>' for x,y in((10,-36),(54,-72),(54,-52),(98,-30),(36,-18),(72,-18)))+'<path d="M49 0V-10A8 8 0 0 1 65-10V0Z" fill="#ffc46b"/></g>'
castle+=neon(f'<path d="{cas}"/>',"#7f9cff",1.8,tr="translate(300 176)")
sword='<path d="M-7-58V40L0 52 7 40V-58"/><path d="M-26-58H26"/><path d="M0-58V-84"/><circle cx="0" cy="-90" r="6"/><path d="M0-48V34"/>'
save("stories",doc(stars(90,2,150)+glow(560,82,190)+moon+ridge(3,150,84,"#1c2a66")+ridge(8,182,66,"#131d4c")+castle+ridge(11,214,40,"#0a1030")+neon(sword,"#62d8ff",3,tr="translate(146 126)")+'<path d="M96 196Q104 166 130 164 150 156 168 166 192 172 198 198Z" fill="#060a20"/>'+neon('<path d="M96 196Q104 166 130 164 150 156 168 166 192 172 198 198"/>',"#3d55c8",1.6),"#070b24","#2b3a8c","#8fa6ff"))

# Racing: a striped sun, hills, a road to the horizon and a car from behind
hy=138; sun='<defs><linearGradient id="u" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd86b"/><stop offset="1" stop-color="#ff3f8e"/></linearGradient><clipPath id="k"><path d="'+"".join(f"M280 {y}H520V{y+h}H280Z" for y,h in((20,56),(80,12),(96,10),(110,8),(122,6),(132,4)))+f'"/></clipPath></defs><circle cx="400" cy="{hy-16}" r="86" fill="url(#u)" clip-path="url(#k)"/>'
hills='<path d="M0 138V112L60 88 120 116 180 82 250 124 290 138ZM800 138V108L742 84 690 112 620 80 548 124 510 138Z" fill="#2a0b3d"/>'
ground=f'<rect y="{hy}" width="{W}" height="{H-hy}" fill="#12061f"/>'
grid="".join(f'<path d="M{400+(i*34)} {hy}L{400+i*190} {H}"/>' for i in range(-12,13) if abs(i)>1)+"".join(f'<path d="M0 {y}H800"/>' for y in(141,147,156,169,187,211))
road=f'<path d="M380 {hy}H420L600 {H}H200Z" fill="#0b0813"/>'
edge=f'<path d="M380 {hy}L200 {H}"/><path d="M420 {hy}L600 {H}"/>'
mid='<path d="M400 142V146M400 151V157M400 164V172" stroke-width="2"/>'
car='<path d="M-74 26C-80 4-72-8-56-12L-36-36H36L56-12C72-8 80 4 74 26Z" fill="#0d0a18"/><path d="M-70 24V40H-46V28M70 24V40H46V28" fill="#05040a"/>'
carl='<path d="M-74 26C-80 4-72-8-56-12L-36-36H36L56-12C72-8 80 4 74 26Z"/><path d="M-49-12H49"/>'
save("racing",doc(stars(50,4,90)+glow(400,120,220)+sun+hills+neon('<path d="M0 112L60 88 120 116 180 82 250 124 290 138M800 108L742 84 690 112 620 80 548 124 510 138"/>',"#b04bff",1.8)+ground+f'<g stroke="#b04bff" stroke-width="1.2" opacity=".55" fill="none">{grid}</g>'+road+f'<g stroke="#ffd86b">{mid}</g>'+neon(edge,"#ff4fa8",3)+f'<g transform="translate(400 186)">{car}</g>'+neon(carl,"#62d8ff",2.2,tr="translate(400 186)")+neon('<path d="M-64 6H-30M30 6H64"/>',"#ff3b4e",5,"#ffd0d0","translate(400 186)"),"#12072e","#7a1e63","#ff7a5c"))

# Build: a night meadow, a cottage with warm light, trees, a fire, a garden
def tree(x,y,s): 
    t="M0 0V-16M-26-14L0-50 26-14ZM-21-34L0-66 21-34ZM-15-52L0-82 15-52Z"
    return f'<path transform="translate({x} {y}) scale({s})" d="{t}" fill="#08251f"/>'+neon(f'<path d="{t}"/>',"#2fd992",1.9/s if s else 2,tr=f"translate({x} {y}) scale({s})")
house='<path d="M-56 0V-42H56V0Z" fill="#14202a"/><path d="M-70-40L0-88 70-40Z" fill="#0b151d"/><path d="M28-70V-96H42V-60" fill="#0b151d"/>'
hl='<path d="M-56 0V-42M56-42V0M-70-40L0-88 70-40ZM28-70V-96H42V-60"/>'
win='<rect x="-42" y="-32" width="24" height="18" rx="2" fill="#ffc46b"/><rect x="20" y="-32" width="24" height="18" rx="2" fill="#ffc46b"/><path d="M-11 0V-28H11V0Z" fill="#ffb04a"/>'
smoke='<path d="M35-104C28-114 42-120 35-132 30-142 42-146 38-156"/>'
fire='<path d="M0 0C-16-4-16-20-4-34-3-24 4-26 2-40 16-28 18-6 0 0Z"/>'
logs='<path d="M-20 6L20-2M-20-2L20 6"/>'
crops="".join(f'<path d="M{x} {y}V{y-13}M{x} {y-5}C{x-7} {y-7} {x-8} {y-12} {x-8} {y-14}M{x} {y-5}C{x+7} {y-7} {x+8} {y-12} {x+8} {y-14}"/>' for y in(190,212) for x in range(560 if y==190 else 548,730,27))
save("build",doc(stars(80,7,130)+glow(330,140,210,.8)+'<circle cx="690" cy="52" r="22" fill="#eafff4"/><circle cx="700" cy="46" r="20" fill="#0c3a40"/>'+'<path d="M0 150Q140 104 300 140T620 132 800 146V240H0Z" fill="#0b2b2a"/><path d="M0 180Q200 150 420 176T800 166V240H0Z" fill="#071c1b"/>'+tree(70,190,1.15)+tree(136,182,.85)+tree(196,192,1)+tree(770,172,.8)+f'<g transform="translate(330 186)">{house}{win}</g>'+neon(hl,"#62d8ff",2.2,tr="translate(330 186)")+neon(smoke,"#9fb6c9",1.6,tr="translate(330 186)")+neon(fire,"#ff8a3c",3,"#ffe6a8","translate(470 204)")+neon(logs,"#b8713a",2.4,"#ffd0a0","translate(470 208)")+neon(crops,"#39e6a0",1.9),"#06141f","#0f4a4c","#ffb35a"))

# The stars that twinkle: three layers for each picture, which the website fades in and out one after another.
# Each scene says where its open sky is, so that no star lands on a moon, a roof or a mountain
def sky(name,x,y):
    far=lambda a,b,r:(x-a)**2+(y-b)**2>r*r
    return {"online":y<84 and not(80<x<212 and y>34) and not(290<x<510 and y>62) and not(590<x<718 and y>62),
            "stories":y<60 and far(560,82,62) and not(112<x<180),
            "racing":y<76 and far(400,122,96),
            "build":y<92 and not(250<x<400 and y>22) and far(690,52,36)}[name]
for k,name in enumerate(("online","stories","racing","build")):
    r=random.Random(40+k); spots=[]
    while len(spots)<42:
        x,y=r.randint(8,W-8),r.randint(7,92)
        if sky(name,x,y) and all((x-a)**2+(y-b)**2>26**2 for a,b in spots): spots.append((x,y))
    for layer in range(3):
        o=""
        for i,(x,y) in enumerate(spots[layer::3]):
            big=i<4; a=(7.5 if big else 0); R=r.uniform(1.5,2.1) if big else r.uniform(1.1,1.7)
            o+=f'<circle cx="{x}" cy="{y}" r="{13 if big else 6}" fill="url(#h)"/><circle cx="{x}" cy="{y}" r="{R:.1f}" fill="#fff"/>'
            if big: o+=f'<path d="M{x} {y-a}L{x+.9} {y-.9} {x+a} {y} {x+.9} {y+.9} {x} {y+a} {x-.9} {y+.9} {x-a} {y} {x-.9} {y-.9}Z" fill="#fff"/>'
        open(f"{out}/games-{name}-stars{layer+1}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs><radialGradient id="h"><stop offset="0" stop-color="#dfe9ff" stop-opacity=".65"/><stop offset=".4" stop-color="#b9ccff" stop-opacity=".2"/><stop offset="1" stop-color="#b9ccff" stop-opacity="0"/></radialGradient></defs>{o}</svg>')
