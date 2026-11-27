"""ساخت سایت: python3 build.py  (خروجی در پوشه‌ی dist). آدرس سایت: SITE_URL=https://your-domain.ir python3 build.py"""
import json,os,re,shutil,hashlib,datetime
SITE=os.environ.get('SITE_URL','https://example.com').rstrip('/')
R=os.path.dirname(os.path.abspath(__file__));S=R+'/src';D=R+'/dist';NAME='تایپ ده‌انگشتی'
rd=lambda p:open(p,encoding='utf-8').read()
def wr(p,t):
    os.makedirs(os.path.dirname(D+'/'+p),exist_ok=True);open(D+'/'+p,'w',encoding='utf-8').write(t)
shutil.rmtree(D,ignore_errors=True);shutil.copytree(S+'/static',D);shutil.copy(S+'/site.css',D+'/assets_tmp.css')
os.makedirs(D+'/assets');shutil.move(D+'/assets_tmp.css',D+'/assets/site.css')
L=json.load(open(S+'/lessons.json',encoding='utf-8'));ART=json.load(open(S+'/articles.json',encoding='utf-8'))
STAGES=['پایه و اصول','ردیف میانی','ردیف بالا','ردیف پایین','اعداد و نشانه‌ها','Shift و حروف ویژه','تسلط و سرعت']
SDESC=['ارگونومی، جای شروع انگشت‌ها و قوانین طلایی','اشاره، میانی، حلقه و کوچک روی ردیف میانی','حروف ردیف بالا با کمک همه‌ی انگشت‌ها','ردیف پایین و مرور همه‌ی حروف','ردیف اعداد و نشانه‌ها','حروف بزرگ و حروف ویژه با Shift','کلمه‌ها، جمله‌ها و آزمون نهایی']
TYPE={'info':'مطالعه','rev':'مرور','words':'کلمات','sent':'جمله‌ها','test':'آزمون','cap':'حروف بزرگ','capsent':'جمله‌ی بزرگ','':'تمرین حروف'}
today=datetime.date.today().isoformat()
def lessons(lang):
    out=[l for l in L if len(l)<7 or l[6]==lang];return out
def ld(o):return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False)+'</script>'
def page(path,title,desc,body,schema=None,typ='website',pubpath=None):
    pre='../' if '/' in path else '';pp=pubpath if pubpath is not None else path
    url=SITE+('/'+pp if pp else '/')
    head=f'<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>{title}</title><meta name="description" content="{desc}"><link rel="canonical" href="{url}"><meta property="og:type" content="{typ}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png"><meta property="og:locale" content="fa_IR"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#6d4aff"><link rel="manifest" href="{pre}manifest.webmanifest"><link rel="icon" href="{pre}icons/icon-192.png"><link rel="apple-touch-icon" href="{pre}icons/apple-touch-icon.png"><link rel="stylesheet" href="{pre}assets/site.css">{ld(schema) if schema else ""}</head><body>'
    nav=f'<header class="nav"><div class="wrap nav-in"><a class="brand" href="{pre}index.html">⌨️ {NAME}</a><nav><a href="{pre}courses.html">دوره‌ها</a><a href="{pre}articles/index.html">مقالات</a><a class="btn" href="{pre}learn.html">شروع تمرین</a></nav></div></header>'
    foot=f'<footer><div class="wrap"><a href="{pre}index.html">خانه</a><a href="{pre}courses.html">دوره‌ها</a><a href="{pre}articles/index.html">مقالات</a><a href="{pre}learn.html">تمرین</a><p>© {datetime.date.today().year} {NAME}</p></div></footer>'
    return head+nav+'<main class="wrap">'+body+'</main>'+foot+'</body></html>'
