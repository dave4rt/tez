# finds the points of the face on the pictures of a new person: python3 tools/npc_titik.py foto/npc/<name>  -> titik.json (pip install mediapipe, needs Python 3.12 or older)
import sys,json,glob,os,cv2,mediapipe as mp
M=mp.solutions.face_mesh.FaceMesh(static_image_mode=True,refine_landmarks=True,max_num_faces=1,min_detection_confidence=.2)
K={"eyeL":468,"eyeR":473,"nose":4,"lipT":0,"lip":13,"lipB":17,"chin":152,"wL":127,"wR":356}   # 468 and 473: middle of the iris
for d in sys.argv[1:]:
    o={}
    for f in sorted(glob.glob(d+"/*.jpg")):
        im=cv2.imread(f); r=M.process(im[...,::-1]); 
        if not r.multi_face_landmarks: print("no face:",f); continue
        q=r.multi_face_landmarks[0].landmark; o[os.path.basename(f)[:-4]]={k:[round(q[i].x*im.shape[1],1),round(q[i].y*im.shape[0],1)] for k,i in K.items()}
    json.dump(o,open(d+"/titik.json","w"),indent=1); print(d,list(o))
