"""Recupera las tablas completas desde los lotes: {slug: [tabla,...]}. tabla = [cabecera, fila, fila...]"""
import sys,glob,os,json,runpy
AQ=os.path.dirname(os.path.abspath(__file__));T={}
def busca(o):
    if isinstance(o,dict):
        if 'slug' in o:
            L=[]
            def r(x):
                if isinstance(x,dict):
                    if 'tabla' in x:L.append([list(f) for f in x['tabla']])
                    [r(v) for k,v in x.items() if k!='tabla']
                elif isinstance(x,(list,tuple)):[r(v) for v in x]
            r(o)
            if L:T[o['slug']]=L
        else:[busca(v) for v in o.values()]
    elif isinstance(o,(list,tuple)):[busca(v) for v in o]
def cargar():
    for d in ['septiembre-2026','octubre-2026','octubre-2026-tanda2','noviembre-2026','diciembre-2026']:
        D=AQ+'/../'+d
        for f in sorted(glob.glob(D+'/lote_*.py')):
            for m in('comun','gutenberg'):sys.modules.pop(m,None)
            sys.path[:0]=[D,AQ+'/../octubre-2026'];a=os.getcwd();os.chdir(D)
            try:g=runpy.run_path(f,run_name='x');[busca(v) for k,v in g.items() if not k.startswith('__')]
            except BaseException as e:print('ERR',f,repr(e)[:200])
            os.chdir(a);del sys.path[:2]
    return T
if __name__=='__main__':
    cargar();json.dump(T,open(AQ+'/tablas.json','w'),ensure_ascii=False,indent=1);print(len(T))
