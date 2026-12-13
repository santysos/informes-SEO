from comun import *
A=[]
for p in range(1,20):
    x=api('GET',f'/posts?context=edit&status=publish&per_page=40&page={p}&_fields=id,slug,link,title,content,modified_gmt,categories,meta');A+=x;time.sleep(6)
    if len(A)>=240:break
for a in A:a['el']=bool((a.pop('meta') or {}).get('_elementor_edit_mode')) if 'meta' in a else False
os.makedirs(AQ+'/antes',exist_ok=True);json.dump(A,open(AQ+'/antes/posts.json','w'),ensure_ascii=False);print(len(A))
