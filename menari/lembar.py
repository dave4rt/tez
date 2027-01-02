# python3 lembar.py folder out.jpg cols : small sheet of stills
import sys,glob,re; from PIL import Image, ImageDraw
d,o,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); F=sorted(glob.glob(d+'/s_*.png'),key=lambda p:int(re.findall(r's_(\d+)',p)[0]))
W=300;H=533; S=Image.new('RGB',(W*n,H*-(-len(F)//n)))
for i,p in enumerate(F):
    im=Image.open(p).convert('RGB').resize((W,H)); ImageDraw.Draw(im).text((6,4),re.findall(r's_(\d+)',p)[0],fill='yellow',font_size=30,stroke_width=3,stroke_fill='black'); S.paste(im,(i%n*W,i//n*H))
S.save(o,quality=88)
