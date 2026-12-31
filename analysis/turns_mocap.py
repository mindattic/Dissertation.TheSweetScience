"""Hip turn, chest turn, foot pivot and weight shift for every classified punch: python turns_mocap.py <bvh folder> <punch csv> <out json>
Load = where chest (or hips) is turned farthest away in the 0.5 s before the fist's peak speed; end = the arm's full extension proxy, 50 ms after that peak.
Feet: heading of ankle-to-toe-base seen from above, positive = turning the way the punch turns."""
import sys,csv,json,glob,os,numpy as np
from mocap_study import *
R=list(csv.DictReader(open(sys.argv[2]))); C={}; out={}
for f in glob.glob(sys.argv[1]+'/*.bvh'): J,W=fk(f); C[os.path.basename(f)[:-4]]={k:lp(v) for k,v in J.items()}
A={}
for r in R:
    J=C[r['take']]; i=int(float(r['frame'])); s=r['side']; sg=-1 if s=='Left' else 1; e=i+6; lo=i-60
    ya=lambda a,b:sg*np.unwrap(np.arctan2(-(J[b]-J[a])[:,2],(J[b]-J[a])[:,0])); h,c=ya('LeftUpLeg','RightUpLeg'),ya('LeftArm','RightArm')
    lead=s if r['hand']=='lead' else('Right' if s=='Left' else 'Left'); rear='Right' if lead=='Left' else 'Left'
    com=sum(m*(J[a]+(J[b]-J[a])*q) for a,b,m,q in SEG)/sum(z[2] for z in SEG); L=lo+int(np.argmin(c[lo:i+1])); H=lo+int(np.argmin(h[lo:i+1]))
    cf=lambda k:(lambda ax:float((com[k]-J[rear+'Foot'][k])@ax/(ax@ax)))((J[lead+'Foot'][k]-J[rear+'Foot'][k])*[1,0,1])
    fy=lambda x:sg*np.unwrap(np.arctan2(-(J[x+'ToeBase']-J[x+'Foot'])[:,2],(J[x+'ToeBase']-J[x+'Foot'])[:,0])); fl,fr=fy(lead),fy(rear); pk=lambda v:(int(np.argmax(d1(v)[i-42:i+13]))-42)/.12
    S,E,Hd=J[s+'Arm'],J[s+'ForeArm'],J[s+'Hand']; bend=lambda k:float(np.degrees(np.arccos((S-E)[k]@(Hd-E)[k]/nrm((S-E)[k])/nrm((Hd-E)[k]))))
    A.setdefault(r['hand']+' '+r['kind'],[]).append(dict(chest_turn=np.degrees(c[e]-c[L]),hip_turn=np.degrees(h[e]-h[H]),lead_foot=np.degrees(fl[e]-fl[L]),rear_foot=np.degrees(fr[e]-fr[L]),lead_foot_peak_ms=pk(fl),rear_foot_peak_ms=pk(fr),weight_load=cf(L),weight_end=cf(e),bend_load=bend(L),bend_peak=bend(i),bend_end=bend(e),load_to_peak_ms=(i-L)/.12,elbow_below_shoulder_end=float(S[e,1]-E[e,1]),elbow_below_fist_end=float(Hd[e,1]-E[e,1])))
for k,v in A.items():
    out[k]=dict(n=len(v),**{q:[round(float(x),3) for x in np.percentile([z[q] for z in v],[50,25,75])] for q in v[0]}); print(k,len(v)); [print('  ',q,x) for q,x in out[k].items() if q!='n']
json.dump(out,open(sys.argv[3],'w'),indent=1)
