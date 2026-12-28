<?php
/**
 * Página ao vivo: endereço próprio do site, fora do wp-admin, aberta só com a senha que o dono escolhe.
 * Mostra contagens dos últimos minutos. Nenhum registro individual sai daqui.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Vivo {

	const CAMINHO = '/painel-ao-vivo/';
	const COOKIE  = 'stc_vivo';
	const DURACAO = 2592000;

	/** password_hash usa só os primeiros 72 bytes. */
	const SENHA_MIN = 12;
	const SENHA_MAX = 72;

	/** Leitura longa: a visita pode ter começado bem antes da janela. */
	const ALCANCE = 7200;

	/** Períodos da página, em minutos. */
	const JANELAS = array( 5, 30, 60, 240, 1440 );

	/* ---------- Endereço e acesso ---------- */

	public static function url() {
		return home_url( self::CAMINHO );
	}

	private static function caminho() {
		return (string) wp_parse_url( self::url(), PHP_URL_PATH );
	}

	/** Roda no init. Sem senha definida a página não existe, e o WordPress segue para o 404 dele. */
	public static function atender() {
		$pedido = isset( $_SERVER['REQUEST_URI'] ) ? (string) wp_parse_url( 'http://x' . wp_unslash( $_SERVER['REQUEST_URI'] ), PHP_URL_PATH ) : ''; // phpcs:ignore WordPress.Security.ValidatedSanitizedInput -- só comparado.
		if ( rtrim( $pedido, '/' ) !== rtrim( self::caminho(), '/' ) || '' === self::hash_senha() ) {
			return;
		}
		global $wpdb;
		$antes = $wpdb->suppress_errors( true );
		try {
			$r = self::resposta( wp_unslash( $_SERVER ), wp_unslash( $_GET ), wp_unslash( $_POST ), wp_unslash( $_COOKIE ) ); // phpcs:ignore WordPress.Security.NonceVerification -- origem conferida; o cookie é SameSite=Strict.
		} catch ( Throwable $e ) {
			// Sem banco não há como contar tentativas: ninguém entra.
			unset( $e );
			$r = self::pagina( 500, false, 'O site não conseguiu responder agora. Tente de novo em um minuto.' );
		} finally {
			$wpdb->suppress_errors( $antes );
		}
		if ( ! defined( 'DONOTCACHEPAGE' ) ) {
			define( 'DONOTCACHEPAGE', true );
		}
		do_action( 'litespeed_control_set_nocache', 'space-today-coletor' );
		if ( null !== $r['cookie'] ) {
			setcookie(
				self::COOKIE,
				$r['cookie'],
				array(
					'expires'  => '' === $r['cookie'] ? 1 : STC_Banco::agora() + self::DURACAO,
					'path'     => self::caminho(),
					'secure'   => STC_Rotas::https(),
					'httponly' => true,
					'samesite' => 'Strict',
				)
			);
		}
		status_header( $r['status'] );
		foreach ( $r['cabecalhos'] as $nome => $valor ) {
			header( "$nome: $valor" );
		}
		echo $r['corpo']; // phpcs:ignore WordPress.Security.EscapeOutput -- JSON ou página montada em vivo.php, com escape.
		exit;
	}

	/** @return array status, cabecalhos, cookie (null: não mexe; vazio: apaga) e corpo. */
	public static function resposta( array $srv, array $get, array $post, array $cookies ) {
		if ( ! STC_Rotas::https() && 'local' !== wp_get_environment_type() ) {
			return self::pagina( 403, false, 'Abra este endereço com https.' );
		}
		$dentro = self::sessao_vale( isset( $cookies[ self::COOKIE ] ) && is_string( $cookies[ self::COOKIE ] ) ? $cookies[ self::COOKIE ] : '' );

		if ( isset( $srv['REQUEST_METHOD'] ) && 'POST' === $srv['REQUEST_METHOD'] ) {
			if ( ! STC_Coleta::mesma_origem( $srv ) ) {
				return self::pagina( 403, false, 'Pedido recusado. Abra a página de novo e tente outra vez.' );
			}
			if ( isset( $post['sair'] ) ) {
				return self::ir( '' );
			}
			return self::entrar( $srv, isset( $post['senha'] ) && is_string( $post['senha'] ) ? $post['senha'] : '' );
		}
		if ( isset( $get['dados'] ) ) {
			return self::json( $dentro, 'dias' === $get['dados'] ? 0 : self::janela( isset( $get['janela'] ) ? $get['janela'] : '' ) );
		}
		return self::pagina( 200, $dentro, '' );
	}

	private static function janela( $pedida ) {
		return is_string( $pedida ) && in_array( $pedida, array_map( 'strval', self::JANELAS ), true ) ? (int) $pedida : 5;
	}

	private static function entrar( array $srv, $senha ) {
		// Conta antes de conferir: tentativas simultâneas não escapam do limite.
		if ( ! STC_Coleta::pode_tentar( $srv, 'vivo', 5, 60 ) ) {
			return self::pagina( 429, false, 'Muitas tentativas. Espere um minuto; se já tentou dezenas de vezes hoje, só amanhã.' );
		}
		if ( strlen( $senha ) > self::SENHA_MAX || ! password_verify( $senha, self::hash_senha() ) ) {
			return self::pagina( 401, false, 'Senha incorreta.' );
		}
		return self::ir( self::sessao( STC_Banco::agora() + self::DURACAO ) );
	}

	/** Troca o POST por uma leitura: recarregar não reenvia a senha. */
	private static function ir( $cookie ) {
		return array(
			'status'     => 303,
			'cabecalhos' => array( 'Location' => self::url() ) + self::cabecalhos( 'text/html; charset=utf-8' ),
			'cookie'     => $cookie,
			'corpo'      => '',
		);
	}

	private static function hash_senha() {
		return (string) get_option( 'stc_vivo_senha', '' );
	}

	/** Trocar a senha muda a assinatura e derruba todos os aparelhos. */
	private static function sessao( $ate ) {
		return $ate . '.' . hash_hmac( 'sha256', 'vivo|' . $ate . '|' . self::hash_senha(), (string) get_option( 'stc_segredo' ) );
	}

	private static function sessao_vale( $cookie ) {
		if ( '' === self::hash_senha() || ! preg_match( '~^(\d{10})\.[0-9a-f]{64}$~D', $cookie, $m ) || (int) $m[1] < STC_Banco::agora() ) {
			return false;
		}
		return hash_equals( self::sessao( (int) $m[1] ), $cookie );
	}

	/** @return string Vazio se gravou; senão, o motivo. */
	public static function definir_senha( $senha, $repetida ) {
		if ( $senha !== $repetida ) {
			return 'As duas senhas não são iguais. Nada mudou.';
		}
		if ( strlen( $senha ) < self::SENHA_MIN || strlen( $senha ) > self::SENHA_MAX || false !== strpos( $senha, "\0" ) ) {
			return 'A senha precisa ter de 12 a 72 caracteres (letra com acento vale por duas). Nada mudou.';
		}
		update_option( 'stc_vivo_senha', password_hash( $senha, PASSWORD_DEFAULT ) );
		return '';
	}

	public static function ligada() {
		return '' !== self::hash_senha();
	}

	/* ---------- Saída ---------- */

	private static function cabecalhos( $tipo, $nonce = '' ) {
		return array(
			'Content-Type'            => $tipo,
			'Cache-Control'           => 'no-store, private',
			'X-LiteSpeed-Cache-Control' => 'no-cache',
			'X-Robots-Tag'            => 'noindex, nofollow',
			'X-Frame-Options'         => 'DENY',
			'X-Content-Type-Options'  => 'nosniff',
			'Referrer-Policy'         => 'same-origin',
			'Content-Security-Policy' => "default-src 'none'; base-uri 'none'; form-action 'self'; frame-ancestors 'none'; connect-src 'self'; img-src 'self'"
				. ( $nonce ? "; script-src 'nonce-$nonce'; style-src 'nonce-$nonce'" : '' ),
		);
	}

	private static function pagina( $status, $dentro, $aviso ) {
		$nonce = bin2hex( random_bytes( 16 ) );
		ob_start();
		require __DIR__ . '/vivo.php';
		return array(
			'status'     => $status,
			'cabecalhos' => self::cabecalhos( 'text/html; charset=utf-8', $nonce ),
			'cookie'     => null,
			'corpo'      => ob_get_clean(),
		);
	}

	/** Janela 0: os dias fechados. */
	private static function json( $dentro, $janela ) {
		global $wpdb;
		$status = 401;
		$dados  = array( 'erro' => 'senha' );
		if ( $dentro ) {
			$antes = $wpdb->suppress_errors( true );
			try {
				$dados  = $janela ? self::dados( $janela ) : STC_Fechados::dados();
				$status = 200;
			} catch ( Throwable $e ) {
				unset( $e );
				$status = 500;
				$dados  = array( 'erro' => 'leitura' );
			} finally {
				$wpdb->suppress_errors( $antes );
			}
		}
		return array(
			'status'     => $status,
			'cabecalhos' => self::cabecalhos( 'application/json; charset=utf-8' ),
			'cookie'     => null,
			'corpo'      => wp_json_encode( $dados ),
		);
	}

	/* ---------- Números ---------- */

	/** @param int $janela Minutos que valem como "agora". */
	public static function dados( $janela ) {
		global $wpdb;
		$agora  = STC_Banco::agora();
		$hoje   = STC_Banco::dia( $agora );
		$vistas = STC_Banco::t( 'vistas' );

		// Uma pessoa vale uma vez, na página em que deu o último sinal: as listas somam o número grande.
		$pessoas = array();
		$desde   = $agora - 60 * $janela - self::ALCANCE;
		foreach ( STC_Banco::linhas( $wpdb->prepare( "SELECT LOWER(HEX(vis)) v,pag,canal,origem,disp,pais FROM $vistas WHERE dia>=%s AND ts>=%d AND ult>%d ORDER BY ult DESC,id DESC", STC_Banco::dia( $desde ), $desde, $agora - 60 * $janela ) ) as $l ) {
			// O código do visitante muda à meia-noite: quem atravessa a virada pode contar duas vezes por alguns minutos.
			$pessoas += array( $l['v'] => $l );
		}

		$minuto = intdiv( $agora, 60 );
		$serie  = array_fill( 0, 30, 0 );
		foreach ( STC_Banco::linhas( $wpdb->prepare( "SELECT ts DIV 60 m,COUNT(*) n FROM $vistas WHERE dia>=%s AND ts>=%d GROUP BY ts DIV 60", STC_Banco::dia( $agora - 1800 ), ( $minuto - 29 ) * 60 ) ) as $l ) {
			$i = 29 - ( $minuto - (int) $l['m'] );
			if ( isset( $serie[ $i ] ) ) {
				$serie[ $i ] = (int) $l['n'];
			}
		}
		$meia  = STC_Banco::linhas( $wpdb->prepare( "SELECT SUM(ts>%d) a,SUM(ts<=%d) b FROM $vistas WHERE dia>=%s AND ts>%d", $agora - 1800, $agora - 1800, STC_Banco::dia( $agora - 3600 ), $agora - 3600 ) )[0];
		$total = STC_Banco::linhas( $wpdb->prepare( "SELECT COUNT(*) v,COUNT(DISTINCT vis) p FROM $vistas WHERE dia=%s", $hoje ) )[0];

		$periodos = self::periodos( $agora );
		$atual    = $periodos[ array_search( $janela, self::JANELAS, true ) ];

		return array(
			'hora'       => STC_Banco::local( $agora )->format( 'H:i:s' ),
			'minuto'     => STC_Banco::local( $agora )->format( 'H:i' ),
			'janela'     => $janela,
			'pessoas'    => count( $pessoas ),
			'vistas'     => $atual['vistas'],
			'periodos'   => $periodos,
			'por_minuto' => $serie,
			'meia_hora'  => (int) $meia['a'],
			'antes'      => (int) $meia['b'],
			'hoje'       => array( 'vistas' => (int) $total['v'], 'visitantes' => (int) $total['p'] ),
			'paginas'    => self::paginas( $pessoas ),
			'origens'    => self::origens( $pessoas ),
			'aparelhos'  => self::contar( $pessoas, 'disp', STC_Classifica::APARELHOS ),
			'paises'     => self::paises( $pessoas ),
		);
	}

	/**
	 * Pessoas e visualizações de cada período, numa leitura só. Pessoa: abriu página ou deu sinal de leitura no período.
	 * O código do visitante muda à meia-noite: quem veio antes e depois dela conta duas vezes nos períodos que a atravessam.
	 */
	private static function periodos( $agora ) {
		global $wpdb;
		$campos = array();
		foreach ( self::JANELAS as $i => $min ) {
			$corte    = $agora - 60 * $min;
			$campos[] = $wpdb->prepare( "COUNT(DISTINCT IF(ult>%d AND ts>=%d,vis,NULL)) p$i,COALESCE(SUM(ts>%d),0) v$i", $corte, $corte - self::ALCANCE, $corte ); // phpcs:ignore WordPress.DB.PreparedSQL -- $i é índice da lista fixa.
		}
		$desde = $agora - 60 * max( self::JANELAS ) - self::ALCANCE;
		$l     = STC_Banco::linhas( 'SELECT ' . implode( ',', $campos ) . ' FROM ' . STC_Banco::t( 'vistas' ) . $wpdb->prepare( ' WHERE dia>=%s AND ts>=%d', STC_Banco::dia( $desde ), $desde ) )[0];
		$r     = array();
		foreach ( self::JANELAS as $i => $min ) {
			$r[] = array( 'min' => $min, 'pessoas' => (int) $l[ "p$i" ], 'vistas' => (int) $l[ "v$i" ] );
		}
		return $r;
	}

	private static function somar( array $pessoas, $campo ) {
		$n = array_count_values( array_map( 'intval', array_column( $pessoas, $campo ) ) );
		arsort( $n );
		return $n;
	}

	private static function contar( array $pessoas, $campo, array $nomes ) {
		$r = array();
		foreach ( self::somar( $pessoas, $campo ) as $id => $n ) {
			$r[] = array( 'nome' => isset( $nomes[ $id ] ) ? $nomes[ $id ] : 'outro', 'n' => $n );
		}
		return $r;
	}

	private static function paginas( array $pessoas ) {
		$todas  = self::somar( $pessoas, 'pag' );
		$n      = array_slice( $todas, 0, 12, true );
		$fichas = STC_Leitura::fichas( array_keys( $n ) );
		$r      = array();
		foreach ( $n as $id => $q ) {
			$r[] = array(
				'titulo'  => isset( $fichas[ $id ] ) ? $fichas[ $id ]['titulo'] : null,
				'caminho' => isset( $fichas[ $id ] ) ? $fichas[ $id ]['caminho'] : '',
				'n'       => $q,
			);
		}
		return self::resto( $r, $todas );
	}

	private static function resto( array $r, array $todas ) {
		$falta = array_sum( $todas ) - array_sum( array_column( $r, 'n' ) );
		if ( $falta ) {
			$r[] = array( 'resto' => true, 'n' => $falta );
		}
		return $r;
	}

	/** Google, X, um site... ou, sem nome, o tipo de chegada. */
	private static function origens( array $pessoas ) {
		$textos = STC_Leitura::textos( array_keys( self::somar( $pessoas, 'origem' ) ) );
		$soma   = array();
		foreach ( $pessoas as $p ) {
			$canal = isset( STC_Classifica::CANAIS[ (int) $p['canal'] ] ) ? STC_Classifica::CANAIS[ (int) $p['canal'] ] : '';
			$nome  = isset( $textos[ (int) $p['origem'] ] ) ? $textos[ (int) $p['origem'] ]['valor'] : '';
			$chave = $canal . '|' . $nome;
			$soma[ $chave ] = isset( $soma[ $chave ] ) ? $soma[ $chave ] + 1 : 1;
		}
		arsort( $soma );
		$r = array();
		foreach ( array_slice( $soma, 0, 8, true ) as $chave => $n ) {
			list( $canal, $nome ) = explode( '|', $chave, 2 );
			$r[] = array( 'canal' => $canal, 'nome' => $nome, 'n' => $n );
		}
		return self::resto( $r, $soma );
	}

	private static function paises( array $pessoas ) {
		$todos  = self::somar( $pessoas, 'pais' );
		$n      = array_slice( $todos, 0, 6, true );
		$textos = STC_Leitura::textos( array_keys( $n ) );
		$r      = array();
		foreach ( $n as $id => $q ) {
			$r[] = array( 'codigo' => isset( $textos[ $id ] ) ? $textos[ $id ]['valor'] : '', 'n' => $q );
		}
		return self::resto( $r, $todos );
	}
}
