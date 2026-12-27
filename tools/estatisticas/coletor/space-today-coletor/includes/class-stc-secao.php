<?php
/**
 * Conta as páginas que o plugin Space Today Newsletter entrega prontas, fora do tema.
 *
 * Elas não passam por wp_footer e saem em origem isolada (CSP sandbox): o r.js entra na saída, só para
 * navegador de leitor. Robô e programa de envio da newsletter recebem o arquivo byte a byte.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

final class STC_Secao {

	const PASTA = '/newsletter-astrobiologia/';

	/** Só caminho de página desta seção, em letras simples; o resto devolve ''. */
	public static function caminho( $uri ) {
		$c    = (string) wp_parse_url( (string) $uri, PHP_URL_PATH );
		$c    = (string) preg_replace( '~/index\.html$~D', '/', $c );
		$raiz = self::raiz();
		return 0 === strpos( $c, $raiz ) && preg_match( '~^(?:[A-Za-z0-9_\-]+/|[A-Za-z0-9_\-]+\.html$)*$~D', substr( $c, strlen( $raiz ) ) ) && strlen( $c ) <= 300 ? $c : '';
	}

	public static function raiz() {
		return rtrim( (string) wp_parse_url( home_url( '/' ), PHP_URL_PATH ), '/' ) . self::PASTA;
	}

	/** Página isolada não informa de onde partiu o envio: vale a assinatura que só este site emite. */
	public static function assinada( $d, $s ) {
		$p = explode( '|', $d, 5 );
		return 5 === count( $p ) && 0 === strpos( $p[4], self::raiz() ) && hash_equals( STC_Coleta::assinar( $d ), $s );
	}

	/** Roda antes da entrega da newsletter (template_redirect, prioridade 0). */
	public static function preparar() {
		$ua = isset( $_SERVER['HTTP_USER_AGENT'] ) ? sanitize_text_field( wp_unslash( $_SERVER['HTTP_USER_AGENT'] ) ) : '';
		$c  = isset( $_SERVER['REQUEST_URI'] ) ? self::caminho( wp_unslash( $_SERVER['REQUEST_URI'] ) ) : ''; // phpcs:ignore WordPress.Security.ValidatedSanitizedInput -- caminho() só aceita letras simples.
		if ( '' === $c || ! class_exists( 'Space_Today_Newsletter', false ) || ! get_query_var( 'stn_secao' )
			|| ! isset( $_SERVER['REQUEST_METHOD'] ) || 'GET' !== $_SERVER['REQUEST_METHOD']
			|| false === strpos( $ua, 'Mozilla/' ) || STC_Classifica::robo( $ua ) || current_user_can( 'edit_posts' ) ) {
			return;
		}
		$codigo = STC_Rotas::codigo( '0|page|0|0|' . $c, array( 'o' => 1 ) );
		$marca  = '-st' . substr( hash( 'sha256', $codigo ), 0, 8 );

		// Cópia guardada pelo navegador só vale se já tiver este mesmo contador.
		unset( $_SERVER['HTTP_IF_MODIFIED_SINCE'] );
		$tem = isset( $_SERVER['HTTP_IF_NONE_MATCH'] ) ? (string) wp_unslash( $_SERVER['HTTP_IF_NONE_MATCH'] ) : ''; // phpcs:ignore WordPress.Security.ValidatedSanitizedInput
		unset( $_SERVER['HTTP_IF_NONE_MATCH'] );
		if ( preg_match( '~([0-9a-f]{32})' . $marca . '~', $tem, $m ) ) {
			$_SERVER['HTTP_IF_NONE_MATCH'] = '"' . $m[1] . '"';
		}

		while ( ob_get_level() > 0 && @ob_end_clean() ) { // phpcs:ignore WordPress.PHP.NoSilencedErrors -- o mesmo que a newsletter faz.
			continue;
		}
		// A newsletter fecha os buffers que encontra; este não pode ser fechado e sai sozinho no fim do pedido.
		remove_action( 'shutdown', 'wp_ob_end_flush_all', 1 );
		ob_start(
			static function ( $html ) use ( $codigo, $marca ) {
				return self::por( $html, $codigo, $marca );
			},
			0,
			0
		);
	}

	private static function por( $html, $codigo, $marca ) {
		$tipo = '';
		$etag = '';
		foreach ( headers_list() as $h ) {
			if ( 0 === stripos( $h, 'Content-Type:' ) ) {
				$tipo = strtolower( trim( substr( $h, 13 ) ) );
			} elseif ( preg_match( '~^ETag:\s*"([0-9a-f]{32})"$~i', $h, $m ) ) {
				$etag = $m[1];
			}
		}
		if ( '' === $etag ) {
			return $html;
		}
		if ( 304 === http_response_code() ) {
			header( 'ETag: "' . $etag . $marca . '"' );
			return $html;
		}
		$fim = strripos( $html, '</body>' );
		if ( 200 !== http_response_code() || 0 !== strpos( $tipo, 'text/html' ) || false === $fim ) {
			return $html;
		}
		$html = substr( $html, 0, $fim ) . $codigo . substr( $html, $fim );
		header( 'ETag: "' . $etag . $marca . '"' );
		header( 'Content-Length: ' . strlen( $html ) );
		return $html;
	}
}
