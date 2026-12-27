<?php
/**
 * Tabelas, opções, relógio, dicionário de textos e contagem de descartes.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Banco {

	const PAGINA  = 1;
	const ORIGEM  = 2;
	const UTM     = 3;
	const PAIS    = 4;
	const DESTINO = 5;
	const BUSCA   = 6;
	const PERDIDA = 7;

	const TABELAS = array( 'sais', 'dic', 'vistas', 'eventos', 'diario', 'descartes', 'ritmo' );

	const OPCOES = array(
		'stc_versao_bd',
		'stc_segredo',
		'stc_regras',
		'stc_chave_hash',
		'stc_chave_criada',
		'stc_vivo_senha',
		'stc_inicio',
		'stc_fechado_ate',
		'stc_dobrado_ate',
		'stc_agregado_em',
		'stc_cache_7d',
		'stc_cache_28d',
		'stc_cache_90d',
		'stc_cache_12m',
	);

	const TIPOS_CONVERSAO = array(
		1 => 'assinatura',
		2 => 'afiliado',
		3 => 'patrocinador',
		4 => 'newsletter',
	);

	const OUTROS = '(outros)';

	/** Nome completo de uma tabela do plugin. */
	public static function t( $nome ) {
		global $wpdb;
		return $wpdb->prefix . 'stc_' . $nome;
	}

	/* ---------- Relógio (o filtro existe para os testes) ---------- */

	public static function agora() {
		return (int) apply_filters( 'stc_agora', time() );
	}

	public static function local( $ts ) {
		$d = new DateTime( '@' . (int) $ts );
		return $d->setTimezone( wp_timezone() );
	}

	public static function dia( $ts ) {
		return self::local( $ts )->format( 'Y-m-d' );
	}

	/** Soma dias a uma data AAAA-MM-DD, sem passar por fuso. */
	public static function mais( $dia, $n ) {
		$d = new DateTime( $dia . ' 00:00:00', new DateTimeZone( 'UTC' ) );
		return $d->modify( sprintf( '%+d days', $n ) )->format( 'Y-m-d' );
	}

	/** Dias de $a até $b (0 se iguais). */
	public static function distancia( $a, $b ) {
		$utc = new DateTimeZone( 'UTC' );
		$i   = ( new DateTime( $a, $utc ) )->diff( new DateTime( $b, $utc ) );
		return $i->invert ? -$i->days : $i->days;
	}

	/** Instante em que o dia pode ser fechado: 03:00 do dia seguinte, hora local. */
	public static function fecha_em( $dia ) {
		return ( new DateTime( self::mais( $dia, 1 ) . ' 03:00:00', wp_timezone() ) )->getTimestamp();
	}

	/* ---------- Consultas ---------- */

	/** Executa e lança exceção em caso de erro, sem levar o SQL na mensagem. */
	public static function q( $sql ) {
		global $wpdb;
		$r = $wpdb->query( $sql ); // phpcs:ignore WordPress.DB.PreparedSQL -- já preparado por quem chama.
		if ( false === $r ) {
			throw new RuntimeException( 'Falha no banco.' );
		}
		return $r;
	}

	public static function linhas( $sql ) {
		global $wpdb;
		$r = $wpdb->get_results( $sql, ARRAY_A ); // phpcs:ignore WordPress.DB.PreparedSQL -- já preparado por quem chama.
		if ( '' !== (string) $wpdb->last_error ) {
			throw new RuntimeException( 'Falha no banco.' );
		}
		return is_array( $r ) ? $r : array();
	}

	/* ---------- Instalação ---------- */

	public static function conferir_versao() {
		if ( get_option( 'stc_versao_bd' ) !== STC_VERSAO_BD ) {
			self::instalar();
		}
	}

	public static function instalar() {
		global $wpdb;
		require_once ABSPATH . 'wp-admin/includes/upgrade.php';

		$fim = 'ENGINE=InnoDB ' . $wpdb->get_charset_collate();
		$bin = $wpdb->has_cap( 'utf8mb4' ) && 'utf8mb4' === $wpdb->charset ? 'COLLATE utf8mb4_bin ' : '';

		dbDelta( 'CREATE TABLE ' . self::t( 'sais' ) . " (
  dia DATE NOT NULL,
  sal BINARY(32) NOT NULL,
  PRIMARY KEY  (dia)
) $fim;" );

		dbDelta( 'CREATE TABLE ' . self::t( 'dic' ) . " (
  id INT UNSIGNED NOT NULL AUTO_INCREMENT,
  tipo TINYINT UNSIGNED NOT NULL,
  hash BINARY(8) NOT NULL,
  valor VARCHAR(255) {$bin}NOT NULL,
  ref BIGINT UNSIGNED NOT NULL DEFAULT 0,
  dia DATE NOT NULL,
  PRIMARY KEY  (id),
  UNIQUE KEY tipo_hash (tipo,hash),
  KEY tipo_dia (tipo,dia)
) $fim;" );

		dbDelta( 'CREATE TABLE ' . self::t( 'vistas' ) . " (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  pvid BINARY(8) NOT NULL,
  ts INT UNSIGNED NOT NULL,
  ult INT UNSIGNED NOT NULL DEFAULT 0,
  dia DATE NOT NULL,
  hora TINYINT UNSIGNED NOT NULL,
  vis BINARY(8) NOT NULL,
  sess BINARY(8) NOT NULL,
  entrada TINYINT UNSIGNED NOT NULL DEFAULT 0,
  pag INT UNSIGNED NOT NULL,
  cat BIGINT UNSIGNED NOT NULL DEFAULT 0,
  autor BIGINT UNSIGNED NOT NULL DEFAULT 0,
  canal TINYINT UNSIGNED NOT NULL,
  origem INT UNSIGNED NOT NULL DEFAULT 0,
  utm INT UNSIGNED NOT NULL DEFAULT 0,
  disp TINYINT UNSIGNED NOT NULL,
  nav TINYINT UNSIGNED NOT NULL,
  pais INT UNSIGNED NOT NULL DEFAULT 0,
  engaj SMALLINT UNSIGNED NULL,
  rol TINYINT UNSIGNED NULL,
  PRIMARY KEY  (id),
  UNIQUE KEY pvid (pvid),
  KEY vis_ts (vis,ts),
  KEY dia_ts (dia,ts)
) $fim;" );

		dbDelta( 'CREATE TABLE ' . self::t( 'eventos' ) . " (
  id BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  pvid BINARY(8) NOT NULL,
  ts INT UNSIGNED NOT NULL,
  dia DATE NOT NULL,
  tipo TINYINT UNSIGNED NOT NULL,
  regra SMALLINT UNSIGNED NOT NULL DEFAULT 0,
  conv TINYINT UNSIGNED NOT NULL DEFAULT 0,
  alvo INT UNSIGNED NOT NULL DEFAULT 0,
  extra TINYINT UNSIGNED NOT NULL DEFAULT 0,
  pag INT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY  (id),
  UNIQUE KEY unico (pvid,tipo,regra,alvo),
  KEY dia_tipo (dia,tipo)
) $fim;" );

		dbDelta( 'CREATE TABLE ' . self::t( 'diario' ) . " (
  dim TINYINT UNSIGNED NOT NULL,
  dia DATE NOT NULL,
  item BIGINT UNSIGNED NOT NULL,
  sub TINYINT UNSIGNED NOT NULL DEFAULT 0,
  vistas INT UNSIGNED NOT NULL DEFAULT 0,
  visitantes INT UNSIGNED NOT NULL DEFAULT 0,
  sessoes INT UNSIGNED NOT NULL DEFAULT 0,
  sess_med INT UNSIGNED NOT NULL DEFAULT 0,
  sess_rej INT UNSIGNED NOT NULL DEFAULT 0,
  engaj_s INT UNSIGNED NOT NULL DEFAULT 0,
  engaj_n INT UNSIGNED NOT NULL DEFAULT 0,
  rol_soma INT UNSIGNED NOT NULL DEFAULT 0,
  rol_n INT UNSIGNED NOT NULL DEFAULT 0,
  rol_fim INT UNSIGNED NOT NULL DEFAULT 0,
  n INT UNSIGNED NOT NULL DEFAULT 0,
  n2 INT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY  (dim,dia,item,sub)
) $fim;" );

		dbDelta( 'CREATE TABLE ' . self::t( 'descartes' ) . " (
  dia DATE NOT NULL,
  motivo VARCHAR(16) NOT NULL,
  n INT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY  (dia,motivo)
) $fim;" );

		// Contagem por rede (código com a chave do dia, nunca o IP). Janela 0 vale o dia; as outras, um minuto.
		dbDelta( 'CREATE TABLE ' . self::t( 'ritmo' ) . " (
  chave BINARY(8) NOT NULL,
  janela INT UNSIGNED NOT NULL,
  dia DATE NOT NULL,
  n INT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY  (chave,janela),
  KEY janela (janela)
) $fim;" );

		// add_option não mexe no que já existe: reativar preserva segredo e regras.
		add_option( 'stc_segredo', bin2hex( random_bytes( 32 ) ) );
		add_option( 'stc_regras', array() );
		self::agendar();
		update_option( 'stc_versao_bd', STC_VERSAO_BD );
	}

	public static function agendar() {
		if ( ! wp_next_scheduled( 'stc_hora' ) ) {
			wp_schedule_event( time() + 300, 'hourly', 'stc_hora' );
		}
	}

	public static function desativar() {
		wp_clear_scheduled_hook( 'stc_hora' );
		// Reativar sem passar pelo gancho de ativação (rede) refaz o agendamento.
		delete_option( 'stc_versao_bd' );
	}

	public static function apagar_tudo() {
		global $wpdb;
		foreach ( self::TABELAS as $nome ) {
			$wpdb->query( 'DROP TABLE IF EXISTS ' . self::t( $nome ) ); // phpcs:ignore WordPress.DB.PreparedSQL -- nome fixo.
		}
		foreach ( self::OPCOES as $opcao ) {
			delete_option( $opcao );
		}
		wp_clear_scheduled_hook( 'stc_hora' );
	}

	/* ---------- Dicionário ---------- */

	/**
	 * Troca textos por ids, criando os que faltam. Duas leituras no máximo, qualquer que seja a quantidade.
	 *
	 * @param array  $pedidos nome => array( tipo, valor, ref ). Valor vazio dá id 0.
	 * @param string        $dia   Dia local.
	 * @param callable|null $cabe  Recebe o tipo; falso se esta rede já criou itens demais hoje.
	 * @return array nome => id
	 */
	public static function ids( array $pedidos, $dia, $cabe = null ) {
		global $wpdb;
		$ids   = array();
		$busca = array();
		foreach ( $pedidos as $nome => $p ) {
			$ids[ $nome ] = 0;
			if ( '' === (string) $p[1] ) {
				unset( $pedidos[ $nome ] );
				continue;
			}
			$pedidos[ $nome ][3] = self::hash( $p[1] );
			$busca[]             = $wpdb->prepare( '(tipo=%d AND hash=UNHEX(%s))', $p[0], $pedidos[ $nome ][3] );
		}
		if ( ! $busca ) {
			return $ids;
		}

		$t       = self::t( 'dic' );
		$achados = array();
		foreach ( self::linhas( "SELECT id,tipo,LOWER(HEX(hash)) h,ref FROM $t WHERE " . implode( ' OR ', $busca ) ) as $l ) {
			$achados[ $l['tipo'] . $l['h'] ] = $l;
		}

		$criados = null;
		foreach ( $pedidos as $nome => $p ) {
			$chave = $p[0] . $p[3];
			if ( isset( $achados[ $chave ] ) ) {
				$ids[ $nome ] = (int) $achados[ $chave ]['id'];
				// O endereço passou a ser de outro conteúdo.
				if ( $p[2] && (int) $achados[ $chave ]['ref'] !== (int) $p[2] ) {
					self::q( $wpdb->prepare( "UPDATE $t SET ref=%d WHERE id=%d", $p[2], $ids[ $nome ] ) );
				}
				continue;
			}
			if ( null === $criados ) {
				$criados = array();
				foreach ( self::linhas( $wpdb->prepare( "SELECT tipo,COUNT(*) n FROM $t WHERE tipo BETWEEN 1 AND 7 AND dia=%s GROUP BY tipo", $dia ) ) as $l ) {
					$criados[ (int) $l['tipo'] ] = (int) $l['n'];
				}
			}
			$ja = isset( $criados[ $p[0] ] ) ? $criados[ $p[0] ] : 0;
			// Conteúdo publicado não tem teto: a assinatura da página já impede invenção.
			if ( ! $p[2] && ( $ja >= self::teto( $p[0] ) || ( $cabe && ! $cabe( $p[0] ) ) ) ) {
				self::descartar( 'teto', $dia );
				$ids[ $nome ] = self::outros( $p[0], $dia );
				continue;
			}
			$criados[ $p[0] ] = $ja + 1;
			$ids[ $nome ]     = self::criar( $p[0], $p[1], $p[2], $dia );
		}
		return $ids;
	}

	/** Item que junta o que passou do teto ou foi raro demais para ser guardado. */
	public static function outros( $tipo, $dia ) {
		return self::criar( $tipo, self::OUTROS, 0, $dia );
	}

	private static function criar( $tipo, $valor, $ref, $dia ) {
		global $wpdb;
		$t    = self::t( 'dic' );
		$hash = self::hash( $valor );
		$n    = self::q(
			$wpdb->prepare(
				"INSERT IGNORE INTO $t (tipo,hash,valor,ref,dia) VALUES (%d,UNHEX(%s),%s,%d,%s)",
				$tipo,
				$hash,
				self::corta( $valor, 255 ),
				$ref,
				$dia
			)
		);
		if ( $n && $wpdb->insert_id ) {
			return (int) $wpdb->insert_id;
		}
		return (int) $wpdb->get_var( $wpdb->prepare( "SELECT id FROM $t WHERE tipo=%d AND hash=UNHEX(%s)", $tipo, $hash ) );
	}

	private static function hash( $valor ) {
		return substr( hash( 'sha256', $valor ), 0, 16 );
	}

	/** Teto diário de itens novos. O filtro existe para os testes. */
	private static function teto( $tipo ) {
		$tetos = array(
			self::PAGINA => 5000,
			self::ORIGEM => 1000,
		);
		return (int) apply_filters( 'stc_teto_dic', isset( $tetos[ $tipo ] ) ? $tetos[ $tipo ] : 500, $tipo );
	}

	/* ---------- Miudezas ---------- */

	public static function descartar( $motivo, $dia ) {
		global $wpdb;
		$t = self::t( 'descartes' );
		self::q( $wpdb->prepare( "INSERT INTO $t (dia,motivo,n) VALUES (%s,%s,1) ON DUPLICATE KEY UPDATE n=n+1", $dia, $motivo ) );
	}

	/** Corta por caracteres, com ou sem a extensão mbstring (o WordPress traz um substituto). */
	public static function corta( $texto, $max ) {
		return mb_substr( $texto, 0, $max, 'UTF-8' );
	}

	/** Regras do dono, precedidas das quatro fixas. */
	public static function regras() {
		$todas = array();
		foreach ( self::TIPOS_CONVERSAO as $id => $tipo ) {
			$todas[] = array(
				'id'     => $id,
				'nome'   => ucfirst( $tipo ) . ' (marcada na página)',
				'tipo'   => $tipo,
				'modo'   => 'atributo',
				'padrao' => '',
			);
		}
		return array_merge( $todas, self::regras_do_dono() );
	}

	public static function regras_do_dono() {
		$r = get_option( 'stc_regras', array() );
		return is_array( $r ) ? array_values( $r ) : array();
	}
}
