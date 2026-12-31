"""Audit of the first timing script: does 'the hips peak 83-100 ms before the fist' survive a control for the search window?
Usage: python audit_timing.py <folder of bvh files>. Loads the first script's own kinematics so only the timing rule differs."""
import sys,glob,os,numpy as np
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'original_mocap.py')).read().split("allp=[]")[0]
exec(src)
F=120.; rng=np.random.default_rng(1); P=[]; null={}
wins=[(-30,8),(-45,8),(-60,8),(-60,20),(-24,12)]
for f in sorted(glob.glob(sys.argv[1]+'/*.bvh')):
    J={k:sm(v) for k,v in fk(f).items()}
    leg=np.mean(np.linalg.norm(J['LeftUpLeg']-J['LeftLeg'],axis=1)+np.linalg.norm(J['LeftLeg']-J['LeftFoot'],axis=1))
    for k in J: J[k]=J[k]/leg
    arm=np.mean(np.linalg.norm(J['LeftArm']-J['LeftForeArm'],axis=1)+np.linalg.norm(J['LeftForeArm']-J['LeftHand'],axis=1))
    yaw=lambda a,b:np.unwrap(np.arctan2(-(b-a)[:,2],(b-a)[:,0]))
    hv=np.gradient(yaw(J['LeftUpLeg'],J['RightUpLeg']))*F; cv=np.gradient(yaw(J['LeftArm'],J['RightArm']))*F
    for s in('Left','Right'):
        h=J[s+'Hand']; sh=J[s+'Arm']; e=np.linalg.norm(h-sh,axis=1)/arm; ev=np.gradient(e)*F
        rel=h-J['Hips']; v=np.linalg.norm(np.gradient(rel,axis=0),axis=1)*F; i=1
        rad=np.sum(np.gradient(h-sh,axis=0)*(h-sh),axis=1)
        while i<len(v)-60:
            if v[i]>4.5 and v[i]==v[max(0,i-20):i+21].max() and i>65:
                sg=-1 if s=='Left' else 1   # turn that brings this shoulder forward
                r=dict(f=os.path.basename(f),s=s,i=i,ev=ev[i],v=v[i])
                for w in wins:
                    q=slice(i+w[0],i+w[1])
                    for n,x in(('hip',hv),('chest',cv)):
                        r[n,'abs',w]=(np.argmax(abs(x[q]))+w[0])/F*1000; k=np.argmax(sg*x[q])
                        r[n,'signed',w]=(k+w[0])/F*1000; r[n,'agree',w]=np.sign(x[q][np.argmax(abs(x[q]))])==sg
                        r[n,'edge',w]=np.argmax(abs(x[q])) in(0,w[1]-w[0]-1)
                P.append(r); i+=30
            i+=1
    for w in wins:
        for n,x in(('hip',hv),('chest',cv)):
            c=rng.integers(70,len(x)-70,400); null.setdefault((n,w),[]).extend([(np.argmax(abs(x[k+w[0]:k+w[1]]))+w[0])/F*1000 for k in c])
print(len(P),'peaks; on the way out (arm lengthening):',sum(p['ev']>0 for p in P),'; on the way back:',sum(p['ev']<=0 for p in P))
q=lambda a:np.round(np.percentile(a,[25,50,75]),0)
for w in wins:
    print('\nwindow',[round(x/F*1000) for x in w])
    for n in('hip','chest'):
        for lab,S in(('all',P),('outward only',[p for p in P if p['ev']>0]),('return',[p for p in P if p['ev']<=0])):
            if S: print(f'  {n:5} {lab:12} n={len(S)} abs',q([p[n,"abs",w] for p in S]),'signed',q([p[n,"signed",w] for p in S]),'dir agrees %.2f edge %.2f'%(np.mean([p[n,"agree",w] for p in S]),np.mean([p[n,"edge",w] for p in S])))
        print('       random moments:',q(null[n,w]))
