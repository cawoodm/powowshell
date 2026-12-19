import math, random
from PIL import Image
random.seed(7)
# DawnBringer 32 (DB32) palette
P = ["000000","222034","45283c","663931","8f563b","df7126","d9a066","eec39a",
     "fbf236","99e550","6abe30","37946e","4b692f","524b24","323c39","3f3f74",
     "306082","5b6ee1","639bff","5fcde4","cbdbfc","ffffff","9badb7","847e87",
     "696a6a","595652","76428a","ac3232","d95763","d77bba","8f974a","8a6f30"]
C = [tuple(int(h[i:i+2],16) for i in (0,2,4)) for h in P]
BLACK,NAVY,PLUM,BROWN,WOOD,ORANGE,TAN,SKIN,YEL,LIME,GRASS,TEAL,DGREEN,OLIVE,SLATE,INDIGO,\
BLUE,ROYAL,SKY,CYAN,PALE,WHITE,LSTONE,STONE,DSTONE,SHADOW,PURPLE,RED,PINK,ROSE,MOSS,OCHRE = range(32)
W,H = 160,112
px = [[0]*W for _ in range(H)]
castle = [[False]*W for _ in range(H)]
def put(x,y,c,cm=False):
    if 0<=x<W and 0<=y<H:
        px[y][x]=c
        if cm: castle[y][x]=True
def rect(x0,y0,x1,y1,c,cm=False):
    for y in range(y0,y1):
        for x in range(x0,x1): put(x,y,c,cm)

# --- sunset sky with dithered bands
bands=[(0,NAVY),(14,INDIGO),(26,PURPLE),(38,PINK),(50,ORANGE),(60,TAN)]
for y in range(72):
    for x in range(W):
        c=bands[0][1]
        for i,(by,bc) in enumerate(bands):
            if y>=by: c=bc
            if y==by-1 or (y==by-2 and x%2==0):
                if (x+y)%2==0: c=bc
        px[y][x]=c
for _ in range(40):
    x,y=random.randrange(W),random.randrange(22)
    px[y][x]=PALE if random.random()<.7 else WHITE
# sun
sx,sy=11,62
for y in range(sy-12,sy+12):
    for x in range(sx-12,sx+12):
        d=math.hypot(x-sx,y-sy)
        if d<9: put(x,y,YEL)
        elif d<11 and (x+y)%2==0: put(x,y,YEL)
# clouds
def cloud(cx,cy,w):
    for i in range(w):
        h=int(3*math.sin(math.pi*i/w))+1
        for j in range(h): put(cx+i,cy-j,ROSE if j==h-1 else PINK)
        put(cx+i,cy+1,PURPLE)
cloud(10,30,22); cloud(26,34,14); cloud(100,22,26); cloud(138,40,18)
# hills
for x in range(W):
    h1=int(66+4*math.sin(x/9)+3*math.sin(x/4+1))
    for y in range(h1,84): px[y][x]=PLUM
    h2=int(74+3*math.sin(x/13+2)+2*math.sin(x/5))
    for y in range(h2,84): px[y][x]=SLATE if y<h2+2 else DGREEN
# ground
for y in range(84,H):
    for x in range(W):
        c=TEAL if y<90 else GRASS
        if random.random()<.06: c=LIME if y>=90 else GRASS
        px[y][x]=c
# moat
for y in range(95,102):
    for x in range(W):
        c=BLUE
        if (x*3+y*7)%23==0 or ((x+y*5)%31<2 and y%2==0): c=CYAN
        if y==95: c=DGREEN
        px[y][x]=c
# path
for y in range(102,H):
    hw=9+(y-102)
    for x in range(80-hw,80+hw): put(x,y,SKIN if (x+y)%7 else TAN)

