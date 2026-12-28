<?php
/**
 * Monta as respostas de leitura. Só totais; grupos pequenos são filtrados aqui, antes do envio.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Leitura {

	const PERIODOS = array(
		'hoje' => 1,
		'7d'   => 7,
		'28d'  => 28,
		// 13 semanas inteiras: comparar períodos com o mesmo número de sábados e domingos.
		'90d'  => 91,
		'12m'  => 364,
	);

	/** Menor grupo que sai do site. */
	const MINIMO = 5;

	const SOMAS = 'SUM(vistas) vistas,SUM(visitantes) visitantes,SUM(sessoes) sessoes,SUM(sess_med) sess_med,SUM(sess_rej) sess_rej,SUM(engaj_s) engaj_s,SUM(engaj_n) engaj_n,SUM(rol_soma) rol_soma,SUM(rol_n) rol_n,SUM(rol_fim) rol_fim,SUM(n) n,SUM(n2) n2';

	/* ---------- Resumo ---------- */

	/** Resposta de um período. Os quatro períodos fechados ficam guardados até o próximo fechamento. */
	public static function resumo( $periodo ) {
		if ( 'hoje' === $periodo ) {
			$agregado = (int) get_option( 'stc_agregado_em', 0 );
			if ( ! $agregado || STC_Banco::dia( $agregado ) !== STC_Banco::dia( STC_Banco::agora() ) ) {
				STC_Agrega::rodar( 20 );
			}
			return self::calcular( $periodo );
		}
		$cache = get_option( 'stc_cache_' . $periodo );
		if ( is_array( $cache ) && isset( $cache['marca'], $cache['dados'] ) && self::marca() === $cache['marca'] ) {
			return $cache['dados'];
		}
		return self::guardar( $periodo );
	}

	public static function guardar( $periodo ) {
		$marca = self::marca();
		$dados = self::calcular( $periodo );
		update_option( 'stc_cache_' . $periodo, array( 'marca' => $marca, 'dados' => $dados ), false );
		return $dados;
	}

	public static function esquecer() {
		foreach ( array( '7d', '28d', '90d', '12m' ) as $periodo ) {
			delete_option( 'stc_cache_' . $periodo );
		}
	}

	/** Sem dia fechado a resposta depende de ontem, então a data entra na marca. */
	private static function marca() {
		$f = (string) get_option( 'stc_fechado_ate', '' );
		return STC_VERSAO . '|' . ( '' !== $f ? $f : 'nenhum ' . STC_Banco::dia( STC_Banco::agora() ) );
	}

	private static function calcular( $periodo ) {
		$agora  = STC_Banco::agora();
		$hoje   = STC_Banco::dia( $agora );
		$inicio = (string) get_option( 'stc_inicio', '' );
		$dias   = self::PERIODOS[ $periodo ];
		$eh_hoje = 'hoje' === $periodo;
		$corte   = null;
		// O dia da instalação foi medido pela metade: entra nos totais, não nas médias.
		$cheio = '' !== $inicio ? STC_Banco::mais( $inicio, 1 ) : '';

		if ( $eh_hoje ) {
			$corte   = (int) get_option( 'stc_agregado_em', 0 );
			$pronto  = STC_Banco::dia( $corte ) === $hoje;
			$corte   = $pronto ? $corte : $agora;
			$ontem   = STC_Banco::mais( $hoje, -1 );
			$atual   = array( $hoje, $hoje );
			$antes   = array( STC_Agrega::ONTEM_ATE_AGORA, STC_Agrega::ONTEM_ATE_AGORA );
			$ref     = array( 'inicio' => $ontem, 'fim' => $ontem, 'ate' => STC_Banco::local( $corte )->format( 'H:i' ) );
			// Logo depois da meia-noite, com a soma ocupada, o dia ainda não tem números: vazio, nunca zero.
			$com     = $pronto && '' !== $inicio && $inicio <= $hoje ? 1 : 0;
		} else {
			$fechado = (string) get_option( 'stc_fechado_ate', '' );
			$fim     = '' !== $fechado ? $fechado : STC_Banco::mais( $hoje, -1 );
			$atual   = array( STC_Banco::mais( $fim, 1 - $dias ), $fim );
			$antes   = array( STC_Banco::mais( $fim, 1 - 2 * $dias ), STC_Banco::mais( $fim, -$dias ) );
			$ref     = array( 'inicio' => $antes[0], 'fim' => $antes[1], 'ate' => null );
			$cheio   = $cheio > $fim ? $inicio : $cheio;
			$com     = '' === $fechado || '' === $inicio ? 0 : max( 0, min( $dias, STC_Banco::distancia( $cheio, $fim ) + 1 ) );
		}
		$compara = $com > 0 && $ref['inicio'] > $inicio;
		$antes   = $compara ? $antes : null;

		$r = array(
			'esquema'         => 1,
			'periodo'         => $periodo,
			'inicio'          => $atual[0],
			'fim'             => $atual[1],
			'anterior'        => $compara ? $ref : null,
			'gerado_em'       => STC_Banco::local( $agora )->format( DATE_ATOM ),
			'dados_ate'       => $eh_hoje && $com ? STC_Banco::local( $corte )->format( DATE_ATOM ) : null,
			'dias'            => $dias,
			'dias_com_dado'   => $com,
			'totais'          => null,
			'totais_ant'      => null,
			'serie'           => array(
				'unidade'    => $eh_hoje ? 'hora' : ( '12m' === $periodo ? 'semana' : 'dia' ),
				'rotulos'    => array(),
				'vistas'     => array(),
				'visitantes' => array(),
				'sessoes'    => array(),
				'conversoes' => $eh_hoje ? null : array(),
				'vistas_ant' => null,
			),
			'calor'           => null,
			'paginas'         => array(),
			'categorias'      => array(),
			'autores'         => array(),
			'canais'          => array(),
			'origens'         => array(),
			'utm'             => array(),
			'dispositivos'    => array(),
			'navegadores'     => array(),
			'paises'          => array(),
			'buscas'          => array(),
			'nao_encontradas' => array(),
			'saidas'          => array(),
			'regras'          => array(),
			'oportunidades'   => array(
				'sem_conversao'  => array(),
				'acervo_em_alta' => array(),
			),
		);
		if ( ! $com ) {
			return $r;
		}

		$r['totais'] = self::totais( $atual, $com );
		if ( ! $eh_hoje && $cheio > $atual[0] && $cheio > $inicio ) {
			$r['totais']['visitantes_media'] = self::totais( array( $cheio, $atual[1] ), $com )['visitantes_media'];
		}
		$r['totais_ant'] = $antes ? self::totais( $antes, $dias ) : null;
		$r['serie']      = $eh_hoje
			? self::serie_horas( $r['serie'], $atual, $antes, (int) STC_Banco::local( $corte )->format( 'G' ) )
			: self::serie_dias( $r['serie'], $atual, $antes, $inicio, '12m' === $periodo ? 7 : 1 );
		$r['calor']      = $eh_hoje ? null : self::calor( array( max( $atual[0], $cheio ), $atual[1] ), $cheio );

		$r['paginas']    = self::paginas( $atual, $antes );
		$r['categorias'] = self::nomeados( 2, $atual, $antes, 20 );
		$r['autores']    = self::nomeados( 3, $atual, $antes, 10 );
		$r['canais']     = self::canais( $atual, $antes );
		$r['origens']    = self::origens( $atual, $antes );
		$r['utm']        = self::utm( $atual, $antes );

		$r['dispositivos'] = self::publico( 7, $atual, STC_Classifica::APARELHOS, true );
		$r['navegadores']  = self::publico( 8, $atual, STC_Classifica::NAVEGADORES, false );
		$r['paises']       = self::paises( $atual );

		$r['buscas']          = self::ocorrencias( 25, $atual, 'termo' );
		$r['nao_encontradas'] = self::ocorrencias( 26, $atual, 'caminho' );
		$r['saidas']          = self::ocorrencias( 24, $atual, 'destino' );
		$r['regras']          = self::regras( $atual );

		$r['oportunidades']['sem_conversao'] = self::sem_conversao( $atual, $r['totais'] );
		if ( $antes && ! $eh_hoje ) {
			$r['oportunidades']['acervo_em_alta'] = self::acervo_em_alta( $atual, $antes );
		}
		return $r;
	}

	/* ---------- Somas ---------- */

	/**
	 * Somas de uma dimensão por item.
	 *
	 * @param array      $i     array( início, fim ).
	 * @param string     $ordem Coluna de ordenação, de lista fixa.
	 * @param int        $max   0 = todos.
	 * @param array|null $itens Só estes itens.
	 * @param string     $filtro Coluna que precisa somar o mínimo, de lista fixa.
	 */
	private static function somas( $dim, array $i, $ordem = 'vistas', $max = 0, $itens = null, $filtro = '' ) {
		global $wpdb;
		if ( array() === $itens ) {
			return array();
		}
		$so  = null === $itens ? '' : ' AND item IN (' . implode( ',', array_map( 'intval', $itens ) ) . ')';
		$sql = $wpdb->prepare( 'SELECT item,' . self::SOMAS . ' FROM ' . STC_Banco::t( 'diario' ) . " WHERE dim=%d AND dia BETWEEN %s AND %s$so GROUP BY item", $dim, $i[0], $i[1] )
			. ( $filtro ? " HAVING SUM($filtro)>=" . self::MINIMO : '' ) . " ORDER BY $ordem DESC,item" . ( $max ? ' LIMIT ' . (int) $max : '' );
		$r = array();
		foreach ( STC_Banco::linhas( $sql ) as $l ) {
			$r[ (int) $l['item'] ] = array_map( 'intval', $l );
		}
		return $r;
	}

	/** Conversões por item: item => array( tipo => n ), mais a soma de sessões em "sessoes". */
	private static function conversoes( $dim, array $i, $itens = null ) {
		global $wpdb;
		if ( array() === $itens ) {
			return array();
		}
		$so = null === $itens ? '' : ' AND item IN (' . implode( ',', array_map( 'intval', $itens ) ) . ')';
		$r  = array();
		foreach ( STC_Banco::linhas( $wpdb->prepare( 'SELECT item,sub,SUM(n) n,SUM(n2) n2 FROM ' . STC_Banco::t( 'diario' ) . " WHERE dim=%d AND dia BETWEEN %s AND %s$so GROUP BY item,sub", $dim, $i[0], $i[1] ) ) as $l ) {
			$item = (int) $l['item'];
			if ( ! isset( $r[ $item ] ) ) {
				$r[ $item ] = array( 'tipos' => self::sem_acoes(), 'sessoes' => 0 );
			}
			if ( isset( STC_Banco::TIPOS_CONVERSAO[ (int) $l['sub'] ] ) ) {
				$r[ $item ]['tipos'][ STC_Banco::TIPOS_CONVERSAO[ (int) $l['sub'] ] ] = (int) $l['n'];
				$r[ $item ]['sessoes'] += (int) $l['n2'];
			}
		}
		return $r;
	}

	private static function sem_acoes() {
		return array_fill_keys( array_values( STC_Banco::TIPOS_CONVERSAO ), 0 );
	}

	private static function acoes( array $conv, $item ) {
		return isset( $conv[ $item ] ) ? $conv[ $item ]['tipos'] : self::sem_acoes();
	}

	private static function div( $a, $b, $casas = 4 ) {
		return $b > 0 ? round( $a / $b, $casas ) : null;
	}

	/** Segundos por visualização medida, inteiro. */
	private static function tempo( array $s ) {
		return $s['engaj_n'] > 0 ? (int) round( $s['engaj_s'] / $s['engaj_n'] ) : null;
	}

	private static function rolagem( array $s ) {
		return $s['rol_n'] > 0 ? round( $s['rol_soma'] / $s['rol_n'] / 100, 4 ) : null;
	}

	/** Visualizações anteriores do item: null sem comparação, 0 se não houve visita. */
	private static function antes( $antes, array $somas, $item ) {
		if ( ! $antes ) {
			return null;
		}
		return isset( $somas[ $item ] ) ? $somas[ $item ]['vistas'] : 0;
	}

	private static function totais( array $i, $dias ) {
		$s = self::somas( 0, $i );
		$s = isset( $s[0] ) ? $s[0] : array_fill_keys( array( 'vistas', 'visitantes', 'sessoes', 'sess_med', 'sess_rej', 'engaj_s', 'engaj_n', 'rol_soma', 'rol_n', 'rol_fim' ), 0 );
		$c = self::somas( 27, $i );
		$c = isset( $c[0] ) ? $c[0]['n2'] : 0;
		return array(
			'vistas'            => $s['vistas'],
			'visitantes_media'  => self::div( $s['visitantes'], $dias, 1 ),
			'visitantes_soma'   => $s['visitantes'],
			'sessoes'           => $s['sessoes'],
			'vistas_por_sessao' => self::div( $s['vistas'], $s['sessoes'], 2 ),
			'rejeicao'          => self::div( $s['sess_rej'], $s['sess_med'] ),
			'rejeicao_base'     => $s['sess_med'],
			'tempo_s'           => self::tempo( $s ),
			'tempo_cobertura'   => self::div( $s['engaj_n'], $s['vistas'] ),
			'rolagem'           => self::rolagem( $s ),
			'leu_fim'           => self::div( $s['rol_fim'], $s['rol_n'] ),
			'conversoes'        => self::acoes( self::conversoes( 23, $i ), 0 ),
			'sessoes_conv'      => $c,
			'taxa_sessao'       => self::div( $c, $s['sessoes'] ),
		);
	}

	/** Um dia encerrado: totais, páginas mais vistas e canais. */
	public static function do_dia( $dia ) {
		$i = array( $dia, $dia );
		$t = self::totais( $i, 1 );
		$r = array( 'vistas' => $t['vistas'], 'visitantes' => $t['visitantes_soma'], 'sessoes' => $t['sessoes'], 'tempo_s' => $t['tempo_s'], 'paginas' => array(), 'canais' => array() );
		foreach ( array_slice( self::paginas( $i, null ), 0, 8 ) as $p ) {
			$r['paginas'][] = array( 'titulo' => $p['titulo'], 'caminho' => $p['caminho'], 'n' => $p['vistas'] );
		}
		foreach ( array_slice( self::canais( $i, null ), 0, 8 ) as $c ) {
			$r['canais'][] = array( 'canal' => $c['canal'], 'n' => $c['vistas'] );
		}
		return $r;
	}

	/* ---------- Séries e mapa de calor ---------- */

	public static function por_dia( $dim, $colunas, array $i ) {
		global $wpdb;
		$r = array();
		foreach ( STC_Banco::linhas( $wpdb->prepare( "SELECT dia,$colunas FROM " . STC_Banco::t( 'diario' ) . ' WHERE dim=%d AND dia BETWEEN %s AND %s GROUP BY dia', $dim, $i[0], $i[1] ) ) as $l ) {
			$r[ $l['dia'] ] = $l;
		}
		return $r;
	}

	/** Passo de 1 dia ou de 7. Trecho todo anterior ao início da coleta é null: desconhecido, não zero. */
	private static function serie_dias( array $serie, array $atual, $antes, $inicio, $passo ) {
		$total = self::por_dia( 0, 'SUM(vistas) vistas,SUM(visitantes) visitantes,SUM(sessoes) sessoes', $atual );
		$conv  = self::por_dia( 23, 'SUM(n) n', $atual );
		$velho = $antes ? self::por_dia( 0, 'SUM(vistas) vistas', $antes ) : array();
		if ( $antes ) {
			$serie['vistas_ant'] = array();
		}
		$desloca = $antes ? STC_Banco::distancia( $atual[0], $antes[0] ) : 0;

		for ( $d = $atual[0]; $d <= $atual[1]; $d = STC_Banco::mais( $d, $passo ) ) {
			$com = 0;
			$s   = array( 'vistas' => 0, 'visitantes' => 0, 'sessoes' => 0, 'n' => 0, 'ant' => 0 );
			for ( $k = 0; $k < $passo; $k++ ) {
				$x    = STC_Banco::mais( $d, $k );
				$com += $x >= $inicio ? 1 : 0;
				foreach ( array( 'vistas', 'visitantes', 'sessoes' ) as $m ) {
					$s[ $m ] += isset( $total[ $x ] ) ? (int) $total[ $x ][ $m ] : 0;
				}
				$s['n'] += isset( $conv[ $x ] ) ? (int) $conv[ $x ]['n'] : 0;
				if ( $antes ) {
					$y         = STC_Banco::mais( $x, $desloca );
					$s['ant'] += isset( $velho[ $y ] ) ? (int) $velho[ $y ]['vistas'] : 0;
				}
			}
			$serie['rotulos'][]    = $d;
			$serie['vistas'][]     = $com ? $s['vistas'] : null;
			$serie['visitantes'][] = $com ? (int) round( $s['visitantes'] / $com ) : null;
			$serie['sessoes'][]    = $com ? $s['sessoes'] : null;
			$serie['conversoes'][] = $com ? $s['n'] : null;
			if ( $antes ) {
				$serie['vistas_ant'][] = $s['ant'];
			}
		}
		return $serie;
	}

	/** Sessões não são contadas por hora: a lista vem com 24 nulos, para manter o tamanho. */
	private static function serie_horas( array $serie, array $atual, $antes, $ate ) {
		$hoje  = self::somas( 10, $atual );
		$ontem = $antes ? self::somas( 10, $antes ) : array();
		if ( $antes ) {
			$serie['vistas_ant'] = array();
		}
		for ( $h = 0; $h < 24; $h++ ) {
			$chegou                = $h <= $ate;
			$serie['rotulos'][]    = sprintf( '%02d', $h );
			$serie['vistas'][]     = $chegou ? ( isset( $hoje[ $h ] ) ? $hoje[ $h ]['vistas'] : 0 ) : null;
			$serie['visitantes'][] = $chegou ? ( isset( $hoje[ $h ] ) ? $hoje[ $h ]['visitantes'] : 0 ) : null;
			$serie['sessoes'][]    = null;
			if ( $antes ) {
				$serie['vistas_ant'][] = $chegou ? self::antes( $antes, $ontem, $h ) : null;
			}
		}
		return $serie;
	}

	/** Média por ocorrência do dia da semana, só com dias medidos. Dia da semana sem medição: null. */
	private static function calor( array $i, $inicio ) {
		global $wpdb;
		$ocorre = array_fill( 0, 7, 0 );
		for ( $d = max( $i[0], $inicio ); $d <= $i[1]; $d = STC_Banco::mais( $d, 1 ) ) {
			$ocorre[ (int) ( new DateTime( $d ) )->format( 'N' ) - 1 ]++;
		}
		$r = array();
		foreach ( $ocorre as $s => $n ) {
			$r[ $s ] = array_fill( 0, 24, $n ? 0 : null );
		}
		foreach ( STC_Banco::linhas( $wpdb->prepare( 'SELECT WEEKDAY(dia) s,item h,SUM(vistas) v FROM ' . STC_Banco::t( 'diario' ) . ' WHERE dim=10 AND dia BETWEEN %s AND %s GROUP BY WEEKDAY(dia),item', $i[0], $i[1] ) ) as $l ) {
			if ( $ocorre[ (int) $l['s'] ] && (int) $l['h'] < 24 ) {
				$r[ (int) $l['s'] ][ (int) $l['h'] ] = round( $l['v'] / $ocorre[ (int) $l['s'] ], 1 );
			}
		}
		return $r;
	}

	/* ---------- Conteúdo ---------- */

	public static function textos( array $ids ) {
		if ( ! $ids ) {
			return array();
		}
		$r = array();
		foreach ( STC_Banco::linhas( 'SELECT id,valor,ref FROM ' . STC_Banco::t( 'dic' ) . ' WHERE id IN (' . implode( ',', array_map( 'intval', $ids ) ) . ')' ) as $l ) {
			$r[ (int) $l['id'] ] = $l;
		}
		return $r;
	}

	/** Caminho, título e data de cada página. Título null: início, arquivo ou conteúdo fora do ar. */
	public static function fichas( array $ids ) {
		global $wpdb;
		$textos = self::textos( $ids );
		$posts  = array();
		$refs   = array_filter( array_unique( array_map( 'intval', array_column( $textos, 'ref' ) ) ) );
		if ( $refs ) {
			foreach ( STC_Banco::linhas( "SELECT ID,post_title,post_date FROM {$wpdb->posts} WHERE post_status='publish' AND ID IN (" . implode( ',', $refs ) . ')' ) as $p ) {
				$posts[ (int) $p['ID'] ] = $p;
			}
		}
		$r = array();
		foreach ( $textos as $id => $t ) {
			$p        = isset( $posts[ (int) $t['ref'] ] ) ? $posts[ (int) $t['ref'] ] : null;
			$titulo   = $p ? self::puro( $p['post_title'], 120 ) : '';
			$r[ $id ] = array(
				'caminho'   => STC_Banco::corta( $t['valor'], 160 ),
				'titulo'    => '' !== $titulo ? $titulo : null,
				'publicado' => $p && $p['post_date'] > '1900' ? substr( $p['post_date'], 0, 10 ) : null,
			);
		}
		return $r;
	}

	private static function puro( $texto, $max = 200 ) {
		return STC_Classifica::texto( html_entity_decode( wp_strip_all_tags( $texto ), ENT_QUOTES | ENT_HTML5, 'UTF-8' ), $max );
	}

	private static function paginas( array $atual, $antes ) {
		// Uma linha a mais, porque "(outros)" é pulado.
		$somas  = self::somas( 1, $atual, 'vistas', 41, null, 'visitantes' );
		$ids    = array_keys( $somas );
		$fichas = self::fichas( $ids );
		$conv   = self::conversoes( 21, $atual, $ids );
		$velho  = $antes ? self::somas( 1, $antes, 'vistas', 0, $ids ) : array();
		$r      = array();
		foreach ( $somas as $id => $s ) {
			if ( ! isset( $fichas[ $id ] ) || STC_Banco::OUTROS === $fichas[ $id ]['caminho'] || count( $r ) >= 40 ) {
				continue;
			}
			$r[] = $fichas[ $id ] + array(
				'vistas'     => $s['vistas'],
				'vistas_ant' => self::antes( $antes, $velho, $id ),
				'entradas'   => $s['sessoes'],
				'rejeicao'   => self::div( $s['sess_rej'], $s['sess_med'] ),
				'tempo_s'    => self::tempo( $s ),
				'rolagem'    => self::rolagem( $s ),
				'leu_fim'    => self::div( $s['rol_fim'], $s['rol_n'] ),
				'conversoes' => self::acoes( $conv, $id ),
			);
		}
		return $r;
	}

	/** Categorias (dim 2) e autores (dim 3). */
	private static function nomeados( $dim, array $atual, $antes, $max ) {
		global $wpdb;
		$somas = self::somas( $dim, $atual, 'vistas', $max, null, 'visitantes' );
		if ( ! $somas ) {
			return array();
		}
		$ids   = array_keys( $somas );
		$lista = implode( ',', $ids );
		$nomes = array();
		$sql   = 2 === $dim
			? "SELECT term_id id,name nome,'' login FROM {$wpdb->terms} WHERE term_id IN ($lista)"
			: "SELECT ID id,display_name nome,user_login login FROM {$wpdb->users} WHERE ID IN ($lista)";
		foreach ( STC_Banco::linhas( $sql ) as $l ) {
			$nome = self::puro( $l['nome'] );
			// O WordPress usa o login como nome de exibição até alguém trocar: o login não sai do site.
			if ( 3 === $dim && ( '' === $nome || $l['nome'] === $l['login'] || STC_Classifica::tem_email( $nome ) ) ) {
				$nome = 'Autor ' . (int) $l['id'];
			}
			$nomes[ (int) $l['id'] ] = $nome;
		}
		$velho = $antes ? self::somas( $dim, $antes, 'vistas', 0, $ids ) : array();
		$r     = array();
		foreach ( $somas as $id => $s ) {
			if ( empty( $nomes[ $id ] ) ) {
				continue;
			}
			$r[] = array(
				'nome'       => $nomes[ $id ],
				'vistas'     => $s['vistas'],
				'vistas_ant' => self::antes( $antes, $velho, $id ),
				'tempo_s'    => self::tempo( $s ),
			);
		}
		return $r;
	}

	/* ---------- Aquisição ---------- */

	private static function canais( array $atual, $antes ) {
		$conv  = self::conversoes( 22, $atual );
		$velho = $antes ? self::somas( 4, $antes ) : array();
		$r     = array();
		foreach ( self::somas( 4, $atual ) as $id => $s ) {
			if ( ! isset( STC_Classifica::CANAIS[ $id ] ) ) {
				continue;
			}
			$linha = array(
				'canal'        => STC_Classifica::CANAIS[ $id ],
				'vistas'       => $s['vistas'],
				'vistas_ant'   => self::antes( $antes, $velho, $id ),
				'sessoes'      => $s['sessoes'],
				'rejeicao'     => self::div( $s['sess_rej'], $s['sess_med'] ),
				'tempo_s'      => self::tempo( $s ),
				'sessoes_conv' => min( $s['sessoes'], isset( $conv[ $id ] ) ? $conv[ $id ]['sessoes'] : 0 ),
				'conversoes'   => self::acoes( $conv, $id ),
			);
			$r[] = self::reservar( $linha, $s );
		}
		return $r;
	}

	private static function origens( array $atual, $antes ) {
		$somas  = self::somas( 5, $atual, 'sessoes' );
		$conv   = self::conversoes( 28, $atual );
		$velho  = $antes ? self::somas( 5, $antes ) : array();
		$textos = self::textos( array_slice( array_keys( $somas ), 0, 60 ) );
		$grandes = count( array_filter( $somas, array( __CLASS__, 'grande' ) ) );
		// Se vai existir "outras", ela ocupa a 30ª linha.
		$max    = $grandes <= 30 && count( $somas ) === $grandes ? 30 : 29;
		$outras = array(
			'nome'       => 'outras',
			'canal'      => null,
			'vistas'     => 0,
			'vistas_ant' => $antes ? 0 : null,
			'sessoes'    => 0,
			'conversoes' => self::sem_acoes(),
		);
		$r = array();
		foreach ( $somas as $id => $s ) {
			$linha = array(
				'vistas'     => $s['vistas'],
				'vistas_ant' => self::antes( $antes, $velho, $id ),
				'sessoes'    => $s['sessoes'],
				'conversoes' => self::acoes( $conv, $id ),
			);
			$nome = isset( $textos[ $id ] ) ? $textos[ $id ]['valor'] : STC_Banco::OUTROS;
			if ( count( $r ) < $max && self::grande( $s ) && STC_Banco::OUTROS !== $nome ) {
				$r[] = array( 'nome' => $nome, 'canal' => STC_Classifica::canal_do_nome( $nome ) ) + $linha;
				continue;
			}
			$outras['vistas']  += $linha['vistas'];
			$outras['sessoes'] += $linha['sessoes'];
			if ( $antes ) {
				$outras['vistas_ant'] += $linha['vistas_ant'];
			}
			foreach ( $linha['conversoes'] as $tipo => $n ) {
				$outras['conversoes'][ $tipo ] += $n;
			}
		}
		if ( self::grande( $outras ) ) {
			$r[] = $outras;
		}
		return $r;
	}

	/** Com menos de 5 visitantes, taxa e tempo descreveriam uma pessoa: saem vazios. */
	private static function reservar( array $linha, array $s ) {
		if ( $s['visitantes'] < self::MINIMO ) {
			$linha['rejeicao'] = null;
			$linha['tempo_s']  = null;
		}
		return $linha;
	}

	private static function grande( array $s ) {
		return $s['sessoes'] >= self::MINIMO;
	}

	private static function utm( array $atual, $antes ) {
		// Uma linha a mais, porque "(outros)" é pulado.
		$somas  = array_filter( self::somas( 6, $atual, 'sessoes', 21 ), array( __CLASS__, 'grande' ) );
		$ids    = array_keys( $somas );
		$textos = self::textos( $ids );
		$conv   = self::conversoes( 29, $atual, $ids );
		$velho  = $antes ? self::somas( 6, $antes, 'sessoes', 0, $ids ) : array();
		$r      = array();
		foreach ( $somas as $id => $s ) {
			$p = isset( $textos[ $id ] ) ? explode( '|', $textos[ $id ]['valor'] ) : array();
			if ( 3 !== count( $p ) || count( $r ) >= 20 ) {
				continue;
			}
			$r[] = array(
				'fonte'      => $p[0],
				'meio'       => $p[1],
				'campanha'   => $p[2],
				'vistas'     => $s['vistas'],
				'vistas_ant' => self::antes( $antes, $velho, $id ),
				'sessoes'    => $s['sessoes'],
				'conversoes' => self::acoes( $conv, $id ),
			);
		}
		return $r;
	}

	/* ---------- Público ---------- */

	private static function publico( $dim, array $atual, array $nomes, $detalhe ) {
		$r = array();
		foreach ( self::somas( $dim, $atual ) as $id => $s ) {
			if ( ! isset( $nomes[ $id ] ) ) {
				continue;
			}
			$linha = array( 'nome' => $nomes[ $id ], 'vistas' => $s['vistas'], 'sessoes' => $s['sessoes'] );
			if ( $detalhe ) {
				$linha['rejeicao'] = self::div( $s['sess_rej'], $s['sess_med'] );
				$linha['tempo_s']  = self::tempo( $s );
				$linha             = self::reservar( $linha, $s );
			}
			$r[] = $linha;
		}
		return $r;
	}

	private static function paises( array $atual ) {
		$somas  = self::somas( 9, $atual );
		$textos = self::textos( array_keys( $somas ) );
		$outros = array( 'codigo' => 'outros', 'vistas' => 0, 'sessoes' => 0 );
		$max    = count( $somas ) <= 20 && count( array_filter( $somas, array( __CLASS__, 'grande' ) ) ) === count( $somas ) ? 20 : 19;
		$r      = array();
		foreach ( $somas as $id => $s ) {
			$codigo = isset( $textos[ $id ] ) ? $textos[ $id ]['valor'] : '';
			if ( count( $r ) < $max && self::grande( $s ) && preg_match( '~^[A-Z]{2}$~D', $codigo ) ) {
				$r[] = array( 'codigo' => $codigo, 'vistas' => $s['vistas'], 'sessoes' => $s['sessoes'] );
				continue;
			}
			$outros['vistas']  += $s['vistas'];
			$outros['sessoes'] += $s['sessoes'];
		}
		if ( self::grande( $outros ) ) {
			$r[] = $outros;
		}
		return $r;
	}

	private static function ocorrencias( $dim, array $atual, $campo ) {
		$somas  = self::somas( $dim, $atual, 'n', 21, null, 'sessoes' );
		$textos = self::textos( array_keys( $somas ) );
		$r      = array();
		foreach ( $somas as $id => $s ) {
			if ( ! isset( $textos[ $id ] ) || STC_Banco::OUTROS === $textos[ $id ]['valor'] || count( $r ) >= 20 ) {
				continue;
			}
			$linha = array( $campo => STC_Banco::corta( $textos[ $id ]['valor'], 200 ), 'n' => $s['n'] );
			if ( 25 === $dim ) {
				$linha['sem_resultado'] = $s['n2'];
			}
			$r[] = $linha;
		}
		return $r;
	}

	/* ---------- Dinheiro ---------- */

	/** Regras em vigor, inclusive as que ainda não contaram nada. Removidas seguem só nos totais. */
	private static function regras( array $atual ) {
		$somas = self::somas( 20, $atual );
		$r     = array();
		foreach ( STC_Banco::regras() as $regra ) {
			$s   = isset( $somas[ $regra['id'] ] ) ? $somas[ $regra['id'] ] : array( 'n' => 0, 'n2' => 0 );
			$r[] = self::regra_publica( $regra ) + array( 'n' => $s['n'], 'sessoes' => $s['n2'] );
		}
		usort(
			$r,
			static function ( $a, $b ) {
				return $b['n'] - $a['n'] ? $b['n'] - $a['n'] : $a['id'] - $b['id'];
			}
		);
		return $r;
	}

	private static function regra_publica( array $regra ) {
		return array(
			'id'   => (int) $regra['id'],
			'nome' => $regra['nome'],
			'tipo' => $regra['tipo'],
			'modo' => $regra['modo'],
		);
	}

	/** Muito lida e com taxa abaixo da metade da média. Busca, 404, "(outros)" e páginas de obrigado ficam de fora. */
	private static function sem_conversao( array $atual, array $totais ) {
		global $wpdb;
		$acoes = array_sum( $totais['conversoes'] );
		if ( $acoes < 20 || ! $totais['vistas'] ) {
			return array();
		}
		$obrigado = '';
		foreach ( STC_Banco::regras_do_dono() as $regra ) {
			if ( 'pagina' === $regra['modo'] ) {
				$obrigado .= $wpdb->prepare( ' AND LEFT(d.valor,CHAR_LENGTH(%s))<>%s', $regra['padrao'], $regra['padrao'] );
			}
		}
		// Produto cruzado: a divisão do MySQL arredonda em 4 casas e trocaria páginas perto do limite.
		$t      = STC_Banco::t( 'diario' );
		$linhas = STC_Banco::linhas(
			$wpdb->prepare(
				"SELECT p.item,p.v,COALESCE(c.n,0) n FROM
				(SELECT item,SUM(vistas) v FROM $t WHERE dim=1 AND dia BETWEEN %s AND %s GROUP BY item HAVING SUM(vistas)>=100) p
				JOIN " . STC_Banco::t( 'dic' ) . " d ON d.id=p.item AND LEFT(d.valor,1)='/'$obrigado
				LEFT JOIN (SELECT item,SUM(n) n FROM $t WHERE dim=21 AND dia BETWEEN %s AND %s GROUP BY item) c ON c.item=p.item
				WHERE COALESCE(c.n,0)*2*%d<p.v*%d ORDER BY p.v DESC,p.item LIMIT 15",
				$atual[0],
				$atual[1],
				$atual[0],
				$atual[1],
				$totais['vistas'],
				$acoes
			)
		);
		$fichas = self::fichas( array_column( $linhas, 'item' ) );
		$r      = array();
		foreach ( $linhas as $l ) {
			$f   = $fichas[ (int) $l['item'] ];
			$r[] = array(
				'caminho'          => $f['caminho'],
				'titulo'           => $f['titulo'],
				'vistas'           => (int) $l['v'],
				'conversoes_total' => (int) $l['n'],
			);
		}
		return $r;
	}

	private static function acervo_em_alta( array $atual, array $antes ) {
		global $wpdb;
		$t      = STC_Banco::t( 'diario' );
		$linhas = STC_Banco::linhas(
			$wpdb->prepare(
				"SELECT p.item,p.v,a.v ant FROM
				(SELECT item,SUM(vistas) v FROM $t WHERE dim=1 AND dia BETWEEN %s AND %s GROUP BY item HAVING SUM(vistas)>=50) p
				JOIN (SELECT item,SUM(vistas) v FROM $t WHERE dim=1 AND dia BETWEEN %s AND %s GROUP BY item HAVING SUM(vistas)>=10) a ON a.item=p.item
				JOIN " . STC_Banco::t( 'dic' ) . " d ON d.id=p.item
				JOIN {$wpdb->posts} w ON w.ID=d.ref AND w.post_status='publish' AND w.post_date<%s
				WHERE p.v>=1.5*a.v ORDER BY p.v-a.v DESC,p.item LIMIT 15",
				$atual[0],
				$atual[1],
				$antes[0],
				$antes[1],
				STC_Banco::mais( $atual[1], -180 )
			)
		);
		$fichas = self::fichas( array_column( $linhas, 'item' ) );
		$r      = array();
		foreach ( $linhas as $l ) {
			$r[] = $fichas[ (int) $l['item'] ] + array( 'vistas' => (int) $l['v'], 'vistas_ant' => (int) $l['ant'] );
		}
		return $r;
	}

	/* ---------- Estado ---------- */

	/** @param array $srv Equivalente a $_SERVER: diz por qual CDN este pedido passou. */
	public static function estado( array $srv ) {
		global $wpdb;
		$agora    = STC_Banco::agora();
		$hoje     = STC_Banco::dia( $agora );
		$agregado = (int) get_option( 'stc_agregado_em', 0 );
		$inicio   = (string) get_option( 'stc_inicio', '' );
		$fechado  = (string) get_option( 'stc_fechado_ate', '' );
		$ultima   = (int) $wpdb->get_var( 'SELECT MAX(ts) FROM ' . STC_Banco::t( 'vistas' ) );

		$atraso = 0;
		foreach ( STC_Agrega::pendentes( $hoje ) as $dia ) {
			$atraso += $agora >= STC_Banco::fecha_em( $dia ) ? 1 : 0;
		}
		$semana = self::somas( 0, array( STC_Banco::mais( $hoje, -7 ), $hoje ) );

		$descartes = array_fill_keys( array( 'robo', 'limite', 'assinatura', 'origem', 'admin', 'teto', 'invalido' ), 0 );
		foreach ( STC_Banco::linhas( $wpdb->prepare( 'SELECT motivo,SUM(n) n FROM ' . STC_Banco::t( 'descartes' ) . ' WHERE dia>%s GROUP BY motivo', STC_Banco::mais( $hoje, -7 ) ) ) as $l ) {
			if ( isset( $descartes[ $l['motivo'] ] ) ) {
				$descartes[ $l['motivo'] ] = (int) $l['n'];
			}
		}

		return array(
			'esquema' => 1,
			'site'    => array(
				'nome' => self::puro( (string) get_bloginfo( 'name' ) ),
				'url'  => self::raiz_do_site(),
				'fuso' => self::fuso(),
			),
			'coletor' => array(
				'versao'           => STC_VERSAO,
				'inicio_coleta'    => '' !== $inicio ? $inicio : null,
				'ultima_coleta'    => $ultima ? STC_Banco::local( $ultima )->format( DATE_ATOM ) : null,
				'ultima_agregacao' => $agregado ? STC_Banco::local( $agregado )->format( DATE_ATOM ) : null,
				'fechado_ate'      => '' !== $fechado ? $fechado : null,
				'dias_pendentes'   => $atraso,
				'cobertura_tempo'  => isset( $semana[0] ) ? self::div( $semana[0]['engaj_n'], $semana[0]['vistas'] ) : null,
				'descartes_7d'     => $descartes,
			) + STC_Coleta::situacao_rede( $srv ) + array( 'cron' => self::cron() ),
			'regras'  => array_map( array( __CLASS__, 'regra_publica' ), STC_Banco::regras() ),
		);
	}

	/** Só esquema e host: os caminhos gravados já trazem a pasta, se o site estiver numa. */
	private static function raiz_do_site() {
		$u = wp_parse_url( home_url() );
		return $u['scheme'] . '://' . $u['host'] . ( isset( $u['port'] ) ? ':' . $u['port'] : '' );
	}

	/** Fuso manual ("-03:00") vira nome aceito por qualquer navegador. */
	private static function fuso() {
		$nome = wp_timezone_string();
		if ( preg_match( '~^([+\-])(\d{2}):00$~', $nome, $m ) ) {
			return '00' === $m[2] ? 'UTC' : 'Etc/GMT' . ( '-' === $m[1] ? '+' : '-' ) . (int) $m[2];
		}
		return $nome;
	}

	private static function cron() {
		if ( defined( 'DISABLE_WP_CRON' ) && DISABLE_WP_CRON ) {
			return 'desligado';
		}
		$proximo = wp_next_scheduled( 'stc_hora' );
		return ! $proximo || $proximo < time() - 7200 ? 'atrasado' : 'ok';
	}
}
