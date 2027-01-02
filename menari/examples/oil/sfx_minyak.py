# Realistic ASMR effects for the oil film (user's rule: real kitchen sounds, close and dry, no cartoon pops, no slide whistles). Ring buffer: tails run on over the loop.
import numpy as np, wave
SR=48000; FR=776; N=int(FR/30*SR); r=np.random.default_rng(11); T=lambda d:np.arange(int(d*SR))/SR; F=lambda f:f/30
o=np.zeros((N,2)); z=np.zeros((N,2))   # o = touched things (a little louder), z = air, roar, steam (low). stereo: small pans keep it close to the ears
def put(t,x,g,b=None,p=0.): i=int(t*SR); ix=(i+np.arange(len(x)))%N; q=o if b is None else b; np.add.at(q[:,0],ix,x*g*np.sqrt((1-p)/2)*1.414); np.add.at(q[:,1],ix,x*g*np.sqrt((1+p)/2)*1.414)
def flt(x,a,b,k=2):
    f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); H=1/np.sqrt(1+(q/b)**(2*k)); H=H*(1 if a<=0 else 1/np.sqrt(1+(a/np.maximum(q,1e-3))**(2*k))); return np.fft.irfft(f*H,len(x))
def nz(d,a,b,k=2): n=int(d*SR); x=flt(r.normal(size=n+2048),a,b,k)[1024:1024+n]; return x/(x.std()+1e-9)*.22
def slow(n,lo,hi,rate):   # random wander between lo and hi, `rate` changes per second
    m=max(4,int(n/SR*rate)+3); v=r.uniform(lo,hi,m); x=np.linspace(0,m-1.001,n); i=x.astype(int); u=x-i; u=u*u*(3-2*u); return v[i]*(1-u)+v[i+1]*u
def modal(t,fs,g,d,p=0.,noise=.0,b=None,bright=1.):   # struck solid: inharmonic modes with their own decay + a contact click
    L=min(2.5,max(d)*7); q=T(L); x=np.zeros(len(q))
    for k,(h,dd) in enumerate(zip(fs,d)): x+=np.sin(2*np.pi*h*(1+r.normal()*.004)*q+r.random()*6)*np.exp(-q/dd)*(bright**k)/(1+k*.35)
    x*=np.minimum(1,q*3000); c=nz(L,900,9000)*np.exp(-q*420); put(t,x*.3+c*noise,g,b,p)
def thump(t,g,f0=70,d=.09,p=0.): q=T(d*6); put(t,(np.sin(2*np.pi*(f0*q+f0*.35*.02*(1-np.exp(-q/.02))))*np.exp(-q/d)+nz(d*6,40,380)*1.6*np.exp(-q/(d*.4)))*np.minimum(1,q*900),g,None,p)
def bubble(t,f0,g,p=0.,rise=.25,d=.03): q=T(d*5); put(t,np.sin(2*np.pi*np.cumsum(f0*(1+rise*q/d*.25))/SR)*np.exp(-q/d)*np.minimum(1,q*1500),g,None,p)   # one real air bubble in a liquid: short damped tone that rises slightly
def water(f,span,n,g,lo=420,hi=2600,p=0.,body=.35):   # pouring, scooping: many bubbles of all sizes + fine splash
    for _ in range(n): u=r.random(); s=r.random()**1.6; h=hi*(lo/hi)**s; bubble(F(f+span*u),h,g*(.25+.75*r.random())*(.5+.7*s),p+r.uniform(-.35,.35),r.uniform(.1,.6),.006+.022*s)
    d=F(span)+.12; q=T(d); put(F(f),nz(d,1400,9000)*np.minimum(1,q*14)*np.minimum(1,(d-q)*10)*slow(len(q),.4,1,28),g*body,None,p)
def spit(a,b,rate,g,lo=2200,hi=9500,p=.4,sh=2.5):   # fat spitting in the pan: dry ticks, few loud, many tiny
    for _ in range(r.poisson(max(0,(b-a)/30*rate))):
        t=F(a+(b-a)*r.random()); d=.0015+.006*r.random(); n=nz(d*5+.004,lo*(.6+.8*r.random()),hi); q=np.arange(len(n))/SR; put(t,n*np.exp(-q/d),g*(.12+1.6*r.random()**sh*1.),None,r.uniform(-p,p))
