"""Packs the game into one page: python build.py -> single/index.html"""
import re,os
h=open('index.html',encoding='utf8').read()
def put(m):
    s=open(m[1],encoding='utf8').read(); assert '</script' not in s.lower(); return f'<script>\n{s}\n</script>'
a,b=h.index('<!--code-->'),h.index('<!--/code-->'); os.makedirs('single',exist_ok=True)
open('single/index.html','w',encoding='utf8',newline='\n').write(h[:a]+re.sub(r'<script src="([a-z]+\.js)"></script>',put,h[a:b])+h[b:])
