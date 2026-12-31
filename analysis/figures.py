"""Figures 1 and 2. python figures.py <data folder> <figures folder>"""
import sys,json,csv,numpy as np,matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
D,O=sys.argv[1:3]; B,OR,A='#257de0','#f47230','#00b894'; I,M='#191919','#666666'
plt.rcParams.update({'font.family':'Segoe UI','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#bbbbbb','text.color':I,'axes.labelcolor':M,'xtick.color':M,'ytick.color':M,'svg.fonttype':'path','axes.titlesize':10.5,'axes.titlelocation':'left','grid.color':'#e6e6e6','axes.grid':True,'axes.axisbelow':True,'legend.frameon':False})
R=list(csv.DictReader(open(D+'/mocap_punches.csv'))); rng=np.random.default_rng(0)
f,ax=plt.subplots(figsize=(7.2,3.6)); P=[('Hips','t_hip'),('Chest','t_chest'),('Shoulder joint','t_shoulder'),('Elbow','t_elbow')]
for j,(h,c) in enumerate((('lead',B),('rear',OR))):
    for i,(n,k) in enumerate(P):
        x=np.array([float(r[k]) for r in R if r['kind']=='straight' and r['hand']==h and r[k]]); y=-i+(.17 if j==0 else -.17); q=np.percentile(x,[25,50,75])
        ax.scatter(x,y+rng.uniform(-.07,.07,len(x)),s=8,color=c,alpha=.25,lw=0); ax.plot(q[[0,2]],[y,y],color=c,lw=2.2,solid_capstyle='round'); ax.scatter(q[1],y,s=52,color=c,edgecolor='white',lw=1.5,zorder=4,label=(f'{h.capitalize()} straight (n = {len(x)})' if i==0 else None)); ax.text(q[1],y+(.13 if j==0 else -.26),f'{q[1]:+.0f}',ha='center',fontsize=8.5,color=I)
ax.axvline(0,color=M,lw=1); ax.set_yticks([0,-1,-2,-3],[p[0] for p in P]); ax.set_xlim(-230,90); ax.set_ylim(-3.55,.5); ax.set_xlabel("Time of the part's own peak speed against the fist's peak speed (ms)"); ax.grid(axis='y',visible=False); ax.legend(loc='lower left',fontsize=9); f.tight_layout(); f.savefig(O+'/fig-01-order-of-peaks.svg')
m=json.load(open(D+'/models.json')); t=m['thruster']; f,a=plt.subplots(1,2,figsize=(7.2,3.1),sharex=True)
for (p,v),c in zip(t['by_push'].items(),(B,OR,A)):
    l=f'{float(p)*100:.0f} cm of leg drive'; a[0].plot(t['delays_ms'],v['speed'],color=c,lw=2,label=l); i=int(np.argmax(v['speed'])); a[0].scatter(t['delays_ms'][i],v['speed'][i],s=48,color=c,edgecolor='white',lw=1.5,zorder=4); a[1].plot(t['delays_ms'],np.array(v['time'])*1000,color=c,lw=2)
a[0].set_title('Fist speed at full stroke (m/s)'); a[1].set_title('Time from first movement (ms)'); a[0].legend(fontsize=8.5,loc='upper right',bbox_to_anchor=(1,.50)); [x.set_xlabel('Delay of the arm behind the body (ms)') for x in a]; f.tight_layout(); f.savefig(O+'/fig-02-two-stage-model.svg')
