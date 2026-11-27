"""بررسی لینک‌های داخلی، داده‌های ساختاریافته، canonical و فایل‌های کش آفلاین در dist"""
import os,re,json,sys
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dist');os.chdir(D)
errs=[];n=0
for r,_,fs in os.walk('.'):
    for f in fs:
        if not f.endswith('.html'):continue
        p=os.path.join(r,f);h=open(p,encoding='utf-8').read()
        if h.count('<title>')!=1:errs.append(f'{p}: title')
        if 'rel="canonical"' not in h:errs.append(f'{p}: no canonical')
        for m in re.findall(r'(?:href|src)="([^"]+)"',h):
            if m.startswith(('http','#','mailto')):continue
            n+=1
            if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(p),m.split('#')[0].split('?')[0]))):errs.append(f'{p}: broken {m}')
        for j in re.findall(r'<script type="application/ld\+json">(.*?)</script>',h,re.S):
            try:json.loads(j)
            except Exception as e:errs.append(f'{p}: bad json-ld {e}')
sw=open('sw.js',encoding='utf-8').read()
for a in json.loads(re.search(r'ASSETS=(\[.*?\]);',sw).group(1)):
    if a!='./' and not os.path.exists(a):errs.append(f'sw asset missing {a}')
for need in ('sitemap.xml','robots.txt','manifest.webmanifest','og.png'):
    if not os.path.exists(need):errs.append('missing '+need)
print(f'{n} links checked, {len(errs)} problems');[print(' -',e) for e in errs];sys.exit(1 if errs else 0)
