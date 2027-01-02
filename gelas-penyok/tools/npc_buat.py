# Makes the photos of a person who does not exist, on this computer, without a GPU (about 45 s per picture on 4 cores with AMX, 10 GB of disk, 10 GB of memory)
#   uv venv --python 3.12 ovv && uv pip install --python ovv/bin/python openvino-genai pillow numpy mediapipe
#   model: https://huggingface.co/OpenVINO/FLUX.2-klein-4B-int8-ov (Apache 2.0: pictures may be used in paid videos without naming anything). All files into the folder MODEL (default ./ov)
#   ovv/bin/python tools/npc_buat.py budi          the resting face. LOOK at it before you go on (other seed: budi::31)
#   ovv/bin/python tools/npc_buat.py budi:grin budi:gape budi:angry budi:sulk     then tools/npc_titik.py, tools/npc.py (reference/NPC.md)
# one kind of work per call (resting faces, or expressions): both at once need more than 15 GB of memory
import sys,time,os,numpy as np,openvino as ov,openvino_genai as g
from PIL import Image
# name: (seed, who). Funny = ugly in a loving way (user's rule): a big nose, a unibrow, moles, a walrus moustache, crooked teeth. The joke is the odd face of this one person, never a mocking picture of a people
W={
"budi":(21,"45-year-old Indonesian village man, sun-tanned brown skin, messy short black hair, very thick bushy unibrow, small close-set eyes, huge round bulbous nose, thin crooked lips, acne-scarred skin"),
"liang":(22,"50-year-old Chinese man, chubby round face, short black bowl haircut lifted off the forehead, eyes that are only extremely narrow thin slits, puffy eyelids, short sparse eyebrows at different heights, big round shiny nose, one big dark mole with a hair on the cheek beside the nose, tiny pursed mouth, thin sparse moustache"),
"karyo":(23,"72-year-old Indonesian village farmer, dark sun-tanned skin, thin messy grey hair, wild long bushy grey eyebrows, sagging eyelids with big bags, very big wide drooping nose, toothless sunken mouth with the lower lip pushed over the upper lip, deep wrinkles"),
"viktor":(61,"50-year-old European man, completely bald, fair natural skin, an ordinary plain innocent face, slightly round cheeks, normal medium nose, light brown eyebrows, clean-shaven"),
"kofi":(25,"40-year-old West African man, dark brown skin, very short black hair, long face, sleepy half closed droopy eyes with big bags, one thick eyebrow much higher than the other, big crooked nose, small patchy moustache, crooked mouth pulled to one side"),
"mei":(51,"23-year-old Chinese woman, naturally beautiful, soft oval face, light clear skin, gentle almond-shaped eyes, small straight nose, soft natural pink lips, straight black hair pulled back behind her shoulders, light natural makeup"),
"rina":(37,"75-year-old Indonesian village grandmother, an old woman with a soft clean face and many wrinkles, brown skin, grey white hair pulled back into a bun, toothless sunken mouth with the lips folded inward, thin eyebrows raised very high, big round surprised eyes, big round nose, clean skin")}
T="Passport photo of a very funny-looking, comically ugly, odd-faced {w}. Realistic photograph of a character actor in a comedy film. Symmetrical front view, head perfectly upright, looking straight into the camera with a dull, empty, clueless stare, no smile. The whole forehead is free of hair. Soft even frontal light without shadows, plain light grey background, plain grey t-shirt, sharp natural skin texture. A fictional person."
K=" It is the same funny ugly face with the same nose, eyebrows, moles, moustache and skin."
E={"shock":"The same person in the same photo, only the eyes are now extremely wide open and bulging and the eyebrows raised high in shock."+K,
"gape":"The same person in the same photo, now shocked: eyes wide open and bulging, eyebrows raised, mouth wide open."+K,
"angry":"The same person in the same photo, now furious: eyebrows pulled down and together, eyes narrowed, lips pressed together."+K,
"grin":"The same person in the same photo, now with a huge silly happy grin that shows crooked uneven teeth."+K,
"sulk":"The same person in the same photo, now sulking like a child about to cry: lower lip pushed out, corners of the mouth pulled far down, inner eyebrows raised."+K}

CANTIK={"mei","viktor"}   # no funny face (user's wish): Mei is pretty, Viktor is an ordinary man with an innocent face
def base(n): return T.format(w=W[n][1]) if n not in CANTIK else T.replace("a very funny-looking, comically ugly, odd-faced {w}. Realistic photograph of a character actor in a comedy film.","a {w}.").replace("dull, empty, clueless stare","relaxed, calm, empty face, smooth forehead, relaxed eyebrows").format(w=W[n][1])
def ubah(n,e): return (E[e] if n not in CANTIK else E[e].replace(K," It is the same face with the same nose and skin.").replace("crooked uneven teeth","even white teeth"))+" Head, position, hair, clothes, light and background stay exactly the same."

HERE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M=os.environ.get("MODEL","ov"); p1=p2=None
for x in sys.argv[1:]:
    n,*r=x.split(":"); e=r[0] if r else ""; seed=int(r[1]) if len(r)>1 else W[n][0]; D=f"{HERE}/foto/npc/{n}/"; os.makedirs(D,exist_ok=True); t=time.time(); k=dict(num_inference_steps=4,width=512,height=512,rng_seed=seed)
    if not e: p1=p1 or g.Text2ImagePipeline(M,"CPU"); q=p1.generate(base(n),**k)
    else: p2=p2 or g.Image2ImagePipeline(M,"CPU"); q=p2.generate(ubah(n,e),ov.Tensor(np.array(Image.open(D+"neutral.jpg").convert("RGB"))[None]),**k)
    Image.fromarray(q.data[0]).save(D+(e or "neutral")+".jpg",quality=95); print(n,e or "neutral",round(time.time()-t),"s",flush=True)
