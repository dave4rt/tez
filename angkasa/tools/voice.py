# python tools/voice.py <recording> [language]  -> public/voice.wav (no dead air, peak at 0 dBFS) + public/words.json
import json, os, subprocess, sys, numpy as np, wave
src=sys.argv[1]; lang=sys.argv[2] if len(sys.argv)>2 else None; P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/public/"; SR=48000
def load(sr,*af): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",src,*af,"-f","f32le","-ac","1","-ar",str(sr),"-"]),np.float32).copy()
raw=load(SR); g=20*np.log10(1/np.abs(raw).max())
a=load(SR,"-af",f"volume={g:.2f}dB,silenceremove=start_periods=1:start_threshold=-36dB:stop_periods=-1:stop_duration=0.08:stop_threshold=-36dB")
a=a/np.abs(a).max()
w=wave.open(P+"voice.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype("<i2").tobytes()); w.close()
from faster_whisper import WhisperModel
src=P+"voice.wav"; seg,info=WhisperModel("small",device="cpu",compute_type="int8").transcribe(load(16000),language=lang,word_timestamps=True,beam_size=5)
W=[{"w":x.word.strip(),"s":round(x.start,2),"e":round(x.end,2)} for s in seg for x in s.words]
json.dump(W,open(P+"words.json","w"),ensure_ascii=False)
print(f"{len(raw)/SR:.2f} s -> {len(a)/SR:.2f} s, gain {g:+.1f} dB, peak {20*np.log10(np.abs(a).max()):.1f} dBFS, language {info.language}"); print(" ".join(f"{x['w']}@{x['s']}" for x in W))