def sizzle(a,b,g,env=None,lo=3200,hi=12000,bus=None):   # frying: hiss made of thousands of tiny ticks, breathing
    d=F(b-a); q=T(d); x=nz(d,lo,hi)*(.45+.55*np.abs(nz(d,8,60)*3).clip(0,1.6)); e=np.minimum(1,q*18)*np.minimum(1,(d-q)*10); e*=np.interp(q*30+a,*zip(*env)) if env else 1; put(F(a),x*e*slow(len(q),.7,1,9),g,z if bus is None else bus)
def cloth(f,d=.22,g=.3,p=0.): q=T(d); put(F(f),nz(d,500,3800)*np.sin(np.pi*q/d)**1.5*slow(len(q),.3,1,45),g,None,p)
def tick(f,g=.5,p=0.,h=2300): modal(F(f),[h,h*1.63,h*2.71],g,[.006,.004,.002],p,.9)
# --- the bed: gas flame and burning oil, low
full=lambda a,b:nz(N/SR,a,b); X=np.arange(N)/SR*30
def bed(pts,x,g): e=np.interp(X,*zip(*pts))*g; z[:,0]+=x*e; z[:,1]+=np.roll(x,2911)*e
def ringslow(k,lo,hi): v=r.uniform(lo,hi,k); x=np.arange(N)/N*k; i=x.astype(int); u=x-i; u=u*u*(3-2*u); return v[i%k]*(1-u)+v[(i+1)%k]*u
FIRE=[(0,.8),(22,.7),(27,1.5),(40,.85),(76,.75),(82,1.7),(100,1.5),(124,1.4),(129,.4),(131,.28),(300,.25),(352,.3),(372,.12),(439,.05),(446,.5),(476,.7),(530,.65),(538,1.5),(556,.75),(600,.6),(664,.6),(668,.2),(676,.14),(716,.05),(724,0),(750,0),(753,1.1),(765,.9),(776,.8)]
bed(FIRE,full(45,420)*ringslow(170,.45,1.25),.95); bed(FIRE,full(400,2200)*ringslow(320,.15,1.),.2)
bed([(0,.5),(590,.5),(597,0),(750,0),(753,.5),(776,.5)],full(500,3200)*ringslow(90,.8,1),.05); bed([(0,0),(129,0),(134,.5),(238,.5),(249,.22),(290,.25),(301,1.0),(350,.9),(366,0),(776,0)],full(70,700)*ringslow(200,.7,1.1),.32)     # burner; close under the pan
# user's rule: no sound that is not needed. One clear sound per important action, silence between them; no cloth, creaks, tinkles, air swishes
for a,b,k,g in ((0,24,12,.32),(84,126,18,.36),(556,660,6,.22),(753,776,12,.32)): spit(a,b,k,g)
water(2,17,34,.3,500,2400,0,.4)                                                                    # 0.1 s the dipper tips
def flare(f,g,d):   # water in burning oil: crack of steam first, then the soft heavy breath of the flame. No bang
    n=T(.14); put(F(f),nz(.14,1500,12000)*np.exp(-n*34)*np.minimum(1,n*1200),1.3*g); sizzle(f,f+d*20,.7*g,[(f,1.),(f+5,.6),(f+d*20,.0)]); n=T(d); put(F(f+1),nz(d,38,240)*np.minimum(1,n*16)*np.exp(-n*3.2/d)*slow(len(n),.6,1.2,16),2.1*g,z); put(F(f+1),nz(d,240,1300)*np.minimum(1,n*12)*np.exp(-n*4.2/d)*slow(len(n),.4,1.1,30),.6*g,z); thump(F(f),.7*g,48,.12); spit(f,f+18,60,.8*g,1800,10000,.7,1.8)
