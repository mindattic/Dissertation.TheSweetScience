"""Draws the motion capture as a shaded mannequin seen by a level camera, so the pose estimator itself can be tested against known joints.
python render_figure.py <bvh folder> <out folder> [offsets in degrees]. Writes <take>_<offset>.mp4 at 24 frames a second with half-frame shutter blur, grain
and film-like contrast, and <take>_<offset>.npz with the true keypoints and the frame times."""
import sys,os,glob,cv2,numpy as np
from skeleton2d import *; from validate_projection_util import facing
rng=np.random.default_rng(5); W,H=720,540
BONES=[(11,13,.085),(13,15,.06),(12,14,.085),(14,16,.06),(15,20,.04),(16,21,.04),(5,7,.055),(7,9,.045),(6,8,.055),(8,10,.045)]
def draw(P,d,sc):
    im=np.full((H,W,3),(48,48,48),np.float32); im[int(H*.80):]=170
    items=[]
    for a,b,r in BONES: items.append(((d[a]+d[b])/2,'c',a,b,r))
    items+=[((d[5]+d[6]+d[11]+d[12])/4,'t',0,0,0),(d[[0,3,4]].mean(),'h',0,0,0),(d[9]+.03,'g',9,7,0),(d[10]+.03,'g',10,8,0)]
    for z,t,a,b,r in sorted(items):
        if t=='c':
            col=60 if (a in(11,12)) else 190
            for q in(1.,.8,.55,.3): cv2.line(im,tuple(np.int32(P[a]*8)),tuple(np.int32(P[b]*8)),(col*(1.25-.55*q),)*3,max(1,int(2*r*sc*q)),cv2.LINE_AA,3)
        elif t=='t':
            hw=.10*sc; sh=P[[5,6]]; hp=P[[11,12]]; q=np.concatenate([sh+[[-.05*sc,-.04*sc]],sh+[[.05*sc,-.04*sc]],hp+[[-hw,.03*sc]],hp+[[hw,.03*sc]],((sh.mean(0)+hp.mean(0))/2+np.array([[-hw,0],[hw,0]]))])
            cv2.fillConvexPoly(im,cv2.convexHull(np.float32(q)).astype(np.int32),(185,)*3,cv2.LINE_AA)
            w=np.concatenate([hp+[[-hw,-.06*sc]],hp+[[hw,-.06*sc]],hp+[[-hw,.12*sc]],hp+[[hw,.12*sc]]]); cv2.fillConvexPoly(im,cv2.convexHull(np.float32(w)).astype(np.int32),(55,)*3,cv2.LINE_AA)
            n=(sh.mean(0)); cv2.line(im,tuple(np.int32(n)),tuple(np.int32(P[[3,4]].mean(0))),(170,)*3,int(.11*sc),cv2.LINE_AA)
        elif t=='h':
            c=P[[0,3,4,17]].mean(0); cv2.ellipse(im,tuple(np.int32(c)),(int(.085*sc),int(.12*sc)),0,0,360,(200,)*3,-1,cv2.LINE_AA)
            cv2.ellipse(im,tuple(np.int32(c-[0,.05*sc])),(int(.088*sc),int(.08*sc)),0,180,360,(35,)*3,-1,cv2.LINE_AA)
            if d[0]>d[[3,4]].mean()-.06:
                for e in(1,2): cv2.circle(im,tuple(np.int32(P[e])),max(1,int(.012*sc)),(40,)*3,-1,cv2.LINE_AA)
                cv2.circle(im,tuple(np.int32(P[0])),max(1,int(.018*sc)),(140,)*3,-1,cv2.LINE_AA)
        else:
            v=P[a]-P[b]; c=P[a]+v/(np.linalg.norm(v)+1e-6)*.07*sc; cv2.circle(im,tuple(np.int32(c)),int(.085*sc),(45,)*3,-1,cv2.LINE_AA); cv2.circle(im,tuple(np.int32(c-[.02*sc]*2)),int(.03*sc),(90,)*3,-1,cv2.LINE_AA)
    return im
if __name__=='__main__':
    out=sys.argv[2]; os.makedirs(out,exist_ok=True)
    for f in sorted(glob.glob(sys.argv[1]+'/*.bvh')):
        n=os.path.basename(f)[:-4]; X=body(f)
        for off in [int(v) for v in sys.argv[3:]] or [0,45]:
            sc=210.; P,d=project(X,facing(X)-np.pi/2+np.radians(off),scale=sc,cx=W/2,cy=H*.48); vw=cv2.VideoWriter(f'{out}/{n}_{off}.mp4',cv2.VideoWriter_fourcc(*'mp4v'),24,(W,H)); ts=np.arange(0,len(P)-3,5); K=[]
            for t in ts:
                im=(draw(P[t],d[t],sc)+draw(P[t+1],d[t+1],sc)+draw(P[t+2],d[t+2],sc))/3; K.append(P[t:t+3].mean(0)); im=cv2.GaussianBlur(im,(0,0),1.1)+rng.normal(size=(H,W,1))*9; vw.write(np.uint8(np.clip((im-20)*1.15,0,255)))
            vw.release(); np.savez(f'{out}/{n}_{off}.npz',k=np.array(K),frame=ts); print(n,off,len(ts))
