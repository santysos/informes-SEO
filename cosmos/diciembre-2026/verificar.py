"""Verifica en el sitio los artículos programados y sus enlaces."""
import sys,re,json,collections,time,urllib.request
sys.path.insert(0,'.');from publicar import *
from cosapi import sql
r=[p for s in('future','publish') for p in call('GET','/wp/v2/posts',params={'status':s,'per_page':100,'context':'edit'}) if p['slug'] in {d['slug'] for d in PO}]
print(len(r))
for p in sorted(r,key=lambda p:p['date']):
    c=p['content']['rendered'];d=next(x for x in PO if x['slug']==p['slug'])
    print(p['id'],p['status'],p['date'],p['date_gmt'][11:16],p['categories'],p['featured_media'],c.count('<table'),'FAQPage' in c,'wa.me' in c,p['meta'].get('_yoast_wpseo_title')==d['seo'],p['meta'].get('_yoast_wpseo_metadesc')==d['meta'])
n=collections.Counter(re.sub(r'-\d$','',p['slug']) for s in('publish','future','draft') for p in call('GET','/wp/v2/posts',params={'status':s,'per_page':100,'_fields':'slug'}));print('repetidos',[k for k,v in n.items() if v>1],len(n))
L=set(re.findall(r'href="(https://www\.bienesraicescosmos[^"]*)"',''.join(p['content']['rendered'] for p in r)));F={W+d['url'] for d in PO}
for u in sorted(L-F):
    try:
        q=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=60)
        if q.url!=u:print('redirige',u,q.url)
    except Exception as e:print('MAL',u,e)
    time.sleep(.5)
print(len(L),'enlaces')
print(sql("SELECT (LENGTH(option_value)-LENGTH(REPLACE(option_value,'publish_future_post','')))/19 c FROM wp0i_options WHERE option_name='cron'"))
