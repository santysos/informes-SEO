import os,re,json,base64,urllib.request,time
AQ=os.path.dirname(os.path.abspath(__file__));e=dict(re.findall(r'^(CH_[A-Z_]+)=["\']?(.*?)["\']?$',open(AQ+'/../../.env').read(),re.M))
CAB={'Authorization':'Basic '+base64.b64encode((e['CH_WP_USER']+':'+e['CH_WP_APP_PASS']).encode()).decode(),'User-Agent':'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120.0 Safari/537.36','Content-Type':'application/json'}
W=e['CH_WP_BASE'].rstrip('/')
def api(m,p,d=None):
    r=urllib.request.Request(W+p,headers=CAB,method=m,data=json.dumps(d).encode() if d is not None else None)
    return json.loads(urllib.request.urlopen(r,timeout=90).read())
