"""Scores, ranking and training against fight. python rank.py <data folder> <comma-separated indicators that passed the gate>"""
import sys,csv,json,numpy as np
D=sys.argv[1]; IN=sys.argv[2].split(','); rng=np.random.default_rng(17); A=json.load(open(D+'/anchors.json')); N=10000
AN=dict(cover=(A['cover'][2],A['cover'][0]),balance=(A['balance'][2],A['balance'][0]),recovery=(A['recovery'][2],A['recovery'][0]))
R=list(csv.DictReader(open(D+'/film_punches.csv'))); FR=json.load(open(D+'/film_frames.json')); K={}
for r in R: K.setdefault((r['boxer'],r['setting']),{}).setdefault(r['shot'],[]).append([float(r[i]) if r[i] not in('','nan') else np.nan for i in('cover','balance','recovery')])
I3=['cover','balance','recovery']; RD=FR['readiness']; ra=np.array(A['readiness']); RAN=(np.percentile(ra,10),np.percentile(ra,90))
def score(v,i): lo,hi=RAN if i=='readiness' else AN[i]; return np.clip((v-lo)/(hi-lo),0,1)
def draw(S,rd):   # one resample: shots, then punches in shots; medians
    ks=list(S); c=[ks[j] for j in rng.integers(0,len(ks),len(ks))]; x=np.concatenate([np.array(S[k])[rng.integers(0,len(S[k]),len(S[k]))] for k in c]); m=dict(zip(I3,[np.nanmedian(x[:,j]) if np.isfinite(x[:,j]).any() else np.nan for j in range(3)]))
    q=[rd[k] for k in rd if rd[k][1]]; b=np.array(q)[rng.integers(0,len(q),len(q))].sum(0) if q else (0,0); m['readiness']=b[0]/b[1] if b[1] else np.nan; return m
B={}; out={}
for key,S in K.items():
    s='|'.join(key); x=np.concatenate([np.array(v) for v in S.values()]); rd=RD[s]; tot=np.array(list(rd.values())).sum(0); B[key]=[draw(S,rd) for _ in range(2000)]
    o=dict(punches=len(x),shots=len(S),frames=FR['frames'][s],eligible=len(x)>=10 and len(S)>=2)
    for j,i in enumerate(I3): c=[b[i] for b in B[key]]; o[i]=dict(n=int(np.isfinite(x[:,j]).sum()),median=float(np.nanmedian(x[:,j])),ci=[float(z) for z in np.nanpercentile(c,[2.5,97.5])])
    c=[b['readiness'] for b in B[key]]; o['readiness']=dict(value=float(tot[0]/max(1,tot[1])),frames=int(tot[1]),ci=[float(z) for z in np.nanpercentile(c,[2.5,97.5])]); g=lambda i:o[i]['value'] if i=='readiness' else o[i]['median']; o['scores']={i:float(score(g(i),i)) for i in IN}; o['composite']=float(np.nanmean(list(o['scores'].values()))); out[s]=o
rank={}
for st in('training','fight'):
    E=[k for k in K if k[1]==st and out['|'.join(k)]['eligible'] and ' or ' not in k[0] and 'partner' not in k[0]]
    if len(E)<2: rank[st]=dict(eligible=[k[0] for k in E],note='fewer than two eligible'); continue
    W=rng.dirichlet(np.ones(len(IN)),N); Z=np.array([[[score(b[i],i) for i in IN] for b in B[k]] for k in E]); ix=rng.integers(0,2000,(len(E),N)); P=np.array([np.nansum(Z[e][ix[e]]*W,1)/np.maximum((np.isfinite(Z[e][ix[e]])*W).sum(1),1e-9) for e in range(len(E))]); w=P.argmax(0); eq=np.array([np.nanmean(Z[e][ix[e]],1) for e in range(len(E))]).argmax(0)
    rank[st]=dict(eligible=[k[0] for k in E],first={k[0]:float((w==e).mean()) for e,k in enumerate(E)},first_equal_weights={k[0]:float((eq==e).mean()) for e,k in enumerate(E)},first_by_single={i:{k[0]:float((np.nan_to_num(Z[:,:,IN.index(i)],nan=-1)[np.arange(len(E))[:,None],ix].argmax(0)==e).mean()) for e,k in enumerate(E)} for i in IN})
tf={}
for b in {k[0] for k in K}:
    if all((b,s) in K and sum(map(len,K[(b,s)].values()))>=5 for s in('training','fight')): tf[b]={i:dict(diff_fight_minus_training=float(np.nanmedian(d)),ci=[float(z) for z in np.nanpercentile(d,[2.5,97.5])]) for i in I3+['readiness'] for d in [np.array([q[i] for q in B[(b,'fight')]])-np.array([q[i] for q in B[(b,'training')]])]}
json.dump(dict(used=IN,boxers=out,ranking=rank,training_against_fight=tf),open(D+'/film_results.json','w'),indent=1); print(json.dumps(dict(boxers=out,ranking=rank,tf=tf),indent=1))
