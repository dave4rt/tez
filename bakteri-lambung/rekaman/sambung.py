# new hook recording up to "drink." + the first recording from "He did this" on; the join sits in the pause, every later word stays on its frame
import subprocess, numpy as np, wave, json
D='/tmp/claude-0/s/759160388329/scratchpad/vo/'; SR=48000; CUT=6.915
def rd(p): w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(np.float32)/32767
def wr(p,a): w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(a,-1,1)*32767).astype('<i2').tobytes()); w.close()
k=rd(D+'kait.wav'); v=rd(D+'voice_v3.wav'); n=int(CUT*SR)
def lufs(p):
    r=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; return float([l for l in r.split('\n') if l.strip().startswith('I:')][-1].split()[1])
def spek(a):
    F=np.abs(np.fft.rfft(a[:len(a)//4096*4096].reshape(-1,4096)*np.hanning(4096)))**2; f=np.fft.rfftfreq(4096,1/SR); P=F.mean(0); return np.array([10*np.log10(P[(f>=lo)&(f<hi)].mean()+1e-12) for lo,hi in zip([80,150,300,600,1200,2400,4800,9600],[150,300,600,1200,2400,4800,9600,16000])])
wr(D+'t_lama.wav',v[:n]); l0=lufs(D+'t_lama.wav'); l1=lufs(D+'kait.wav'); g=10**((l0-l1)/20); print('LUFS old hook %.1f, new %.1f, gain %+.2f dB, new peak %.2f'%(l0,l1,l0-l1,np.abs(k*g).max()))
print('spectrum new minus old per octave (80..16k):',np.round(spek(k*g)-spek(v[:n]),1)); print('new minus rest of the old take:',np.round(spek(k*g)-spek(v[n:]),1))
k=k*g; pk=np.abs(k).max(); k=k/pk*0.999 if pk>1 else k
f=int(.004*SR); k[-f:]*=np.linspace(1,0,f); k=np.concatenate([k,np.zeros(max(0,n-len(k)),np.float32)])[:n]; r=v[n:].copy(); r[:int(.002*SR)]*=np.linspace(0,1,int(.002*SR))
a=np.concatenate([k,r]); assert len(a)==len(v); wr(D+'voice.wav',a)
W=json.load(open(D+'kait.json')); O=[x for x in json.load(open(D+'words_v3.json')) if x['s']>=6.9]; json.dump(W+O,open(D+'words.json','w'),ensure_ascii=False)
print(' '.join(f"{x['w']}@{x['s']}" for x in (W+O)[:32]))
db=lambda x:round(20*np.log10(np.sqrt(np.mean(x**2))+1e-9)); print('join 6.6-7.1:',[db(a[int(t*SR):int((t+.02)*SR)]) for t in np.arange(6.6,7.1,.02)])
