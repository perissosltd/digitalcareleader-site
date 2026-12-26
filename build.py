import base64,io,re,os,shutil,json
from PIL import Image
FP='assets/playfair-display-latin-wght-normal.woff2'; FI='assets/inter-latin-wght-normal.woff2'
b64=lambda p,m:f'data:{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
rd=lambda f:open(f,encoding='utf-8').read()
for a,b in (('img1.png','logo-white.png'),('img0.png','logo.png')):
    Image.open('assets/'+a).convert('RGBA').resize((640,110),Image.LANCZOS).save('/tmp/'+b,'PNG')
S='https://digitalcareleader.com'
src=rd('src/home.html'); ck=rd('src/cookie.html')
LEGAL='''<style>.legal{padding-block:clamp(44px,6vw,80px)}.legal .w{max-width:820px}.legal h1{font-size:clamp(38px,5vw,56px)}.legal .in{font-size:19px;color:var(--soft);margin-top:14px}.legal .up{font-size:15px;color:var(--soft);margin-top:10px}.legal h2{font-size:clamp(25px,3vw,32px);margin:48px 0 14px}.legal h3{margin:26px 0 8px}.legal p+p{margin-top:14px}.legal ul{padding-left:22px;display:grid;gap:8px;margin:12px 0}.legal ul+p{margin-top:14px}.legal a:not(.b){color:var(--teal)}.legal table{border-collapse:collapse;width:100%;margin-top:14px;font-size:16px}.legal th,.legal td{text-align:left;vertical-align:top;padding:12px 14px;border:1px solid #cfdcdc;width:50%}.legal th{background:var(--mist)}header nav a[href^="#"]{}</style>
<main id="main"><section class="legal"><div class="w">'''
def page(kind,title,desc,path,mode):
    s=src
    if kind!='home':
        a=s.index('<main id="main">'); b=s.index('</main>'); s=s[:a]+LEGAL+rd('src/'+kind+'.body.html')+'</div></section>'+s[b:]
        i=s.index("<script>{\ndocument.documentElement.classList.add('js')"); s=s[:i]+'</body></html>'
        s=re.sub(r'(<nav aria-label="Main">)(.*?)(</nav>)',lambda m:m[1]+m[2].replace('href="#','href="%%HOME%%#')+m[3],s)
        s=s.replace('<a href="#main" aria-label','<a href="%%HOME%%" aria-label')
    live=mode=='site'
    s=re.sub(r'(<meta name="description" content=")[^"]*',lambda m:m[1]+desc,s)
    head=''
    if live:
        head='<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
        head+='\n<meta name="google-site-verification" content="VBWCvm65pD2xbH8nYMAw_cYsQ4GpOHNp4dUSM4MaKM8">'
        if kind in('nf','academy'): head+='\n<meta name="robots" content="noindex">'
        else: head+=f'\n<link rel="canonical" href="{S}{path}">\n<meta property="og:type" content="website">\n<meta property="og:site_name" content="Digital Care Leader">\n<meta property="og:title" content="{title}">\n<meta property="og:description" content="{desc}">\n<meta property="og:url" content="{S}{path}">\n<meta property="og:image" content="{S}/share.png">\n<meta name="twitter:card" content="summary_large_image">\n<link rel="preload" href="/fonts/playfair.woff2" as="font" type="font/woff2" crossorigin>'
    elif kind=='home': head='<meta name="claude:search" content="Private preview of the Digital Care Leader website, a UK service that helps care providers spend less time chasing care notes and paperwork. Shows example one-page plans, how it works and links to the free plan tool. Teal, white and black with serif headlines.">'
    v={'COOKIE':ck,'HEAD':head,'TITLE':title,
      'HOME':'/' if live else 'index.html','ACAD':'/academy' if live else 'academy.html','PRIV':'/privacy' if live else 'privacy.html','TERMS':'/terms' if live else 'terms.html',
      'TOOL':'https://workflow.digitalcareleader.com/?utm_source=website' if live else 'https://dcl-plan-tool-perissos.vercel.app/',
      'PLAYFAIR':'/fonts/playfair.woff2' if live else b64(FP,'font/woff2'),'INTER':'/fonts/inter.woff2' if live else b64(FI,'font/woff2'),
      'LOGOW':'/logo-white.png' if live else b64('/tmp/logo-white.png','image/png'),'LOGO':'/logo.png' if live else b64('/tmp/logo.png','image/png')}
    for k,x in v.items(): s=s.replace('%%'+k+'%%',x)
    assert '%%' not in re.sub(r'data:[^")]*','',s),re.findall(r'%%\w+%%',s)
    t=re.sub(r'<style>.*?</style>|<[^>]+>','',re.sub(r'data:[^")]*','',s),flags=re.S)
    bad=re.findall(r'.{25}, (?:and|but|or|so|because|which)\b.{15}',t)
    print(mode,kind,len(s),'comma',bad,'dash',s.count('—'),'£',s.count('£'),'AI',len(re.findall(r'\bAI\b',t)))
    return s
P=[('home','index.html','Digital Care Leader | Less time chasing notes and paperwork','Free one-page plans that help care teams spend less time chasing notes and paperwork, using the systems they already have.','/'),
('privacy','privacy.html','Privacy policy | Digital Care Leader','How Digital Care Leader collects, uses and looks after your personal data.','/privacy'),
('terms','terms.html','Terms of use | Digital Care Leader','The terms for using this website and the free one-page plan.','/terms'),
('academy','academy.html','DCL Academy | Join the waitlist','Professional qualifications for digital leaders in adult social care. Join the DCL Academy waitlist.','/academy'),
('nf','404.html','Page not found | Digital Care Leader','This page could not be found.','/404')]
for mode in('preview','site'):
    shutil.rmtree(mode,ignore_errors=True); os.makedirs(mode)
    for k,f,t,d,p in P:
        if mode=='preview' and k=='nf': continue
        open(f'{mode}/{f}','w',encoding='utf-8').write(page(k,t,d,p,mode))
L='site/'; os.makedirs(L+'fonts'); shutil.copy(FP,L+'fonts/playfair.woff2'); shutil.copy(FI,L+'fonts/inter.woff2')
for x in('logo.png','logo-white.png'): shutil.copy('/tmp/'+x,L+x)
shutil.copy('assets/favicon.svg',L+'favicon.svg')
if True: shutil.copy('assets/share.png',L+'share.png')
w=lambda f,t:open(L+f,'w').write(t)
w('robots.txt',f'User-agent: *\nAllow: /\nSitemap: {S}/sitemap.xml\n')
w('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{S}{p}</loc></url>\n' for *_,p in P[:3])+'</urlset>\n')
w('_redirects','/contact      /#contact  302\n/contact.html /#contact  302\n/report       /        302\n/report.html  /        302\n')
w('_headers','''/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  Strict-Transport-Security: max-age=31536000
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://*.google-analytics.com https://*.googletagmanager.com; font-src 'self'; connect-src 'self' https://perissos.app.n8n.cloud https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com; frame-ancestors 'none'; base-uri 'self'; form-action 'self'
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
''')
