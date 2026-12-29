# python3 tools/check_faces.py   the skin of every expression against `flat`: cheeks, forehead, nose, neck may differ by at most 5 of 255 levels, otherwise the face changes colour when the expression changes
import numpy as np, glob, os, sys
from PIL import Image
D=sys.argv[1] if len(sys.argv)>1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/public"; rd=lambda n:np.asarray(Image.open(f"{D}/face_{n}.jpg").convert("RGB")).astype(float); F=rd("flat"); h,w=F.shape[:2]
R={"forehead":(.45,.33,.55,.36),"cheek 1":(.36,.52,.41,.58),"cheek 2":(.59,.52,.64,.58),"nose":(.485,.5,.515,.57),"jaw 1":(.32,.70,.36,.76),"jaw 2":(.64,.70,.68,.76),"neck":(.4,.93,.6,.99),"side":(.05,.5,.12,.6)}; bad=0
for p in sorted(glob.glob(D+"/face_*.jpg")):
    n=os.path.basename(p)[5:-4]; q=rd(n); d={k:abs(q[int(b*h):int(e*h),int(a*w):int(c*w)].mean((0,1))-F[int(b*h):int(e*h),int(a*w):int(c*w)].mean((0,1))).max() for k,(a,b,c,e) in R.items()}; worst=max(d.values()); lim=5; bad+=worst>lim
    print(f"{n:9} worst {worst:5.1f} at {max(d,key=d.get):9} {'ERROR' if worst>lim else 'ok'}")
sys.exit(int(bad>0))
