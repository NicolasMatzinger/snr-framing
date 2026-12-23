"""Simulierte Kartenserver für die Tests. V=6 ist die richtige HiPS-Pixelanordnung."""
import numpy as np,healpy as hp,re,io,sys
from playwright.sync_api import sync_playwright
def fits(a):
    c=["SIMPLE  =                    T","BITPIX  =                  -32","NAXIS   =                    2","NAXIS1  =                  512","NAXIS2  =                  512","END"]
    return ''.join(x.ljust(80) for x in c).ljust(2880).encode()+a.astype('>f4').tobytes().ljust(((a.size*4+2879)//2880)*2880,b'\0')
o=np.arange(512)
def spread(v):
    r=np.zeros_like(v)
    for b in range(9): r|=((v>>b)&1)<<(2*b)
    return r
X,Y=np.meshgrid(o,o)
import os
V=int('6');SW=V&4
FX=(lambda a:511-a) if V&1 else (lambda a:a)
FY=(lambda a:511-a) if V&2 else (lambda a:a)
def tile(k,n,ch):
    ns=2**k*512
    if ns>2**20: return None
    ip=n*512*512+(spread(FY(Y))<<1|spread(FX(X)) if not SW else spread(FX(X))<<1|spread(FY(Y)))   # row=x HiPS convention
    t,p=hp.pix2ang(ns,ip.astype(np.int64),nest=True);ra=p;de=np.pi/2-t
    a0,d0=np.radians([94.25,22.5667]);d=np.degrees(np.arccos(np.clip(np.sin(de)*np.sin(d0)+np.cos(de)*np.cos(d0)*np.cos(ra-a0),-1,1)))
    ring=np.exp(-((d-.375)/.03)**2)
    s=(3+.35*ring) if ch=='ha' else (.5+.2*ring*(ra>a0))
    return fits(s+np.random.normal(0,(.5 if ch=='ha' else .3)*2.**(k-6),s.shape))
def prop(did,f,extra=''): return f"creator_did={did}\nobs_title=t\nhips_order=6\nhips_order_min=0\nhips_tile_width=512\nhips_tile_format={f}\nhips_frame=equatorial\ndataproduct_type=image\nhips_version=1.4\n{extra}"
log=[]
def h(r):
    u=r.request.url;H={'access-control-allow-origin':'*'}
    ch='ha' if 'halpha' in u else 'o3' if 'oiii' in u else None
    if ch and MODE!='down':
        if 'alasky' in u and ch=='o3': return r.fulfill(status=404,headers=H)  # exercise mirror fallback
        if u.split('?')[0].endswith('properties'): return r.fulfill(body=prop('ivo://t/'+ch,'fits','hips_pixel_bitpix=-32\nhips_pixel_cut=0 50\n'),headers=H)
        m=re.search(r'Norder(\d+)/Dir\d+/Npix(\d+)\.fits',u)
        if m: log.append(int(m[1]));return r.fulfill(body=tile(int(m[1]),int(m[2]),ch),headers=H)
    if 'DSSColor' in u and u.split('?')[0].endswith('properties'): return r.fulfill(body=prop('ivo://t/dss','jpeg'),headers=H)
    if 'DSSColor' in u and 'Npix' in u:
        from PIL import Image;b=io.BytesIO();a=np.full((512,512,3),30,np.uint8);i=np.random.randint(0,512,(2,300));a[i[0],i[1]]=255;Image.fromarray(a).save(b,'JPEG');return r.fulfill(body=b.getvalue(),headers=H,content_type='image/jpeg')
    r.fulfill(status=404,headers=H)
