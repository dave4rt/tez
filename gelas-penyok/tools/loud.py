"""Loudness helpers. master(): makes a voice as loud as it goes without clipping. Peaks are limited at 4x oversampling, so nothing distorts after AAC."""
import re, subprocess, wave, numpy as np
SR=48000
def rd(p,*af,ch=1): return (lambda x: x if ch==1 else x.reshape(-1,ch))(np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",p,*(("-af",",".join(af)) if af else ()),"-f","f32le","-ac",str(ch),"-ar",str(SR),"-"]),np.float32).astype(float))
def wr(p,x): w=wave.open(p,"wb"); w.setnchannels(1 if np.ndim(x)==1 else x.shape[1]); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x,-1,1)*32767).astype("<i2").tobytes()); w.close()
def measure(p):
    t=subprocess.run(["ffmpeg","-hide_banner","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",t)[-1]),float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS",t)[-1])
LIM=lambda db:["aresample=192000",f"alimiter=limit={10**(db/20):.4f}:attack=4:release=70:level=disabled:latency=1","aresample=48000"]
def master(src,dst,target=-12.5,ceil=-1.2):
    """rumble out, a little presence, 3:1 compression, then gain into the limiter until the target loudness is met"""
    base=["highpass=f=75","equalizer=f=3200:t=q:w=0.9:g=2","acompressor=threshold=-21dB:ratio=3:attack=5:release=90:knee=6"]; g=0.
    for _ in range(6):
        x=rd(src,*base,f"volume={g:.2f}dB",*LIM(ceil)); wr(dst,x); L,_p=measure(dst)
        if abs(L-target)<.15: break
        g+=(target-L)*1.15
    pre=rd(src,*base,f"volume={g:.2f}dB"); n=min(len(pre),len(x)); k=int(.02*SR); m=n//k; a=np.abs(pre[:m*k]).reshape(m,k).max(1); over=20*np.log10(np.maximum(a/10**(ceil/20),1)); L,p=measure(dst)
    print(f"voice mastered: {L:.1f} LUFS, true peak {p:.1f} dBFS, limiter works on {100*(over>.5).mean():.0f} % of the time, at most {over.max():.1f} dB"); return L
if __name__=="__main__":
    import sys; master(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else -12.5)
