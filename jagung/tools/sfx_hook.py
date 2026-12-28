# SFX of EggHook (120 frames): one sound per action, and near silence for the stare
import numpy as np, wave
SR=48000; N=int(4*SR); o=np.zeros(N); r=np.random.default_rng(2); T=lambda d:np.arange(int(d*SR))/SR; F=lambda f:f/30
def put(t,x,g): i=int(t*SR); x=x[:N-i]; o[i:i+len(x)]+=x*g
def lp(x,k): f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(f/(1+(q/k)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
def tone(f,t): return np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,t.shape))/SR)
h=T(22/30); put(0,(tone(100,h)+.5*tone(201,h))*np.linspace(.5,1,len(h)),.12); put(0,tone(np.linspace(700,2300,len(h)),h)*np.linspace(.1,1,len(h))**2,.12)  # hum + rising whistle
for i in range(9): f=22*(1-(1-i/9)**1.6); k=T(.05); put(F(f),bp(r.normal(size=len(k)),900,4200)*np.exp(-k*80),.35+.05*i)                                  # rattle, speeding up
for f,g in ((6.5,.6),(44,.8)): w=T(.3); put(F(f),bp(r.normal(size=len(w)),300,2600)*np.sin(np.pi*w/.3)**3,g)                                                   # crash zoom whooshes
b=T(1.1); put(F(22),lp(r.normal(size=len(b)),3000)*np.exp(-b*7),1.3); put(F(22),tone(38+95*np.exp(-b*14),b)*np.exp(-b*4.5),1.0)                                # blast
s=T(.2); put(F(24),bp(r.normal(size=len(s)),700,2500)*np.sin(np.pi*s/.2),.35)                                                                                  # shoes slide
t=T(.22); put(F(47),tone(62+50*np.exp(-t*30),t)*np.exp(-t*15),.8)                                                                                              # zoom lands
w=T(.22); put(F(59),tone(np.linspace(1700,700,len(w)),w)*np.minimum(1,w*20),.12)                                                                              # falling whistle
s=T(.16); put(F(66),bp(r.normal(size=len(s)),200,1500)*np.exp(-s*24)*(1+.8*np.sin(2*np.pi*38*s)),1.4); put(F(66),tone(260*np.exp(-s*9),s)*np.exp(-s*20),.6)      # splat
for f in (75,79): k=T(.03); put(F(f),tone(1500 if f<77 else 1900,k)*np.exp(-k*130),.12)                                                                        # blink
for k in (84,97,110): q=T(.12); put(F(k),tone(4400,q)*(.5+.5*np.sign(np.sin(2*np.pi*34*q)))*np.sin(np.pi*q/.12),.05)                                           # crickets
o=np.tanh(o*1.1); o*=.85/abs(o).max(); w=wave.open("out/sfx_hook.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype("<i2").tobytes())
