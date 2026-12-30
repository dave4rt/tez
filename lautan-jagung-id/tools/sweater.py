# python tools/sweater.py  -> public/sweater.png: the fair-isle jumper from the user's photo, redrawn as a clean repeat (u repeats round the body, v = shoulder to hem)
import numpy as np, sys
from PIL import Image
W,H=64,256; C={".":(236,231,220),"g":(168,160,148),"b":(160,128,84),"d":(78,70,60)}; a=np.zeros((H,W,3)); a[:]=C["."]; y=10
def band(rows,sy=1,gap=3):
    global y
    for r in rows:
        r=(r*(W//len(r)+1))[:W]
        for _ in range(sy):
            for x,c in enumerate(r):
                if c!="." and y<H: a[y,x]=C[c]
            y+=1
    y+=gap
zig=["g...............","gg....g.........","..g..g.g....g..g","...gg...g..g.gg.",".........gg....."]
line=["bbgbbbgbbbgbbbgb","gbbbgbbbgbbbgbbb","bbgbbbgbbbgbbbgb"]
rose=["......gggg......","....gg.bb.gg....","...g.bb..bb.g...","g.g.b..gg..b.g.g","gg..b.g..g.b..gg","g.g.b..gg..b.g.g","...g.bb..bb.g...","....gg.bb.gg....","......gggg......"]
leaf=["...d....","...d....","..ddd...","..dbd..g",".ddbdd.g",".dbbbd.g",".ddbdd.g","..dbd..g","..ddd...","...d....","...d...."]
horn=[".bb..........bb.","..bb........bb..","...bb......bb...","...bb......bb...","....bb....bb....",".....bbbbbb.....","......bbbb......",".......bb......."]
dots=["..dddd..",".dddddd.",".ddbbdd.",".ddbbdd.",".dddddd.","..dddd.."]
chain=["d..dd..d","gdd..ddg","d..dd..d"]
seq=[(zig,1),(line,1),(zig,1),(rose,1),(leaf,1),(horn,1),(dots,1),(chain,1),(rose,1),(zig,1),(line,1),(leaf,1),(horn,1),(dots,1),(chain,1),(zig,1),(rose,1),(line,1),(zig,1),(leaf,1),(horn,1),(dots,1)]
for r,s in seq:
    if y+len(r)>H-26: break
    band(r,s)
r=np.random.default_rng(4); x=np.arange(W); 
v=np.where((np.arange(H)[:,None]+(x[None]%4>1))%2==0,1.0,.93); a*=v[...,None]*(1+.07*r.normal(size=(H,W,1)))      # stitches and fluff
rib=.84+.2*abs(np.sin(np.pi*x/4)); a[H-24:]=np.array(C["."])*rib[None,:,None]*(1+.03*r.normal(size=(24,W,1)))          # ribbed hem, cuffs and collar
Image.fromarray(np.clip(a*.97,0,255).astype("uint8")).save((sys.argv[1] if len(sys.argv)>1 else "public")+"/sweater.png"); print("bands end at",y)
