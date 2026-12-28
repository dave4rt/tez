# All effects for the train film, written into a ring: a sound that runs past the end continues at the start, so the loop has no click and no gap.
import numpy as np, wave
SR=48000; FR=740; DUR=FR/30; N=int(DUR*SR); o=np.zeros(N); r=np.random.default_rng(5); T=lambda d:np.arange(int(d*SR))/SR; F=lambda f:f/30
z=np.zeros(N)   # two buses (user's rule): o = things that are touched (ASMR details, a little louder), z = air: wind, steam, leaks, fire roar, whooshes (stays low)
def put(t,x,g,b=None): i=int(t*SR)%N; np.add.at(o if b is None else b,(i+np.arange(len(x)))%N,x*g)
def lp(x,k): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(f/(1+(q/k)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
nz=lambda d:r.normal(size=int(d*SR)); tone=lambda f,t:np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,t.shape))/SR); X=np.arange(N)/SR*30; w=lambda k,p=0:np.sin(2*np.pi*k*X/FR+p)
def bed(pts,x,g): z[:]+=x*np.interp(X,*zip(*pts))*g
full=lambda a,b:bp(r.normal(size=N),a,b)
OUT=[(0,.2),(118,.2),(130,.8),(150,.75),(160,.95),(163,.2),(434,.2),(435,.5),(491,.5),(492,.2),(740,.2)]
for i in range(115):   # chuffs: a whole number per film
    f=i*FR/115; g=np.interp(f,*zip(*OUT)); q=T(.17); put(F(f),bp(nz(.17),90,700 if g<.4 else 1500)*np.exp(-q*19)*np.minimum(1,q*90),g*(1.2 if i%4==0 else .85),z)
    if i%4==1:
        for d in (0,.07): q=T(.05); put(F(f)+d,bp(nz(.05),900,3500)*np.exp(-q*90),g*.5)
roar=full(60,620)*(1+.35*w(170)+.2*w(279)); bed([(0,.45),(40,.5),(47,1.3),(60,1.1),(66,1),(68,.12),(103,.12),(110,.6),(119,.7),(124,1.2),(131,.5),(138,.15),(150,.12),(167,.15),(174,.6),(212,.6),(220,1),(250,.6),(266,.55),(270,.12),(292,.45),(311,.45),(316,.25),(324,.45),(349,.4),(354,.1),(380,.4),(433,.4),(441,.05),(491,.05),(492,.6),(522,.7),(578,.1),(716,.1),(736,.45),(740,.45)],roar,1.4)
crk=(r.random(N)<.0009)*r.normal(size=N)*8; bed([(0,.4),(47,.9),(67,.6),(69,0),(170,.2),(268,.4),(270,0),(492,.5),(578,.15),(590,0),(725,.1),(740,.4)],bp(crk,1200,7000),1.1)
def clang(f,g=1): q=T(.9); put(F(f),sum(a*tone(h,q)*np.exp(-q*d) for h,a,d in ((212,.8,9),(537,.6,8),(911,.45,10),(1467,.3,13),(2290,.2,18))),.42*g); q=T(.2); put(F(f),lp(nz(.2),2200)*np.exp(-q*30),.9*g); put(F(f),tone(60+60*np.exp(-q*30),q)*np.exp(-q*16),.8*g)
# ---- ASMR (user's rule): close, dry and detailed. Many tiny crisp grains instead of one noise burst, soft attacks, a little body below, nothing shrill
def grain(t,f0,g,d=.012): q=T(d); put(t,(np.sin(2*np.pi*f0*q+r.random()*6)*.6+bp(nz(d),f0*.6,min(f0*1.9,15000))*1.1)*np.exp(-q/d*4.5)*np.minimum(1,q*4000),g)
def crunch(f,span,n,g,lo=1500,hi=8500):   # coal, gravel: dense at the start, then single crumbs
    for _ in range(n): u=r.random()**1.7; grain(F(f+span*u),lo*(hi/lo)**r.random(),g*(.25+r.random())*(1-.6*u),.006+.014*r.random())
def slide(f,d=.14,g=.5):   # metal on metal: a fine ripple, not a hiss
    q=T(d); put(F(f),bp(nz(d),1100,6500)*np.sin(np.pi*q/d)**1.3*(.45+.55*np.abs(np.sin(2*np.pi*(55+25*q/d)*q))),g*.9); put(F(f),tone(2150+240*q/d,q)*np.sin(np.pi*q/d)**2,g*.05)
