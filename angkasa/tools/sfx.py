import numpy as np, wave
SR=48000; N=5*SR; o=np.zeros(N); r=np.random.default_rng(1); T=lambda d:np.arange(int(d*SR))/SR
def put(t,x,g): i=int(t*SR); x=x[:N-i]; o[i:i+len(x)]+=x*g
def lp(x,k): 
    f=np.fft.rfft(x); q=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(f/(1+(q/k)**4),len(x))
t=T(5); put(0,lp(r.normal(size=N),300),.012)                                  # room tone
for a in (.05,.5,1.05): put(a,lp(r.normal(size=9000),1500)*np.hanning(9000),.05)  # cloth
put(1.93,np.sin(2*np.pi*1900*T(.09)),.12); put(1.97,lp(r.normal(size=3000),900)*np.exp(-T(3000/SR)*60),.5)
h=T(1.5); put(1.95,(np.sin(2*np.pi*100*h)+.5*np.sin(2*np.pi*200*h)+.3*np.sin(2*np.pi*301*h))*np.minimum(1,h*8),.07) # hum
for i in range(26): a=2.65+.8*(1-(1-i/26)**1.8); put(a,np.sin(2*np.pi*(700+20*i)*T(.03))*np.exp(-T(.03)*90),.05+.006*i)   # egg rattle
w=T(.8); put(2.66,np.sin(2*np.pi*np.cumsum(500+1500*(w/.8)**2)/SR)*(w/.8)**2,.09)                                        # steam whistle
b=T(1.4); put(3.467,lp(r.normal(size=len(b)),2600)*np.exp(-b*6),1.3); put(3.467,np.sin(2*np.pi*np.cumsum(38+90*np.exp(-b*14))/SR)*np.exp(-b*4),.9)
for i in range(16): put(3.75+.9*r.random(),lp(r.normal(size=2400),1200)*np.exp(-T(.05)*80),.28)                          # splats
put(4.12,np.sin(2*np.pi*70*T(.25))*np.exp(-T(.25)*18),.7); put(4.55,np.sin(2*np.pi*2100*T(.4))*np.exp(-T(.4)*9),.12)     # body thud, ding
o=np.tanh(o*1.1); o*=.85/abs(o).max()
w=wave.open("out/sfx.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype("<i2").tobytes())
