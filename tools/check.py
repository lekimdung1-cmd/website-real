# file: tools/check.py — đo chiều cao từng trang và tìm nội dung trùng lặp (chỉ dùng khi phát triển)
import os, re, sys, html, collections
from playwright.sync_api import sync_playwright
S='site'; pages=sorted(f for f in os.listdir(S) if f.endswith('.html'))
# 1) trùng lặp: mọi khối chữ trong <main>, và từng câu dài
blocks=collections.defaultdict(list); sents=collections.defaultdict(list)
for f in pages:
    t=open(f'{S}/{f}',encoding='utf-8').read(); m=t[t.index('<main'):t.index('</main>')]
    m=re.sub(r'<svg.*?</svg>','',m,flags=re.S); m=re.sub(r'<(option|label|legend|button)[^>]*>.*?</\1>','',m,flags=re.S)
    for x in re.split(r'<[^>]+>',m):
        x=html.unescape(re.sub(r'\s+',' ',x)).strip()
        if len(x)>=22: blocks[x.lower()].append(f)
        for s_ in re.split(r'(?<=[.?!:;])\s+',x):
            if len(s_)>=28: sents[s_.lower()].append(f)
dup=[(k,v) for k,v in blocks.items() if len(v)>1]; dups=[(k,v) for k,v in sents.items() if len(v)>1 and k not in dict(dup)]
print('khối chữ trùng:',len(dup)); [print('  ',v,'|',k[:90]) for k,v in dup]
print('câu trùng:',len(dups)); [print('  ',v,'|',k[:90]) for k,v in dups]
# 2) chiều cao
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in ((1440,900),(1920,1080),(390,844)):
        pg=b.new_page(viewport={'width':w,'height':h}); row=[]
        for f in pages:
            pg.goto(f'http://localhost:8765/{f}',wait_until='networkidle'); hh=pg.evaluate('document.documentElement.scrollHeight'); ov=pg.evaluate('document.documentElement.scrollWidth-innerWidth')
            row.append((f.replace('.html',''),round(hh/h,1),ov))
        print(f'{w}x{h} (số màn hình):',' '.join(f'{n}={s}'+('!' if s<5 else '')+(f' tràn{o}' if o>0 else '') for n,s,o in row)); pg.close()
    b.close()
