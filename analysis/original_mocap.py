import numpy as np,sys,glob,os,json
def load(p):
    t=open(p).read().split('MOTION'); names=[];par=[];off=[];ch=[];st=[];n=-1;end=False
    for l in t[0].splitlines():
        w=l.split()
        if not w: continue
        if w[0] in('ROOT','JOINT'): names.append(w[1]);par.append(st[-1] if st else -1);n=len(names)-1;end=False
        elif w[0]=='End': end=True
        elif w[0]=='{': st.append(-9 if end else n)
        elif w[0]=='}': 
            if st.pop()==-9: end=False
        elif w[0]=='OFFSET' and not end: off.append([float(x) for x in w[1:4]])
        elif w[0]=='CHANNELS': ch.append(int(w[1]))
    m=t[1].split('\n'); d=np.array([[float(x) for x in r.split()] for r in m[3:] if r.strip()]); return names,par,np.array(off),ch,d
def R(ax,a):
    c,s=np.cos(a),np.sin(a);o=np.zeros_like(a);i=np.ones_like(a)
    M={'x':[[i,o,o],[o,c,-s],[o,s,c]],'y':[[c,o,s],[o,i,o],[-s,o,c]],'z':[[c,-s,o],[s,c,o],[o,o,i]]}[ax]
    return np.moveaxis(np.array(M),2,0)
def fk(p):
    N,P,O,C,d=load(p); d=d[1:]; k=0;W=[];X=[]
    for j in range(len(N)):
        if C[j]==6: t=d[:,k:k+3];k+=3
        else: t=None
        a=np.radians(d[:,k:k+3]);k+=3
        r=R('z',a[:,0])@R('y',a[:,1])@R('x',a[:,2])
        if P[j]<0: W.append(r);X.append(t)
        else: X.append(X[P[j]]+(W[P[j]]@O[j]));W.append(W[P[j]]@r)
    return {n:x for n,x in zip(N,X)}
