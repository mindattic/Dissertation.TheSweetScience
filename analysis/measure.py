"""Measures punches from a 2D skeleton track (Halpe 26 order), the same code for projected motion capture, rendered figures and film."""
import numpy as np
NOSE,LSH,RSH,LEL,REL,LWR,RWR,LHI,RHI,LKN,RKN,LAN,RAN=0,5,6,7,8,9,10,11,12,13,14,15,16
MASS=[(LHI,LKN,.1,.433),(RHI,RKN,.1,.433),(LKN,LAN,.061,.5),(RKN,RAN,.061,.5),(LSH,LEL,.028,.436),(RSH,REL,.028,.436),(LEL,LWR,.022,.682),(REL,RWR,.022,.682)]
nrm=lambda a:np.linalg.norm(a,axis=-1)
def smooth(x,fps):
    n=max(1,int(round(fps/28))); y=x
    for _ in range(n*n): y=np.concatenate([y[:1],(y[:-2]+2*y[1:-1]+y[2:])/4,y[-1:]])
    return y
def com(k):
    ms=(k[:,LSH]+k[:,RSH])/2; mh=(k[:,LHI]+k[:,RHI])/2; c=.497*(ms*.5+mh*.5)+.081*(ms+(k[:,NOSE]-ms)*.9); m=.578
    for a,b,w,r in MASS: c=c+w*(k[:,a]+(k[:,b]-k[:,a])*r); m+=w
    return c/m
def punches(k,s,fps,vmin=5.,conf=.4):
    """k (T,26,2) pixels, s (T,26). fps: frames per second of real motion. Returns a list of dicts, and the between-punch readiness."""
    k=smooth(np.asarray(k,float),fps); T=len(k); out=[]
    if T<12: return out,(0,0)
    ms=(k[:,LSH]+k[:,RSH])/2; mh=(k[:,LHI]+k[:,RHI])/2; tor=np.nanmedian(nrm(ms-mh)); busy=np.zeros(T,bool); c=com(k)
    gate=(s[:,[NOSE,LSH,RSH,LEL,REL,LWR,RWR,LHI,RHI]]>=conf).all(1); feet=(s[:,[LAN,RAN]]>=conf).all(1)
    def turn(a,b):   # heading of the left-to-right line from its apparent width; valid for a camera level with the body
        w=(k[:,b]-k[:,a])[:,0]; full=np.nanpercentile(abs(w),98)+1e-6; return np.gradient(np.arcsin(np.clip(w/full,-1,1)))*fps
    wh,wc=turn(LHI,RHI),turn(LSH,RSH); R=int(round(.25*fps)); 
    for sd,(S,E,W,O) in {'L':(LSH,LEL,LWR,RWR),'R':(RSH,REL,RWR,LWR)}.items():
        arm=np.nanpercentile(nrm(k[:,S]-k[:,E]),95)+np.nanpercentile(nrm(k[:,E]-k[:,W]),95); ext=nrm(k[:,W]-k[:,S])/arm
        v=nrm(np.gradient(k[:,W]-k[:,S],axis=0))/tor*fps; de=np.gradient(ext); i=2
        while i<T-3:
            if v[i]>vmin and v[i]==v[max(0,i-R):i+R+1].max() and de[i]>0:
                b=i
                while b>0 and i-b<.5*fps and v[b]>.25*v[i]: b-=1
                e=i+int(np.argmax(ext[i:i+R+1])); gain=ext[e]-ext[b]
                if gain>.25 and ext[e]>.6 and e>b and gate[b:e+1].mean()>=.8:
                    r=e; lim=min(T-1,e+int(fps))
                    while r<lim and ext[r]>ext[b]+.2*gain: r+=1
                    done=ext[r]<=ext[b]+.2*gain
                    lo=max(0,i-int(round(.3*fps))); hi=min(T,i+int(round(.08*fps))+1); d=k[e,W]-k[b,W]
                    # sign of turn that carries this shoulder towards the punch, read from the shoulders' own displacement
                    sg=np.sign(np.nansum(wc[b:i+1])) or 1.
                    pk=lambda w:(lo+int(np.argmax(sg*w[lo:hi]))-i)/fps*1000
                    x=k[e,[LAN,RAN]][:,0]; half=abs(x[0]-x[1])/2
                    busy[b:r+1]=True
                    out.append(dict(side=sd,start=b,peak=i,end=e,back=r if done else -1,v=v[i],ext=ext[e],gain=gain,cover=float(np.mean(nrm(k[b:e+1,O]-k[b:e+1,NOSE]))/tor),
                      balance=float(abs(c[e,0]-x.mean())/half) if feet[e] and half>.12*tor else np.nan, recovery=(r-e)/(e-b) if done else np.nan, t_out=(e-b)/fps*1000,t_back=(r-e)/fps*1000 if done else np.nan,
                      hip_lead=-pk(wh),chest_lead=-pk(wc),lean=float(np.degrees(np.arctan2(abs((ms-mh)[e,0]),abs((ms-mh)[e,1])))),stance=float(2*half/tor) if feet[e] else np.nan,dx=float(d[0]/tor)))
                    i=e+max(2,int(.08*fps)); continue
            i+=1
    near=np.minimum(nrm(k[:,LWR]-k[:,NOSE]),nrm(k[:,RWR]-k[:,NOSE]))/tor; ok=gate&~busy
    return out,(int((near[ok]<.75).sum()),int(ok.sum()))
