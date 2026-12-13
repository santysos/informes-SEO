"""«Le puede interesar» en los posts. Sin banderas: prepara y revisa. --aplicar publica. --revertir deshace. Retomable (hecho.json)."""
from comun import *
import html,sys
from collections import Counter
from textos import UNIR,ADD
A={a['id']:a for a in json.load(open(AQ+'/antes/posts.json'))}
ORIG={i:a['content']['raw'] for i,a in A.items()};VIEJA={A[o]['link']:A[n]['link'] for o,n in UNIR.items()};RUTA={k.split('.com',1)[1]:v for k,v in VIEJA.items()}
def base(i):
    s=ORIG[i]
    for k,v in VIEJA.items():s=re.sub(re.escape(k.rstrip('/'))+r'/?(?=["#?])',v,s)
    for k,v in RUTA.items():s=re.sub(r'href="'+re.escape(k.rstrip('/'))+r'/?(?=["#?])','href="'+v,s)
    if i in ADD:
        t,b=ADD[i];m=re.search(r'<!-- wp:heading[^>]*-->\s*<h[23][^>]*>(?:<strong>)?\s*'+re.escape(t)+r'\s*(?:</strong>)?</h[23]>',s);assert m,(i,t)
        s=s[:m.start()]+'\n\n'.join(b)+'\n\n'+s[m.start():]
    return s
for i in A:
    if i not in UNIR:A[i]['content']['raw']=base(i);D={int(k):v for k,v in json.load(open(AQ+'/relacionados.json')).items()}
M={ # correcciones a mano
9651:[9574,9272,11384,9568],11384:[9272,9574,9354,11359],9441:[9147,11819,11805,9669],12150:[13639,12147,12146],13620:[13621,12152,12154,12149],
13621:[13620,12149,12152,12154],9568:[9690,9574,9629,9651],8259:[8254,8720,8676,9513],8078:[8004,8713,8725,13628],11820:[11823,11819,9556,11796],
8126:[9623,8583,8112,8177],12153:[12152,12151,13621,9513],8145:[9507,11344,12145],9434:[9669,11816,11805,9604],8288:[8230,8267,8244,8117],8120:[9551,8516,8577],
9690:[9586,9568,9629],8589:[8579,9561,9623,8587],13629:[8162,13632,8177,13633],9534:[8162,9539,9687,11389],13632:[11344,13629,13633,12145],13633:[12148,11379,12146,12151],
9640:[9594,8035,8267,9645],13635:[13624,9477,9472,9287],8267:[8678,8244,9594,8035],8583:[8177,8162,9623,8126],13639:[13642,13645,13641,12150],13640:[13644,12439,8587,13646],
9556:[11819,11820,11823],11344:[12145,13632,8145,12154],9561:[9623,11379,8589,9586],11314:[13651,8511,11369,8237],12439:[8135,13640,8720,8192],12147:[12150,12146,12151,12148],
9528:[9629,9499,9522],11818:[9604,11823,11815,11314],8277:[8048,9681,9687,8035],8086:[9614,8676,8579],8230:[8288,8117,8099,8267],8099:[8117,8676,9361,8230],
13651:[12146,11344,12152,11374],12149:[12145,12152,13621,12154],9522:[8713,9528,9499,8078],11369:[9551,8516,11314],12151:[12146,13633,12153,12148],9507:[9629,8145,9528],
11354:[11374,11379,13633,8951],8105:[9660,8071,8674,8192],9499:[9513,9528,9507],9574:[9651,9272,11384]}
M.update({8901:[13624,8674,8192,13646,9354],8112:[9623,8583,8126,9645],8282:[9645,9017,9342,9623],9687:[8170,8048,8577,9477],8516:[11369,8120,9545,8518]})
NO=[9405,9472,9672] # pilares en medición y un post hecho con Elementor: reciben enlaces, no se tocan
# refuerzo: artículo que recibía menos de 3 -> quién más lo enlaza
X={13643:[9017,9348],8516:[9594,8511],8244:[8059,8004],9084:[13653,13625,8059,13652],9072:[11805,9441,9434,11815],13651:[11314,12146,8511,11344],9522:[8713,8078,9507],13640:[13644,8720,9354,8192],13639:[12150,12147,13646],
8277:[8048,9687],13629:[12148,8162],13632:[13629,9354],13630:[11795,11798],13635:[13624,8674],13623:[9477,13652],12439:[8192,8720],12437:[11359,9272],11389:[9243,9220],
9651:[9574,8267],9640:[9594,8035],9614:[8579,9147],8288:[8230],8259:[8720,8676,9507],8145:[9513,9507,11344],8120:[8516,11369],8135:[8720,8115],8105:[8071,8674],8099:[8117,8115,8220]}
q=lambda L:list(dict.fromkeys(UNIR.get(x,x) for x in L))
M={k:[x for x in q(v) if x!=k] for k,v in M.items() if k not in UNIR};X={k:q(v) for k,v in X.items() if k not in UNIR}
U={a['link']:i for i,a in A.items()};tit=lambda i:html.unescape(re.sub('<[^>]+>','',A[i]['title']['raw'])).strip()
ya=lambda i:{U[l] for l in re.findall(r'href="([^"#?]+)',A[i]['content']['raw']) if l in U and U[l]!=i}
def armar():
    R={i:[x for x in dict.fromkeys(M.get(i,D[i])) if x!=i and x not in ya(i)] for i in A if i not in NO and i not in UNIR}
    for t,L in X.items():
        for a in L:
            if a in R and t not in R[a] and t not in ya(a):R[a].append(t)
    N=Counter(x for i in A if i not in UNIR for x in ya(i))+Counter(x for v in R.values() for x in v)
    return R,N
