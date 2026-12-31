# joint tracks of the running horse (vertex animation) -> bone directions per phase, smoothed over the cycle, for the tack horse. axes out: x lateral(left+), f forward, z up
import numpy as np, json
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra, connected_components
d=np.load("lari_b7421fcc.npz"); P,T=d["P"].astype(float),d["tri"]; n=P.shape[1]; s=1.5/16
# weld doubles
_,inv=np.unique(np.round(P[0],3),axis=0,return_inverse=True); inv=inv.ravel(); N=inv.max()+1; first=np.zeros(N,int); first[inv]=np.arange(n); Q=P[:,first]; F=inv[T]
E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); L=np.linalg.norm(Q[0][E[:,0]]-Q[0][E[:,1]],axis=1)+1e-6; G=coo_matrix((L,(E[:,0],E[:,1])),shape=(N,N)).tocsr(); G=G.maximum(G.T)
nc,lab=connected_components(G); big=np.argmax(np.bincount(lab)); print("bagian",np.bincount(lab)[:12]); body=lab==big
# hoof seeds: lowest vertex of each quadrant at any frame, using geodesic extremes
q=Q[0]; trunk=np.where(body&(abs(q[:,0]-0)<1)&(q[:,2]>15))[0][:1]; g0=dijkstra(G,indices=trunk[0]); 
def seed(front,left):
    m=body&((q[:,0]>-3) if front else (q[:,0]<-6))&((q[:,1]>0) if left else (q[:,1]<0))&(q[:,2]<8); i=np.where(m)[0]; return i[np.argmax(np.where(np.isfinite(g0[i]),g0[i],-1))]
J={}
for nm,fr,le in(("FL",1,1),("FR",1,0),("HL",0,1),("HR",0,0)):
    k=seed(fr,le); g=dijkstra(G,indices=k); print(nm,q[k].round(1))
    def ring(a,b): m=body&(g>=a)&(g<b); return Q[:,m].mean(1)
    prof=[ring(x,x+.6) for x in np.arange(0,13,.5)]; J[nm]=np.array(prof)  # rings x frames x 3
np.save("cincin.npy",J,allow_pickle=True)
for nm in J: print(nm,[tuple(r[0][[0,2]].round(1)) for r in J[nm]])
# trunk, neck, head as rigid pieces
def rigid(m):
    A=Q[:,m]; c=A.mean(1); R=[]; ref=A[0]-c[0]
    for t in range(len(A)): U,_,V=np.linalg.svd(ref.T@(A[t]-c[t])); D=np.diag([1,1,np.sign(np.linalg.det(V.T@U.T))]); R.append(V.T@D@U.T)
    return c,np.array(R)
for nm,m in(("badan",body&(q[:,0]>-4)&(q[:,0]<1)&(q[:,2]>11)),("pinggul",body&(q[:,0]<-5)&(q[:,0]>-8)&(q[:,2]>13)),("leher",body&(q[:,0]>6)&(q[:,0]<9)),("kepala",lab>=0) ):
    if nm=="kepala": m=body&(q[:,0]>12)
    c,R=rigid(m); pit=np.degrees(np.arctan2(R[:,2,0],R[:,0,0])); print(nm,m.sum(),"pitch",pit[::2].round(1),"z",c[::2,2].round(2),"x",np.diff(c[:,0]).round(1)[::3])
# ---- directions
def pt(nm,i): return J[nm][i:i+2].mean(0)   # frames x 3
cb,Rb=rigid(body&(q[:,0]>-4)&(q[:,0]<1)&(q[:,2]>11)); cp,Rp=rigid(body&(q[:,0]<-5)&(q[:,0]>-8)&(q[:,2]>13)); cs,Rs=rigid(body&(q[:,0]>3)&(q[:,0]<5.5)&(q[:,2]>12))
at=lambda c,R,p:np.array([c[t]+R[t]@(np.array(p)-c[0]) for t in range(len(c))])
D={}
for sd,y in(("L",1),("R",-1)):
    sh=at(cs,Rs,(5.6,1.0*y,11.6)); hp=at(cp,Rp,(-6.2,1.1*y,13.6)); F="F"+sd; H="H"+sd
    c=[sh,pt(F,18),pt(F,11),pt(F,3),pt(F,0)]; h=[hp,pt(H,20),pt(H,12),pt(H,3),pt(H,0)]
    for k in range(4): D[f"{F}{k}"]=c[k+1]-c[k]; D[f"{H}{k}"]=h[k+1]-h[k]
D={k:v/np.linalg.norm(v,axis=1,keepdims=True) for k,v in D.items()}
def pit(m): c,R=rigid(m); return np.arctan2(R[:,2,0],R[:,0,0])
S={"badan":np.arctan2(Rb[:,2,0],Rb[:,0,0]),"pinggul":np.arctan2(Rp[:,2,0],Rp[:,0,0]),"dada":np.arctan2(Rs[:,2,0],Rs[:,0,0]),"leher":pit(body&(q[:,0]>6)&(q[:,0]<9)),"kepala":pit(body&(q[:,0]>12)),"z":cb[:,2]*s}
xs=cb[:,0]; tt=np.arange(P.shape[0]); K=4
def fit(y,per): B=np.column_stack([np.ones(len(tt))]+[f(2*np.pi*k*tt/per) for k in range(1,K+1) for f in(np.cos,np.sin)]); c,_,_,_=np.linalg.lstsq(B,y,rcond=None); return c,((B@c-y)**2).sum()
best=min(np.arange(10,14,.05),key=lambda p:sum(fit(v,p)[1].sum() if False else ((fit(v,p)[1])) for v in D.values())); v=np.polyfit(tt,xs,1)[0]*s; print("periode",best,"langkah m",v*best,"m/s",v*24)
out={"langkah":float(v*best),"perioda_s":float(best/24),"arah":{k:fit(v,best)[0].round(4).tolist() for k,v in D.items()},"sudut":{k:fit(v,best)[0].round(4).tolist() for k,v in S.items()}}
json.dump(out,open("lari.json","w")); print({k:v for k,v in out["sudut"].items()}); print("sisa",{k:round(float(np.sqrt(fit(v,best)[1]/len(tt))),3) for k,v in D.items()})
for k in("FL0","FL1","FL2","FL3","HL0","HL1","HL2","HL3"): print(k,[tuple(D[k][t][[0,2]].round(2)) for t in range(0,12,3)])