FAQ=[('تایپ ده‌انگشتی چقدر طول می‌کشد؟','بستگی به میزان تمرین دارد. توصیه‌ی ما روزی حدود ۱۵ دقیقه تمرین پیوسته است و هر درس بعد از رسیدن به دقت ۹۰٪ درس بعدی را باز می‌کند.'),('به چه کیبوردی نیاز دارم؟','به کیبورد فیزیکی (USB یا بلوتوث). چیدمان فارسی ISIRI 9147 و چیدمان‌های QWERTY، Dvorak و Colemak برای انگلیسی پشتیبانی می‌شوند.'),('پیشرفتم کجا ذخیره می‌شود؟','در مرورگر خودتان. ثبت‌نام لازم نیست، ولی پاک کردن داده‌های مرورگر پیشرفت را هم پاک می‌کند.'),('آیا آفلاین هم کار می‌کند؟','بله. بعد از اولین بازدید می‌توانید سایت را مثل یک اپ نصب کنید و بدون اینترنت تمرین کنید.')]
FEAT=[('🗺️','مسیر مرحله‌به‌مرحله',f'{len(lessons("fa"))} درس فارسی و {len(lessons("en"))} درس انگلیسی، از ارگونومی تا تسلط.'),('🎨','کیبورد مجازی رنگی','هر کلید با رنگ انگشتِ مسئولش و راهنمای کلید بعدی.'),('🌐','فارسی و انگلیسی','ISIRI 9147، QWERTY، Dvorak و Colemak با یک منو.'),('🧠','تمرین هوشمند','کلیدهای ضعیف و کند شما بیشتر تمرین می‌شوند.'),('🎮','بازی و مدال','بازی کلمات، هدف روزانه، مدال و گواهی پایان دوره.'),('📱','نصب‌پذیر و آفلاین','مثل یک اپ نصب می‌شود و بدون اینترنت هم کار می‌کند.')]
home='<section class="hero"><h1>تایپ ده‌انگشتی را اصولی و مرحله‌به‌مرحله یاد بگیرید</h1><p>از نشستن درست و جای انگشت‌ها تا اعداد، Shift و سرعت. آموزش فارسی و انگلیسی، با تمرین هوشمند و بازی.</p><a class="btn" href="learn.html">شروع تمرین</a><a class="btn o" href="courses.html">مشاهده‌ی دوره‌ها</a></section>'
home+='<div class="grid">'+''.join(f'<div class="card"><h3>{i} {t}</h3><p>{d}</p></div>' for i,t,d in FEAT)+'</div><h2>مسیر یادگیری</h2><div class="grid">'
for s,(n,d) in enumerate(zip(STAGES,SDESC)):
    c=len([l for l in lessons('fa') if l[0]==s]);home+=f'<div class="card stage"><b>{s+1}</b> <h3 style="display:inline">{n}</h3><p>{d} · {c} درس</p></div>'
home+='</div><h2>مقالات آموزشی</h2><div class="grid">'+''.join(f'<a class="card" style="text-decoration:none;color:inherit" href="articles/{a["slug"]}.html"><h3>{a["title"]}</h3><p>{a["desc"]}</p></a>' for a in ART)+'</div><h2>سؤال‌های متداول</h2>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)
home+='<div class="cta"><h2>آماده‌اید؟</h2><p>اولین درس فقط چند دقیقه طول می‌کشد.</p><a class="btn" href="learn.html">شروع تمرین</a></div>'
faq_ld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
wr('index.html',page('index.html',f'{NAME} | آموزش اصولی تایپ فارسی و انگلیسی','آموزش مرحله‌به‌مرحله‌ی تایپ ده‌انگشتی فارسی و انگلیسی با کیبورد مجازی، تمرین هوشمند، بازی و گواهی پایان دوره.',home,[{"@context":"https://schema.org","@type":"WebSite","name":NAME,"url":SITE+"/","inLanguage":"fa"},faq_ld],pubpath=''))
def table(lang):
    h='<div class="tw"><table><tr><th>درس</th><th>عنوان</th><th>نوع</th><th>هدف</th></tr>'
    for n,l in enumerate(lessons(lang)):
        ty=l[5] if len(l)>5 else '';h+=f'<tr><td>{n+1}</td><td>{l[3]}</td><td>{TYPE.get(ty,ty)}</td><td>'+('—' if ty=='info' else f'دقت ۹۰٪ و {min(30,4+n)} کلمه در دقیقه')+'</td></tr>'
    return h+'</table></div>'
