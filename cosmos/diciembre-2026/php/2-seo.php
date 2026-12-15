/* Cosmos — SEO: descripción de las fichas y páginas de ciudad, tipo y operación. */
function cosmos_seo_num( $v ) { return (float) preg_replace( '/[^0-9.]/', '', (string) $v ); }

function cosmos_seo_desc_propiedad( $id ) {
	$t   = wp_get_post_terms( $id, 'tipo-propiedad', array( 'fields' => 'names' ) );
	$c   = wp_get_post_terms( $id, 'ciudad-propiedad', array( 'fields' => 'names' ) );
	$o   = wp_get_post_terms( $id, 'tipo-operacion', array( 'fields' => 'slugs' ) );
	$m   = function ( $k ) use ( $id ) { return trim( (string) get_post_meta( $id, $k, true ) ); };
	$sec = $m( 'sector' );
	$gen = array( 'urbano', 'rural', 'semi urbano', 'centro' );
	$txt = get_the_title( $id ) . '. ';
	$lug = array();
	if ( $sec && ! in_array( mb_strtolower( $sec ), $gen, true ) && false === mb_stripos( $txt, $sec ) ) { $lug[] = 'sector ' . $sec; }
	if ( ! is_wp_error( $c ) && $c && false === mb_stripos( $txt, $c[0] ) ) { $lug[] = $c[0]; }
	$d = array();
	if ( $a = cosmos_seo_num( $m( 'area_total' ) ) ) { $d[] = $a >= 10000 ? rtrim( rtrim( number_format( $a / 10000, 1, ',', '.' ), '0' ), ',' ) . ' ha de terreno' : number_format( $a, 0, ',', '.' ) . ' m² de terreno'; }
	if ( $a = cosmos_seo_num( $m( 'area_construida' ) ) ) { $d[] = number_format( $a, 0, ',', '.' ) . ' m² de construcción'; }
	if ( $a = (int) $m( 'habitaciones' ) ) { $d[] = $a . ( 1 === $a ? ' habitación' : ' habitaciones' ); }
	if ( $a = (int) $m( 'banos' ) ) { $d[] = $a . ( 1 === $a ? ' baño' : ' baños' ); }
	if ( $lug ) { $txt .= ucfirst( implode( ', ', $lug ) ) . '. '; }
	if ( $d ) { $txt .= ucfirst( implode( ', ', $d ) ) . '. '; }
	$est = $m( 'estado_publicacion' );
	if ( 'vendida' === $est || 'rentada' === $est ) {
		return $txt . 'Esta propiedad ya fue ' . $est . '; vea otras parecidas en Cosmos Bienes Raíces.';
	}
	if ( $p = cosmos_seo_num( $m( 'precio' ) ) ) {
		$arr  = ! is_wp_error( $o ) && array( 'arriendo' ) === array_values( $o );
		$txt .= ( $arr ? 'Arriendo: $' : 'Precio: $' ) . number_format( $p, 0, ',', '.' ) . ( $arr ? ' al mes. ' : '. ' );
	}
	return $txt . 'Fotos y visitas con Cosmos Bienes Raíces.';
}
function cosmos_seo_filtro_desc( $desc ) {
	return ( ! $desc && is_singular( 'propiedades' ) ) ? cosmos_seo_desc_propiedad( get_queried_object_id() ) : $desc;
}
add_filter( 'wpseo_metadesc', 'cosmos_seo_filtro_desc' );
add_filter( 'wpseo_opengraph_desc', function ( $d ) { return is_singular( 'propiedades' ) ? cosmos_seo_desc_propiedad( get_queried_object_id() ) : $d; } );

function cosmos_es_listado() { return is_tax( array( 'ciudad-propiedad', 'tipo-propiedad', 'tipo-operacion' ) ); }

/* Vendidas y rentadas salen del listado, igual que en /propiedades/. */
add_action( 'pre_get_posts', function ( $q ) {
	if ( is_admin() || ! $q->is_main_query() || ! $q->is_tax( array( 'ciudad-propiedad', 'tipo-propiedad', 'tipo-operacion' ) ) ) { return; }
	$q->set( 'posts_per_page', 24 );
	$q->set( 'meta_query', array(
		'relation' => 'OR',
		array( 'key' => 'estado_publicacion', 'compare' => 'NOT EXISTS' ),
		array( 'key' => 'estado_publicacion', 'value' => array( 'vendida', 'rentada' ), 'compare' => 'NOT IN' ),
	) );
} );

function cosmos_h1_listado( $t ) {
	$h = get_term_meta( $t->term_id, 'cosmos_h1', true );
	if ( $h ) { return $h; }
	if ( 'ciudad-propiedad' === $t->taxonomy ) { return 'Propiedades en venta en ' . $t->name; }
	if ( 'tipo-operacion' === $t->taxonomy ) { return 'Propiedades en ' . mb_strtolower( $t->name ); }
	return $t->name . ': propiedades disponibles';
}
add_shortcode( 'cosmos_listado_titulo', function () {
	$t = get_queried_object();
	if ( ! $t instanceof WP_Term ) { return ''; }
	$p = max( 1, (int) get_query_var( 'paged' ) );
	$o = '<div class="cbr-lst-hero"><p class="cbr-lst-miga"><a href="/">Inicio</a> › <a href="/propiedades/">Propiedades</a> › ' . esc_html( $t->name ) . '</p><h1>' . esc_html( cosmos_h1_listado( $t ) . ( $p > 1 ? ', página ' . $p : '' ) ) . '</h1>';
	if ( 1 === $p && $t->description ) { $o .= '<div class="cbr-lst-intro">' . wpautop( wp_kses_post( $t->description ) ) . '</div>'; }
	return $o . '</div>';
} );
add_shortcode( 'cosmos_listado_paginas', function () {
	global $wp_query;
	$p = paginate_links( array( 'total' => $wp_query->max_num_pages, 'prev_text' => 'Anterior', 'next_text' => 'Siguiente' ) );
	return $p ? '<nav class="cbr-lst-pag" aria-label="Páginas">' . $p . '</nav>' : '';
} );
add_shortcode( 'cosmos_listado_enlaces', function () {
	$a = get_queried_object();
	$o = '<div class="cbr-lst-enl">';
	foreach ( array( 'ciudad-propiedad' => 'Por ciudad', 'tipo-propiedad' => 'Por tipo' ) as $tx => $n ) {
		$o .= '<h2>' . $n . '</h2><p>';
		foreach ( get_terms( array( 'taxonomy' => $tx, 'hide_empty' => true, 'orderby' => 'count', 'order' => 'DESC' ) ) as $t ) {
			if ( $a instanceof WP_Term && $a->term_id === $t->term_id ) { continue; }
			$o .= '<a href="' . esc_url( get_term_link( $t ) ) . '">' . esc_html( mb_convert_case( $t->name, MB_CASE_TITLE ) ) . '</a> ';
		}
		$o .= '</p>';
	}
	return $o . '</div>';
} );
