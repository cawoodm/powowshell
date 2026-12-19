import math
from PIL import Image
# DawnBringer 32 subset
BLACK=(0,0,0); NAVY=(0x22,0x20,0x34); PLUM=(0x45,0x28,0x3c); INDIGO=(0x3f,0x3f,0x74)
YEL=(0xfb,0xf2,0x36); ORANGE=(0xdf,0x71,0x26); TAN=(0xd9,0xa0,0x66); SKIN=(0xee,0xc3,0x9a)
WHITE=(0xff,0xff,0xff); PALE=(0xcb,0xdb,0xfc); SKY=(0x63,0x9b,0xff); CYAN=(0x5f,0xcd,0xe4)
LSTONE=(0x9b,0xad,0xb7); BROWN=(0x66,0x39,0x31)
N=32
g=[[None]*N for _ in range(N)]
def put(x,y,c):
    if 0<=x<N and 0<=y<N: g[y][x]=c
def ell(cx,cy,rx,ry,x,y,rot=0):
    dx,dy=x-cx,y-cy
    a=math.radians(rot); u=dx*math.cos(a)+dy*math.sin(a); v=-dx*math.sin(a)+dy*math.cos(a)
    return (u/rx)**2+(v/ry)**2
# back wing (behind body)
for y in range(N):
    for x in range(N):
        d=ell(17.5,9,5,3.6,x+.5,y+.5,-35)
        if d<1: put(x,y,PALE if d<.55 else SKY)
# legs
for x0 in (11,15,19):
    put(x0,25,NAVY); put(x0,26,NAVY); put(x0-1,27,NAVY)
# body (abdomen + thorax)
for y in range(N):
    for x in range(N):
        d=ell(13,19,9.5,6.5,x+.5,y+.5)
        if d<1:
            band=int((x+0.5+(y-19)*0.25)//3)
            dark=band%2==1 and 4<=x<=18
            sh=(y-19)/6.5
            if dark: c=INDIGO if sh<-0.55 else NAVY
            else: c=WHITE if (sh<-0.75 and 6<x<17 and not dark) else (YEL if sh<0.35 else ORANGE)
            put(x,y,c)
# fuzzy thorax-head neck
# stinger
put(3,20,NAVY); put(2,20,NAVY); put(1,21,NAVY)
# head
for y in range(N):
    for x in range(N):
        d=ell(24.5,17.5,4.6,4.4,x+.5,y+.5)
        if d<1: put(x,y,BLACK if d>.62 and x<24 else (INDIGO if (y<16 and x<27) else NAVY))
# eye
put(25,16,WHITE); put(26,16,WHITE); put(25,17,WHITE); put(26,17,BLACK)
# cheek / smile
put(27,20,TAN); put(26,21,TAN)
# antennae
for (x,y) in [(24,12),(24,11),(25,10),(25,9),(26,8),(27,8),(28,8),(28,9)]: put(x,y,NAVY)
# front wing (over body)
for y in range(N):
    for x in range(N):
        d=ell(11,8.5,6.2,4.2,x+.5,y+.5,-25)
        if d<1:
            c=WHITE if d<.25 else (PALE if d<.7 else CYAN)
            put(x,y,c)
# wing veins
for (x,y) in [(8,9),(9,9),(10,9),(11,8),(12,8),(13,7)]: put(x,y,SKY)
# outline
out=[]
for y in range(N):
    for x in range(N):
        if g[y][x] is None:
            for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
                xx,yy=x+dx,y+dy
                if 0<=xx<N and 0<=yy<N and g[yy][xx] not in (None,BLACK):
                    out.append((x,y)); break
for x,y in out: g[y][x]=BLACK
img=Image.new("RGBA",(N,N))
img.putdata([(g[y][x]+(255,)) if g[y][x] else (0,0,0,0) for y in range(N) for x in range(N)])
img.save("/home/user/powowshell/pixelart/bee_32x32.png")
big=img.resize((N*16,N*16),Image.NEAREST)
bg=Image.new("RGBA",big.size,(0x99,0xe5,0x50,255)); bg.alpha_composite(big)
bg.save("/home/user/powowshell/pixelart/bee_preview.png")
