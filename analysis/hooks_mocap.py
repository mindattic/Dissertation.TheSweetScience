"""Hooks in the motion capture, found by a rule made for hooks: python hooks_mocap.py <bvh folder> <out csv>
A hook here: the fist's speed relative to the hips peaks above 3 m/s while moving inwards across the line to the
target (more than 0.7 of its horizontal direction), the elbow bent 50-130 degrees and never straighter than 140 in the next 0.15 s, the elbow no more than 20 cm below the
shoulder and the fist at least 25 cm in front of the hips. The target's direction is taken from where the head faces. "Contact" is the moment the
fist crosses the body's midline plane or, failing that, 1.2 x the time of the peak; both are proxies, since nothing is hit."""
import sys,glob,os,csv,numpy as np
from mocap_study import *
rows=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.bvh')):
    J,W=fk(f); J={k:lp(v) for k,v in J.items()}; T=len(J['Hips']); n=os.path.basename(f)[:-4]
    com=sum(m*(J[a]+(J[b]-J[a])*r) for a,b,m,r in SEG)/sum(s[2] for s in SEG); up=np.array([0,1.,0])
    ln=lambda a,b:J[b]-J[a]; yaw=lambda v:np.unwrap(np.arctan2(-v[:,2],v[:,0])); yh=yaw(ln('LeftUpLeg','RightUpLeg')); yc=yaw(ln('LeftArm','RightArm'))
    ft={s:np.unwrap(np.arctan2(-(J[s+'ToeBase']-J[s+'Foot'])[:,2],(J[s+'ToeBase']-J[s+'Foot'])[:,0])) for s in('Left','Right')}; q=lambda v:v/nrm(v)
    for s in('Left','Right'):
        o='Right' if s=='Left' else 'Left'; H,E,S=J[s+'Hand'],J[s+'ForeArm'],J[s+'Arm']; v=d1(H-J['Hips']); sp=nrm(v); sg=-1 if s=='Left' else 1
        bend=np.degrees(np.arccos(np.clip(np.sum((S-E)*(H-E),1)/nrm(S-E)/nrm(H-E),-1,1)))
        for i in range(70,T-70):
            if sp[i]<3 or sp[i]<sp[i-24:i+25].max(): continue
            r=q((J['RightArm'][i]-J['LeftArm'][i])*[1,0,1])         # boxer's right at that moment
            # the target's direction: where the head faces, averaged over 0.6 s
            hd=(W['Head'][i-36:i+37]@np.array([0,0,1.])).mean(0); fw=q(hd*[1,0,1]); rr=np.cross(fw,up); side=v[i]@rr*sg*-1; h=nrm(v[i]*[1,0,1]); inn=v[i]@rr*(1 if s=='Left' else -1)
            if inn<.7*h or abs(v[i][1])>.6*sp[i] or not 50<bend[i]<130 or bend[i:i+19].max()>140 or J[s+'ForeArm'][i,1]<J[s+'Arm'][i,1]-.2 or (H[i]-J['Hips'][i])@fw<.25: continue
            lead='Left' if (J['LeftFoot'][i]-J['RightFoot'][i])@fw>0 else 'Right'
            b=i
            while b>i-48 and sp[b]>1: b-=1
            mid=(H-(J['LeftArm']+J['RightArm'])/2)@rr*(1 if s=='Left' else -1); c=i
            while c<i+20 and mid[c]<0: c+=1
            w=slice(max(0,i-42),i+9); t=lambda x:(int(np.argmax(x[w]))-42)/120*1000; sl=lambda k:np.degrees(np.arctan2((H-E)[k,1],nrm((H-E)[k]*[1,0,1])))
            lo=max(0,i-60); load=lo+int(np.argmin((sg*yc)[lo:i+1])); hl=lo+int(np.argmin((sg*yh)[lo:i+1])); a=lead; z='Right' if a=='Left' else 'Left'; ax=(J[a+'Foot'][c]-J[z+'Foot'][c])*[1,0,1]
            cf=lambda k:float((com[k]-J[z+'Foot'][k])@ax/(ax@ax)); piv=lambda x:float(np.degrees((sg*ft[x])[c]-(sg*ft[x])[load]))
            pt=lambda x:(lambda u:(int(np.argmax(u))-30)/120*1000)((sg*d1(ft[x]))[i-30:i+31])
            rows.append(dict(take=n,t=round(i/120,2),hand='lead' if s==lead else 'rear',side=s,speed=sp[i],bend_load=bend[load],bend_peak=bend[i],bend_contact=bend[c],elbow_minus_fist=E[c,1]-H[c,1],elbow_minus_shoulder=E[c,1]-S[c,1],fist_minus_shoulder=H[c,1]-S[c,1],slope_contact=sl(c),slope_load=sl(load),
              chest_turn=np.degrees((sg*yc)[c]-(sg*yc)[load]),hip_turn=np.degrees((sg*yh)[c]-(sg*yh)[hl]),load_to_contact_ms=(c-load)/.12,lead_pivot=piv(a),rear_pivot=piv(z),lead_pivot_t=pt(a),rear_pivot_t=pt(z),com_load=cf(load),com_contact=cf(c),t_hip=t(sg*d1(yh)),t_chest=t(sg*d1(yc)),contact_after_peak_ms=(c-i)/.12))
with open(sys.argv[2],'w',newline='') as fh:
    w=csv.DictWriter(fh,rows[0].keys()); w.writeheader(); [w.writerow({k:v if isinstance(v,str) else round(float(v),3) for k,v in r.items()}) for r in rows]
for h in('lead','rear'):
    R=[r for r in rows if r['hand']==h]; print(h,len(R),{t:sum(r['take']==t for r in R) for t in sorted({r['take'] for r in R})})
    for k in list(rows[0])[4:]: x=np.array([r[k] for r in R]); print('   %-22s %8.2f [%.2f, %.2f]'%(k,*np.percentile(x,[50,25,75]))) if len(x) else 0
for r in rows: print({k:(v if isinstance(v,str) else round(float(v),2)) for k,v in r.items() if k in('take','t','hand','side','speed','bend_contact','chest_turn','hip_turn','elbow_minus_shoulder')})
