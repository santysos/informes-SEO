import urllib.request,re,html,json,time
UA={'User-Agent':'Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/120.0 Safari/537.36'}
class N(urllib.request.HTTPRedirectHandler):
    def redirect_request(s,*a,**k):return None
op=urllib.request.build_opener(N)
def g(u):
    for i in range(3):
        t=time.time()
        try:
            r=op.open(urllib.request.Request(u,headers=UA),timeout=50);return r.status,r.read().decode('utf8','ignore'),round(time.time()-t,1)
        except urllib.error.HTTPError as e:return e.code,e.headers.get('Location') or '',0
        except Exception as e:time.sleep(30)
    return 0,'',0
B='https://www.comercialhidrobo.com'
ix=g(B+'/sitemap_index.xml')[1];M={}
for s in re.findall('<loc>(.*?)</loc>',ix):
    for u in re.findall(r'<loc>(.*?)</loc>',g(s)[1]):M[u]=s.split('/')[-1]
    time.sleep(1)
print(len(M),flush=True);out={}
for u,s in M.items():
    c,h,t=g(u);o=dict(sm=s,st=c,t=t)
    if c!=200:o['a']=h
    else:
        f=lambda r:[html.unescape(re.sub('<[^>]+>','',x)).strip() for x in re.findall(r,h,re.S)]
        o.update(title=(f(r'<title>(.*?)</title>')or[''])[0],h1=f(r'<h1\b[^>]*>(.*?)</h1>'),desc=(re.findall(r'<meta name="description" content="(.*?)"',h)or[''])[0],canon=(re.findall(r'rel="canonical" href="(.*?)"',h)or[''])[0],noindex='noindex' in ''.join(re.findall(r'<meta name=.robots.[^>]*>',h)),links=sorted(set(re.findall(r'href="(https://www\.comercialhidrobo\.com/[^"#?]*)',h))),wa=len(re.findall('wa.me|api.whatsapp',h)))
        b=re.sub(r'(?s)<(script|style|header|footer|nav).*?</\1>','',h);o['w']=len(re.sub('<[^>]+>',' ',b).split())
    out[u]=o;json.dump(out,open('a.json','w'),ensure_ascii=False);time.sleep(.4)
print('FIN')
