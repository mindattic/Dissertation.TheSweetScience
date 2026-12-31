"""Pose estimation over a clip. python pose.py <clip> <out.npz> [start_s end_s]
RTMPose-x (Halpe 26 keypoints, 384x288) on YOLOX-x person boxes, both through rtmlib. Keeps the six tallest people per frame,
with the median grey level inside the trunks and the torso (used only to tell which boxer is which) and each frame's
difference from the one before (used to find frames repeated by the transfer from film)."""
import sys,os,cv2,numpy as np,time
from rtmlib import BodyWithFeet
from rtmlib.tools.base import RTMLIB_SETTINGS; RTMLIB_SETTINGS['onnxruntime']['cuda']='DmlExecutionProvider'
clip,out=sys.argv[1:3]; t0,t1=(float(sys.argv[3]),float(sys.argv[4])) if len(sys.argv)>4 else (0,1e9)
M=BodyWithFeet(mode='performance',to_openpose=False,backend='onnxruntime',device=os.environ.get('POSE_DEVICE','cuda'))
c=cv2.VideoCapture(clip); fps=c.get(cv2.CAP_PROP_FPS); n=0; K=[];S=[];G=[];D=[];T=[]; prev=None; st=time.time()
def grey(g,q):
    m=np.zeros(g.shape,np.uint8); cv2.fillConvexPoly(m,cv2.convexHull(q.astype(np.int32)),1); v=g[m>0]; return float(np.median(v)) if len(v)>8 else np.nan
while True:
    ok,f=c.read()
    if not ok or n/fps>t1: break
    t=n/fps; n+=1
    if t<t0: continue
    g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY); sm=cv2.resize(g,(160,120)).astype(np.float32); D.append(np.nan if prev is None else float(np.abs(sm-prev).mean())); prev=sm; T.append(t)
    k,s=M(f); k=np.asarray(k,np.float32).reshape(-1,26,2); s=np.asarray(s,np.float32).reshape(-1,26)
    h=np.ptp(k[:,:,1],axis=1) if len(k) else np.zeros(0); o=np.argsort(-h)[:6]; kk=np.full((6,26,2),np.nan,np.float32); ss=np.zeros((6,26),np.float32); gg=np.full((6,2),np.nan,np.float32)
    for a,b in enumerate(o):
        kk[a]=k[b]; ss[a]=s[b]; p=k[b]; hip=p[[11,12]]; kn=p[[13,14]]; sh=p[[5,6]]
        gg[a]=[grey(g,np.r_[hip*.8+kn*.2,hip*.45+kn*.55]),grey(g,np.r_[sh*.75+hip*.25,sh*.3+hip*.7])]
    K.append(kk);S.append(ss);G.append(gg)
    if len(T)%500==0: print(f'{t:.0f}s {len(T)/(time.time()-st):.1f} fps',flush=True)
np.savez_compressed(out,k=np.array(K),s=np.array(S),g=np.array(G),d=np.array(D),t=np.array(T),fps=fps); print(out,len(T))
