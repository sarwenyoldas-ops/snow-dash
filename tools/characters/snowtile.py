"""naadloze sneeuwgrond: hoogtekaart met duinen, ribbels en skisporen, belicht van linksboven"""
import numpy as np
from PIL import Image
H=W=1024; r=np.random.default_rng(4); fy=np.fft.fftfreq(H)[:,None]*H; fx=np.fft.fftfreq(W)[None]*W
def noise(f0,f1,sx=1,sy=1,p=1.6,seed=0):
    q=np.sqrt((fx*sx)**2+(fy*sy)**2); a=np.where((q>f0)&(q<f1),1/np.maximum(q,1)**p,0); n=np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(0,1,(H,W)))*a).real; return n/n.std()
h=10*noise(1,9,1,1.5,1.2,1)+2.6*noise(8,40,.7,2.0,1.3,2)*np.clip(.6+.5*noise(1,6,seed=3),0,1.6)+.5*noise(40,300,1,1,1,5)
h+=7*np.tanh(1.2*noise(2,7,.8,2.2,1.4,9))   # zachte opgewaaide randen
gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2; n=np.stack([-gx,-gy,np.full_like(h,2.4)],2); n/=np.linalg.norm(n,axis=2,keepdims=True)
L=np.array([-.55,-.5,.72]); L/=np.linalg.norm(L); d=np.clip((n@L),0,1); flat=L[2]; s=(d-flat)
lo=np.array([188,212,238.]); mid=np.array([232,241,250.]); hi=np.array([255,255,255.]); t=np.clip(s*1.25,-1,1)[...,None]
im=np.where(t<0,mid+(mid-lo)*t*1.15,mid+(hi-mid)*t*2.2); im+=r.normal(0,1.6,(H,W,1)); sp=(r.random((H,W))>.9991)&(s>-.05); im[sp]=255
im=np.clip(im,0,255).astype(np.uint8); Image.fromarray(im).save('w/snow.png'); print(im.mean((0,1)),im.std((0,1)))
