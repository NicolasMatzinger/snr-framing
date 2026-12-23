"""Macht aus data/sh2.tsv (VizieR VII/20, Sharpless 1959) die Datei data/sh2.txt: Name|RA|Dez|gross|klein. Im Projektordner starten."""
out=[]
for l in open('data/sh2.tsv',encoding='utf-8'):
    p=[x.strip() for x in l.split('\t')]
    if len(p)==4 and p[0].isdigit():
        ra,de,d=float(p[1]),float(p[2]),int(p[3] or 0)
        assert 0<=ra<360 and -90<=de<=90 and 0<=d<2000,l
        out.append(f'Sh2-{int(p[0])}|{ra:.3f}|{de:.3f}|{d}|{d}')
assert len(out)==313,len(out)
open('data/sh2.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(out))
