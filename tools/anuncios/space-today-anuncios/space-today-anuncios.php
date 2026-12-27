<?php
/**
 * Plugin Name: Space Today Anúncios e Privacidade
 * Description: Aviso de cookies com aceitar e recusar, links de privacidade no rodapé, anúncios do Google só em matérias liberadas e ads.txt.
 * Version: 1.0.0
 * Requires at least: 6.2
 * Requires PHP: 7.4
 * Author: Space Today
 * License: GPL-2.0-or-later
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }

define( 'STA_VERSAO', '1.0.0' );
define( 'STA_COOKIE', 'sta_escolha' );

/* ---------- Ajustes ---------- */

function sta_padrao() {
	return array(
		'google_tag'   => '',          // GT-… ou G-…
		'meta_pixel'   => '',          // só números
		'adsense'      => '',          // ca-pub-…
		'anuncios'     => 0,           // liga os blocos
		'bloco_meio'   => '',          // número do bloco dentro do texto
		'bloco_fim'    => '',          // número do bloco do fim
		'desde'        => '2026-09-01',
		'fora'         => '',          // IDs separados por vírgula
		'pag_priv'     => 'politica-de-privacidade-do-space-today',
		'pag_termos'   => 'termos-de-uso-do-space-today',
		'pag_sobre'    => 'sobre-nos',
		'pag_contato'  => 'contato',
	);
}
function sta_op( $k ) {
	$o = wp_parse_args( (array) get_option( 'sta_ajustes', array() ), sta_padrao() );
	return $o[ $k ];
}
function sta_limpa( $e ) {
	$e = (array) $e; $s = sta_padrao();
	$t = function ( $k ) use ( $e ) { return isset( $e[ $k ] ) && is_scalar( $e[ $k ] ) ? trim( (string) $e[ $k ] ) : ''; };
	$s['google_tag']  = preg_match( '/^(GT|G)-[A-Z0-9]{4,20}$/', strtoupper( $t( 'google_tag' ) ) ) ? strtoupper( $t( 'google_tag' ) ) : '';
	$s['meta_pixel']  = preg_match( '/^\d{8,20}$/', $t( 'meta_pixel' ) ) ? $t( 'meta_pixel' ) : '';
	$pub = preg_replace( '/^(ca-)?pub-/', '', strtolower( $t( 'adsense' ) ) );
	$s['adsense']     = preg_match( '/^\d{16}$/', $pub ) ? 'ca-pub-' . $pub : '';
	$s['anuncios']    = empty( $e['anuncios'] ) ? 0 : 1;
	foreach ( array( 'bloco_meio', 'bloco_fim' ) as $k ) { $s[ $k ] = preg_match( '/^\d{6,20}$/', $t( $k ) ) ? $t( $k ) : ''; }
	$s['desde']       = preg_match( '/^\d{4}-\d{2}-\d{2}$/', $t( 'desde' ) ) ? $t( 'desde' ) : sta_padrao()['desde'];
	$s['fora']        = implode( ',', array_filter( array_map( 'absint', explode( ',', $t( 'fora' ) ) ) ) );
	foreach ( array( 'pag_priv', 'pag_termos', 'pag_sobre', 'pag_contato' ) as $k ) { $s[ $k ] = sanitize_title( $t( $k ) ); }
	return $s;
}
add_action( 'admin_init', function () {
	register_setting( 'sta', 'sta_ajustes', array( 'type' => 'array', 'sanitize_callback' => 'sta_limpa' ) );
} );

/* ---------- Quais matérias podem ter anúncio ---------- */