def li(i):
    return f'<!-- wp:list-item -->\n<li><a href="{A[i]["link"]}">{html.escape(tit(i),quote=False)}</a></li>\n<!-- /wp:list-item -->\n'
def nuevo(i,L):
    s=A[i]['content']['raw'];assert 'cw-rel-v1' not in s
    j=s.find('Contenido relacionado</h3>')
    if j>0:
        k=s.find('</ul>',j);assert 0<k-j<2500,(i,k-j);return s[:k]+''.join(map(li,L))+s[k:]
    b='<!-- wp:heading -->\n<h2 class="wp-block-heading" id="le-puede-interesar">Le puede interesar</h2>\n<!-- /wp:heading -->\n\n<!-- wp:list {"className":"cw-rel-v1"} -->\n<ul class="wp-block-list cw-rel-v1">\n'+''.join(map(li,L))+'</ul>\n<!-- /wp:list -->'
    k=s.find('<!-- cta-ch-v1 -->')
    # el comentario puede ir dentro de un bloque HTML: entonces se inserta antes de ese bloque
    if k>0:
        h=s.rfind('<!-- wp:html',0,k)
        if h>=0 and s.find('<!-- /wp:html',h)>k:k=h
        return s[:k].rstrip()+'\n\n'+b+'\n\n'+s[k:]
    return s.rstrip()+'\n\n'+b
if __name__=='__main__':
    R,N=armar();F=AQ+'/hecho.json';H=json.load(open(F)) if os.path.exists(F) else {}
    if '--aplicar' in sys.argv:
        for i,L in R.items():
            if not L or str(i) in H:continue
            c=nuevo(i,L)
            for t in range(3):
                try:
                    m=api('GET',f'/posts/{i}?context=edit&_fields=modified_gmt,content')
                    if 'cw-rel-v1' in m['content']['raw'] or m['content']['raw']==c:break
                    if m['modified_gmt']!=A[i]['modified_gmt']:print('CAMBIÓ, se salta',i,A[i]['slug'],flush=True);c=None;break
                    time.sleep(2);r=api('POST',f'/posts/{i}?context=edit&_fields=id,content',{'content':c});assert A[L[0]]['link'] in r['content']['raw'];break
                except AssertionError:raise
                except Exception as x:print('reintento',i,x,flush=True);time.sleep(90)
            else:raise SystemExit(f'PARO en {i}')
            if c:H[i]=L;json.dump(H,open(F,'w'));print(len(H),i,A[i]['slug'],len(L),flush=True)
            time.sleep(6)
        print('LISTO')
    elif '--revertir' in sys.argv:
        for i in H:api('POST',f'/posts/{i}',{'content':ORIG[int(i)]});time.sleep(8);print('revertido',i)
    else:
        print('posts con bloque',sum(bool(v) for v in R.values()),'enlaces',sum(map(len,R.values())),'recibidos',sorted(Counter(N[i] for i in A if i not in UNIR).items()))
        print('menos de 3',[(N[i],A[i]['slug']) for i in A if N[i]<3 and i not in UNIR]);print('pocos',[(i,len(v)) for i,v in R.items() if len(v)<3])
        z=Counter()
        for i,L in R.items():
            if L:
                c=nuevo(i,L);s=A[i]['content']['raw'];z['lista existente' if 'cw-rel-v1' not in c else 'antes del cta' if 'cta-ch-v1' in s else 'final']+=1
                assert len(re.findall('<!-- wp:',c))-len(re.findall('<!-- wp:',s))==len(re.findall('<!-- /wp:',c))-len(re.findall('<!-- /wp:',s))
        print(z);print('enlaces viejos corregidos',[i for i in A if i not in UNIR and i not in ADD and A[i]['content']['raw']!=ORIG[i]]);print('destinos',[(i,len(re.sub('<[^>]+>','',ORIG[i]).split()),len(re.sub('<[^>]+>','',A[i]['content']['raw']).split())) for i in ADD]);print('NO con cambios',[i for i in NO if A[i]['content']['raw']!=ORIG[i]])
        print('anclas 2025',[tit(i) for i in A if '2025' in tit(i)][:20])
