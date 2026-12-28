# timing of the words when there is no voice-over: as fast as his own recordings
import json
T={"1":"Jika kamu menembakkan peluru pada baju zirah zaman dahulu, kamu mungkin mengira bajunya akan menahan peluru.",
"2":"Jika kamu membuka helm di luar angkasa, air liur di lidahmu akan mendidih.",
"3":"Jika tali lift putus, melompat di detik terakhir tidak akan menyelamatkanmu.",
"4":"Jika kamu berteduh di bawah pohon saat hujan petir, pohon itu bisa meledak seperti bom.",
"5":"Jika kamu jatuh ke dalam lava, kamu tidak akan tenggelam."}
A={}
for k,s in T.items():
    t=0.;L=[]
    for w in s.split():
        d=(.15+.03*len(w.strip(",.")))*1.12; L.append({"w":w,"s":round(t,2),"e":round(t+d,2)}); t+=d+(.134 if w[-1]=="," else 0)
    A[k]=L; print(k,round(t*30)," ".join(f"{q['w']}@{round(q['s']*30)}" for q in L))
json.dump(A,open("public/words5.json","w"),ensure_ascii=False)