def click(f,g=.5,h=3100): q=T(.03); put(F(f),(tone(h,q)+.7*tone(h*1.51,q)+.4*tone(h*.52,q))*np.exp(-q*190),g*.5); grain(F(f),5200,g*.7,.006)
def stomp(f,g=1.): g*=1.45; q=T(.2); put(F(f),tone(58+52*np.exp(-q*35),q)*np.exp(-q*18),.85*g); put(F(f),lp(nz(.2),420)*np.exp(-q*32),.8*g); click(f+.5,.45*g,1900); click(f+2.2,.3*g,2700); crunch(f,2,5,.2*g,900,4000)   # boot on the pedal: soft thump, then the spring clicks
def step(f): q=T(.1); put(F(f),lp(nz(.1),330)*np.exp(-q*38)*np.minimum(1,q*300),.5); crunch(f+.5,2,4,.14,1200,5200)
def whoosh(f,d=.35,g=.6): q=T(d); put(F(f),bp(nz(d),180,1500)*np.sin(np.pi*q/d)**2,g*1.05,z); put(F(f),bp(nz(d),4000,9000)*np.sin(np.pi*q/d)**4,g*.16,z)
def lumps(f,n,span,g=.6,lo=350,hi=2100):
    for _ in range(n): u=F(f+span*r.random()); q=T(.05); h=lo+(hi-lo)*r.random(); put(u,(tone(h,q)*.5+bp(nz(.05),lo,hi)*.8)*np.exp(-q*85),g*(.4+.8*r.random())); grain(u,3000+4500*r.random(),g*.4*r.random(),.007)
def scoop(f): slide(f-3,.22,.55); crunch(f-.5,9,85,.5); lumps(f,12,8,.55); q=T(.22); put(F(f),lp(nz(.22),520)*np.exp(-q*16)*np.minimum(1,q*200),.55); crunch(f+9,12,16,.26,2500,9500)   # the blade sinks in, crumbs trickle
def hiss(f,d,g,a=1600,b=8000): q=T(d); put(F(f),bp(nz(d),a*.7,b*.85)*np.minimum(1,q*9)*np.exp(-q*1.3)*np.minimum(1,(d-q)*9),g*.9,z)
def crackle(a,b,rate,g):   # fire close to the ear: rare soft pops over fine ticks
    for _ in range(int((b-a)*rate)): t=F(a+(b-a)*r.random()); grain(t,1800*(4.2**r.random()),g*r.random()**2.2,.004+.012*r.random())
for a,b,k,g in ((0,66,2.2,.55),(108,137,2.2,.5),(163,167,.9,.25),(168,266,2.4,.6),(290,352,2.0,.5),(378,433,2.0,.5),(492,578,2.4,.6),(578,590,1.2,.35),(716,740,2.0,.5)): crackle(a,b,k,g)
scoop(5); [step(k) for k in (21,26,34,38,81,85,88,92,94,104,108,113,117,373,385,389,710,712,721,725,732,735)]
whoosh(35,.25,.6); lumps(42,14,7,.7); q=T(.6); put(F(47),lp(nz(.6),1300)*np.minimum(1,q*25)*np.exp(-q*4.5),1.0)     # throw, coal lands, flames burst out
for s_,c,g in ((64,67,1),(266,269,.75),(350,353,.75)): stomp(s_); slide(c-4,.12); clang(c,g)
clang(129,.45)                                                                                     # the side wall falls shut
scoop(94); slide(104,.22,.6); clang(110,.25); whoosh(112,.22,.5); lumps(120,12,6,.65); q=T(.5); put(F(123),lp(nz(.5),1300)*np.minimum(1,q*25)*np.exp(-q*5),.9)   # "every time they feed coal": second shovel, door, fire
for k in range(22): q=T(.05); put(F(132+k*.7+r.random()),bp(nz(.05),500,2600)*np.sin(np.pi*q/.05)*1.,.28*(1-k/24))   # crows take off
whoosh(118,.55,.8); q=T(.75); put(F(131),(tone(740+8*np.sin(40*q),q)+.8*tone(932,q)+.6*tone(1108,q)+.5*bp(nz(.75),1500,6000))*np.minimum(1,q*25)*np.minimum(1,(.75-q)*6),.2)   # the drone pulls out, whistle
def flyin(cut,g=1.):   # crash zoom out of the wide view, through a window that is really there: air rises, the frame passes the ear, then it is close and quiet inside
    q=T(.46); put(F(cut)-.46,bp(nz(.46),220,2600)*(q/.46)**2*np.minimum(1,(.46-q)*45),.9*g,z); put(F(cut)-.46,bp(nz(.46),4500,10000)*(q/.46)**3*np.minimum(1,(.46-q)*45),.2*g,z); q=T(.16); put(F(cut)-.02,lp(nz(.16),700)*np.exp(-q*26)*np.minimum(1,q*250),.9*g); click(cut+.4,.3*g,1500); q=T(.35); put(F(cut),tone(48+40*np.exp(-q*20),q)*np.exp(-q*10),.6*g)
