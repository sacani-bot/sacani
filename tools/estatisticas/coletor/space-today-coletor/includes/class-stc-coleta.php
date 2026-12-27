<?php
/**
 * Validação e gravação do que o rastreador envia. Não conhece a rota: recebe campos e cabeçalhos.
 *
 * O IP e o user-agent só existem em variáveis locais. Nada aqui os grava, nem em mensagem de erro.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Coleta {

	const TIPOS_PAGINA = array( 'post', 'page', 'home', 'arquivo', 'busca', '404' );

	/** Faixas publicadas pela Cloudflare. */
	const FAIXAS_PROXY = array(
		'173.245.48.0/20',
		'103.21.244.0/22',
		'103.22.200.0/22',
		'103.31.4.0/22',
		'141.101.64.0/18',
		'108.162.192.0/18',
		'190.93.240.0/20',
		'188.114.96.0/20',
		'197.234.240.0/22',
		'198.41.128.0/17',
		'162.158.0.0/15',
		'104.16.0.0/13',
		'104.24.0.0/14',
		'172.64.0.0/13',
		'131.0.72.0/22',
		'2400:cb00::/32',
		'2606:4700::/32',
		'2803:f800::/32',
		'2405:b500::/32',
		'2405:8100::/32',
		'2a06:98c0::/29',
		'2c0f:f248::/32',
	);

	/**
	 * Processa um envio.
	 *
	 * @param array $c   Campos do corpo, sem barras de escape.
	 * @param array $srv Equivalente a $_SERVER.
	 * @return string "ok" ou o motivo de não ter gravado. Só para testes: a rota nunca o revela.
	 */
	public static function receber( array $c, array $srv ) {
		$agora = STC_Banco::agora();
		$dia   = STC_Banco::dia( $agora );
		$t     = self::campo( $c, 't' );

		$motivo = self::barrar( $c, $srv, $t );
		if ( '' !== $motivo ) {
			// Só a visualização conta como descarte: pulsos do mesmo robô inflariam o número.
			if ( 'v' === $t || 'invalido' === $motivo ) {
				STC_Banco::descartar( $motivo, $dia );
			}
			return $motivo;
		}
		$rede = self::rede( $srv ) + array( 'sal' => self::sal( $dia ), 'folga' => self::situacao_rede( $srv )['ip_real'] ? 1 : 10 );
		if ( ! self::no_ritmo( $rede, $agora, $dia ) ) {
			if ( 'v' === $t ) {
				STC_Banco::descartar( 'limite', $dia );
			}
			return 'limite';
		}
		if ( 'v' === $t ) {
			$motivo = self::vista( $c, $srv, $rede, $agora, $dia );
			if ( in_array( $motivo, array( 'assinatura', 'invalido', 'limite' ), true ) ) {
				STC_Banco::descartar( $motivo, $dia );
			}
			return $motivo;
		}
		return self::complemento( $c, $rede, $agora, $t );
	}

	private static function campo( array $c, $nome ) {
		return isset( $c[ $nome ] ) && is_string( $c[ $nome ] ) ? $c[ $nome ] : '';
	}

	private static function srv( array $srv, $nome ) {
		return isset( $srv[ $nome ] ) && is_string( $srv[ $nome ] ) ? $srv[ $nome ] : '';
	}

	/** Barreiras comuns a todos os tipos de envio. */
	private static function barrar( array $c, array $srv, $t ) {
		$isolada = 'null' === self::srv( $srv, 'HTTP_ORIGIN' ) && STC_Secao::assinada( self::campo( $c, 'd' ), self::campo( $c, 's' ) );
		if ( ! $isolada && ! self::mesma_origem( $srv ) ) {
			return 'origem';
		}
		if ( STC_Classifica::robo( self::srv( $srv, 'HTTP_USER_AGENT' ) ) ) {
			return 'robo';
		}
		// Página em cache leva o script também a quem edita o site.
		$usuario = wp_validate_auth_cookie( '', 'logged_in' );
		if ( $usuario && user_can( $usuario, 'edit_posts' ) ) {
			return 'admin';
		}
		if ( (int) self::srv( $srv, 'CONTENT_LENGTH' ) > 4096
			|| ! in_array( $t, array( 'v', 'p', 'e' ), true )
			|| ! preg_match( '~^[0-9a-f]{16}$~D', self::campo( $c, 'id' ) ) ) {
			return 'invalido';
		}
		return '';
	}

	public static function mesma_origem( array $srv ) {
		// O navegador conta de onde partiu o pedido, e a página não consegue forjar isto.
		$de = self::srv( $srv, 'HTTP_SEC_FETCH_SITE' );
		if ( '' !== $de && 'same-origin' !== $de && 'same-site' !== $de ) {
			return false;
		}
		$origem = self::srv( $srv, 'HTTP_ORIGIN' );
		$oculta = 'null' === $origem;
		if ( '' === $origem || 'null' === $origem ) {
			$origem = self::srv( $srv, 'HTTP_REFERER' );
		}
		if ( '' === $origem ) {
			// "null" sem mais nada é quadro isolado de outro site, salvo se o navegador atestar a origem.
			return ! $oculta || 'same-origin' === $de;
		}
		$host = STC_Classifica::sem_www( (string) wp_parse_url( $origem, PHP_URL_HOST ) );
		return in_array( $host, array( self::host_do_site(), STC_Classifica::sem_www( (string) wp_parse_url( site_url(), PHP_URL_HOST ) ) ), true );
	}

	public static function host_do_site() {
		return STC_Classifica::sem_www( (string) wp_parse_url( home_url(), PHP_URL_HOST ) );
	}

	public static function assinar( $d ) {
		return substr( hash_hmac( 'sha256', $d, (string) get_option( 'stc_segredo' ) ), 0, 32 );
	}

	/* ---------- Freios por rede ---------- */

	private static function codigo_da_rede( array $rede, $para ) {
		return substr( hash_hmac( 'sha256', $para . '|' . $rede['ip'], $rede['sal'] ), 0, 16 );
	}

	/** Soma um e devolve o total da janela. */
	private static function contar( $chave, $janela, $dia ) {
		global $wpdb;
		$t = STC_Banco::t( 'ritmo' );
		$n = STC_Banco::q( $wpdb->prepare( "INSERT INTO $t (chave,janela,dia,n) VALUES (UNHEX(%s),%d,%s,1) ON DUPLICATE KEY UPDATE n=LAST_INSERT_ID(n+1)", $chave, $janela, $dia ) );
		return 1 === (int) $n ? 1 : (int) $wpdb->insert_id;
	}

	/**
	 * Até 300 envios por minuto de uma mesma rede. Folgado, porque operadoras de celular dividem o IP;
	 * dez vezes mais se o endereço real dos leitores não chega até aqui.
	 */
	private static function no_ritmo( array $rede, $agora, $dia ) {
		try {
			$n = self::contar( self::codigo_da_rede( $rede, 'rede' ), intdiv( $agora, 60 ), $dia );
		} catch ( RuntimeException $e ) {
			// Disputa no banco não pode custar uma visita.
			return true;
		}
		return $n <= (int) apply_filters( 'stc_teto_rede', 300 ) * $rede['folga'];
	}

	/** Freio de senha: soma a tentativa e diz se esta rede ainda pode tentar, por minuto e por dia. */
	public static function pode_tentar( array $srv, $para, $por_minuto, $por_dia ) {
		$agora = STC_Banco::agora();
		$dia   = STC_Banco::dia( $agora );
		$chave = self::codigo_da_rede( self::rede( $srv ) + array( 'sal' => self::sal( $dia ) ), $para );
		return self::contar( $chave, intdiv( $agora, 60 ), $dia ) <= $por_minuto && self::contar( $chave, 0, $dia ) <= $por_dia;
	}

	/** Quantos textos novos uma rede cria por dia: um emissor só não esgota o teto de todos. */
	private static function cota( array $rede, $dia ) {
		return static function ( $tipo ) use ( $rede, $dia ) {
			if ( STC_Banco::PAGINA === $tipo || STC_Banco::PAIS === $tipo ) {
				return true;
			}
			$max = STC_Banco::ORIGEM === $tipo || STC_Banco::UTM === $tipo ? 20 : 40;
			return self::contar( self::codigo_da_rede( $rede, 'novos' . $tipo ), 0, $dia ) <= $max * $rede['folga'];
		};
	}

	/* ---------- Visualização ---------- */

	private static function vista( array $c, array $srv, array $rede, $agora, $dia ) {
		global $wpdb;

		$d = self::campo( $c, 'd' );
		if ( ! hash_equals( self::assinar( $d ), self::campo( $c, 's' ) ) ) {
			return 'assinatura';
		}
		$p = explode( '|', $d, 5 );
		if ( 5 !== count( $p ) || ! preg_match( '~^\d{1,19}\|[a-z0-9]+\|\d{1,19}\|\d{1,19}\|.~', $d ) || ! in_array( $p[1], self::TIPOS_PAGINA, true ) || strlen( $p[4] ) > 1000 ) {
			return 'invalido';
		}
		foreach ( array( 'r' => 100, 'us' => 60, 'um' => 60, 'uc' => 60, 'q' => 80, 'n' => 160 ) as $nome => $max ) {
			// Folga de 4 bytes por caractere: o limite do rastreador é em caracteres.
			if ( strlen( self::campo( $c, $nome ) ) > $max * 4 ) {
				return 'invalido';
			}
		}

		$ua     = self::srv( $srv, 'HTTP_USER_AGENT' );
		$vis    = substr( hash_hmac( 'sha256', self::host_do_site() . '|' . $rede['ip'] . '|' . $ua, $rede['sal'] ), 0, 16 );
		$vistas = STC_Banco::t( 'vistas' );

		$recentes = (int) $wpdb->get_var( $wpdb->prepare( "SELECT COUNT(*) FROM $vistas WHERE vis=UNHEX(%s) AND ts>%d", $vis, $agora - 60 ) );
		if ( $recentes >= 30 ) {
			return 'limite';
		}

		$pedidos = array( 'pag' => array( STC_Banco::PAGINA, $p[4], (int) $p[0] ) );
		$pedidos['pais'] = array( STC_Banco::PAIS, $rede['pais'], 0 );

		$sessao = $wpdb->get_row(
			$wpdb->prepare( "SELECT LOWER(HEX(sess)) sess,canal,origem,utm FROM $vistas WHERE vis=UNHEX(%s) AND ult>=%d ORDER BY ts DESC,id DESC LIMIT 1", $vis, $agora - 1800 ),
			ARRAY_A
		);
		if ( $sessao ) {
			$entrada = 0;
		} else {
			$entrada = 1;
			// Duas abas abertas no mesmo instante chegam aqui juntas: o código sai igual para as duas.
			$sessao  = array( 'sess' => substr( hash_hmac( 'sha256', 'sessao|' . $vis . '|' . intdiv( $agora, 300 ), $rede['sal'] ), 0, 16 ) );
			$us      = STC_Classifica::livre( self::campo( $c, 'us' ), 60 );
			$um      = STC_Classifica::livre( self::campo( $c, 'um' ), 60 );
			$uc      = STC_Classifica::livre( self::campo( $c, 'uc' ), 60 );
			$r       = STC_Classifica::sem_www( self::campo( $c, 'r' ) );
			if ( ! preg_match( '~^[a-z0-9.\-]{1,100}$~D', $r ) || $r === self::host_do_site() ) {
				$r = '';
			}
			list( $sessao['canal'], $origem ) = STC_Classifica::origem( $r, $us, $um, $uc );
			if ( 1 === $sessao['canal'] && '1' === self::campo( $c, 'ri' ) ) {
				$sessao['canal'] = 9;
			}

			$pedidos['origem'] = array( STC_Banco::ORIGEM, $origem, 0 );
			if ( '' !== $us . $um . $uc ) {
				$pedidos['utm'] = array( STC_Banco::UTM, str_replace( '|', '', $us ) . '|' . str_replace( '|', '', $um ) . '|' . str_replace( '|', '', $uc ), 0 );
			}
		}

		$busca = 'busca' === $p[1] ? STC_Classifica::minusculas( STC_Classifica::livre( self::campo( $c, 'q' ), 80 ) ) : '';
		if ( '' !== $busca ) {
			$pedidos['busca'] = array( STC_Banco::BUSCA, $busca, 0 );
		}
		if ( '404' === $p[1] ) {
			$pedidos['perdida'] = array( STC_Banco::PERDIDA, STC_Classifica::livre( self::campo( $c, 'n' ), 160 ), 0 );
		}

		$ids = STC_Banco::ids( $pedidos, $dia, self::cota( $rede, $dia ) );

		$gravou = STC_Banco::q(
			$wpdb->prepare(
				"INSERT IGNORE INTO $vistas (pvid,ts,ult,dia,hora,vis,sess,entrada,pag,cat,autor,canal,origem,utm,disp,nav,pais)
				VALUES (UNHEX(%s),%d,%d,%s,%d,UNHEX(%s),UNHEX(%s),%d,%d,%d,%d,%d,%d,%d,%d,%d,%d)",
				$c['id'],
				$agora,
				$agora,
				$dia,
				(int) STC_Banco::local( $agora )->format( 'G' ),
				$vis,
				$sessao['sess'],
				$entrada,
				$ids['pag'],
				(int) $p[2],
				(int) $p[3],
				$sessao['canal'],
				$entrada ? $ids['origem'] : $sessao['origem'],
				$entrada ? ( isset( $ids['utm'] ) ? $ids['utm'] : 0 ) : $sessao['utm'],
				STC_Classifica::aparelho( $ua, '1' === self::campo( $c, 'tp' ) ),
				STC_Classifica::navegador( $ua ),
				$ids['pais']
			)
		);
		if ( ! $gravou ) {
			return 'repetida';
		}

		$eventos = array();
		if ( ! empty( $ids['busca'] ) ) {
			$eventos[] = array( 3, 0, 0, $ids['busca'], '1' === self::campo( $c, 'z' ) ? 1 : 0 );
		}
		if ( ! empty( $ids['perdida'] ) ) {
			$eventos[] = array( 4, 0, 0, $ids['perdida'], 0 );
		}
		self::gravar_eventos( $c['id'], $agora, $dia, array_merge( $eventos, self::confirmacoes( $p[4], $vis, $sessao['sess'] ) ) );
		return 'ok';
	}

	/**
	 * Conversões por página de obrigado: uma por sessão e regra, mesmo que o leitor recarregue.
	 * O mérito é da última página lida antes dela; sem página anterior, fica só no total (página 0).
	 */
	private static function confirmacoes( $caminho, $vis, $sess ) {
		global $wpdb;
		$paginas = array();
		foreach ( STC_Banco::regras_do_dono() as $regra ) {
			if ( 'pagina' === $regra['modo'] ) {
				$paginas[] = $regra;
			}
		}
		$casa = static function ( $texto ) use ( $paginas ) {
			return array_filter(
				$paginas,
				static function ( $regra ) use ( $texto ) {
					return 0 === strpos( $texto, $regra['padrao'] );
				}
			);
		};
		$casadas = $casa( $caminho );
		if ( ! $casadas ) {
			return array();
		}
		$vistas = STC_Banco::t( 'vistas' );
		$onde   = $wpdb->prepare( 'v.vis=UNHEX(%s) AND v.sess=UNHEX(%s)', $vis, $sess );
		$ja     = array();
		foreach ( STC_Banco::linhas( 'SELECT DISTINCT e.regra FROM ' . STC_Banco::t( 'eventos' ) . " e JOIN $vistas v ON v.pvid=e.pvid WHERE $onde AND e.tipo=1" ) as $l ) {
			$ja[ (int) $l['regra'] ] = true;
		}
		$merito = 0;
		foreach ( STC_Banco::linhas( "SELECT v.pag,d.valor FROM $vistas v JOIN " . STC_Banco::t( 'dic' ) . " d ON d.id=v.pag WHERE $onde ORDER BY v.ts DESC,v.id DESC LIMIT 30" ) as $l ) {
			if ( ! $casa( $l['valor'] ) ) {
				$merito = (int) $l['pag'];
				break;
			}
		}
		$eventos = array();
		foreach ( $casadas as $regra ) {
			if ( ! isset( $ja[ $regra['id'] ] ) ) {
				$eventos[] = array( 1, $regra['id'], self::codigo( $regra['tipo'] ), 0, 0, $merito );
			}
		}
		return $eventos;
	}

	/** Chave aleatória do dia. Ao nascer a de hoje, todas as anteriores somem. */
	private static function sal( $dia ) {
		global $wpdb;
		$t   = STC_Banco::t( 'sais' );
		$ler = $wpdb->prepare( "SELECT HEX(sal) FROM $t WHERE dia=%s", $dia );
		$sal = $wpdb->get_var( $ler );
		if ( ! $sal ) {
			STC_Banco::q( $wpdb->prepare( "INSERT IGNORE INTO $t (dia,sal) VALUES (%s,UNHEX(%s))", $dia, bin2hex( random_bytes( 32 ) ) ) );
			STC_Banco::q( $wpdb->prepare( "DELETE FROM $t WHERE dia<%s", $dia ) );
			$sal = $wpdb->get_var( $ler );
		}
		if ( ! $sal ) {
			throw new RuntimeException( 'Sem chave do dia.' );
		}
		return hex2bin( $sal );
	}

	/* ---------- Pulso e evento ---------- */

	private static function complemento( array $c, array $rede, $agora, $t ) {
		global $wpdb;
		$vistas = STC_Banco::t( 'vistas' );
		$v      = $wpdb->get_row( $wpdb->prepare( "SELECT ts,dia,pag,ult FROM $vistas WHERE pvid=UNHEX(%s)", $c['id'] ), ARRAY_A );
		if ( ! $v || (int) $v['ts'] < $agora - 86400 || $v['dia'] <= (string) get_option( 'stc_fechado_ate', '' ) ) {
			return 'sem_vista';
		}

		if ( 'p' === $t ) {
			$e = self::campo( $c, 'e' );
			$k = self::campo( $c, 'k' );
			if ( ! preg_match( '~^\d{1,4}$~D', $e ) || (int) $e > 1800 || ! in_array( $k, array( '0', '25', '50', '75', '100' ), true ) ) {
				STC_Banco::descartar( 'invalido', STC_Banco::dia( $agora ) );
				return 'invalido';
			}
			// Leitura longa mantém a sessão viva: a pausa é o tempo sem visita descontado o que foi lido.
			STC_Banco::q( $wpdb->prepare( "UPDATE $vistas SET ult=IF(%d<=ult+1800+GREATEST(0,%d-CAST(COALESCE(engaj,0) AS SIGNED)),GREATEST(ult,%d),ult),engaj=GREATEST(COALESCE(engaj,0),%d),rol=GREATEST(COALESCE(rol,0),%d) WHERE pvid=UNHEX(%s)", $agora, $e, $agora, $e, $k, $c['id'] ) );
			return 'ok';
		}

		// Antes de criar qualquer texto: uma visualização só não pode encher a lista de destinos.
		$te = STC_Banco::t( 'eventos' );
		$ja = (int) $wpdb->get_var( $wpdb->prepare( "SELECT COUNT(*) FROM $te WHERE pvid=UNHEX(%s)", $c['id'] ) );
		if ( $ja >= 20 ) {
			return 'cheio';
		}
		$eventos = self::eventos_do_clique( $c, $v['dia'], self::cota( $rede, STC_Banco::dia( $agora ) ) );
		if ( ! $eventos ) {
			STC_Banco::descartar( 'invalido', STC_Banco::dia( $agora ) );
			return 'invalido';
		}
		if ( $agora > (int) $v['ult'] && $agora <= (int) $v['ult'] + 1800 ) {
			STC_Banco::q( $wpdb->prepare( "UPDATE $vistas SET ult=GREATEST(ult,%d) WHERE pvid=UNHEX(%s)", $agora, $c['id'] ) );
		}
		foreach ( $eventos as $i => $e ) {
			$eventos[ $i ][5] = (int) $v['pag'];
		}
		// O evento pertence ao dia da visualização, mesmo que o clique venha depois da meia-noite.
		self::gravar_eventos( $c['id'], $agora, $v['dia'], $eventos );
		return 'ok';
	}

	private static function eventos_do_clique( array $c, $dia, $cabe ) {
		if ( 'conv' === self::campo( $c, 'ev' ) ) {
			$codigo = self::codigo( self::campo( $c, 'c' ) );
			return $codigo ? array( array( 1, $codigo, $codigo, 0, 0 ) ) : array();
		}
		if ( 'saida' !== self::campo( $c, 'ev' ) ) {
			return array();
		}
		$alvo = STC_Classifica::texto( self::campo( $c, 'a' ), 200 );
		$alvo = preg_replace( '~[?#].*$~s', '', $alvo );
		if ( ! preg_match( '~^([a-z0-9.\-]+)(:\d+)?(/.*)?$~iD', $alvo, $m ) ) {
			return array();
		}
		$host    = STC_Classifica::sem_www( $m[1] );
		$caminho = isset( $m[3] ) ? $m[3] : '';
		if ( '' === $host || $host === self::host_do_site() ) {
			return array();
		}
		// Em link de conversa (WhatsApp, Telegram) o caminho pode ser um número de telefone.
		$conversa = STC_Classifica::no_dominio( $host, 'wa.me' ) || STC_Classifica::no_dominio( $host, 'whatsapp.com' );
		$so_host  = STC_Classifica::tem_email( $caminho ) || preg_match( $conversa ? '~\d{8}~' : '~^/(\+|%2B)\d{8}~i', $caminho );
		$visivel  = $so_host ? $host : $host . rtrim( $caminho, '/' );
		$ids     = STC_Banco::ids( array( 'a' => array( STC_Banco::DESTINO, $visivel, 0 ) ), $dia, $cabe );
		$eventos = array( array( 2, 0, 0, $ids['a'], 0 ) );

		foreach ( STC_Banco::regras_do_dono() as $regra ) {
			if ( 'clique' !== $regra['modo'] ) {
				continue;
			}
			$partes = explode( '/', $regra['padrao'], 2 );
			if ( STC_Classifica::no_dominio( $host, $partes[0] ) && ( empty( $partes[1] ) || 0 === strpos( $caminho, '/' . $partes[1] ) ) ) {
				$eventos[] = array( 1, $regra['id'], self::codigo( $regra['tipo'] ), 0, 0 );
			}
		}
		return $eventos;
	}

	private static function codigo( $tipo ) {
		return (int) array_search( $tipo, STC_Banco::TIPOS_CONVERSAO, true );
	}

	/** @param array $eventos Lista de array( tipo, regra, conv, alvo, extra, página que leva o mérito ). */
	private static function gravar_eventos( $pvid, $agora, $dia, array $eventos ) {
		global $wpdb;
		if ( ! $eventos ) {
			return;
		}
		$linhas = array();
		foreach ( $eventos as $e ) {
			$linhas[] = $wpdb->prepare( '(UNHEX(%s),%d,%s,%d,%d,%d,%d,%d,%d)', $pvid, $agora, $dia, $e[0], $e[1], $e[2], $e[3], $e[4], isset( $e[5] ) ? $e[5] : 0 );
		}
		STC_Banco::q( 'INSERT IGNORE INTO ' . STC_Banco::t( 'eventos' ) . ' (pvid,ts,dia,tipo,regra,conv,alvo,extra,pag) VALUES ' . implode( ',', $linhas ) );
	}

	/* ---------- Rede ---------- */

	/**
	 * IP reduzido (em binário) e país. O cabeçalho da CDN só vale se quem conecta for a CDN:
	 * fora disso qualquer um poderia inventá-lo.
	 */
	public static function rede( array $srv ) {
		$ip   = self::srv( $srv, 'REMOTE_ADDR' );
		$pais = '';
		if ( self::no_proxy( $ip ) ) {
			$real = trim( self::srv( $srv, self::cabecalho_ip() ) );
			if ( filter_var( $real, FILTER_VALIDATE_IP ) ) {
				$ip = $real;
			}
			$codigo = strtoupper( self::srv( $srv, 'HTTP_CF_IPCOUNTRY' ) );
			if ( preg_match( '~^[A-Z]{2}$~D', $codigo ) && 'XX' !== $codigo ) {
				$pais = $codigo;
			}
		}
		return array(
			'ip'   => self::reduzir( $ip ),
			'pais' => $pais,
		);
	}

	/** Situação da CDN neste pedido, para a tela e para a rota de estado. Não devolve IP. */
	public static function situacao_rede( array $srv ) {
		$ip = self::srv( $srv, 'REMOTE_ADDR' );
		$cf = trim( self::srv( $srv, 'HTTP_CF_CONNECTING_IP' ) );
		if ( self::no_proxy( $ip ) ) {
			$real = (bool) filter_var( trim( self::srv( $srv, self::cabecalho_ip() ) ), FILTER_VALIDATE_IP );
			$cdn  = '' !== $cf ? 'cloudflare' : 'outra';
			return array( 'cdn' => $cdn, 'ip_real' => $real || 'cloudflare' === $cdn, 'pais' => '' !== self::srv( $srv, 'HTTP_CF_IPCOUNTRY' ) );
		}
		if ( '' !== $cf && self::reduzir( $cf ) === self::reduzir( $ip ) ) {
			// O servidor já troca o endereço da Cloudflare pelo do leitor.
			return array( 'cdn' => 'cloudflare', 'ip_real' => true, 'pais' => false );
		}
		foreach ( array( 'HTTP_CF_CONNECTING_IP', 'HTTP_X_FORWARDED_FOR', 'HTTP_X_REAL_IP', 'HTTP_TRUE_CLIENT_IP', 'HTTP_X_SUCURI_CLIENTIP', 'HTTP_INCAP_CLIENT_IP', 'HTTP_FASTLY_CLIENT_IP' ) as $nome ) {
			$primeiro = trim( explode( ',', self::srv( $srv, $nome ) )[0] );
			if ( '' !== $primeiro && self::reduzir( $primeiro ) !== self::reduzir( $ip ) ) {
				return array( 'cdn' => 'outra', 'ip_real' => false, 'pais' => false );
			}
		}
		return array( 'cdn' => 'nenhuma', 'ip_real' => true, 'pais' => false );
	}

	/** Quem usa outra CDN informa as faixas em stc_faixas_proxy e o cabeçalho aqui. */
	private static function cabecalho_ip() {
		return (string) apply_filters( 'stc_cabecalho_ip', 'HTTP_CF_CONNECTING_IP' );
	}

	private static function no_proxy( $ip ) {
		$bin = self::binario( $ip );
		if ( '' === $bin ) {
			return false;
		}
		foreach ( (array) apply_filters( 'stc_faixas_proxy', self::FAIXAS_PROXY ) as $faixa ) {
			$partes = explode( '/', $faixa, 2 );
			$rede   = self::binario( $partes[0] );
			if ( strlen( $rede ) !== strlen( $bin ) ) {
				continue;
			}
			$bits  = isset( $partes[1] ) ? (int) $partes[1] : strlen( $rede ) * 8;
			$bytes = intdiv( $bits, 8 );
			$resto = $bits % 8;
			if ( substr( $bin, 0, $bytes ) !== substr( $rede, 0, $bytes ) ) {
				continue;
			}
			$mascara = 0xFF << ( 8 - $resto ) & 0xFF;
			if ( ! $resto || ( ord( $bin[ $bytes ] ) & $mascara ) === ( ord( $rede[ $bytes ] ) & $mascara ) ) {
				return true;
			}
		}
		return false;
	}

	private static function binario( $ip ) {
		if ( ! filter_var( $ip, FILTER_VALIDATE_IP ) ) {
			return '';
		}
		$bin = (string) inet_pton( $ip );
		$v4  = str_repeat( "\0", 10 ) . "\xff\xff";
		return 16 === strlen( $bin ) && 0 === strpos( $bin, $v4 ) ? substr( $bin, 12 ) : $bin;
	}

	/** IPv6 vale pelos primeiros 64 bits: o resto muda sozinho no mesmo aparelho. */
	private static function reduzir( $ip ) {
		$bin = self::binario( $ip );
		return 16 === strlen( $bin ) ? substr( $bin, 0, 8 ) : $bin;
	}
}
