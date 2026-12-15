import sys,json,time;sys.path[:0]=['.','/private/tmp/claude-501/s/530322692457/scratchpad']
from metas import *;from cosapi import *
import base64
datos=dict(p={str(k):v for k,v in PAGINAS.items()},t=[[a,b,*v] for (a,b),v in LISTADOS.items()])
b=base64.b64encode(json.dumps(datos,ensure_ascii=False).encode()).decode()
php='''
add_action( 'init', function () {
	if ( get_option( 'cosmos_seo_dic2026b' ) ) { return; }
	update_option( 'cosmos_seo_dic2026b', 'en curso', false );
	$d = json_decode( base64_decode( 'B64' ), true );
	$n = 'Cosmos Bienes Raíces';
	try {
	$o = get_option( 'wpseo_titles' );
	$o['website_name'] = $n; $o['company_name'] = $n; $o['alternate_website_name'] = 'Inmobiliaria Cosmos'; $o['company_alternate_name'] = 'Inmobiliaria Cosmos';
	$o['org-email'] = 'info@bienesraicescosmos.com'; $o['org-phone'] = '+593988539308';
	$o['noindex-tax-post_tag'] = true; $o['noindex-author-wpseo'] = true;
	$o['title-tax-category'] = '%%term_title%%: guías y consejos %%page%% %%sep%% %%sitename%%';
	foreach ( array( 'ciudad-propiedad', 'tipo-propiedad', 'tipo-operacion' ) as $x ) { $o[ 'title-tax-' . $x ] = 'Propiedades en %%term_title%% %%page%% %%sep%% %%sitename%%'; }
	update_option( 'wpseo_titles', $o );
	foreach ( $d['p'] as $id => $v ) { update_post_meta( (int) $id, '_yoast_wpseo_title', $v[0] ); update_post_meta( (int) $id, '_yoast_wpseo_metadesc', $v[1] ); }
	$tm = get_option( 'wpseo_taxonomy_meta' ); if ( ! is_array( $tm ) ) { $tm = array(); }
	$log = array();
	remove_filter( 'pre_term_description', 'wp_filter_kses' );
	foreach ( $d['t'] as $v ) {
		$t = get_term_by( 'slug', $v[1], $v[0] );
		if ( ! $t ) { $log[] = 'sin ' . $v[1]; continue; }
		$tm[ $v[0] ][ $t->term_id ] = array_merge( isset( $tm[ $v[0] ][ $t->term_id ] ) ? $tm[ $v[0] ][ $t->term_id ] : array(), array( 'wpseo_title' => $v[2], 'wpseo_desc' => $v[3] ) );
		update_term_meta( $t->term_id, 'cosmos_h1', $v[4] );
		if ( $v[5] ) { wp_update_term( $t->term_id, $v[0], array( 'description' => $v[5] ) ); }
	}
	update_option( 'wpseo_taxonomy_meta', $tm );
	global $wpdb; $wpdb->query( "DELETE FROM {$wpdb->prefix}yoast_indexable WHERE object_type IN ('post','term','home-page','post-type-archive','user')" );
	update_option( 'cosmos_seo_dic2026b', 'listo ' . implode( ', ', $log ), false );
	} catch ( Throwable $e ) { update_option( 'cosmos_seo_dic2026b', 'fallo ' . $e->getMessage() . ' ' . basename( $e->getFile() ) . ':' . $e->getLine(), false ); }
}, 99 );
'''.replace('B64',b)
r=call('POST','/code-snippets/v1/snippets/7',{'name':'Cosmos: carga única de títulos (dic 2026)','code':php,'scope':'global','active':True});print(r['id'],r['active'],r.get('code_error'))
try: print('ajustes',call('POST','/wp/v2/settings',{'description':'Inmobiliaria en Otavalo con más de 20 años de experiencia en Imbabura.'})['description'])
except Exception as e: print('descripcion:',str(e)[:200])
try: print(call('POST','/wp/v2/settings',{'timezone':'America/Guayaquil'})['timezone'])
except Exception as e: print('zona:',str(e)[:200])
time.sleep(5);urllib.request.urlopen(urllib.request.Request('https://www.bienesraicescosmos.com/?v='+str(time.time()),headers={'User-Agent':UA}),timeout=120).read()
print(sql("select option_name,option_value from wp0i_options where option_name in ('cosmos_seo_dic2026b','blogname','timezone_string')"))
if 'listo' in str(sql("select option_value from wp0i_options where option_name='cosmos_seo_dic2026b'")): print(call('POST',f"/code-snippets/v1/snippets/{r['id']}",{'active':False}).get('active'))
