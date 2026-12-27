<?php
/**
 * O que o plugin põe na página e as rotas: coleta (aberta) e leitura (com chave).
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Rotas {

	/** Verdadeiro quando uma rota de leitura foi mesmo atendida por este plugin. */
	private static $leitura = false;

	/* ---------- Página ---------- */

	public static function injetar() {
		if ( is_admin() || is_feed() || is_embed() || is_preview() || is_customize_preview() || current_user_can( 'edit_posts' ) ) {
			return;
		}
		$z = is_search() && ! $GLOBALS['wp_query']->found_posts ? 1 : 0;
		echo self::codigo( self::descrever_pagina(), array( 'z' => $z ) ); // phpcs:ignore WordPress.Security.EscapeOutput -- montado e escapado em codigo().
	}

	/** O trecho que vai na página: dados assinados e o r.js. */
	public static function codigo( $d, array $mais = array() ) {
		$dados = array(
			'u' => esc_url_raw( rest_url( STC_ESPACO . '/v' ) ),
			'x' => esc_url_raw( admin_url( 'admin-ajax.php?action=stc_v' ) ),
			'd' => $d,
			's' => STC_Coleta::assinar( $d ),
		) + $mais;
		// JSON com < > e & escapados: não há como fechar a tag.
		return '<script type="application/json" id="stc-d">' . wp_json_encode( $dados, JSON_HEX_TAG | JSON_HEX_AMP | JSON_UNESCAPED_SLASHES ) . "</script>\n" . sprintf(
			"<script src=\"%s\" defer data-no-optimize=\"1\" data-no-defer=\"1\" data-cfasync=\"false\"></script>\n",
			esc_url( add_query_arg( 'ver', STC_VERSAO, plugins_url( 'assets/r.js', STC_ARQUIVO ) ) )
		);
	}

	/** post_id|tipo|categoria|autor|caminho. Só fala da página, nunca do visitante. */
	private static function descrever_pagina() {
		if ( is_404() ) {
			return '0|404|0|0|(404)';
		}
		if ( is_search() ) {
			return '0|busca|0|0|(busca)';
		}
		if ( is_front_page() ) {
			return '0|home|0|0|' . self::caminho( home_url( '/' ) );
		}
		if ( is_singular() ) {
			$id   = (int) get_queried_object_id();
			$tipo = is_page() ? 'page' : 'post';
			return $id . '|' . $tipo . '|' . self::categoria( $id ) . '|' . (int) get_post_field( 'post_author', $id ) . '|' . self::caminho( get_permalink( $id ) );
		}
		$url = self::endereco_do_arquivo();
		return '0|arquivo|0|0|' . ( is_string( $url ) && '' !== $url ? self::caminho( $url ) : '(arquivo)' );
	}

	/**
	 * Endereço oficial da listagem. O que veio na barra do navegador não serve: qualquer um inventa
	 * /categoria/luz/nome-e-telefone/ e a página assinada levaria o texto para o banco.
	 */
	private static function endereco_do_arquivo() {
		if ( is_category() || is_tag() || is_tax() ) {
			return get_term_link( get_queried_object() );
		}
		if ( is_author() ) {
			return get_author_posts_url( (int) get_queried_object_id() );
		}
		if ( is_home() ) {
			return get_permalink( (int) get_option( 'page_for_posts' ) );
		}
		if ( is_post_type_archive() ) {
			$tipo = get_query_var( 'post_type' );
			return get_post_type_archive_link( is_array( $tipo ) ? (string) reset( $tipo ) : (string) $tipo );
		}
		if ( is_day() ) {
			return get_day_link( (int) get_the_time( 'Y' ), (int) get_the_time( 'm' ), (int) get_the_time( 'd' ) );
		}
		if ( is_month() ) {
			return get_month_link( (int) get_the_time( 'Y' ), (int) get_the_time( 'm' ) );
		}
		return is_year() ? get_year_link( (int) get_the_time( 'Y' ) ) : '';
	}

	/** Mantém os parâmetros só quando o site usa endereços do tipo /?p=123. */
	private static function caminho( $url ) {
		$u = wp_parse_url( (string) $url );
		$c = isset( $u['path'] ) ? $u['path'] : '/';
		return substr( isset( $u['query'] ) && ! get_option( 'permalink_structure' ) ? $c . '?' . $u['query'] : $c, 0, 1000 );
	}

	/** Categoria principal do Yoast ou do Rank Math; sem ela, a de menor número. */
	private static function categoria( $id ) {
		$termos = get_the_terms( $id, 'category' );
		if ( ! is_array( $termos ) || ! $termos ) {
			return 0;
		}
		$ids = array_map( 'intval', wp_list_pluck( $termos, 'term_id' ) );
		foreach ( array( '_yoast_wpseo_primary_category', 'rank_math_primary_category' ) as $meta ) {
			$principal = (int) get_post_meta( $id, $meta, true );
			if ( $principal && in_array( $principal, $ids, true ) ) {
				return $principal;
			}
		}
		return min( $ids );
	}

	public static function nao_adiar( $lista ) {
		$lista   = is_array( $lista ) ? $lista : array();
		$lista[] = 'space-today-coletor/assets/r.js';
		return $lista;
	}

	/** [spacetoday_nao_contar]: o r.js cuida do clique e do texto. */
	public static function atalho_nao_contar() {
		return '<a href="#" role="button" data-stc-fora>' . esc_html( 'Não contar minhas visitas' ) . '</a>';
	}

	/* ---------- Rotas ---------- */

	public static function registrar() {
		register_rest_route(
			STC_ESPACO,
			'/v',
			array(
				'methods'             => 'POST',
				'callback'            => array( __CLASS__, 'coletar' ),
				'permission_callback' => '__return_true',
			)
		);
		foreach ( array( 'estado', 'resumo' ) as $nome ) {
			register_rest_route(
				STC_ESPACO,
				'/' . $nome,
				array(
					'methods'             => 'GET',
					'callback'            => array( __CLASS__, $nome ),
					'permission_callback' => array( __CLASS__, 'autorizar' ),
				)
			);
		}
	}

	private static function sem_cache() {
		if ( ! defined( 'DONOTCACHEPAGE' ) ) {
			define( 'DONOTCACHEPAGE', true );
		}
		do_action( 'litespeed_control_set_nocache', 'space-today-coletor' );
	}

	public static function coletar( WP_REST_Request $pedido ) {
		self::receber( (array) $pedido->get_body_params() );
		$r = new WP_REST_Response( null, 204 );
		$r->header( 'Cache-Control', 'no-store' );
		return $r;
	}

	/** Reserva por admin-ajax.php, para sites que fecham a REST a anônimos. */
	public static function reserva() {
		self::receber( wp_unslash( $_POST ) ); // phpcs:ignore WordPress.Security.NonceVerification -- página em cache não pode levar nonce.
		status_header( 204 );
		header( 'Cache-Control: no-store' );
		exit;
	}

	/** Nada do que acontece aqui chega ao navegador: a resposta é sempre 204. */
	private static function receber( array $campos ) {
		global $wpdb;
		self::sem_cache();
		$antes = $wpdb->suppress_errors( true );
		try {
			STC_Coleta::receber( $campos, wp_unslash( $_SERVER ) );
		} catch ( Throwable $e ) {
			// Estatística nunca derruba o site nem registra dado do visitante.
			unset( $e );
		} finally {
			$wpdb->suppress_errors( $antes );
		}
	}

	/** Confere HTTPS e chave antes de qualquer consulta às tabelas. */
	public static function autorizar( WP_REST_Request $pedido ) {
		self::$leitura = true;
		self::sem_cache();
		// Direto no cabeçalho: com ?_envelope=1 o WordPress leva os da resposta para dentro do corpo.
		if ( ! headers_sent() ) {
			header( 'Cache-Control: no-store, private' );
			header( 'X-Robots-Tag: noindex' );
		}
		if ( ! self::https() && 'local' !== wp_get_environment_type() ) {
			return self::erro( 'stc_https', 'A leitura exige HTTPS.', 403 );
		}
		$chave = (string) $pedido->get_header( 'X-Spacetoday-Token' );
		$hash  = (string) get_option( 'stc_chave_hash', '' );
		// Vale a chave ou um administrador identificado pelo WordPress (senha de aplicativo, por exemplo).
		if ( ( '' === $hash || ! hash_equals( $hash, hash( 'sha256', $chave ) ) ) && ! current_user_can( 'manage_options' ) ) {
			return self::erro( 'stc_chave', 'Chave recusada.', 401 );
		}
		return true;
	}

	/** O HTTPS pode terminar na CDN; quem forja o cabeçalho só prejudica a si mesmo. */
	public static function https() {
		return is_ssl()
			|| ( isset( $_SERVER['HTTP_X_FORWARDED_PROTO'] ) && 'https' === strtolower( trim( explode( ',', sanitize_text_field( wp_unslash( $_SERVER['HTTP_X_FORWARDED_PROTO'] ) ) )[0] ) ) );
	}

	public static function estado() {
		return self::responder(
			static function () {
				if ( (int) get_option( 'stc_agregado_em', 0 ) < STC_Banco::agora() - 600 ) {
					STC_Agrega::rodar( 20 );
				}
				return STC_Leitura::estado( wp_unslash( $_SERVER ) );
			}
		);
	}

	public static function resumo( WP_REST_Request $pedido ) {
		$periodo = $pedido->get_param( 'periodo' );
		if ( ! is_string( $periodo ) || ! isset( STC_Leitura::PERIODOS[ $periodo ] ) ) {
			return self::erro( 'stc_periodo', 'Período inválido. Use hoje, 7d, 28d, 90d ou 12m.', 400 );
		}
		return self::responder(
			static function () use ( $periodo ) {
				return STC_Leitura::resumo( $periodo );
			}
		);
	}

	private static function responder( callable $montar ) {
		global $wpdb;
		$antes = $wpdb->suppress_errors( true );
		try {
			return new WP_REST_Response( $montar(), 200 );
		} catch ( Throwable $e ) {
			unset( $e );
			return self::erro( 'stc_erro', 'Falha interna ao montar os números.', 500 );
		} finally {
			$wpdb->suppress_errors( $antes );
		}
	}

	private static function erro( $codigo, $mensagem, $status ) {
		return new WP_Error( $codigo, $mensagem, array( 'status' => $status ) );
	}

	/**
	 * Cabeçalhos das rotas de leitura, erros inclusive. X-Spacetoday-Coletor só sai se o pedido
	 * chegou até aqui: um bloqueio de outro plugin não pode parecer chave recusada.
	 */
	public static function cabecalhos( $resposta, $servidor, $pedido ) {
		if ( self::$leitura && $resposta instanceof WP_REST_Response && preg_match( '~^/' . STC_ESPACO . '/(estado|resumo)$~', (string) $pedido->get_route() ) ) {
			$resposta->header( 'Content-Type', 'application/json; charset=utf-8' );
			$resposta->header( 'Cache-Control', 'no-store, private' );
			$resposta->header( 'Vary', 'X-Spacetoday-Token' );
			$resposta->header( 'X-Robots-Tag', 'noindex' );
			$resposta->header( 'X-Spacetoday-Coletor', '1' );
		}
		return $resposta;
	}
}
