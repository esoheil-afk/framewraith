#!/usr/bin/env python3
"""A draft of the car wallpaper for wide monitors (21:9), without the black area on
the right. Started December 29, 2026. Not in any build: Sam looks at it first.

The car and everything left of it stay as they are. On the right the city goes on,
made from pieces of the same picture, with a wet street that reflects it.
Usage: wide-wallpaper.py WALLPAPER-GAMING.JPG OUT.JPG
"""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
A=sys.argv[1]
s=np.asarray(Image.open(A).convert('RGB')).astype(np.float32)
H=2160; W=5120; HZ=1128; E=2930
def up(src,cut,_):               # behind the car nothing was drawn: there the towers stand in the mist
    p=src.copy()[:HZ]; y=np.arange(HZ)[:,None,None].astype(np.float32)
    a=p[cut-150:cut].mean(0); haze=G(a,(70,0))
    k=np.clip((y-(cut-190))/190,0,1); k=k*k*(3-2*k)
    m=haze[None]*np.interp(y,[0,cut,HZ],[1,1.02,.62])
    r=G(rain[:HZ,:p.shape[1]],(3,.6)); m=m*(1+(r[:,:,None])*.10)
    return p*(1-k)+m*k
rain=np.random.default_rng(3).normal(0,1,(HZ,1400)).astype(np.float32); rain=G(rain,(26,.7)); rain/=rain.std()
def size(p,w,k):                  # wider and higher, standing on the horizon
    q=np.asarray(Image.fromarray(np.clip(p,0,255).astype(np.uint8)).resize((w,int(p.shape[0]*k)),Image.LANCZOS)).astype(np.float32)
    return q[-HZ:] if q.shape[0]>=HZ else np.concatenate([np.repeat(q[:1],HZ-q.shape[0],0),q])
fog =size(s[:HZ,254:408][:,::-1],400,2.05)*np.array([.80,.93,.92],np.float32)
one =size(s[:HZ,0:408],720,1.72)
two =size(s[:HZ,0:408][:,::-1],W-E-400-720+60,2.35)
J=60; r=np.linspace(0,1,J)[None,:,None]      # both end in the same mist, so they melt into each other
city=np.concatenate([fog,one[:,:-J],one[:,-J:]*(1-r)+two[:,:J]*r,two[:,J:]],1); assert city.shape[1]==W-E,city.shape
# soft joints between far pieces, hard ones where a building starts
yy=np.linspace(0,1,HZ)[:,None,None]
city*=1.0-.22*np.clip((yy-.72)/.28,0,1)
x=np.arange(W-E)
fall=np.interp(x,[0,400,1100,W-E],[1.05,.98,.85,.62])[None,:,None]
tint=np.array([1.04,.97,1.05])[None,None]
city=city*fall*tint
# the street: light from above, upside down and stretched, on the same wet asphalt
def grain(p,sig): m=G(p.mean(2),sig)+2; return (p.mean(2)+1)/m
near=grain(s[1500:2156,2010:2790],(14,14)); far=grain(s[HZ+4:1490,4:236],(8,10))
def tile(t,h,w):                 # the same asphalt, from pieces picked at random
    g=np.random.default_rng(t.size); t=np.log(np.clip(t,.05,6)); mu=t.mean(); t=t-mu
    ph,pw=min(190,t.shape[0]),min(210,t.shape[1]); o=np.zeros((h+ph,w+pw),np.float32); v=o.copy()
    a=np.hanning(ph+2)[1:-1][:,None]*np.hanning(pw+2)[1:-1][None]; a=a.astype(np.float32)
    for y in range(0,h,ph//2):
        for x in range(0,w,pw//2):
            a0=g.integers(0,t.shape[0]-ph+1); b0=g.integers(0,t.shape[1]-pw+1); q=t[a0:a0+ph,b0:b0+pw]
            if g.random()<.5: q=q[:,::-1]
            o[y:y+ph,x:x+pw]+=q*a; v[y:y+ph,x:x+pw]+=a*a
    return np.exp(o/np.sqrt(np.maximum(v,1e-6))+mu)[:h,:w]
GH=H-HZ; ng=tile(near,GH,W-E); fg=tile(far,GH,W-E)
k=np.clip((np.arange(GH)-230)/200,0,1)[:,None]; tex=fg*(1-k)+ng*k
ref=city[::-1]; ref=np.concatenate([ref,ref[::-1]],0)[:GH]
low=G(ref,(150,48,0)); wide=G(ref,(200,110,0))
d=np.linspace(0,1,GH)[:,None,None]
light=(low*.62+wide*.3)*np.interp(d,[0,.08,.45,1],[1.15,.9,.8,.34])
road=light*np.clip(tex,0,3.2)[:,:,None]**1.35*.80
new=np.concatenate([city,road],0)
new[HZ-10:HZ+10]=G(new[HZ-24:HZ+24],(5,0,0))[14:34]
out=np.zeros((H,W,3),np.float32); out[:,:3840]=s
# where the old picture ends: a building edge on top, soft on the street, and the car stays on top
m=np.zeros((H,W),np.float32); m[:HZ,E+4:]=1; m[:HZ,E:E+4]=np.linspace(.2,.8,4)
gx=np.clip((np.arange(W)-2840)/330,0,1); gx=gx*gx*(3-2*gx); m[HZ:]=gx
full=np.zeros_like(out); full[:,E:]=new; full[HZ:,2700:E]=new[HZ:,:230][:,::-1]
out=out*(1-m[...,None])+full*m[...,None]
rng=np.random.default_rng(5); out[:,E:]+=rng.normal(0,.9,(H,W-E,1))
im=Image.fromarray(np.clip(out+.5,0,255).astype(np.uint8)); im.save(sys.argv[2],quality=90,subsampling=0)