function sta_palavras( $h ) { return count( preg_split( '/\s+/', wp_strip_all_tags( $h ), -1, PREG_SPLIT_NO_EMPTY ) ); }
/** Devolve '' se pode; senão, o motivo. */
function sta_motivo( $post ) {
	$post = get_post( $post );
	if ( ! $post || 'post' !== $post->post_type || 'publish' !== $post->post_status ) { return 'não é matéria publicada'; }
	if ( post_password_required( $post ) ) { return 'matéria com senha'; }
	if ( in_array( (int) $post->ID, array_map( 'intval', explode( ',', sta_op( 'fora' ) ) ), true ) ) { return 'está na lista de exceções'; }
	if ( substr( $post->post_date, 0, 10 ) < sta_op( 'desde' ) ) { return 'anterior à data liberada'; }
	$c = html_entity_decode( $post->post_content, ENT_QUOTES, 'UTF-8' );
	if ( preg_match( '/Getty\s*Images|Shutterstock/iu', $c ) ) { return 'cita foto de agência'; }
	if ( preg_match( '/\bBY[-\s]NC\b|by-nc|não[-\s]comercial|non-?commercial/iu', $c ) ) { return 'tem figura de uso não comercial'; }
	if ( sta_palavras( $c ) < 250 ) { return 'texto curto demais'; }
	return '';
}
function sta_pronto() { return sta_op( 'anuncios' ) && sta_op( 'adsense' ) && ( sta_op( 'bloco_meio' ) || sta_op( 'bloco_fim' ) ); }
function sta_previa() { return isset( $_GET['sta_previa'] ) && current_user_can( 'manage_options' ); } // phpcs:ignore

/* ---------- Blocos dentro da matéria ---------- */

function sta_bloco( $slot ) {
	if ( sta_previa() ) { return '<div class="sta-anuncio sta-previa"><span>Publicidade</span><div>Lugar do anúncio</div></div>'; }
	if ( ! $slot ) { return ''; }
	return '<div class="sta-anuncio" hidden data-slot="' . esc_attr( $slot ) . '"><span>Publicidade</span></div>';
}
/** Posições logo depois de parágrafos que não estão dentro de figura, lista, tabela, citação ou caixa. */
function sta_paragrafos( $html ) {
	$pos = array(); $dentro = 0;
	if ( ! preg_match_all( '~<(/?)(p|figure|ul|ol|table|blockquote|div|section|aside|details|pre|iframe)\b[^>]*>~i', $html, $m, PREG_OFFSET_CAPTURE | PREG_SET_ORDER ) ) { return $pos; }
	foreach ( $m as $t ) {
		$fecha = '/' === $t[1][0]; $tag = strtolower( $t[2][0] );
		if ( 'p' === $tag ) { if ( $fecha && 0 === $dentro ) { $pos[] = $t[0][1] + strlen( $t[0][0] ); } continue; }
		$dentro = max( 0, $dentro + ( $fecha ? -1 : 1 ) );
	}
	return $pos;
}
add_filter( 'the_content', function ( $html ) {
	if ( ! is_singular( 'post' ) || ! in_the_loop() || ! is_main_query() || is_feed() ) { return $html; }
	if ( ! sta_previa() && ! sta_pronto() ) { return $html; }
	if ( '' !== sta_motivo( get_the_ID() ) ) { return $html; }
	$pos = sta_paragrafos( $html ); $n = count( $pos ); $em = array(); $ultimo = 0; $postos = 0;
	foreach ( $pos as $i => $p ) {
		$k = $i + 1;
		if ( $k < 3 || $n - $k < 3 || $postos >= 4 ) { continue; }
		$palavras = sta_palavras( substr( $html, $ultimo, $p - $ultimo ) );
		if ( $palavras < ( $postos ? 450 : 120 ) ) { continue; }
		// Nunca entre um título e o seu texto, nem colado numa figura.
		if ( preg_match( '~^\s*<(figure|ul|ol|table)~i', substr( $html, $p, 60 ) ) ) { continue; }
		$em[] = $p; $ultimo = $p; $postos++;
	}
	foreach ( array_reverse( $em ) as $p ) { $html = substr( $html, 0, $p ) . sta_bloco( sta_op( 'bloco_meio' ) ) . substr( $html, $p ); }
	return $html . sta_bloco( sta_op( 'bloco_fim' ) );
}, 90 );

/* ---------- Cabeçalho, aviso e rodapé ---------- */