flare(24,.75,.8)
water(51,8,34,.32,260,1800,0,.3)                                          # scoop from the bucket
water(73,7,46,.46,350,2200,0,.7); flare(80,1.2,1.4)                                                  # the big one
for i in (0,3,6,9): bubble(F(139+i*3.1),r.uniform(480,760),.5,0,.35,.022)                            # small drops
bubble(F(190),150,.95,0,.35,.07); water(190,4,12,.3,300,1300,0,.2)                                   # the big drop goes under
thump(F(228),.4,70,.06)                                                               # water settles on the iron: dull, no metal ring
n=T(.05); put(F(263),nz(.05,1800,11000)*np.exp(-n*70)*np.minimum(1,n*1500),1.3); sizzle(263,288,1.35,[(263,1.),(267,.8),(275,.35),(288,0)])   # his palm on the hot handle: one short hiss
sizzle(306,354,.8,[(306,0),(310,.9),(314,.8),(338,.5),(354,.1)]); n=T(.14); put(F(310),nz(.14,1200,11000)*np.exp(-n*28)*np.minimum(1,n*900),.8)
for i in range(34): f=312+r.random()*40; bubble(F(f),r.uniform(180,560),.32*(.5+.5*r.random()),0,.45,.02+.02*r.random())   # rolling boil
D_=F(438)-F(354); n=T(D_); L=len(n); e=np.interp(n*30+354,[354,364,390,412,438],[0,.55,.8,.35,.08]); a_=nz(D_+.1,400,4200)[:L]; b_=nz(D_+.1,45,240)[:L]; put(F(354),a_*e*slow(L,.8,1,8),.55,z); put(F(354),b_*e,.8,z)   # steam swells, then hush
def wood(f,g): thump(F(f),.7*g,105,.045); modal(F(f),[238,391,623,1040],.6*g,[.05,.035,.022,.012],0,.35)
wood(412,.95)                                                                                        # head meets the ceiling
n=T(.5); put(F(440),nz(.5,300,8000)*np.exp(-n*10)*np.minimum(1,n*900),1.3,z); put(F(440),nz(.5,40,220)*np.exp(-n*8)*np.minimum(1,n*300),1.9)   # the cloud lets go
wood(457,1.0); thump(F(457),.9,62,.1)                                                                # he lands behind the worktop
for f in (456,472): n=T(.32); put(F(f),nz(.32,160,1100)*np.sin(np.pi*n/.32)**1.6*slow(len(n),.4,1,22),.45,z)   # burning oil goes up
flare(536,1.25,1.2)
n=T(.45); put(F(566),nz(.45,350,2400)*np.sin(np.pi*n/.45)**1.2*np.exp(-n*3),.55)                     # he breathes out smoke
tick(588,.6,0,1700); tick(596,.9,0,1250); thump(F(596),.35,120,.03); n=T(.12); put(F(597),nz(.12,300,1600)*np.exp(-n*38)*np.minimum(1,n*600),.5)   # knob: two clicks, the burner goes out
STEELP=[523,1187,1874,2760,3890,5210]
modal(F(621),STEELP,.26,[.10,.09,.07,.05,.03,.02],0,.4)                                              # fingers take the lid
thump(F(668),.95,92,.07); modal(F(668),STEELP,.85,[.42,.34,.26,.18,.11,.06],0,.7,None,.84); modal(F(671.6),STEELP,.26,[.16,.13,.1,.07,.04,.03],0,.4)   # lid on the wok, one bounce
sizzle(676,728,.2,[(676,.8),(706,.5),(728,0)])   # the last oil under the lid, then nothing
modal(F(746),STEELP,.26,[.2,.17,.13,.09,.06,.04],0,.35); flare(751,.5,.6); water(755,8,30,.28,260,1800,0,.3)
m=np.tanh(o*1.1)*1.1+np.tanh(z*.8)*.62; m*=.8/abs(m).max(); W=wave.open("out/sfx.wav","wb"); W.setnchannels(2); W.setsampwidth(2); W.setframerate(SR); W.writeframes((m*32767).astype("<i2").tobytes())
print("loop step",abs(m[0]-m[-1]).max().round(3),"largest step",abs(np.diff(m,axis=0)).max().round(3))
for a,b,t in ((0,22,"pour"),(24,40,"flare 1"),(50,62,"scoop"),(80,100,"flare 2"),(139,180,"drops"),(226,236,"landing"),(263,280,"palm"),(311,350,"boil"),(372,410,"steam"),(412,416,"ceiling"),(440,452,"release"),(536,552,"fireball"),(584,598,"knob"),(668,676,"lid"),(690,716,"lid shut"),(728,745,"quiet")): i,j=int(a*1600),int(b*1600); print(f"{t:9} rms {20*np.log10(m[i:j].std()):6.1f} peak {20*np.log10(abs(m[i:j]).max()):6.1f}",end=" | ")
