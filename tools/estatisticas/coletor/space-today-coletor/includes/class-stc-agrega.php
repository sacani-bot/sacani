<?php
/**
 * Transforma visualizações e eventos em totais por dia, fecha dias e apaga o que venceu.
 *
 * Um dia é sempre recalculado inteiro, dentro de uma transação: repetir não altera o resultado.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Agrega {

	/** Dia reservado de "diario": ontem até esta mesma hora. */
	const ONTEM_ATE_AGORA = '1000-01-01';

	const MAXIMO = 4294967295;

	const DIMS = '0,1,2,3,4,5,6,7,8,9,10,20,21,22,23,24,25,26,27,28,29';

	/** dim => coluna, com condição opcional. */
	const VISTAS = array(
		0  => array( "'0'", '' ),
		1  => array( 'pag', '' ),
		2  => array( 'cat', ' AND cat>0' ),
		3  => array( 'autor', ' AND autor>0' ),
		4  => array( 'canal', '' ),
		5  => array( 'origem', ' AND origem>0' ),
		6  => array( 'utm', ' AND utm>0' ),
		7  => array( 'disp', '' ),
		8  => array( 'nav', '' ),
		9  => array( 'pais', ' AND pais>0' ),
		10 => array( 'hora', '' ),
	);

	const SESSOES = array(
		0 => array( "'0'", '' ),
		1 => array( 'pag', '' ),
		4 => array( 'canal', '' ),
		5 => array( 'origem', ' WHERE origem>0' ),
		6 => array( 'utm', ' WHERE utm>0' ),
		7 => array( 'disp', '' ),
		8 => array( 'nav', '' ),
		9 => array( 'pais', ' WHERE pais>0' ),
	);

	/** dim => item, sub, condição. */
	const CONVERSOES = array(
		20 => array( 'e.regra', 'e.conv', '' ),
		// A página que leva o mérito vem gravada no evento: na de obrigado, é a anterior a ela.
		21 => array( 'e.pag', 'e.conv', ' AND e.pag>0' ),
		22 => array( 'v.canal', 'e.conv', '' ),
		23 => array( "'0'", 'e.conv', '' ),
		27 => array( "'0'", "'0'", '' ),
		28 => array( 'v.origem', 'e.conv', ' AND v.origem>0' ),
		29 => array( 'v.utm', 'e.conv', ' AND v.utm>0' ),
	);

	/** dim => tipo de evento. */
	const LISTAS = array(
		24 => 2,
		25 => 3,
		26 => 4,
	);

	/** Textos de fora do site: dic.tipo => dims que os usam. A primeira traz as sessões. */
	const RAROS = array(
		2 => array( 5, 28 ),
		3 => array( 6, 29 ),
		5 => array( 24 ),
		6 => array( 25 ),
		7 => array( 26 ),
	);

	/** dic.tipo => dims de "diario" e coluna de "vistas" que o usam. */
	const USOS = array(
		1 => array( '1,21', 'pag' ),
		2 => array( '5,28', 'origem' ),
		3 => array( '6,29', 'utm' ),
		4 => array( '9', 'pais' ),
		5 => array( '24', '' ),
		6 => array( '25', '' ),
		7 => array( '26', '' ),
	);

	public static function pelo_cron() {
		global $wpdb;
		$antes = $wpdb->suppress_errors( true );
		try {
			self::rodar( 50 );
		} catch ( Throwable $e ) {
			// Fica para a próxima hora; a tela mostra a data da última agregação.
			unset( $e );
		} finally {
			$wpdb->suppress_errors( $antes );
		}
	}

	/** @param int $teto_s Tempo máximo, em segundos, para as partes que podem esperar. */
	public static function rodar( $teto_s ) {
		global $wpdb;
		$trava = 'stc_' . substr( md5( DB_NAME . $wpdb->prefix ), 0, 16 );
		if ( '1' !== (string) $wpdb->get_var( $wpdb->prepare( 'SELECT GET_LOCK(%s,0)', $trava ) ) ) {
			return;
		}
		try {
			self::tudo( microtime( true ) + $teto_s );
		} finally {
			$wpdb->get_var( $wpdb->prepare( 'SELECT RELEASE_LOCK(%s)', $trava ) );
		}
	}

	private static function tudo( $limite ) {
		$agora    = STC_Banco::agora();
		$hoje     = STC_Banco::dia( $agora );
		$ontem    = STC_Banco::mais( $hoje, -1 );
		$anterior = (int) get_option( 'stc_agregado_em', 0 );
		$fechado  = (string) get_option( 'stc_fechado_ate', '' );

		foreach ( self::pendentes( $hoje ) as $dia ) {
			if ( microtime( true ) > $limite ) {
				break;
			}
			// Cron parado há mais de um mês: sem os brutos, recalcular zeraria o que já foi somado.
			if ( $dia >= STC_Banco::mais( $hoje, -30 ) || self::tem_brutos( $dia ) ) {
				self::recalcular( $dia, $dia, self::MAXIMO );
			}
			if ( $agora >= STC_Banco::fecha_em( $dia ) ) {
				update_option( 'stc_fechado_ate', $dia, false );
			}
		}

		// Corte em "agora", e não no máximo, para as dimensões não divergirem com visitas que chegam no meio.
		self::recalcular( $hoje, $hoje, $agora );
		self::recalcular( $ontem, self::ONTEM_ATE_AGORA, $agora - 86400 );

		// Antes de guardar as respostas: a faxina muda linhas antigas de lugar.
		self::podar( $hoje, $limite, ! $anterior || STC_Banco::dia( $anterior ) !== $hoje );

		if ( (string) get_option( 'stc_fechado_ate', '' ) !== $fechado ) {
			foreach ( array( '7d', '28d', '90d', '12m' ) as $periodo ) {
				if ( microtime( true ) > $limite ) {
					break;
				}
				STC_Leitura::guardar( $periodo );
			}
		}
		update_option( 'stc_agregado_em', $agora, false );
	}

	/** Dias depois do último fechado, até ontem. Descobre também o primeiro dia de coleta. */
	public static function pendentes( $hoje ) {
		global $wpdb;
		$inicio = (string) get_option( 'stc_inicio', '' );
		if ( '' === $inicio ) {
			$inicio = (string) $wpdb->get_var( 'SELECT MIN(dia) FROM ' . STC_Banco::t( 'vistas' ) );
			if ( '' === $inicio ) {
				return array();
			}
			update_option( 'stc_inicio', $inicio, false );
		}
		$fechado = (string) get_option( 'stc_fechado_ate', '' );
		$dias    = array();
		for ( $d = '' === $fechado ? $inicio : STC_Banco::mais( $fechado, 1 ); $d < $hoje; $d = STC_Banco::mais( $d, 1 ) ) {
			$dias[] = $d;
		}
		return $dias;
	}

	private static function tem_brutos( $dia ) {
		global $wpdb;
		return (bool) $wpdb->get_var( $wpdb->prepare( 'SELECT 1 FROM ' . STC_Banco::t( 'vistas' ) . ' WHERE dia=%s LIMIT 1', $dia ) );
	}

	/** Refaz o dia. READ COMMITTED evita travar a coleta; servidor que não o aceita usa o padrão. */
	public static function recalcular( $fonte, $destino, $corte ) {
		try {
			self::transacao( $fonte, $destino, $corte, true );
		} catch ( RuntimeException $e ) {
			self::transacao( $fonte, $destino, $corte, false );
		}
	}

	private static function transacao( $fonte, $destino, $corte, $leve ) {
		global $wpdb;
		if ( $leve ) {
			STC_Banco::q( 'SET TRANSACTION ISOLATION LEVEL READ COMMITTED' );
		}
		STC_Banco::q( 'START TRANSACTION' );
		try {
			foreach ( self::consultas( $fonte, $destino, $corte ) as $sql ) {
				STC_Banco::q( $sql );
			}
			STC_Banco::q( 'COMMIT' );
		} catch ( RuntimeException $e ) {
			$wpdb->query( 'ROLLBACK' );
			throw $e;
		}
	}

	private static function consultas( $fonte, $destino, $corte ) {
		global $wpdb;
		$diario  = STC_Banco::t( 'diario' );
		$vistas  = STC_Banco::t( 'vistas' );
		$eventos = STC_Banco::t( 'eventos' );
		$sql     = array( $wpdb->prepare( "DELETE FROM $diario WHERE dim IN (" . self::DIMS . ') AND dia=%s', $destino ) );

		foreach ( self::VISTAS as $dim => $x ) {
			$sql[] = $wpdb->prepare(
				"INSERT INTO $diario (dim,dia,item,sub,vistas,visitantes,engaj_s,engaj_n,rol_soma,rol_n,rol_fim)
				SELECT $dim,%s,{$x[0]},0,COUNT(*),COUNT(DISTINCT vis),
				COALESCE(SUM(engaj),0),COUNT(engaj),COALESCE(SUM(rol),0),COUNT(rol),COALESCE(SUM(rol>=75),0)
				FROM $vistas WHERE dia=%s AND ts<=%s{$x[1]} GROUP BY {$x[0]}",
				$destino,
				$fonte,
				$corte
			);
		}
		foreach ( self::SESSOES as $dim => $x ) {
			$sql[] = $wpdb->prepare(
				"INSERT INTO $diario (dim,dia,item,sub,sessoes,sess_med,sess_rej)
				SELECT $dim,%s,{$x[0]},0,COUNT(*),SUM(nv>=2 OR conv>0 OR med>0),SUM(nv=1 AND conv=0 AND med=1 AND eng<10)
				FROM (
					SELECT v.sess,MAX(IF(v.entrada=1,v.pag,0)) pag,MAX(v.canal) canal,MAX(v.origem) origem,
					MAX(v.utm) utm,MAX(v.disp) disp,MAX(v.nav) nav,MAX(v.pais) pais,
					COUNT(*) nv,COUNT(v.engaj) med,COALESCE(SUM(v.engaj),0) eng,COALESCE(MAX(e.tem),0) conv
					FROM $vistas v
					LEFT JOIN (SELECT DISTINCT pvid,1 tem FROM $eventos WHERE dia=%s AND tipo=1 AND ts<=%s) e ON e.pvid=v.pvid
					WHERE v.dia=%s AND v.ts<=%s GROUP BY v.sess
				) s{$x[1]} GROUP BY {$x[0]}
				ON DUPLICATE KEY UPDATE sessoes=VALUES(sessoes),sess_med=VALUES(sess_med),sess_rej=VALUES(sess_rej)",
				$destino,
				$fonte,
				$corte,
				$fonte,
				$corte
			);
		}
		foreach ( self::CONVERSOES as $dim => $x ) {
			$sql[] = $wpdb->prepare(
				"INSERT INTO $diario (dim,dia,item,sub,n,n2)
				SELECT $dim,%s,{$x[0]},{$x[1]},COUNT(DISTINCT e.pvid),COUNT(DISTINCT v.sess)
				FROM $eventos e JOIN $vistas v ON v.pvid=e.pvid
				WHERE e.dia=%s AND e.tipo=1 AND e.ts<=%s{$x[2]} GROUP BY {$x[0]},{$x[1]}",
				$destino,
				$fonte,
				$corte
			);
		}
		foreach ( self::LISTAS as $dim => $tipo ) {
			$sql[] = $wpdb->prepare(
				"INSERT INTO $diario (dim,dia,item,sub,n,n2,sessoes)
				SELECT $dim,%s,e.alvo,0,COUNT(*),SUM(e.extra),COUNT(DISTINCT v.sess)
				FROM $eventos e JOIN $vistas v ON v.pvid=e.pvid
				WHERE e.dia=%s AND e.tipo=$tipo AND e.ts<=%s GROUP BY e.alvo",
				$destino,
				$fonte,
				$corte
			);
		}
		return $sql;
	}

	/* ---------- Poda ---------- */

	private static function podar( $hoje, $limite, $primeira_do_dia ) {
		global $wpdb;
		$fechado = (string) get_option( 'stc_fechado_ate', '' );
		$mes     = STC_Banco::mais( $hoje, -31 );
		$ate     = '' === $fechado ? $mes : max( $mes, min( $fechado, STC_Banco::mais( $hoje, -7 ) ) );
		$diario  = STC_Banco::t( 'diario' );
		$reserva = self::ONTEM_ATE_AGORA;

		// A coleta também apaga a chave anterior, mas só quando chega a primeira visita do dia.
		STC_Banco::q( $wpdb->prepare( 'DELETE FROM ' . STC_Banco::t( 'sais' ) . ' WHERE dia<%s', $hoje ) );

		$condicoes = array(
			STC_Banco::t( 'vistas' ) . $wpdb->prepare( ' WHERE dia<=%s', $ate ),
			STC_Banco::t( 'eventos' ) . $wpdb->prepare( ' WHERE dia<=%s', $ate ),
			// Contagem por rede: a de minuto dura uma hora no máximo; a do dia, até a meia-noite.
			STC_Banco::t( 'ritmo' ) . $wpdb->prepare( ' WHERE dia<%s OR janela BETWEEN 1 AND %d', $hoje, intdiv( STC_Banco::agora(), 60 ) - 2 ),
		);
		if ( $primeira_do_dia ) {
			$velho       = STC_Banco::mais( $hoje, -760 );
			$condicoes[] = STC_Banco::t( 'descartes' ) . $wpdb->prepare( ' WHERE dia<%s', STC_Banco::mais( $hoje, -30 ) );
			$condicoes[] = $diario . ' WHERE dim IN (' . self::DIMS . ')' . $wpdb->prepare( ' AND dia>%s AND dia<%s', $reserva, $velho );
		}
		foreach ( $condicoes as $condicao ) {
			do {
				if ( microtime( true ) > $limite ) {
					return;
				}
				$n = STC_Banco::q( "DELETE FROM $condicao LIMIT 5000" );
			} while ( $n >= 5000 );
		}
		if ( ! $primeira_do_dia ) {
			return;
		}
		self::juntar_raros( $hoje, $limite );
		self::dobrar_mes( $hoje, $limite );
		// Segunda-feira: faxina do dicionário.
		if ( '1' === ( new DateTime( $hoje ) )->format( 'N' ) ) {
			self::podar_dicionario( $hoje, $limite );
		}
	}

	private static function em_transacao( array $consultas ) {
		global $wpdb;
		STC_Banco::q( 'START TRANSACTION' );
		try {
			foreach ( $consultas as $sql ) {
				STC_Banco::q( $sql );
			}
			STC_Banco::q( 'COMMIT' );
		} catch ( RuntimeException $e ) {
			$wpdb->query( 'ROLLBACK' );
			throw $e;
		}
	}

	/** Trecho "coluna=coluna+valor" para somar uma linha em outra que já existe. */
	private static function somando() {
		$colunas = array( 'vistas', 'visitantes', 'sessoes', 'sess_med', 'sess_rej', 'engaj_s', 'engaj_n', 'rol_soma', 'rol_n', 'rol_fim', 'n', 'n2' );
		$soma    = array();
		$mais    = array();
		foreach ( $colunas as $c ) {
			$soma[] = "SUM($c)";
			$mais[] = "$c=$c+VALUES($c)";
		}
		return array( implode( ',', $colunas ), implode( ',', $soma ), implode( ',', $mais ) );
	}

	/**
	 * Busca, endereço errado, destino, origem ou campanha que não juntou 5 sessões e está parado há 28 dias:
	 * a contagem vai para "(outros)" e o texto some. Texto raro pode identificar alguém.
	 */
	private static function juntar_raros( $hoje, $limite ) {
		global $wpdb;
		$diario = STC_Banco::t( 'diario' );
		list( $colunas, $soma, $mais ) = self::somando();
		foreach ( self::RAROS as $tipo => $dims ) {
			$outros = STC_Banco::outros( $tipo, $hoje );
			do {
				if ( microtime( true ) > $limite ) {
					return;
				}
				$ids = array_map(
					'intval',
					$wpdb->get_col(
						$wpdb->prepare(
							"SELECT item FROM $diario WHERE dim=%d AND dia>%s AND item<>%d GROUP BY item HAVING SUM(sessoes)<%d AND MAX(dia)<=%s LIMIT 1000",
							$dims[0],
							self::ONTEM_ATE_AGORA,
							$outros,
							STC_Leitura::MINIMO,
							STC_Banco::mais( $hoje, -28 )
						)
					)
				);
				if ( $ids ) {
					$onde = 'dim IN (' . implode( ',', $dims ) . ') AND item IN (' . implode( ',', $ids ) . ')';
					self::em_transacao(
						array(
							"INSERT INTO $diario (dim,dia,item,sub,$colunas) SELECT dim,dia,$outros,sub,$soma FROM (SELECT * FROM $diario WHERE $onde) x GROUP BY dim,dia,sub ON DUPLICATE KEY UPDATE $mais",
							"DELETE FROM $diario WHERE $onde",
							'DELETE FROM ' . STC_Banco::t( 'dic' ) . ' WHERE id IN (' . implode( ',', $ids ) . ')',
						)
					);
				}
			} while ( count( $ids ) >= 1000 );
		}
	}

	/**
	 * Depois de 190 dias, as páginas com uma visita no dia passam a ser somadas no dia 1º do mês.
	 * Encolhe a tabela sem perder nenhuma visita. Um mês de cada vez.
	 */
	private static function dobrar_mes( $hoje, $limite ) {
		global $wpdb;
		$inicio = (string) get_option( 'stc_inicio', '' );
		if ( '' === $inicio ) {
			return;
		}
		$diario = STC_Banco::t( 'diario' );
		$feito  = (string) get_option( 'stc_dobrado_ate', '' );
		$mes    = '' === $feito ? substr( $inicio, 0, 7 ) . '-01' : STC_Banco::mais( $feito, 1 );
		list( $colunas, $soma, $mais ) = self::somando();
		while ( microtime( true ) < $limite ) {
			$fim = ( new DateTime( $mes ) )->format( 'Y-m-t' );
			if ( $fim >= STC_Banco::mais( $hoje, -190 ) ) {
				return;
			}
			$onde = $wpdb->prepare( 'dim=1 AND dia>%s AND dia<=%s AND vistas<=1', $mes, $fim );
			self::em_transacao(
				array(
					"INSERT INTO $diario (dim,dia,item,sub,$colunas) SELECT dim,'$mes',item,sub,$soma FROM (SELECT * FROM $diario WHERE $onde) x GROUP BY dim,item,sub ON DUPLICATE KEY UPDATE $mais",
					"DELETE FROM $diario WHERE $onde",
				)
			);
			update_option( 'stc_dobrado_ate', $fim, false );
			$mes = STC_Banco::mais( $fim, 1 );
		}
	}

	private static function podar_dicionario( $hoje, $limite ) {
		global $wpdb;
		$dic     = STC_Banco::t( 'dic' );
		$diario  = STC_Banco::t( 'diario' );
		$eventos = STC_Banco::t( 'eventos' );
		$tipos   = array( 5 => 2, 6 => 3, 7 => 4 );
		foreach ( self::USOS as $tipo => $uso ) {
			if ( microtime( true ) > $limite ) {
				return;
			}
			$brutos = '' !== $uso[1]
				? "SELECT DISTINCT {$uso[1]} item FROM " . STC_Banco::t( 'vistas' )
				: "SELECT DISTINCT alvo item FROM $eventos WHERE tipo={$tipos[ $tipo ]}";
			$ids = $wpdb->get_col(
				$wpdb->prepare(
					"SELECT d.id FROM $dic d
					LEFT JOIN (SELECT DISTINCT item FROM $diario WHERE dim IN ({$uso[0]})) a ON a.item=d.id
					LEFT JOIN ($brutos) b ON b.item=d.id
					WHERE d.tipo=%d AND d.dia<%s AND a.item IS NULL AND b.item IS NULL LIMIT 5000",
					$tipo,
					STC_Banco::mais( $hoje, -8 )
				)
			);
			if ( $ids ) {
				STC_Banco::q( "DELETE FROM $dic WHERE id IN (" . implode( ',', array_map( 'intval', $ids ) ) . ')' );
			}
		}
	}
}
