<?php
/**
 * Dias já encerrados para a página ao vivo: ontem, dia a dia, semanas e meses. O dia de hoje nunca entra.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

final class STC_Fechados {

	const DIAS     = 31;
	const SEMANAS  = 13;
	const MESES    = 13;

	public static function dados() {
		$agora = STC_Banco::agora();
		$ontem = STC_Banco::mais( STC_Banco::dia( $agora ), -1 );
		// Tarefa do WordPress parada não pode segurar o fechamento de ontem.
		if ( (string) get_option( 'stc_fechado_ate', '' ) < $ontem && $agora >= STC_Banco::fecha_em( $ontem ) ) {
			STC_Agrega::rodar( 10 );
		}
		$fim    = (string) get_option( 'stc_fechado_ate', '' );
		$inicio = (string) get_option( 'stc_inicio', '' );
		if ( '' === $fim || '' === $inicio || $inicio > $fim ) {
			return array( 'fim' => null );
		}

		$desde = STC_Banco::mais( $fim, -( self::MESES + 1 ) * 31 );
		$lidos = STC_Leitura::por_dia( 0, 'SUM(vistas) vistas,SUM(visitantes) visitantes,SUM(sessoes) sessoes', array( $desde, $fim ) );
		$dias  = array();
		for ( $d = max( $desde, $inicio ); $d <= $fim; $d = STC_Banco::mais( $d, 1 ) ) {
			$l          = isset( $lidos[ $d ] ) ? $lidos[ $d ] : array( 'vistas' => 0, 'visitantes' => 0, 'sessoes' => 0 );
			$dias[ $d ] = array( 'vistas' => (int) $l['vistas'], 'visitantes' => (int) $l['visitantes'], 'sessoes' => (int) $l['sessoes'] );
		}

		$lista = array();
		foreach ( array_slice( $dias, -self::DIAS, null, true ) as $d => $s ) {
			$lista[] = array( 'de' => $d, 'ate' => $d, 'parcial' => $d === $inicio, 'aberto' => false ) + $s;
		}
		return array(
			'fim'       => $fim,
			'eh_ontem'  => $fim === $ontem,
			'inicio'    => $inicio,
			'dia'       => self::dia( $fim, $dias, $inicio ),
			'dias'      => $lista,
			'semanas'   => array_slice( self::juntar( $dias, $inicio, 'semana' ), -self::SEMANAS ),
			'meses'     => array_slice( self::juntar( $dias, $inicio, 'mes' ), -self::MESES ),
		);
	}

	private static function dia( $fim, array $dias, $inicio ) {
		$r     = STC_Leitura::do_dia( $fim );
		$antes = STC_Banco::mais( $fim, -1 );
		$semana = STC_Banco::mais( $fim, -7 );
		// O primeiro dia foi medido em parte: não serve de comparação.
		$r['vespera'] = $antes > $inicio && isset( $dias[ $antes ] ) ? $dias[ $antes ]['vistas'] : null;
		$r['semana']  = $semana > $inicio && isset( $dias[ $semana ] ) ? $dias[ $semana ]['vistas'] : null;
		return $r;
	}

	/** Primeiro e último dia do calendário da semana (segunda a domingo) ou do mês. */
	private static function limites( $d, $tipo ) {
		if ( 'mes' === $tipo ) {
			return array( substr( $d, 0, 7 ) . '-01', ( new DateTime( $d ) )->format( 'Y-m-t' ) );
		}
		$de = STC_Banco::mais( $d, 1 - (int) ( new DateTime( $d ) )->format( 'N' ) );
		return array( $de, STC_Banco::mais( $de, 6 ) );
	}

	/** @return array Do mais antigo ao mais novo. */
	private static function juntar( array $dias, $inicio, $tipo ) {
		$grupos = array();
		foreach ( $dias as $d => $s ) {
			$grupos[ self::limites( $d, $tipo )[0] ][ $d ] = $s;
		}
		$r = array();
		foreach ( $grupos as $de => $g ) {
			$ate      = self::limites( $de, $tipo )[1];
			$cheios   = $g;
			unset( $cheios[ $inicio ] );
			$melhor   = array_search( max( array_column( $g, 'vistas' ) ), array_combine( array_keys( $g ), array_column( $g, 'vistas' ) ), true );
			$anterior = self::limites( STC_Banco::mais( $de, -1 ), $tipo )[0];
			$velho    = $anterior > $inicio && isset( $grupos[ $anterior ][ $anterior ] ) ? array_slice( $grupos[ $anterior ], 0, count( $g ), true ) : array();
			$r[]      = array(
				'de'             => $de,
				'ate'            => $ate,
				'parcial'        => $inicio >= $de && $inicio <= $ate,
				'aberto'         => ! isset( $g[ $ate ] ),
				'dias'           => count( $g ),
				'vistas'         => array_sum( array_column( $g, 'vistas' ) ),
				// O código do visitante muda à meia-noite: por semana e mês só existe a média diária.
				'vistas_dia'     => self::media( $cheios, 'vistas' ),
				'visitantes_dia' => self::media( $cheios, 'visitantes' ),
				'melhor'         => array( 'dia' => $melhor, 'vistas' => $g[ $melhor ]['vistas'] ),
				'antes_dia'      => self::media( $velho, 'vistas' ),
			);
		}
		return $r;
	}

	private static function media( array $g, $campo ) {
		return $g ? (int) round( array_sum( array_column( $g, $campo ) ) / count( $g ) ) : null;
	}
}
