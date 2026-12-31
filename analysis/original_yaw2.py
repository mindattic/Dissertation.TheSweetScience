import re,sys
src=open('mocap.py').read()
src=src.replace("        allp.append(dict(","""        ls,rs=lead,('Right' if lead=='Left' else 'Left')
        def side_on(a,b,t):   # how far the lead side is ahead, in degrees
            q=J[ls+a][t]-J[rs+a][t]; return np.degrees(np.arctan2(q@fw,np.linalg.norm(q-(q@fw)*fw)))
        ld=max(range(max(0,i-60),i+1),key=lambda t:-side_on('Arm','',t) if s==lead else side_on('Arm','',t))
        gu=max(0,i-60); feetv=(J[ls+'Foot']-J[rs+'Foot'])[j]
        extra=dict(chG=side_on('Arm','',gu),chL=side_on('Arm','',ld),chI=side_on('Arm','',min(j,len(che)-1)),hiL=side_on('UpLeg','',ld),hiI=side_on('UpLeg','',j),load=(i-ld)/F*1000,feetF=feetv@fw,feetS=np.linalg.norm(feetv-(feetv@fw)*fw-[0,feetv[1],0]),lean=np.degrees(np.arctan2((J['Neck'][j]-J['Hips'][j])@fw,(J['Neck'][j]-J['Hips'][j])[1])),comfrac=((com-J[rs+'Foot'][j])@fw)/max(.2,feetv@fw),elb=np.degrees(np.arccos(np.clip(((J[s+'Arm'][j]-J[s+'ForeArm'][j])@(J[s+'Hand'][j]-J[s+'ForeArm'][j]))/np.linalg.norm(J[s+'Arm'][j]-J[s+'ForeArm'][j])/np.linalg.norm(J[s+'Hand'][j]-J[s+'ForeArm'][j]),-1,1))),vi=v)
        allp.append(dict(**extra,""")
src=re.sub(r"for q in\('ext'.*?\)\}\)","for q in('chG','chL','chI','hiL','hiI','load','feetF','feetS','lean','comfrac','elb')})",src)

src=src.replace("    for s,i,j,e,v,d in ps:\n        out=J[s+'Hand'][j]-J['Spine1'][j]","""    dirs=[]
    for s,i,j,e,v,d in ps:
        o=J[s+'Hand'][j]-J['Spine1'][j]; o=o*[1,0,1]; n=np.linalg.norm(o)
        if e>.93 and n>.6: dirs.append((i,o/n))
    for s,i,j,e,v,d in ps:
        near=[q for t,q in dirs if abs(t-i)<480 and t!=i]
        if len(near)<2: continue
        face0=np.median(near,axis=0); face0/=np.linalg.norm(face0)
        out=J[s+'Hand'][j]-J['Spine1'][j]""")
src=src.replace("fw=out/np.linalg.norm(out);","fw=face0;")
src=src.replace("kind='upper' if up>.6 else 'hook' if side>.65 else 'straight'","""a1=J[s+'Arm'][i]-el_(s)[i];a2=J[s+'Hand'][i]-el_(s)[i];bend=np.degrees(np.arccos(a1@a2/np.linalg.norm(a1)/np.linalg.norm(a2)))
        low=J[s+'Hand'][i][1]<J['Spine1'][i][1]
        kind='upper' if up>.5 and bend<125 else 'hook' if side>.6 and bend<140 else 'body' if low else 'straight'""")
src=src.replace("allp=[];stand=[]","allp=[];stand=[];el_=lambda s:J[s+'ForeArm']").replace("for k in('straight','hook','upper')","for k in('straight','hook','upper','body')")
exec(src)
