import json,healpy as hp,numpy as np
r=hp.Rotator(coord=['C','G']);out=[]
for L in open('data/cat.txt'):
    p=L.rstrip('\n').split('|');l,b=map(float,p[0].split())
    h,m,s=map(float,p[1].split());ra=15*(h+m/60+s/3600)
    d,mm=p[2].split();dec=(-1 if d[0]=='-' else 1)*(abs(int(d))+int(mm)/60)
    lo,la=r(ra,dec,lonlat=True);lo%=360
    dist=np.hypot((lo-l+180)%360-180,la-b)
    sz=[int(x) for x in p[3].split('x')]
    if dist>0.12:print('CHECK',p[0],round(dist,3))
    out.append(['G'+p[0].replace(' ',''),p[4],round(ra,4),round(dec,4),sz[0],sz[-1],int(len(p)>5)])
print(len(out));json.dump(out,open('data/cat.json','w'),ensure_ascii=False,separators=(',',':'))