add_action( 'wp_head', function () {
	if ( sta_op( 'adsense' ) ) { echo '<meta name="google-adsense-account" content="' . esc_attr( sta_op( 'adsense' ) ) . '">' . "\n"; }
}, 1 );
function sta_link( $k ) { $p = get_page_by_path( sta_op( $k ) ); return $p && 'publish' === $p->post_status ? get_permalink( $p ) : ''; }

add_action( 'wp_enqueue_scripts', function () {
	$b = plugin_dir_url( __FILE__ ) . 'assets/';
	wp_enqueue_style( 'sta', $b . 'sta.css', array(), STA_VERSAO );
	wp_enqueue_script( 'sta', $b . 'sta.js', array(), STA_VERSAO, array( 'in_footer' => true, 'strategy' => 'defer' ) );
	wp_add_inline_script( 'sta', 'var STA=' . wp_json_encode( array(
		'cookie'  => STA_COOKIE,
		'google'  => sta_op( 'google_tag' ),
		'meta'    => sta_op( 'meta_pixel' ),
		'adsense' => is_singular( 'post' ) && sta_pronto() && ! sta_previa() ? sta_op( 'adsense' ) : '',
	) ) . ';', 'before' );
} );
// O Burst grava um cookie próprio: só roda depois do aceite.
add_filter( 'script_loader_tag', function ( $tag, $handle ) {
	return 'burst' === $handle && ! is_admin() ? preg_replace( '~<script(?![^>]*\btype=)~', '<script type="text/plain" data-sta="medicao"', $tag, 1 ) : $tag;
}, 99, 2 );

add_action( 'wp_footer', function () {
	$links = array( 'pag_sobre' => 'Sobre', 'pag_contato' => 'Contato', 'pag_priv' => 'Política de privacidade', 'pag_termos' => 'Termos de uso' );
	echo '<nav class="sta-rodape" aria-label="Informações do site">';
	foreach ( $links as $k => $t ) { $u = sta_link( $k ); if ( $u ) { echo '<a href="' . esc_url( $u ) . '">' . esc_html( $t ) . '</a>'; } }
	echo '<button type="button" data-sta-abrir>Preferências de cookies</button></nav>';
	$priv = sta_link( 'pag_priv' );
	?>
<div class="sta-aviso" role="dialog" aria-labelledby="sta-t" aria-describedby="sta-d" hidden>
	<h2 id="sta-t" tabindex="-1">Sua privacidade no Space Today</h2>
	<p id="sta-d">Com a sua permissão, usamos cookies para medir a audiência e mostrar anúncios, que mantêm o site gratuito. Você pode recusar e ler tudo do mesmo jeito.<?php if ( $priv ) { echo ' <a href="' . esc_url( $priv ) . '">Ler a política de privacidade</a>'; } ?></p>
	<div class="sta-escolhas" hidden>
		<label><input type="checkbox" checked disabled> <span><b>Necessários</b> Guardam esta escolha e o funcionamento do site.</span></label>
		<label><input type="checkbox" name="medicao"> <span><b>Medição</b> Mostram quais matérias são mais lidas (Google e Burst).</span></label>
		<label><input type="checkbox" name="anuncios"> <span><b>Anúncios</b> Permitem anúncios do Google e medição de campanhas da Meta.</span></label>
	</div>
	<div class="sta-botoes">
		<button type="button" data-sta="aceitar">Aceitar</button>
		<button type="button" data-sta="recusar">Recusar</button>
		<button type="button" class="sta-leve" data-sta="escolher" aria-expanded="false">Escolher</button>
		<button type="button" class="sta-leve" data-sta="salvar" hidden>Salvar escolha</button>
	</div>
</div>
	<?php
}, 5 );

/* ---------- ads.txt ---------- */

add_action( 'init', function () {
	$c = isset( $_SERVER['REQUEST_URI'] ) ? strtok( (string) wp_unslash( $_SERVER['REQUEST_URI'] ), '?' ) : ''; // phpcs:ignore
	if ( '/ads.txt' !== $c || ! sta_op( 'adsense' ) ) { return; }
	header( 'Content-Type: text/plain; charset=utf-8' );
	header( 'Cache-Control: public, max-age=3600' );
	echo 'google.com, ' . esc_html( substr( sta_op( 'adsense' ), 3 ) ) . ", DIRECT, f08c47fec0942fa0\n";
	exit;
}, 1 );

