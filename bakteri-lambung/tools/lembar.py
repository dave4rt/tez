# python3 tools/lembar.py out.png cols h a.png b.png ... : one sheet, the frame number on each
import sys; from PIL import Image, ImageDraw, ImageFont
o,c,h,*P=sys.argv[1:]; c=int(c); h=int(h); I=[Image.open(p).convert("RGB") for p in P]; w=int(I[0].width*h/I[0].height); S=Image.new("RGB",(w*min(c,len(I)),h*((len(I)+c-1)//c))); d=ImageDraw.Draw(S); F=ImageFont.load_default(26)
for i,(p,im) in enumerate(zip(P,I)): x,y=i%c*w,i//c*h; S.paste(im.resize((w,h)),(x,y)); d.text((x+6,y+4),p.split("_")[-1][:-4],fill="yellow",font=F,stroke_width=2,stroke_fill="black")
S.save(o)
