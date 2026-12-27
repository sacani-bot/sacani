<?php
/**
 * Medida de carga: 1 milhão de visualizações sintéticas em 30 dias, soma do atraso e leitura.
 * Uso: STC_BD_SOCKET=/caminho/mysqld.sock php carga.php [visualizações]
 */

require __DIR__ . '/wp-falso.php';
ini_set( 'memory_limit', '256M' );

$total = isset( $argv[1] ) ? (int) $argv[1] : 1000000;
$GLOBALS['stc_ativar']();
$hoje = STC_Banco::dia( time() );
$dias = 30;

function medir_tempo( $nome, $f ) {
	$t = microtime( true );
	$r = $f();
	printf( "%-44s %7.2f s\n", $nome, microtime( true ) - $t );
	return $r;
}

medir_tempo( "gerar $total visualizações", static function () use ( $wpdb, $total, $dias, $hoje ) {
	$wpdb->query( "INSERT INTO wp_stc_dic (tipo,hash,valor,ref,dia) SELECT 1,UNHEX(LEFT(SHA2(CONCAT('p',seq),256),16)),CONCAT('/pagina-',seq,'/'),0,'$hoje' FROM seq_1_to_8000" );
	$wpdb->query( "INSERT INTO wp_stc_dic (tipo,hash,valor,ref,dia) SELECT 2,UNHEX(LEFT(SHA2(CONCAT('o',seq),256),16)),CONCAT('site',seq,'.com'),0,'$hoje' FROM seq_1_to_300" );
	for ( $i = 1; $i <= $dias; $i++ ) {
		$dia = STC_Banco::mais( $hoje, -$i );
		$ts  = ( new DateTime( $dia, wp_timezone() ) )->getTimestamp();
		$n   = (int) ( $total / $dias );
		// Cerca de 1,4 visualização por sessão; páginas com distribuição desigual.
		$wpdb->query( "INSERT INTO wp_stc_vistas (pvid,ts,ult,dia,hora,vis,sess,entrada,pag,cat,autor,canal,origem,utm,disp,nav,pais,engaj,rol)
			SELECT UNHEX(LEFT(SHA2(CONCAT('$dia',seq),256),16)),$ts+seq*86000 DIV $n,$ts+seq*86000 DIV $n,'$dia',(seq*86000 DIV $n) DIV 3600,
			UNHEX(LEFT(SHA2(CONCAT('v$dia',seq*10 DIV 14),256),16)),UNHEX(LEFT(SHA2(CONCAT('s$dia',seq*10 DIV 14),256),16)),
			IF(seq*10 DIV 14=(seq-1)*10 DIV 14,0,1),1+FLOOR(8000*POW(RAND(seq+$i),3)),1+seq%20,1+seq%3,1+(seq*10 DIV 14)%8,8001+FLOOR(300*POW(RAND(seq*10 DIV 14),3)),0,1+(seq*10 DIV 14)%3,1+(seq*10 DIV 14)%8,0,
			IF(seq%5=0,NULL,seq%300),IF(seq%5=0,NULL,25*(seq%5)) FROM seq_1_to_$n" );
		$wpdb->query( "INSERT INTO wp_stc_eventos (pvid,ts,dia,tipo,regra,conv,alvo,pag) SELECT pvid,ts,dia,1,1+id%4,1+id%4,0,pag FROM wp_stc_vistas WHERE dia='$dia' AND id%50=0" );
	}
} );
echo 'linhas: ' . $wpdb->get_var( 'SELECT COUNT(*) FROM wp_stc_vistas' ) . "\n";
medir_tempo( 'somar 30 dias atrasados, caches e poda', static function () { STC_Agrega::rodar( 600 ); } );
medir_tempo( 'recalcular um dia', static function () use ( $hoje ) { STC_Agrega::recalcular( STC_Banco::mais( $hoje, -1 ), STC_Banco::mais( $hoje, -1 ), STC_Agrega::MAXIMO ); } );
medir_tempo( 'rodada seguinte', static function () { STC_Agrega::rodar( 600 ); } );
STC_Leitura::esquecer();
foreach ( array_keys( STC_Leitura::PERIODOS ) as $p ) {
	$r = medir_tempo( "resumo $p", static function () use ( $p ) { return STC_Leitura::resumo( $p ); } );
	printf( "%-44s %7.1f KB\n", '  tamanho', strlen( json_encode( $r, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES ) ) / 1000 );
}
printf( "memória: %d MB\n", memory_get_peak_usage() / 1048576 );
