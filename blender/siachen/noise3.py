import numpy as np
def _h(ix,iy,iz):
    n=(ix*374761393+iy*668265263+iz*2147483647*3+ (ix^iz)*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    n=((n^(n>>16))*2246822519)&0xffffffff
    return (n^(n>>15))
_G=np.random.default_rng(3).normal(size=(256,3)); _G/=np.linalg.norm(_G,axis=1)[:,None]
def perlin(x,y,z):
    x,y,z=np.broadcast_arrays(x,y,z); x0=np.floor(x);y0=np.floor(y);z0=np.floor(z)
    fx,fy,fz=x-x0,y-y0,z-z0; i,j,k=[a.astype(np.int64) for a in(x0,y0,z0)]
    f=lambda t:t*t*t*(t*(t*6-15)+10); u,v,w=f(fx),f(fy),f(fz); out=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                g=_G[_h(i+a,j+b,k+c)&255]
                out=out+(g[...,0]*(fx-a)+g[...,1]*(fy-b)+g[...,2]*(fz-c))*(u if a else 1-u)*(v if b else 1-v)*(w if c else 1-w)
    return out*1.5
def fbm(x,y,z,o=5,g=.5,ridged=False):
    s=0;a=1;t=0
    for n in range(o):
        p=perlin(x+17.3*n,y+5.1*n,z-9.7*n)
        s=s+a*((1-2*np.abs(p)) if ridged else p);t+=a;a*=g;x,y,z=x*2.03,y*2.03,z*2.03
    return s/t