# --- castle helpers
def stone(x0,y0,x1,y1):
    for y in range(y0,y1):
        for x in range(x0,x1):
            c=STONE
            r=(y-y0)
            if r%4==3: c=DSTONE
            elif (x+(4 if (r//4)%2 else 0))%8==0: c=DSTONE
            if x==x0: c=LSTONE
            if x>=x1-2: c=SHADOW if c!=DSTONE else SLATE
            put(x,y,c,True)
def battlement(x0,x1,y):
    for x in range(x0,x1):
        if (x-x0)%5<3:
            for yy in range(y-3,y):
                put(x,yy,LSTONE if (x-x0)%5==0 else (SHADOW if x>=x1-1 else STONE),True)
def roof(cx,base,hw,h):
    for i in range(h):
        y=base-i; w=int(hw*(1-i/h))+(1 if i==0 else 0)
        for x in range(cx-w,cx+w+1):
            c=RED
            if x<cx-w//2: c=PINK
            if x>cx+w//3: c=BROWN
            if (y%3==0) and (x%2==0): c=BROWN if c!=BROWN else PLUM
            put(x,y,c,True)
    tip=base-h
    for y in range(tip-7,tip+1): put(cx,y,LSTONE,True)
    for i,y in enumerate(range(tip-7,tip-3)):
        for x in range(cx+1,cx+6-i//2): put(x,y,YEL if y!=tip-5 else ORANGE,True)
def window(x,y,h=5):
    rect(x,y+1,x+3,y+h,YEL,True); put(x+1,y,YEL,True)
    rect(x,y+h-2,x+3,y+h,TAN,True); put(x+1,y+1,WHITE,True)
    for yy in range(y,y+h+1):
        put(x-1,yy,NAVY,True); put(x+3,yy,NAVY,True)
    put(x,y,NAVY,True); put(x+2,y,NAVY,True); put(x+1,y-1,NAVY,True)
    rect(x-1,y+h,x+4,y+h+1,LSTONE,True)

# central keep + tall tower (behind)
stone(62,38,98,70); battlement(62,98,38)
stone(73,26,87,38); roof(80,25,9,14)
window(66,46); window(91,46); window(78,30,5)
# curtain wall
stone(40,60,120,95); battlement(40,120,60)
# side towers
for tx in (24,116):
    stone(tx,42,tx+20,95); battlement(tx-1,tx+21,42)
    rect(tx-1,41,tx+21,42,SHADOW,True)
    roof(tx+10,38,11,18)
    window(tx+8,52,6); window(tx+8,72,6)
window(50,68); window(107,68)
# banners
for bx in (58,98):
    rect(bx,63,bx+6,76,PURPLE,True)
    for i in range(3): put(bx+i,76+i,PURPLE,True); put(bx+5-i,76+i,PURPLE,True)
    rect(bx+2,66,bx+4,72,YEL,True); rect(bx+1,68,bx+5,70,YEL,True)
    rect(bx,63,bx+6,64,OCHRE,True)
# gate
gx0,gx1,gy=71,89,74
for y in range(gy-4,95):
    for x in range(gx0,gx1):
        dx=x-80+0.5
        if y<gy and dx*dx+(y-gy)**2*5>81: continue
        c=NAVY
        put(x,y,c,True)
for y in range(gy-2,93):
    for x in range(gx0+1,gx1-1):
        dx=x-80+0.5
        if y<gy and dx*dx+(y-gy)**2*5>64: continue
        put(x,y,WOOD if x%3 else BROWN,True)
        if y in (80,88): put(x,y,OLIVE,True)
for x in range(gx0+1,gx1-1,3):
    for y in range(gy-3,gy+4):
        if px[y][x]!=NAVY or True: put(x,y,BLACK,True)
rect(gx0+1,gy+3,gx1-1,gy+4,BLACK,True)
# arch keystones
for x in range(gx0-1,gx1+1):
    pass
# torches
for tx in (67,92):
    rect(tx,78,tx+1,83,OCHRE,True); put(tx,77,ORANGE,True); put(tx,76,YEL,True)
    for d in ((-1,77),(1,77)): put(tx+d[0],d[1],ORANGE,True)
# ivy
for _ in range(220):
    x=random.choice([random.randint(24,44),random.randint(116,136),random.randint(40,70),random.randint(90,120)])
    y=95-int(random.random()**2*22)
    if castle[y][x] and px[y][x] not in (YEL,TAN,NAVY,PURPLE):
        put(x,y,random.choice([GRASS,DGREEN,DGREEN,LIME]),True)

# outline castle silhouette
out=[]
for y in range(H):
    for x in range(W):
        if not castle[y][x]:
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+dx,y+dy
                if 0<=xx<W and 0<=yy<H and castle[yy][xx]: out.append((x,y)); break
for x,y in out:
    if y<95: px[y][x]=NAVY
# bridge
rect(70,95,90,102,WOOD)
for x in range(70,90,3): rect(x,95,x+1,102,BROWN)
rect(70,95,90,96,TAN)
for x in (69,90):
    rect(x,93,x+1,103,OCHRE); put(x,92,TAN)
# reflection of sun / castle shimmer
for y in range(96,102):
    for x in range(30,130):
        if px[y][x]==BLUE and (x+y*3)%11==0: px[y][x]=ROYAL

img=Image.new("RGB",(W,H))
img.putdata([C[px[y][x]] for y in range(H) for x in range(W)])
img.save("/home/user/powowshell/pixelart/castle_160x112.png")
img.resize((W*6,H*6),Image.NEAREST).save("/home/user/powowshell/pixelart/castle.png")
used=sorted({px[y][x] for y in range(H) for x in range(W)})
print(len(used),"colors used")