cb='<h1>دوره‌های آموزش تایپ</h1><p class="mu">هر درس بعد از رسیدن به هدفش درس بعدی را باز می‌کند.</p>'
for lg,nm in (('fa','تایپ فارسی'),('en','تایپ انگلیسی')):cb+=f'<h2 id="{lg}">{nm} ({len(lessons(lg))} درس)</h2>'+table(lg)
cb+='<div class="cta"><h2>همین حالا شروع کنید</h2><a class="btn" href="learn.html">شروع تمرین</a></div>'
wr('courses.html',page('courses.html',f'دوره‌ها و درس‌های آموزش تایپ | {NAME}','فهرست کامل درس‌های آموزش تایپ ده‌انگشتی فارسی و انگلیسی از پایه تا تسلط.',cb,{"@context":"https://schema.org","@type":"Course","name":"آموزش تایپ ده‌انگشتی","description":"دوره‌ی مرحله‌به‌مرحله‌ی تایپ فارسی و انگلیسی","inLanguage":"fa","provider":{"@type":"Organization","name":NAME,"sameAs":SITE+"/"}}))
for a in ART:
    b=f'<article><h1>{a["title"]}</h1>{a["body"]}</article>'
    wr(f'articles/{a["slug"]}.html',page(f'articles/{a["slug"]}.html',f'{a["title"]} | {NAME}',a['desc'],b,{"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['desc'],"inLanguage":"fa","dateModified":today,"author":{"@type":"Organization","name":NAME}},'article'))
ab='<h1>مقالات آموزشی</h1><div class="grid">'+''.join(f'<a class="card" style="text-decoration:none;color:inherit" href="{a["slug"]}.html"><h3>{a["title"]}</h3><p>{a["desc"]}</p></a>' for a in ART)+'</div>'
wr('articles/index.html',page('articles/index.html',f'مقالات آموزشی تایپ | {NAME}','مقاله‌های کوتاه درباره‌ی ارگونومی، اصول تایپ ده‌انگشتی و چیدمان کیبورد فارسی.',ab,pubpath='articles/'))
lm=rd(S+'/learn.template.html');lj='/*LESSONS*/const LES_ALL='+json.dumps(L,ensure_ascii=False)+';/*END*/'
lm,c=re.subn(r'/\*LESSONS\*/.*?/\*END\*/',lambda m:lj,lm,flags=re.S);assert c==1
hd=f'<meta name="description" content="تمرین تایپ ده‌انگشتی فارسی و انگلیسی با درس‌های مرحله‌ای، بازی و آمار پیشرفت."><link rel="canonical" href="{SITE}/learn.html"><meta property="og:title" content="تمرین تایپ | {NAME}"><meta property="og:image" content="{SITE}/og.png">'
wr('learn.html',lm.replace('<!--HEAD-->',hd))
pages=['','learn.html','courses.html','articles/']+[f'articles/{a["slug"]}.html' for a in ART]
wr('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{SITE}/{p}</loc><lastmod>{today}</lastmod></url>' for p in pages)+'</urlset>')
wr('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
files=sorted(os.path.relpath(os.path.join(r,f),D) for r,_,fs in os.walk(D) for f in fs)
v=hashlib.md5(b''.join(open(D+'/'+f,'rb').read() for f in files)).hexdigest()[:8]
wr('sw.js',f"""// نسخه‌ی کش خودکار با هر build عوض می‌شود
const V='typing-{v}',ASSETS={json.dumps(['./']+files)};
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(ASSETS)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{{if(e.request.method!=='GET')return;e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request).then(n=>{{const c=n.clone();caches.open(V).then(x=>x.put(e.request,c));return n}}).catch(()=>caches.match('index.html'))))}});
""")
print('built',len(files)+1,'files; sw',v)
