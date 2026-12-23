"""Bedientests mit simulierten Karten. Aufruf: python3 tests/test_app.py
Braucht: pip install playwright numpy healpy pillow && playwright install chromium"""
import re,sys,pathlib,json
sys.path.insert(0,str(pathlib.Path(__file__).parent))
import mock
from mock import *
mock.MODE='ok'
URL=(pathlib.Path(__file__).parent.parent/'index.html').as_uri();fails=0
def ok(n,c,info=''):
    global fails;fails+=not c;print('ok  ' if c else 'FEHL',n,info)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':412,'height':780},device_scale_factor=2.6,has_touch=True,is_mobile=True,timezone_id='Europe/Zurich');g=c.new_page()
    errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.route(re.compile('^https?://'),mock.h);g.goto(URL);g.wait_for_timeout(9000);E=g.evaluate
    pos=lambda:E("[...Object.values(__t.al.getRaDec())]")
    ok('Karten geladen',E("!!(__t.L.ha.h&&__t.L.o3.h)"),g.inner_text('#st'))
    f=E("__t.field()");ok('Feld 2.08 x 1.39',abs(f[0]-2.0815)<.001 and abs(f[1]-1.3904)<.001)
    ok('Rahmen = Feld',E("(()=>{const W=__t.al.getSize(),r=__t.rect(),a=__t.al.pix2world(W[0]/2-r.w/2,W[1]/2),b=__t.al.pix2world(W[0]/2+r.w/2,W[1]/2);return Math.abs((a[0]-b[0])*Math.cos(a[1]*Math.PI/180)-2.0815)<.01})()"))
    def go(q):E("q=>{const e=document.querySelector('#q');e.value=q;e.oninput();document.querySelector('#go').click()}",q);g.wait_for_timeout(400);return g.inner_text('#nm')
    for q,n in [('ctb 1','CTB 1'),('ctb1','CTB 1'),('189.1+3.0','IC 443 (Quallennebel)'),('W5','IC 1848'),('rosette','NGC 2238 (Rosette Nebula)'),('M1','Krebsnebel M1')]:r=go(q);ok('Suche '+q,r==n,r)
    go('06h 17m 00s, +22° 34′ 00″');x=pos();ok('Koordinaten',abs(x[0]-94.25)<.01 and abs(x[1]-22.5667)<.01)
    d=c.new_cdp_session(g);T=lambda t,ps:d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y,'id':i} for i,(x,y) in enumerate(ps)]})
    a=E("__t.al.getFov()[0]");T('touchStart',[(166,250)]);T('touchStart',[(166,250),(246,250)])
    for k in range(1,11):T('touchMove',[(166-8*k,250),(246+8*k,250)]);g.wait_for_timeout(16)
    T('touchEnd',[]);g.wait_for_timeout(500);z=E("__t.al.getFov()[0]");ok('Zwei-Finger-Zoom',abs(a/z-3)<.1,f'{a:.2f} -> {z:.2f}')
    x=pos();T('touchStart',[(206,250)])
    for k in range(1,11):T('touchMove',[(206+8*k,250)]);g.wait_for_timeout(16)
    T('touchEnd',[]);g.wait_for_timeout(900);ok('Verschieben mit einem Finger',abs(pos()[0]-x[0])>.05)
    E("__t.pick(__t.CAT.find(o=>o[0]=='G189.1+3.0'))");g.tap('[data-p=fd]');v=E("__t.S.ro");g.tap('[data-r="90"]');ok('Rotation',E("__t.S.ro")==(v+90)%180);g.tap('[data-r="90"]')
    E("__n.setDay(Date.UTC(2026,11,23))");i=E("(()=>{const i=__n.info(__t.CAT.find(o=>o[0]=='G189.1+3.0'));return [new Date(i.tr).toISOString(),i.max,i.hrs]})()");ok('Transit IC 443 01:36, 70 Grad',i[0].startswith('2026-12-24T00:36') and abs(i[1]-70.3)<.2 and abs(i[2]-10.13)<.1,str(i))
    g.tap('[data-p=nt]');g.tap('#gr');ok('Grosse Grafik offen',E("!document.querySelector('#bg').hidden"));g.go_back();ok('Zurück schliesst Grafik',E("document.querySelector('#bg').hidden"))
    ok('keine Seitenfehler',not errs,str(errs[:2]));b.close()
print('Fehlgeschlagen:',fails);sys.exit(bool(fails))
