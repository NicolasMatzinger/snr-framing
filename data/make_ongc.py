import pyongc,os,sqlite3,math
c=sqlite3.connect(os.path.join(os.path.dirname(pyongc.__file__),'ongc.db'))
out=[]
for n,t,ra,de,mj,mn,m,cn in c.execute("select name,type,ra,dec,majax,minax,messier,commonnames from objects where ra is not null and type not in ('Dup','NonEx')"):
    m=(m or '').split(',')[0]; m=str(int(m.replace('M',''))) if m.replace('M','').isdigit() else ''
    f=lambda x:('%.1f'%x).rstrip('0').rstrip('.') if x else ''
    out.append('|'.join([n,'%.3f'%math.degrees(ra),'%.3f'%math.degrees(de),f(mj),f(mn),m,(cn or '').replace('|',' ')]).rstrip('|'))
s='\n'.join(out);assert '`' not in s and '\\' not in s and '${' not in s and '</' not in s
open('data/ongc.txt','w').write(s);print(len(out),len(s))
import re
for w in ['Rosette','Heart','Soul','Horsehead','Pelican','Iris','Elephant','Wizard','Bubble','North America','Cone','M31','Crescent']:
    print(w,[x for x in out if w.lower() in x.lower()][:4])
for w in ['NGC2024','IC0434','IC1396','NGC0281','IC1805','IC1848','NGC7380','IC5070','M045','Mel022','NGC1976','B033']:print([x for x in out if x.startswith(w)][:2])
