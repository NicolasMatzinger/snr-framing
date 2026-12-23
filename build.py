"""Baut index.html aus src/app.html, data/ und aladin-lite. Aufruf im Projektordner: python3 build.py"""
import os;os.chdir(os.path.dirname(os.path.abspath(__file__)))
import re
j=open('node_modules/aladin-lite/dist/aladin.js',encoding='utf-8').read()
j,n=re.subn(r'export\{f as default\};\s*$','',j);assert n==1
# library in its own scope, exposes A
j=re.sub(r'(?<![\w.$])(?:window\.)?localStorage(?=[.\[])','__ls',j)
assert 'WebAssembly' in j
pre="""const __m={},__ls=(()=>{try{const l=window.localStorage;l.getItem('x');return l}catch(e){return{getItem:k=>k in __m?__m[k]:null,setItem:(k,v)=>{__m[k]=String(v)},removeItem:k=>{delete __m[k]}}}})();
const fetch=(u,o)=>{const q=String(u&&u.href||u);if(q.startsWith('data:application/wasm')){const b=atob(q.slice(q.indexOf(',')+1)),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return Promise.resolve(new Response(a,{headers:{'Content-Type':'application/wasm'}}))}return window.fetch(u,o)};
"""
lib='let A,libErr;try{A=await(async()=>{'+pre+j+'\nreturn f})()}catch(e){libErr=e}'
h=open('src/app.html',encoding='utf-8').read().replace('/*LIB*/',lib).replace('/*CAT*/',open('data/cat.json',encoding='utf-8').read()).replace('/*ONGC*/',__import__('json').dumps(open('data/ongc.txt',encoding='utf-8').read().rstrip('\n')+'\n'+open('data/sh2.txt',encoding='utf-8').read().rstrip('\n'),ensure_ascii=False))
open('index.html','w',encoding='utf-8').write(h);print(len(h))
