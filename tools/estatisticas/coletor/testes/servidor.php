<?php
/**
 * Site de teste para o servidor embutido do PHP: uma página, o r.js e as rotas do plugin.
 * Uso: STC_MANTER=1 STC_AMBIENTE=local STC_CASA=http://127.0.0.1:8099 STC_BD_SOCKET=... php -S 127.0.0.1:8099 servidor.php
 */

$caminho = parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH );
if ( '/wp-content/plugins/space-today-coletor/assets/r.js' === $caminho ) {
	header( 'Content-Type: text/javascript' );
	readfile( dirname( __DIR__ ) . '/space-today-coletor/assets/r.js' );
	return true;
}

require __DIR__ . '/wp-falso.php';

if ( 0 === strpos( $caminho, '/wp-json/' ) ) {
	// Site que fecha a REST a anônimos: serve para testar a reserva.
	if ( getenv( 'STC_REST_FECHADA' ) && '/wp-json/spacetoday/v1/v' === $caminho ) {
		http_response_code( 401 );
		return true;
	}
	do_action( 'rest_api_init' );
	$r = stc_despachar( new WP_REST_Request( substr( $caminho, 8 ), $_GET, $_POST, getallheaders() ) );
	http_response_code( $r->status );
	header( 'Content-Type: application/json; charset=UTF-8' );
	foreach ( $r->headers as $k => $v ) {
		header( "$k: $v" );
	}
	if ( 204 !== $r->status ) {
		echo json_encode( $r->data, JSON_UNESCAPED_UNICODE );
	}
	return true;
}
if ( '/wp-admin/admin-ajax.php' === $caminho ) {
	do_action( 'wp_ajax_nopriv_stc_v' );
	return true;
}
if ( '/favicon.ico' === $caminho ) {
	http_response_code( 404 );
	return true;
}

$tipos = array( '/' => 'home', '/perdida/' => '404' );
if ( isset( $_GET['s'] ) ) {
	$GLOBALS['stc_mundo']['pagina']['tipo'] = 'busca';
} elseif ( isset( $tipos[ $caminho ] ) ) {
	$GLOBALS['stc_mundo']['pagina']['tipo'] = $tipos[ $caminho ];
} else {
	$GLOBALS['stc_mundo']['pagina']['url'] = $caminho;
}
?>
<!doctype html>
<html lang="pt-BR"><meta charset="utf-8"><title>Teste</title>
<body>
<article>
	<p><a id="saida" href="http://localhost:1/loja/item?x=1" data-st-evento="afiliado"><span>Loja</span></a>
	<a id="interno" href="/outra/">Outra</a> <?php echo STC_Rotas::atalho_nao_contar(); // phpcs:ignore ?></p>
	<form id="f" data-st-evento="newsletter" onsubmit="return false"><button id="assinar">Assinar</button></form>
	<div style="height:6000px"></div>
</article>
<?php STC_Rotas::injetar(); ?>
</body></html>