def sm(x,w=7):
    k=np.hanning(w+2)[1:-1];k/=k.sum(); return np.apply_along_axis(lambda v:np.convolve(np.pad(v,w//2,mode='edge'),k,'valid'),0,x)
wrap=lambda a:(a+np.pi)%(2*np.pi)-np.pi
allp=[];stand=[]
for f in sorted(glob.glob(sys.argv[1]+'/*.bvh')):
    J={k:sm(v) for k,v in fk(f).items()}; F=120.
    leg=np.mean(np.linalg.norm(J['LeftUpLeg']-J['LeftLeg'],axis=1)+np.linalg.norm(J['LeftLeg']-J['LeftFoot'],axis=1))
    arm=np.mean(np.linalg.norm(J['LeftArm']-J['LeftForeArm'],axis=1)+np.linalg.norm(J['LeftForeArm']-J['LeftHand'],axis=1))
    for k in J: J[k]=J[k]/leg
    arm/=leg; fl=np.percentile(np.minimum(J['LeftFoot'][:,1],J['RightFoot'][:,1]),5)
    yaw=lambda a,b:np.unwrap(np.arctan2(-(b-a)[:,2],(b-a)[:,0]))   # heading of right->: line from left to right
    hip=yaw(J['LeftUpLeg'],J['RightUpLeg']);che=yaw(J['LeftArm'],J['RightArm'])
    hv=np.gradient(hip)*F;cv=np.gradient(che)*F
    ps=[]
    for s in('Left','Right'):
        sh,h,el=J[s+'Arm'],J[s+'Hand'],J[s+'ForeArm']; e=np.linalg.norm(h-sh,axis=1)/arm; v=np.linalg.norm(np.gradient(h-J['Hips'],axis=0),axis=1)*F
        i=1
        while i<len(v)-60:
            if v[i]>4.5 and v[i]==v[max(0,i-20):i+21].max() and i>50:
                j=i+int(np.argmax(e[i:i+22])); d=(h-J['Hips'])[j]-(h-J['Hips'])[max(0,j-30)]
                out=(h-J['Hips'])[j]; ps.append((s,i,j,e[j],v[i],d)); i+=30
            i+=1
    # facing at a punch: from pelvis to the fist at the end of it, flat
    for s,i,j,e,v,d in ps:
        out=J[s+'Hand'][j]-J['Spine1'][j]; out[1]=0; 
        if np.linalg.norm(out)<.35: continue
        fw=out/np.linalg.norm(out); face=np.arctan2(fw[0],fw[2]); rt=np.array([-fw[2],0,fw[0]])*-1
        rt=np.cross([0,1,0],fw)*1.0   # to the left of fw? sign checked by feet below
        a=J['LeftFoot'][j]-J['RightFoot'][j]; lead='Left' if a@fw>0 else 'Right'
        w0,w1=max(0,i-48),min(len(che)-1,j+48)
        sg=1 if s=='Left' else -1
        dv=(J[s+'Hand'][j]-J[s+'Hand'][i-6]); up=dv[1]/np.linalg.norm(dv); side=abs(dv@rt)/np.linalg.norm(dv)
        kind='upper' if up>.6 else 'hook' if side>.65 else 'straight'
        pc=che[w0:j+1];ph=hip[w0:j+1]; 
        turnc=np.degrees(max(abs(che[j+6]-pc.min()),abs(che[j+6]-pc.max()))) if j+6<len(che) else 0
        turnh=np.degrees(max(abs(hip[j+6]-ph.min()),abs(hip[j+6]-ph.max()))) if j+6<len(che) else 0
        q=slice(max(0,i-30),i+8); th=(np.argmax(abs(hv[q]))+q.start-i)/F*1000; tc=(np.argmax(abs(cv[q]))+q.start-i)/F*1000
        o='Right' if s=='Left' else 'Left'
        gh=np.linalg.norm(J[o+'Hand'][j]-J['Head'][j]); back=J[lead+'Foot'][j]*0; r='Right' if lead=='Left' else 'Left'
        com=J['Hips'][j]; base=(J['LeftFoot']+J['RightFoot'])[j]/2; com0=J['Hips'][max(0,i-40)];
        dist=np.linalg.norm(J[s+'Hand']-J[s+'Arm'],axis=1)/arm; k=j
        while k<len(dist)-1 and k<j+90 and dist[k]>.65: k+=1
        b=i
        while b>i-60 and np.linalg.norm((J[s+'Hand']-J['Hips'])[b]-(J[s+'Hand']-J['Hips'])[b-1])*F>1.0: b-=1
        allp.append(dict(f=os.path.basename(f),hand='lead' if s==lead else 'rear',kind=kind,ext=e,v=v,chest=turnc,hip=turnh,tHip=th,tChest=tc,guard=gh,out=(j-b)/F*1000,back=(k-j)/F*1000,fwd=(com-com0)@fw,heel=(J[r+'Foot'][j][1]-fl),headfwd=((J['Head']-J['Hips'])[j]@fw),drop=com[1]-np.median(J['Hips'][:,1]),
          headside=np.linalg.norm(np.cross((J['Head'][j]-J['Head'][max(0,i-30)])*[1,0,1],fw))))
    # guard: slow hands
    vL=np.linalg.norm(np.gradient(J['LeftHand']-J['Hips'],axis=0),axis=1)*F;vR=np.linalg.norm(np.gradient(J['RightHand']-J['Hips'],axis=0),axis=1)*F
    up=(J['LeftHand'][:,1]>J['Spine1'][:,1])&(J['RightHand'][:,1]>J['Spine1'][:,1])&(vL<1.5)&(vR<1.5)
    if up.sum()>50:
        g=np.where(up)[0]; a=(J['LeftFoot']-J['RightFoot'])[g]; hy=J['Hips'][:,1]-fl; x=hy-np.convolve(np.pad(hy,60,mode='edge'),np.ones(121)/121,'valid'); sp=abs(np.fft.rfft(x*np.hanning(len(x))));fr=np.fft.rfftfreq(len(x),1/F);m=(fr>.6)&(fr<5)
        cy=che[g]; tr=J['Neck'][g]-J['Hips'][g]
        stand.append(dict(f=os.path.basename(f),n=len(g),feet=np.median(np.linalg.norm(a[:,[0,2]],axis=1)),hips=np.median(hy[g])/ (1+0),hipstraight=np.percentile(hy,99),lean=np.degrees(np.median(np.arctan2(np.linalg.norm(tr[:,[0,2]],axis=1),tr[:,1]))),bounceHz=fr[m][np.argmax(sp[m])],bounce=np.std(x)*1.414,
          fistL=np.median(J['LeftHand'][g][:,1]-J['Head'][g][:,1]),fistR=np.median(J['RightHand'][g][:,1]-J['Head'][g][:,1]), apart=np.median(np.linalg.norm((J['LeftHand']-J['RightHand'])[g],axis=1)),
          blade=np.degrees(np.median(abs(wrap(np.arctan2(a[:,0],a[:,2])-(cy+np.pi/2)))))))
for s in stand: print({k:(round(float(v),3) if not isinstance(v,str) else v) for k,v in s.items()})
print(len(allp),'punches')
for h in('lead','rear'):
    for k in('straight','hook','upper'):
        P=[p for p in allp if p['hand']==h and p['kind']==k and p['v']>5]
        if len(P)>2: print(h,k,len(P),{q:[round(float(x),2) for x in np.percentile([p[q] for p in P],[25,50,75])] for q in('ext','v','chest','hip','tHip','tChest','guard','out','back','fwd','heel','drop','headside')})
json.dump(allp,open(os.path.dirname(os.path.abspath(sys.argv[0]))+'/punches.json','w'),default=float)