/* ---------- Tela de ajustes ---------- */

add_action( 'admin_menu', function () {
	add_options_page( 'Anúncios e Privacidade', 'Anúncios e Privacidade', 'manage_options', 'sta', 'sta_tela' );
} );
add_action( 'admin_notices', function () {
	if ( current_user_can( 'manage_options' ) && ( sta_op( 'google_tag' ) || sta_op( 'meta_pixel' ) ) && is_plugin_active( 'space-today-tracking/space-today-tracking.php' ) ) {
		echo '<div class="notice notice-warning"><p><b>Anúncios e Privacidade:</b> o plugin Space Today Tracking também está ligado e carrega Google e Meta antes da permissão do leitor. Desative-o.</p></div>';
	}
} );
function sta_tela() {
	$campos = array(
		'google_tag' => array( 'Tag do Google', 'Exemplo: GT-ABC1234. Só carrega depois do aceite.' ),
		'meta_pixel' => array( 'Pixel da Meta', 'Só números. Deixe vazio se não faz campanha no Facebook ou Instagram.' ),
		'adsense'    => array( 'Código do AdSense', 'Exemplo: ca-pub-0000000000000000. Cria o ads.txt e identifica o site para o Google.' ),
		'bloco_meio' => array( 'Bloco no meio do texto', 'Número do bloco criado no AdSense.' ),
		'bloco_fim'  => array( 'Bloco no fim do texto', 'Número do bloco criado no AdSense.' ),
		'desde'      => array( 'Anúncios em matérias desde', 'Formato AAAA-MM-DD. Matérias anteriores ficam sem anúncio.' ),
		'fora'       => array( 'Matérias sem anúncio', 'Números das matérias, separados por vírgula.' ),
		'pag_sobre'  => array( 'Página Sobre', 'Final do endereço da página.' ),
		'pag_contato' => array( 'Página Contato', 'Final do endereço da página.' ),
		'pag_priv'   => array( 'Página de privacidade', 'Final do endereço da página.' ),
		'pag_termos' => array( 'Página de termos', 'Final do endereço da página.' ),
	);
	echo '<div class="wrap"><h1>Anúncios e Privacidade</h1><form method="post" action="options.php">';
	settings_fields( 'sta' );
	echo '<table class="form-table"><tr><th>Anúncios</th><td><label><input type="checkbox" name="sta_ajustes[anuncios]" value="1" ' . checked( 1, sta_op( 'anuncios' ), false ) . '> Mostrar anúncios nas matérias liberadas</label><p class="description">Só ligue depois da aprovação do Google.</p></td></tr>';
	foreach ( $campos as $k => $c ) {
		printf( '<tr><th><label for="sta-%1$s">%2$s</label></th><td><input class="regular-text" id="sta-%1$s" name="sta_ajustes[%1$s]" value="%3$s"><p class="description">%4$s</p></td></tr>', esc_attr( $k ), esc_html( $c[0] ), esc_attr( sta_op( $k ) ), esc_html( $c[1] ) );
	}
	echo '</table>'; submit_button( 'Salvar' ); echo '</form>';
	echo '<h2>Últimas 30 matérias</h2><p>Para ver os lugares dos anúncios antes de ligar, abra uma matéria liberada por aqui. Só administradores veem essa prévia.</p><table class="widefat striped"><thead><tr><th>Matéria</th><th>Anúncio</th></tr></thead><tbody>';
	foreach ( get_posts( array( 'numberposts' => 30 ) ) as $p ) {
		$m = sta_motivo( $p );
		echo '<tr><td><a href="' . esc_url( add_query_arg( 'sta_previa', 1, get_permalink( $p ) ) ) . '">' . esc_html( get_the_title( $p ) ) . '</a></td><td>' . ( $m ? 'Não: ' . esc_html( $m ) : 'Liberado' ) . '</td></tr>';
	}
	echo '</tbody></table></div>';
}