flyin(162.5)
slide(166,.25,.7); clang(173,.3); whoosh(193,.3,.35); whoosh(206,.28,.6); lumps(215,14,8,.7); q=T(.6); put(F(217),bp(nz(.6),200,1600)*np.exp(-q*6)*np.minimum(1,q*14),.8); clang(254,.2)
q=T(.12); put(F(284),tone(np.linspace(900,1300,len(q)),q)*np.sin(np.pi*q/.12),.1); slide(286,.23,.6); clang(292,.2)
whoosh(300,.28,.55); whoosh(322,.36,.35); crunch(314,3,9,.3,700,3200)   # the lens jumps to the boot, boards and spring close to the ear
for k in (298,314): stomp(k-2,.8 if k<300 else 1.15); slide(k-3,.1,.4); clang(k,.5); slide(k+6,.2,.5)
clang(648,.15); lumps(649,5,10,.3,1500,5000); slide(338,.25,.7); slide(371,.28,.6); clang(380,.25); clang(391,.22)
for k in range(3): q=T(.05); put(F(402+12*k),tone(1250,q)*np.exp(-q*70),.35)                                       # seconds
whoosh(431,.25,.4); q=T(.5); put(F(456),(tone(1900+260*np.sin(60*q)-500*q,q)+.6*tone(2870-700*q,q)+.5*bp(nz(.5),1800,5000))*np.minimum(1,q*30)*np.exp(-q*4.5),.2); q=T(.3); put(F(458),lp(nz(.3),900)*np.exp(-q*14),1.1); clang(458,.35); hiss(459,.75,.5)   # brakes bite, the coach lurches, steam bursts in
for k,d in enumerate((0,3,5,7,9,12)): whoosh(463+d,.36,.85-.06*k); slide(462+d,.1,.5)                          # six people through the windows
for f,g in ((486,.75),(488,.5),(490,.6)): stomp(f,g)
wind=full(350,1500)*(1+.5*w(22)); bed([(0,0),(396,0),(415,.45),(436,.4),(442,0),(491,0),(494,.6),(512,1),(570,.9),(589,.3),(590,0),(740,0)],wind,.7)
q=T(.7); put(F(606),tone(np.linspace(520,150,len(q)),q)*np.minimum(1,q*20)*(1-q/.7),.22)
for k in range(9): q=T(.03); put(F(606+2.2*k),bp(nz(.03),1800,5000)*np.exp(-q*140),.4)
rat=full(700,2600)*np.clip(w(370),0,1)**4; bed([(0,0),(637,0),(642,.3),(660,.8),(697,.8),(702,0),(740,0)],rat,.5)     # pipes rattle
for i,f in enumerate((662,676,689)):
    q=T(.35); put(F(f),sum(a*tone(h*(1+.1*i),q)*np.exp(-q*d) for h,a,d in ((1310,.5,22),(2750,.35,28),(620,.5,16))),.45); put(F(f),bp(nz(.35),800,6000)*np.exp(-q*40),.9); hiss(f+1,(708-f)/30,.4)
lumps(677,5,10,.3,1500,5000); whoosh(698,.4,.6); hiss(702,1.0,.55,900,6500); clang(726,.25); slide(737,.2,.35)
o=np.tanh(o*1.25)*1.15+np.tanh(z*.8)*.72; o*=.8/abs(o).max(); W=wave.open("out/sfx.wav","wb"); W.setnchannels(1); W.setsampwidth(2); W.setframerate(SR); W.writeframes((o*32767).astype("<i2").tobytes()); print("loop step",abs(o[0]-o[-1]).round(3),"largest step",abs(np.diff(o)).max().round(3))
