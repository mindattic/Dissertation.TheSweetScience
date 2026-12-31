"""Motion capture as a 26-keypoint body seen by a level camera."""
import numpy as np
from mocap_study import fk,F
MAP={5:'LeftArm',6:'RightArm',7:'LeftForeArm',8:'RightForeArm',9:'LeftHand',10:'RightHand',11:'LeftUpLeg',12:'RightUpLeg',13:'LeftLeg',14:'RightLeg',15:'LeftFoot',16:'RightFoot',20:'LeftToeBase',21:'RightToeBase',22:'LeftToeBase',23:'RightToeBase',24:'LeftFoot',25:'RightFoot'}
def body(p):
    J,W=fk(p); T=len(J['Hips']); X=np.zeros((T,26,3)); h=J['Head']; H=W['Head']; ax=lambda v:H@np.array(v)
    X[:,0]=h+ax([0,.07,.115]); X[:,1]=h+ax([.03,.105,.095]); X[:,2]=h+ax([-.03,.105,.095]); X[:,3]=h+ax([.075,.085,.01]); X[:,4]=h+ax([-.075,.085,.01]); X[:,17]=h+ax([0,.2,0]); X[:,18]=J['Neck']; X[:,19]=(J['LeftUpLeg']+J['RightUpLeg'])/2
    for i,n in MAP.items(): X[:,i]=J[n]
    return X
def project(X,az,scale=220.,dist=8.,cx=320,cy=240):
    """perspective view from azimuth az (radians), camera at chest height, following the body slowly"""
    c,s=np.cos(az),np.sin(az); m=X[:,19].mean(0); Y=X-m; u=Y[...,0]*c-Y[...,2]*s; d=Y[...,0]*s+Y[...,2]*c; z=dist/(dist-d)
    return np.stack([cx+u*scale*z,cy-(Y[...,1]+.05)*scale*z],-1),d
