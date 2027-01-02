# python tools/mix.py public/voice.wav out/sfx.wav [gap=10] [voice LUFS=-14]  -> out/mix.wav (STEREO)
# The voice leads and sits in the middle. The effects keep their left and right, sit `gap` LU below the voice, give way in the speech band (1-5 kHz), keep their fine detail above 6 kHz, and dip a little while he speaks.
# Voice -14 LUFS as a mono file = -11 LUFS in both ears: louder than YouTube plays anything (-14), and the limiter hardly works, so that the sound stays open.
import sys, numpy as np
from loud import SR, rd, wr, measure, master, LIM
V,S=sys.argv[1:3]; gap=float(sys.argv[3]) if len(sys.argv)>3 else 10; tgt=float(sys.argv[4]) if len(sys.argv)>4 else -14
master(V,"out/voice_loud.wav",tgt); v=rd("out/voice_loud.wav"); s=rd(S,"equalizer=f=2400:t=q:w=0.7:g=-4,treble=g=2.5:f=7500:t=q:w=0.6",ch=2); n=len(s)   # the film decides the length: it ends with the last word
if len(v)>n: v=v[:n].copy(); v[-120:]*=np.linspace(1,0,120)
v=np.pad(v,(0,n-len(v)))
def lufs(x): wr("out/_l.wav",x); return measure("out/_l.wav")[0]
k=int(.03*SR); env=np.sqrt(np.convolve(v**2,np.ones(k)/k,"same")); talk=env>.034; on=np.convolve(talk.astype(float),np.hanning(int(.12*SR)),"same"); on/=max(on.max(),1e-9); s=s*(1-.2*on)[:,None]
vv=np.stack([v,v],1); lv=lufs(vv); P=.6*abs(v).max()
for _ in range(5): s=s*10**((lv-gap-lufs(s))/20); s=P*np.tanh(s/P)
wr("out/sfx_in_mix.wav",s); r=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9); wr("out/_l.wav",(vv+s)*.8); m=rd("out/_l.wav","volume=1.938dB",*LIM(-1.4),ch=2); wr("out/mix.wav",m[:n]); L,p=measure("out/mix.wav")
w=lambda x:20*np.log10(np.sqrt(((x[:,0]-x[:,1])**2).mean())/np.sqrt(((x[:,0]+x[:,1])**2).mean())+1e-9)
print(f"SFX {lufs(s)-lv:+.1f} LU against the voice, {r(s[talk])-r(vv[talk]):+.1f} dB while he speaks, loudest hit {20*np.log10(abs(s).max()/abs(v).max()):+.1f} dB against the voice peak"); print(f"mix: stereo, {L:.1f} LUFS, true peak {p:.1f} dBFS | width of the effects {w(s):+.0f} dB (mono = below -40, wide = -15 to -6)")
