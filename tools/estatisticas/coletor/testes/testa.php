<?php
/**
 * Critérios de aceite A (SPEC, seção 13), sobre banco de verdade e WordPress imitado.
 * Uso: STC_BD_SOCKET=/caminho/mysqld.sock php testa.php
 */

require __DIR__ . '/wp-falso.php';

$falhas = 0;
$feitos = 0;
function confere( $nome, $obtido, $esperado = true ) {
	global $falhas, $feitos;
	$feitos++;
	if ( $obtido !== $esperado ) {
		$falhas++;
		echo "FALHA  $nome\n       obtido:   " . json_encode( $obtido, JSON_UNESCAPED_UNICODE ) . "\n       esperado: " . json_encode( $esperado, JSON_UNESCAPED_UNICODE ) . "\n";
	}
}

/* Relógio dos testes. */
$relogio = 0;
add_filter( 'stc_agora', static function () { global $relogio; return $relogio; } );
function em( $texto ) {
	global $relogio;
	$relogio = ( new DateTime( $texto, wp_timezone() ) )->getTimestamp();
}

const UA1 = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36';
const UA2 = 'Mozilla/5.0 (Linux; Android 14; SM-S911B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/27.0 Chrome/125.0.0.0 Mobile Safari/537.36';

$seq = 0;
function srv( $ip = '200.1.2.3', $ua = UA1, $mais = array() ) {
	return $mais + array( 'REMOTE_ADDR' => $ip, 'HTTP_USER_AGENT' => $ua, 'HTTP_ORIGIN' => 'https://www.exemplo.test', 'HTTPS' => 'on' );
}
function novo_id() {
	global $seq;
	return sprintf( '%016x', ++$seq );
}
function vista( $caminho = '/materia/', $mais = array(), $srv = null, $d = null ) {
	$d  = $d ? $d : "11|post|3|7|$caminho";
	$id = isset( $mais['id'] ) ? $mais['id'] : novo_id();
	$r  = STC_Coleta::receber( $mais + array( 't' => 'v', 'id' => $id, 'd' => $d, 's' => STC_Coleta::assinar( $d ), 'tp' => '0' ), $srv ? $srv : srv() );
	return array( $r, $id );
}
function envio( $c, $srv = null ) {
	return STC_Coleta::receber( $c, $srv ? $srv : srv() );
}
function um( $sql ) {
	global $wpdb;
	return $wpdb->get_var( $sql );
}
function limpar() {
	global $wpdb;
	STC_Banco::apagar_tudo();
	STC_Banco::instalar();
}
function retrato() {
	global $wpdb;
	return md5( serialize( $wpdb->get_results( 'SELECT * FROM wp_stc_diario ORDER BY dim,dia,item,sub' ) ) );
}
/** Chaves de uma resposta, em profundidade; listas valem pelo primeiro item. */
function molde( $v ) {
	if ( ! is_array( $v ) ) {
		return '*';
	}
	if ( array_keys( $v ) === range( 0, count( $v ) - 1 ) ) {
		return is_array( $v[0] ) ? array( molde( $v[0] ) ) : '*';
	}
	return array_map( 'molde', $v );
}

foreach ( array( "(11,'Mat&eacute;ria <b>um</b>','2014-05-09 10:00:00','publish',7)", "(12,'Dois','2026-12-20 10:00:00','publish',7)", "(13,'Rascunho','2026-12-20 10:00:00','draft',7)" ) as $l ) {
	$wpdb->query( "INSERT INTO wp_posts VALUES $l" );
}
$wpdb->query( "INSERT INTO wp_terms VALUES (3,'Lua &amp; Marte'),(5,'Outra')" );
$wpdb->query( "INSERT INTO wp_users VALUES (7,'loginsecreto','loginsecreto'),(8,'Nome Público','outro')" );
$GLOBALS['stc_ativar']();

/* 1, 2: visitantes e duplicatas */
em( '2026-12-20 10:00' );
vista( '/materia/', array(), srv( '200.1.2.3' ) );
list( , $id ) = vista( '/materia/', array(), srv( '200.1.2.4' ) );
confere( '1 dois visitantes no mesmo HTML', um( 'SELECT COUNT(DISTINCT vis) FROM wp_stc_vistas' ), '2' );
confere( '2 id repetido', vista( '/materia/', array( 'id' => $id ), srv( '200.1.2.4' ) )[0], 'repetida' );
confere( '2 não duplica', um( 'SELECT COUNT(*) FROM wp_stc_vistas' ), '2' );
confere( 'NULL até medir', um( 'SELECT COUNT(*) FROM wp_stc_vistas WHERE engaj IS NULL AND rol IS NULL' ), '2' );
confere( 'IPv6 vale por /64', array( vista( '/a/', array(), srv( '2001:db8:1:2::1' ) )[0], vista( '/a/', array(), srv( '2001:db8:1:2:ffff::9' ) )[0], um( 'SELECT COUNT(DISTINCT vis) FROM wp_stc_vistas' ) ), array( 'ok', 'ok', '3' ) );

/* 5: equipe */
$GLOBALS['stc_mundo']['cookie'] = 7;
confere( '5 editor em página de cache', vista()[0], 'admin' );
$GLOBALS['stc_mundo']['cookie'] = 0;

/* Barreiras */
confere( 'robô', vista( '/a/', array(), srv( '1.1.1.1', 'Googlebot/2.1' ) )[0], 'robo' );
confere( 'agente vazio', vista( '/a/', array(), srv( '1.1.1.1', '' ) )[0], 'robo' );
confere( 'Instagram não é robô', vista( '/a/', array(), srv( '1.1.1.1', 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/22A Instagram 350.0' ) )[0], 'ok' );
confere( 'outro site', vista( '/a/', array(), srv( '1.1.1.1', UA1, array( 'HTTP_ORIGIN' => 'https://exemplo.test.mau.net' ) ) )[0], 'origem' );
confere( 'sem origem nem referer', vista( '/a/', array(), array( 'REMOTE_ADDR' => '1.1.1.2', 'HTTP_USER_AGENT' => UA1 ) )[0], 'ok' );
confere( 'assinatura errada', envio( array( 't' => 'v', 'id' => novo_id(), 'd' => '1|post|0|0|/x/', 's' => str_repeat( '0', 32 ) ) ), 'assinatura' );
confere( 'campo gigante', vista( '/a/', array( 'r' => str_repeat( 'a', 500 ) ) )[0], 'invalido' );
confere( 'campo em lista', envio( array( 't' => array( 'v' ), 'id' => 'x' ) ), 'invalido' );
confere( 'corpo grande', vista( '/a/', array(), srv( '1.1.1.1', UA1, array( 'CONTENT_LENGTH' => '5000' ) ) )[0], 'invalido' );
$ult = '';
for ( $i = 0; $i < 31; $i++ ) {
	$ult = vista( '/a/', array(), srv( '9.9.9.9' ) )[0];
}
confere( '31ª em 60 s', $ult, 'limite' );
confere( 'limite deixa 30', um( "SELECT n FROM wp_stc_descartes WHERE motivo='limite'" ), '1' );

/* 7: proxy */
$r1 = STC_Coleta::rede( srv( '200.1.2.3', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.8.8', 'HTTP_CF_IPCOUNTRY' => 'BR' ) ) );
confere( '7 cabeçalho fora das faixas é ignorado', array( inet_ntop( $r1['ip'] ), $r1['pais'] ), array( '200.1.2.3', '' ) );
$r2 = STC_Coleta::rede( srv( '172.71.3.4', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.8.8', 'HTTP_CF_IPCOUNTRY' => 'BR' ) ) );
confere( '7 dentro das faixas vale', array( inet_ntop( $r2['ip'] ), $r2['pais'] ), array( '8.8.8.8', 'BR' ) );
$r3 = STC_Coleta::rede( srv( '2a06:98c7::1', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.4.4' ) ) );
confere( '7 faixa IPv6 /29', inet_ntop( $r3['ip'] ), '8.8.4.4' );
confere( 'fora da /29', strlen( STC_Coleta::rede( srv( '2a06:98c8::1', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.4.4' ) ) )['ip'] ), 8 );
confere( 'CDN cloudflare', STC_Coleta::situacao_rede( srv( '172.71.3.4', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.8.8' ) ) )['ip_real'], true );
confere( 'CDN outra', STC_Coleta::situacao_rede( srv( '10.0.0.1', UA1, array( 'HTTP_X_FORWARDED_FOR' => '8.8.8.8' ) ) ), array( 'cdn' => 'outra', 'ip_real' => false, 'pais' => false ) );
confere( 'CDN nenhuma', STC_Coleta::situacao_rede( srv() )['cdn'], 'nenhuma' );

/* 12, 13 e classificação */
$canal = static function ( $r, $us = '', $um = '', $uc = '' ) {
	return STC_Classifica::origem( $r, $us, $um, $uc );
};
confere( '12 google.com.exemplo.net', $canal( 'google.com.exemplo.net' ), array( 7, 'google.com.exemplo.net' ) );
foreach ( array(
	array( array( 2, 'Google' ), 'www.google.com.br' ),
	array( array( 2, 'Google' ), 'com.google.android.googlequicksearchbox' ),
	array( array( 5, 'Gemini' ), 'gemini.google.com' ),
	array( array( 6, 'Gmail' ), 'mail.google.com' ),
	array( array( 5, 'ChatGPT' ), '', 'chatgpt.com' ),
	array( array( 3, 'YouTube' ), 'm.youtube.com' ),
	array( array( 3, 'YouTube' ), '', 'youtube', 'descricao', 'live' ),
	array( array( 4, 'X' ), 't.co' ),
	array( array( 7, 'client.co' ), 'client.co' ),
	array( array( 6, 'Substack' ), 'autor.substack.com' ),
	array( array( 6, 'Newsletter' ), '', 'st', 'email' ),
	array( array( 8, 'Google' ), 'google.com', 'google', 'cpc' ),
	array( array( 8, 'parceiro' ), '', 'parceiro', 'banner' ),
	array( array( 1, '' ), '' ),
) as $c ) {
	confere( 'canal ' . implode( ',', array_slice( $c, 1 ) ), $canal( ...array_slice( $c, 1 ) ), $c[0] );
}
confere( '13 e-mail', STC_Classifica::livre( 'fala com ana.b@ex.com.br hoje', 80 ), '(oculto)' );
confere( '13 e-mail codificado', STC_Classifica::livre( '/x/ana%40ex.com/', 80 ), '(oculto)' );
confere( '13 telefone', STC_Classifica::livre( '(11) 9.8765-4321', 80 ), '(oculto)' );
confere( 'número curto passa', STC_Classifica::livre( "ngc  1234\n m31", 80 ), 'ngc 1234 m31' );
confere( 'canal do YouTube não é e-mail', STC_Classifica::tem_email( 'youtube.com/@canal.br' ), false );
confere( 'iPad', STC_Classifica::aparelho( 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) Safari', true ), 3 );
confere( 'Samsung', array( STC_Classifica::aparelho( UA2, true ), STC_Classifica::navegador( UA2 ) ), array( 1, 5 ) );
confere( 'computador com toque', STC_Classifica::aparelho( UA1, true ), 2 );

/* Busca, 404, saída, regras */
limpar();
em( '2026-12-20 10:00' );
update_option( 'stc_regras', array(
	array( 'id' => 101, 'nome' => 'Obrigado', 'tipo' => 'newsletter', 'modo' => 'pagina', 'padrao' => '/obrigado/' ),
	array( 'id' => 102, 'nome' => 'Loja', 'tipo' => 'afiliado', 'modo' => 'clique', 'padrao' => 'loja.com/st' ),
) );
vista( '', array( 'q' => 'Ana@Ex.com', 'z' => '1' ), null, '0|busca|0|0|(busca)' );
vista( '', array( 'q' => ' COMETA  Halley' ), null, '0|busca|0|0|(busca)' );
vista( '', array( 'n' => '/velha/' ), null, '0|404|0|0|(404)' );
confere( '13 busca gravada', $wpdb->get_col( 'SELECT valor FROM wp_stc_dic WHERE tipo=6 ORDER BY id' ), array( '(oculto)', 'cometa halley' ) );
list( , $v ) = vista( '/obrigado/' );
confere( 'saída', envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => 'www.loja.com/st/item?u=1' ) ), 'ok' );
confere( 'saída repetida não duplica', envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => 'www.loja.com/st/item' ) ), 'ok' );
confere( 'saída fora da regra', envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => 'notloja.com/st/item' ) ), 'ok' );
confere( 'atributo', envio( array( 't' => 'e', 'id' => $v, 'ev' => 'conv', 'c' => 'assinatura' ) ), 'ok' );
confere( 'tipo inventado', envio( array( 't' => 'e', 'id' => $v, 'ev' => 'conv', 'c' => 'venda' ) ), 'invalido' );
confere( 'eventos gravados', array_map( 'array_values', $wpdb->get_results( 'SELECT tipo,regra,conv,COUNT(*) n FROM wp_stc_eventos GROUP BY tipo,regra,conv ORDER BY tipo,regra' ) ), array( array( '1', '1', '1', '1' ), array( '1', '101', '4', '1' ), array( '1', '102', '2', '1' ), array( '2', '0', '0', '2' ), array( '3', '0', '0', '2' ), array( '4', '0', '0', '1' ) ) );
confere( 'pulso fora da faixa', envio( array( 't' => 'p', 'id' => $v, 'e' => '1801', 'k' => '25' ) ), 'invalido' );
envio( array( 't' => 'p', 'id' => $v, 'e' => '50', 'k' => '75' ) );
envio( array( 't' => 'p', 'id' => $v, 'e' => '20', 'k' => '100' ) );
confere( 'pulso acumulado não regride', $wpdb->get_row( "SELECT engaj,rol FROM wp_stc_vistas WHERE pvid=UNHEX('$v')" ), array( 'engaj' => '50', 'rol' => '100' ) );
confere( 'pulso sem visualização', envio( array( 't' => 'p', 'id' => 'ffffffffffffffff', 'e' => '1', 'k' => '0' ) ), 'sem_vista' );
for ( $i = 0; $i < 30; $i++ ) {
	$ult = envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => "site$i.com/" ) );
}
confere( 'no máximo 20 eventos', array( $ult, um( "SELECT COUNT(*) FROM wp_stc_eventos WHERE pvid=UNHEX('$v')" ) ), array( 'cheio', '20' ) );

/* Teto do dicionário */
$teto = static function ( $n, $tipo ) { return 2 === $tipo ? 1 : $n; };
add_filter( 'stc_teto_dic', $teto, 10, 2 );
em( '2026-12-20 15:00' );
vista( '/a/', array( 'r' => 'um.com' ), srv( '3.3.3.1' ) );
vista( '/a/', array( 'r' => 'dois.com' ), srv( '3.3.3.2' ) );
confere( 'teto usa (outros)', $wpdb->get_col( 'SELECT valor FROM wp_stc_dic WHERE tipo=2 ORDER BY id' ), array( 'um.com', '(outros)' ) );
confere( 'teto conta', um( "SELECT n FROM wp_stc_descartes WHERE motivo='teto'" ), '1' );
unset( $GLOBALS['stc_ganchos']['stc_teto_dic'] );

/* Consultas por visualização: caso comum e pior caso */
$n = $wpdb->consultas;
vista( '/a/', array( 'r' => 'um.com' ), srv( '3.3.3.3' ) );
$comum = $wpdb->consultas - $n;
$n     = $wpdb->consultas;
vista( '', array( 'r' => 'novo.com', 'us' => 'x1', 'um' => 'y', 'uc' => 'z', 'q' => 'nova' ), srv( '172.71.3.4', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.8.8', 'HTTP_CF_IPCOUNTRY' => 'PT' ) ), '9|busca|0|0|(busca2)' );
$pior = $wpdb->consultas - $n;
confere( "até 8 consultas no caso comum ($comum), 16 com quatro textos inéditos ($pior)", $comum <= 8 && $pior <= 16 );

/* 6, 8: virada do dia e vestígios */
$antes = um( "SELECT HEX(vis) FROM wp_stc_vistas WHERE pvid=UNHEX('$v')" );
em( '2026-12-21 00:01' );
list( , $v2 ) = vista( '/a/' );
confere( '6 hash muda', um( "SELECT HEX(vis) FROM wp_stc_vistas WHERE pvid=UNHEX('$v2')" ) !== $antes );
confere( '6 só o sal de hoje', $wpdb->get_col( 'SELECT dia FROM wp_stc_sais' ), array( '2026-12-21' ) );
$achou = array();
foreach ( $wpdb->get_col( 'SHOW TABLES' ) as $tabela ) {
	foreach ( $wpdb->get_results( "SELECT * FROM $tabela" ) as $linha ) {
		foreach ( $linha as $coluna => $valor ) {
			if ( preg_match( '~200\.1\.2\.|8\.8\.8\.8|3\.3\.3\.|Mozilla|Chrome/~', (string) $valor ) || false !== strpos( (string) $valor, inet_pton( '200.1.2.3' ) ) ) {
				$achou[] = "$tabela.$coluna";
			}
		}
	}
}
confere( '8 sem IP nem agente no banco', $achou, array() );

/* 11: caso à mão. Dia 20/12:
 * A: 2 páginas, 40 s e sem medida, 1 conversão.   Mensurável, não rejeitada.
 * B: 1 página, 5 s medidos.                         Mensurável, rejeitada.
 * C e E: 1 página, sem medida.                      Fora da base.
 * D: 1 página, 0 s medidos, com conversão.          Mensurável, não rejeitada.
 */
limpar();
em( '2026-12-20 09:00' );
list( , $a1 ) = vista( '/materia/', array( 'r' => 'google.com' ), srv( '5.0.0.1' ) );
envio( array( 't' => 'p', 'id' => $a1, 'e' => '40', 'k' => '100' ) );
em( '2026-12-20 09:20' );
list( , $a2 ) = vista( '/dois/', array( 'r' => 'bing.com' ), srv( '5.0.0.1' ), '12|post|3|8|/dois/' );
envio( array( 't' => 'e', 'id' => $a2, 'ev' => 'conv', 'c' => 'assinatura' ) );
list( , $b ) = vista( '/materia/', array(), srv( '5.0.0.2' ) );
envio( array( 't' => 'p', 'id' => $b, 'e' => '5', 'k' => '25' ) );
vista( '/materia/', array(), srv( '5.0.0.3' ) );
vista( '/materia/', array(), srv( '5.0.0.5' ) );
em( '2026-12-20 23:58' );
list( , $dd ) = vista( '/materia/', array(), srv( '5.0.0.4' ) );
em( '2026-12-21 00:03' );
envio( array( 't' => 'p', 'id' => $dd, 'e' => '0', 'k' => '0' ), srv( '5.0.0.4' ) );
envio( array( 't' => 'e', 'id' => $dd, 'ev' => 'conv', 'c' => 'afiliado' ), srv( '5.0.0.4' ) );

em( '2026-12-21 02:00' );
STC_Agrega::rodar( 60 );
confere( 'antes das 3h não fecha', get_option( 'stc_fechado_ate', '' ), '' );
$r = STC_Leitura::resumo( '7d' );
confere( '10 sem dia fechado', array( $r['dias_com_dado'], $r['totais'], $r['serie']['rotulos'], $r['calor'], $r['anterior'], $r['paginas'] ), array( 0, null, array(), null, null, array() ) );
em( '2026-12-21 03:01' );
STC_Agrega::rodar( 60 );
confere( 'às 3h fecha', get_option( 'stc_fechado_ate' ), '2026-12-20' );
$x = retrato();
STC_Agrega::rodar( 60 );
confere( '3 agregar duas vezes', retrato(), $x );
$r = STC_Leitura::resumo( '7d' );
$t = $r['totais'];
confere( '11 totais', array( $t['vistas'], $t['visitantes_soma'], $t['sessoes'], $t['rejeicao_base'], $t['rejeicao'], $t['tempo_s'], $t['tempo_cobertura'], $t['rolagem'], $t['leu_fim'], $t['sessoes_conv'], $t['taxa_sessao'], $t['visitantes_media'] ), array( 6, 5, 5, 3, 0.3333, 15, 0.5, 0.4167, 0.3333, 2, 0.4, 5.0 ) );
confere( '11 conversões', $t['conversoes'], array( 'assinatura' => 1, 'afiliado' => 1, 'patrocinador' => 0, 'newsletter' => 0 ) );
confere( '11 página', $r['paginas'][0], array( 'caminho' => '/materia/', 'titulo' => 'Matéria um', 'publicado' => '2014-05-09', 'vistas' => 5, 'vistas_ant' => null, 'entradas' => 5, 'rejeicao' => 0.3333, 'tempo_s' => 15, 'rolagem' => 0.4167, 'leu_fim' => 0.3333, 'conversoes' => array( 'assinatura' => 0, 'afiliado' => 1, 'patrocinador' => 0, 'newsletter' => 0 ) ) );
confere( 'sessão herda a origem', array( $r['canais'][0]['canal'], $r['canais'][1]['canal'], $r['canais'][1]['vistas'] ), array( 'direto', 'busca', 2 ) );
confere( 'grupo pequeno não sai', array( $r['origens'], $r['paises'] ), array( array(), array() ) );
confere( 'login de autor não sai; autor com 1 leitor também não', array_column( $r['autores'], 'nome' ), array( 'Autor 7' ) );
confere( 'página com 1 leitor não sai', count( $r['paginas'] ), 1 );
confere( 'taxa e tempo de grupo pequeno não saem', array( $r['canais'][1]['rejeicao'], $r['canais'][1]['tempo_s'], $r['dispositivos'][0]['tempo_s'] ), array( null, null, 15 ) );
confere( 'categoria decodificada', $r['categorias'][0]['nome'], 'Lua & Marte' );
confere( 'antes do início é null', array_slice( $r['serie']['vistas'], -2 ), array( null, 6 ) );
confere( 'calor', array( $r['calor'][6][9], $r['calor'][6][23], $r['calor'][0][9], count( $r['calor'] ) ), array( 5.0, 1.0, null, 7 ) );
confere( 'evento tardio, dia fechado', envio( array( 't' => 'e', 'id' => $dd, 'ev' => 'conv', 'c' => 'newsletter' ), srv( '5.0.0.4' ) ), 'sem_vista' );

/* Hoje e ontem até a mesma hora */
em( '2026-12-21 10:30' );
vista( '/materia/', array(), srv( '5.0.0.9' ) );
STC_Agrega::rodar( 60 );
em( '2026-12-22 09:10' );
vista( '/materia/', array(), srv( '5.0.0.9' ) );
STC_Agrega::rodar( 60 );
$r = STC_Leitura::resumo( 'hoje' );
confere( 'hoje', array( $r['totais']['vistas'], $r['anterior'], $r['totais_ant']['vistas'], $r['serie']['vistas'][9], $r['serie']['vistas'][10], $r['serie']['vistas_ant'][9], $r['serie']['vistas_ant'][10], $r['serie']['conversoes'], $r['calor'] ), array( 1, array( 'inicio' => '2026-12-21', 'fim' => '2026-12-21', 'ate' => '09:10' ), 0, 1, null, 0, null, null, null ) );
em( '2026-12-22 10:40' );
STC_Agrega::rodar( 60 );
confere( 'ontem até esta hora', STC_Leitura::resumo( 'hoje' )['totais_ant']['vistas'], 1 );
confere( 'dia reservado fora dos períodos', STC_Leitura::resumo( '12m' )['totais']['vistas'], 7 );
confere( 'instante do corte de hoje', array( STC_Leitura::resumo( 'hoje' )['dados_ate'], STC_Leitura::resumo( '12m' )['dados_ate'] ), array( '2026-12-22T10:40:00-03:00', null ) );
confere( 'dia da instalação fora da média', array( STC_Leitura::resumo( '7d' )['dias_com_dado'], STC_Leitura::resumo( '7d' )['totais']['visitantes_media'] ), array( 1, 1.0 ) );

/* 4: cron parado três dias */
em( '2026-12-23 08:00' );
vista( '/rara/', array(), srv( '5.1.0.1' ) );
em( '2026-12-24 08:00' );
vista( '/materia/', array(), srv( '5.1.0.1' ) );
em( '2026-12-26 08:00' );
STC_Agrega::rodar( 60 );
confere( '4 recupera', array( get_option( 'stc_fechado_ate' ), STC_Leitura::resumo( '7d' )['serie']['vistas'] ), array( '2026-12-25', array( null, 6, 1, 1, 1, 1, 0 ) ) );

/* Comparação e poda */
em( '2027-01-10 04:00' );
STC_Agrega::rodar( 60 );
$r = STC_Leitura::resumo( '7d' );
confere( 'comparação', array( $r['inicio'], $r['fim'], $r['anterior']['inicio'], $r['totais_ant']['vistas'], $r['totais']['rejeicao'] ), array( '2027-01-03', '2027-01-09', '2026-12-27', 0, null ) );
confere( 'sem comparação em 28d', STC_Leitura::resumo( '28d' )['anterior'], null );
confere( 'brutos podados', array( um( 'SELECT COUNT(*) FROM wp_stc_vistas' ), um( 'SELECT COUNT(*) FROM wp_stc_eventos' ), um( 'SELECT COUNT(*) FROM wp_stc_sais' ) ), array( '0', '0', '0' ) );
confere( 'agregado preservado', STC_Leitura::resumo( '28d' )['totais']['vistas'], 10 );
em( '2027-08-02 04:00' );
STC_Agrega::rodar( 60 );
STC_Leitura::esquecer();
confere( 'mês dobrado: linhas somem, nenhuma visita se perde', array( STC_Leitura::resumo( '12m' )['totais']['vistas'], array_column( STC_Leitura::resumo( '12m' )['paginas'], 'vistas' ), um( 'SELECT SUM(vistas) FROM wp_stc_diario WHERE dim=1 AND dia>"2000-01-01"' ), $wpdb->get_col( 'SELECT DISTINCT dia FROM wp_stc_diario WHERE dim=1 AND dia>"2000-01-01" ORDER BY dia' ) ), array( 10, array( 8 ), '10', array( '2026-12-01', '2026-12-20' ) ) );
$x = retrato();
em( '2027-08-03 04:00' );
STC_Agrega::rodar( 60 );
confere( 'dobrar de novo não muda nada', retrato(), $x );
confere( 'dicionário guarda página com história', $wpdb->get_col( 'SELECT valor FROM wp_stc_dic WHERE tipo=1 ORDER BY id' ), array( '/materia/', '/dois/', '/rara/' ) );
confere( 'origem rara vira (outros)', $wpdb->get_col( 'SELECT valor FROM wp_stc_dic WHERE tipo=2 ORDER BY id' ), array( '(outros)' ) );

/* 9: rotas */
do_action( 'rest_api_init' );
function pedir( $rota, $url = array(), $cab = array(), $srv = null ) {
	$_SERVER = ( $srv ? $srv : srv() ) + $_SERVER;
	return stc_despachar( new WP_REST_Request( '/spacetoday/v1/' . $rota, $url, array(), $cab ) );
}
$chave = str_repeat( 'ab', 32 );
confere( '9 sem chave cadastrada', pedir( 'estado', array(), array( 'X-Spacetoday-Token' => '' ) )->status, 401 );
update_option( 'stc_chave_hash', hash( 'sha256', $chave ), false );
$n = $wpdb->consultas;
$r = pedir( 'resumo', array( 'periodo' => '7d' ) );
confere( '9 sem chave', array( $r->status, $r->data['code'], $r->headers['X-Spacetoday-Coletor'], $r->headers['Cache-Control'] ), array( 401, 'stc_chave', '1', 'no-store, private' ) );
confere( '9 chave errada', pedir( 'resumo', array( 'periodo' => '7d' ), array( 'X-Spacetoday-Token' => strrev( $chave ) ) )->status, 401 );
confere( '9 chave na URL', pedir( 'resumo', array( 'periodo' => '7d', 'X-Spacetoday-Token' => $chave ) )->status, 401 );
confere( '9 recusa não consulta tabelas', $wpdb->consultas, $n );
$GLOBALS['stc_mundo']['cookie'] = 7;
confere( '9 administrador identificado lê sem a chave', pedir( 'estado', array(), array( 'X-Spacetoday-Token' => '' ) )->status, 200 );
$GLOBALS['stc_mundo']['cookie'] = 0;
$c = array( 'X-Spacetoday-Token' => $chave );
confere( 'período inválido', pedir( 'resumo', array( 'periodo' => '9d' ), $c )->data['code'], 'stc_periodo' );
$_SERVER['HTTPS'] = '';
$r = pedir( 'estado', array(), $c, array( 'HTTPS' => '' ) + srv() );
confere( 'sem HTTPS', array( $r->status, $r->data['code'] ), array( 403, 'stc_https' ) );
$_SERVER['HTTPS'] = 'on';
confere( 'chave certa', pedir( 'estado', array(), $c )->status, 200 );
$wpdb->query( 'RENAME TABLE wp_stc_diario TO x' );
$r = pedir( 'resumo', array( 'periodo' => 'hoje' ), $c );
confere( 'falha interna sem SQL', array( $r->status, $r->data['message'] ), array( 500, 'Falha interna ao montar os números.' ) );
$wpdb->query( 'RENAME TABLE x TO wp_stc_diario' );

/* 10: molde igual ao do contrato, com listas cheias e vazias */
limpar();
$contrato = json_decode( file_get_contents( __DIR__ . '/contrato-7d.json' ), true );
$chaves   = static function ( $r ) { return array_keys( $r ); };
em( '2026-12-20 08:00' );
STC_Agrega::rodar( 60 );
foreach ( array_keys( STC_Leitura::PERIODOS ) as $p ) {
	$r = STC_Leitura::resumo( $p );
	confere( "10 vazio $p", array( $chaves( $r ), array_keys( $r['serie'] ), $r['dias_com_dado'] ), array( $chaves( $contrato ), array_keys( $contrato['serie'] ), 0 ) );
}
foreach ( range( 1, 15 ) as $dia ) {
	for ( $i = 0; $i < ( $dia > 8 ? 60 : 12 ); $i++ ) {
		em( sprintf( '2026-11-%02d 10:%02d', $dia, $i ) );
		$s = srv( "172.71.3.$i", UA2, array( 'HTTP_CF_CONNECTING_IP' => "7.7.7.$i", 'HTTP_CF_IPCOUNTRY' => 'BR' ) );
		list( , $v ) = vista( '/materia/', array( 'r' => 'google.com', 'us' => 'youtube', 'um' => 'descricao', 'uc' => 'live' ), $s );
		envio( array( 't' => 'p', 'id' => $v, 'e' => '30', 'k' => '75' ), $s );
		envio( array( 't' => 'e', 'id' => $v, 'ev' => 'conv', 'c' => 'afiliado' ), $s );
		envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => 'exemplo.com/pagina' ), $s );
		vista( '', array( 'q' => 'cometa' ), $s, '0|busca|0|0|(busca)' );
		vista( '', array( 'n' => '/velha/' ), $s, '0|404|0|0|(404)' );
		vista( '/dois/', array(), $s, '12|post|3|8|/dois/' );
	}
}
em( '2026-11-16 04:00' );
STC_Agrega::rodar( 60 );
$r = STC_Leitura::resumo( '7d' );
confere( '10 molde completo', molde( $r ), molde( $contrato ) );
confere( 'acervo em alta', array( $r['oportunidades']['acervo_em_alta'][0]['caminho'], $r['oportunidades']['acervo_em_alta'][0]['vistas'], $r['oportunidades']['acervo_em_alta'][0]['vistas_ant'] ), array( '/materia/', 420, 84 ) );
confere( 'sem conversão', $r['oportunidades']['sem_conversao'], array( array( 'caminho' => '/dois/', 'titulo' => 'Dois', 'vistas' => 420, 'conversoes_total' => 0 ) ) );
confere( 'país', $r['paises'][0]['codigo'], 'BR' );
confere( '12m em 52 semanas', count( STC_Leitura::resumo( '12m' )['serie']['rotulos'] ), 52 );
$estado = json_decode( file_get_contents( __DIR__ . '/contrato-estado.json' ), true );
foreach ( array( 'ok', 'sincronizado_em', 'tentativa_em', 'intervalo_min', 'erro' ) as $k ) {
	unset( $estado[ $k ] );
}
confere( 'molde do estado', molde( STC_Leitura::estado( srv() ) ), molde( $estado ) );

/* Correções de medição: mérito da conversão, sessão viva, retomada, freios, textos raros */
limpar();
update_option( 'stc_regras', array( array( 'id' => 101, 'nome' => 'Obrigado', 'tipo' => 'newsletter', 'modo' => 'pagina', 'padrao' => '/obrigado/' ) ) );
em( '2026-12-20 10:00' );
vista( '/materia/' );
em( '2026-12-20 10:01' );
vista( '/obrigado/', array(), null, '0|page|0|0|/obrigado/' );
em( '2026-12-20 10:02' );
vista( '/obrigado/', array(), null, '0|page|0|0|/obrigado/' );
vista( '/obrigado/', array(), srv( '5.5.5.5' ), '0|page|0|0|/obrigado/' );
$merito = $wpdb->get_results( 'SELECT COALESCE(d.valor,"") pag,COUNT(*) n FROM wp_stc_eventos e LEFT JOIN wp_stc_dic d ON d.id=e.pag WHERE e.tipo=1 GROUP BY 1 ORDER BY 1' );
confere( 'obrigado: uma por sessão, mérito da página anterior', array_map( 'array_values', $merito ), array( array( '', '1' ), array( '/materia/', '1' ) ) );
STC_Agrega::rodar( 60 );
confere( 'conversão sem página anterior fica só no total', array( um( 'SELECT SUM(n) FROM wp_stc_diario WHERE dim=21 AND dia="2026-12-20"' ), um( 'SELECT SUM(n) FROM wp_stc_diario WHERE dim=23 AND dia="2026-12-20"' ) ), array( '1', '2' ) );

$sessoes = static function ( $ip ) { return (int) um( "SELECT COUNT(DISTINCT sess) FROM wp_stc_vistas WHERE vis=(SELECT vis FROM wp_stc_vistas ORDER BY id DESC LIMIT 1)" ); };
em( '2026-12-20 11:00' );
list( , $v ) = vista( '/materia/', array(), srv( '6.0.0.1' ) );
em( '2026-12-20 11:28' );
envio( array( 't' => 'p', 'id' => $v, 'e' => '1500', 'k' => '75' ), srv( '6.0.0.1' ) );
em( '2026-12-20 11:50' );
vista( '/dois/', array( 'ri' => '1' ), srv( '6.0.0.1' ), '12|post|3|8|/dois/' );
confere( 'leitura longa não parte a sessão', $sessoes( '' ), 1 );
em( '2026-12-20 12:00' );
list( , $v ) = vista( '/materia/', array( 'r' => 'google.com' ), srv( '6.0.0.2' ) );
em( '2026-12-20 14:00' );
envio( array( 't' => 'p', 'id' => $v, 'e' => '20', 'k' => '25' ), srv( '6.0.0.2' ) );
vista( '/dois/', array( 'ri' => '1' ), srv( '6.0.0.2' ), '12|post|3|8|/dois/' );
confere( 'aba esquecida duas horas: sessão nova, canal retomada', array( $sessoes( '' ), um( 'SELECT canal FROM wp_stc_vistas ORDER BY id DESC LIMIT 1' ) ), array( 2, '9' ) );

foreach ( array( 'none', 'cross-site' ) as $de ) {
	confere( "Sec-Fetch-Site $de", vista( '/a/', array(), srv( '6.0.0.3', UA1, array( 'HTTP_SEC_FETCH_SITE' => $de ) ) )[0], 'origem' );
}
confere( 'Origin null sem atestado', vista( '/a/', array(), srv( '6.0.0.3', UA1, array( 'HTTP_ORIGIN' => 'null' ) ) )[0], 'origem' );
confere( 'Origin null atestado', vista( '/a/', array(), srv( '6.0.0.3', UA1, array( 'HTTP_ORIGIN' => 'null', 'HTTP_SEC_FETCH_SITE' => 'same-origin' ) ) )[0], 'ok' );

em( '2026-12-20 15:00' );
$saidas = array();
for ( $i = 0; $i < 310; $i++ ) {
	$saidas[] = vista( '/a/', array( 'r' => "inventado$i.com" ), srv( '7.0.0.1', UA1 . " x$i" ) )[0];
}
confere( 'rede: 300 por minuto', array_count_values( $saidas ), array( 'ok' => 300, 'limite' => 10 ) );
confere( 'rede: 20 origens novas por dia', (int) um( "SELECT COUNT(*) FROM wp_stc_dic WHERE tipo=2 AND valor LIKE 'inventado%'" ), 20 );
confere( 'outra rede segue contando', vista( '/a/', array( 'r' => 'legitima.com' ), srv( '7.0.0.2' ) )[0], 'ok' );
confere( 'outra rede ainda cria origem', (int) um( "SELECT COUNT(*) FROM wp_stc_dic WHERE valor='legitima.com'" ), 1 );
$n = (int) um( 'SELECT COUNT(*) FROM wp_stc_dic WHERE tipo=5' );
list( , $v ) = vista( '/a/', array(), srv( '7.0.0.3' ) );
for ( $i = 0; $i < 60; $i++ ) {
	envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => "lixo$i.com/" ), srv( '7.0.0.3' ) );
}
confere( 'página cheia não cria mais destinos', (int) um( 'SELECT COUNT(*) FROM wp_stc_dic WHERE tipo=5' ) - $n, 20 );
em( '2026-12-20 16:00' );
STC_Agrega::rodar( 60 );
confere( 'contagem de minuto some', (int) um( 'SELECT COUNT(*) FROM wp_stc_ritmo WHERE janela>0' ), 0 );

foreach ( array(
	'edição 2026-12-20'        => 'edição 2026-12-20',
	'/wp/2014/05/09/nota/'     => '/wp/2014/05/09/nota/',
	'20261220'                 => '20261220',
	'chuva 20/12/2026'         => 'chuva 20/12/2026',
	'2026-99-20 1'             => '(oculto)',
	'123.456.789-09'           => '(oculto)',
	'11987654321'              => '(oculto)',
	'fale joao@gma'            => '(oculto)',
	'instagram @spacetoday'    => 'instagram @spacetoday',
) as $entra => $sai ) {
	confere( "texto livre: $entra", STC_Classifica::livre( (string) $entra, 80 ), $sai );
}
foreach ( array( 'wa.me/5511987654321' => 'wa.me', 't.me/+5511987654321' => 't.me', 'whatsapp.com/channel/0029Va' => 'whatsapp.com/channel/0029Va', 'youtube.com/@canal' => 'youtube.com/@canal' ) as $entra => $sai ) {
	list( , $v ) = vista( '/a/', array(), srv( '7.0.1.' . strlen( $entra ) ) );
	envio( array( 't' => 'e', 'id' => $v, 'ev' => 'saida', 'a' => $entra ), srv( '7.0.1.' . strlen( $entra ) ) );
	confere( "destino: $entra", um( "SELECT d.valor FROM wp_stc_eventos e JOIN wp_stc_dic d ON d.id=e.alvo WHERE e.pvid=UNHEX('$v') AND e.tipo=2" ), $sai );
}

/* Busca repetida por uma pessoa só: não sai na lista e, depois de 28 dias, perde o texto. */
limpar();
em( '2026-12-20 10:00' );
for ( $i = 0; $i < 8; $i++ ) {
	vista( '', array( 'q' => 'fulano de tal' ), srv( '8.0.0.1' ), '0|busca|0|0|(busca)' );
	vista( '', array( 'q' => 'eclipse' ), srv( "8.0.1.$i" ), '0|busca|0|0|(busca)' );
}
em( '2026-12-21 04:00' );
STC_Agrega::rodar( 60 );
confere( 'busca de uma pessoa não sai', STC_Leitura::resumo( '7d' )['buscas'], array( array( 'termo' => 'eclipse', 'n' => 8, 'sem_resultado' => 0 ) ) );
em( '2026-12-27 00:05' );
STC_Agrega::rodar( 60 );
confere( 'brutos saem no sétimo dia', (int) um( 'SELECT COUNT(*) FROM wp_stc_vistas' ), 0 );
STC_Leitura::esquecer();
em( '2027-01-19 04:00' );
STC_Agrega::rodar( 60 );
confere( 'texto raro some em 28 dias, contagem fica', array( $wpdb->get_col( 'SELECT valor FROM wp_stc_dic WHERE tipo=6 ORDER BY valor' ), um( 'SELECT SUM(n) FROM wp_stc_diario WHERE dim=25 AND dia>"2000-01-01"' ) ), array( array( '(outros)', 'eclipse' ), '16' ) );

/* Meia-noite com a soma ocupada: vazio, não zero. */
$outra = mysqli_init();
$outra->real_connect( getenv( 'STC_BD_SOCKET' ) ? 'localhost' : ( getenv( 'STC_BD_HOST' ) ?: '127.0.0.1' ), getenv( 'STC_BD_USUARIO' ) ?: 'root', (string) getenv( 'STC_BD_SENHA' ), null, (int) getenv( 'STC_BD_PORTA' ), getenv( 'STC_BD_SOCKET' ) ?: null );
$outra->query( "SELECT GET_LOCK('stc_" . substr( md5( DB_NAME . $wpdb->prefix ), 0, 16 ) . "',0)" );
em( '2027-01-20 00:01' );
$r = STC_Leitura::resumo( 'hoje' );
confere( 'soma ocupada na virada', array( $r['totais'], $r['dados_ate'] ), array( null, null ) );
$outra->close();

/* Seção da newsletter: página isolada, sem origem, vale pela assinatura */
$secao = '0|page|0|0|/newsletter-astrobiologia/edicoes/2026-12-26/01-a/';
$so    = static function ( $o ) { return array( 'HTTP_ORIGIN' => $o, 'HTTP_SEC_FETCH_SITE' => 'cross-site' ); };
confere( 'seção: isolada e assinada entra', vista( '', array(), srv( '9.1.0.1', UA1, $so( 'null' ) ), $secao )[0], 'ok' );
confere( 'seção: assinatura falsa não entra', vista( '', array( 's' => str_repeat( 'a', 32 ) ), srv( '9.1.0.2', UA1, $so( 'null' ) ), $secao )[0], 'origem' );
confere( 'seção: outro site não entra', vista( '', array(), srv( '9.1.0.3', UA1, $so( 'https://outro.test' ) ), $secao )[0], 'origem' );
confere( 'seção: página comum isolada não entra', vista( '/a/', array(), srv( '9.1.0.4', UA1, $so( 'null' ) ) )[0], 'origem' );
foreach ( array(
	'/newsletter-astrobiologia/?a=b'            => '/newsletter-astrobiologia/',
	'/newsletter-astrobiologia/e/1-a/index.html' => '/newsletter-astrobiologia/e/1-a/',
	'/newsletter-astrobiologia/recursos/a.jpg'  => '',
	'/newsletter-astrobiologia/%3Cb%3E/'        => '',
	'/outra/'                                    => '',
) as $entra => $sai ) {
	confere( "seção: caminho $entra", STC_Secao::caminho( $entra ), $sai );
}

/* Rastro da página e tela */
ob_start();
STC_Rotas::injetar();
$html = ob_get_clean();
preg_match( '~id="stc-d">(.*?)</script>~', $html, $m );
$d = json_decode( $m[1], true );
$GLOBALS['stc_mundo']['pagina']['tipo'] = 'categoria';
$_SERVER['REQUEST_URI'] = '/categoria/luz/fulano-11987654321/';
ob_start();
STC_Rotas::injetar();
preg_match( '~"d":"([^"]*)"~', ob_get_clean(), $m );
confere( 'arquivo usa o endereço oficial, não o da barra', $m[1], '0|arquivo|0|0|/categoria/lua/' );
$GLOBALS['stc_mundo']['pagina']['tipo'] = 'desconhecido';
ob_start();
STC_Rotas::injetar();
preg_match( '~"d":"([^"]*)"~', ob_get_clean(), $m );
confere( 'arquivo sem endereço oficial', $m[1], '0|arquivo|0|0|(arquivo)' );
$GLOBALS['stc_mundo']['pagina']['tipo'] = 'post';
confere( 'página descrita', array( $d['d'], $d['s'] === STC_Coleta::assinar( $d['d'] ), $d['z'] ), array( '11|post|3|7|/materia/', true, 0 ) );
$GLOBALS['stc_mundo']['pagina']['meta'] = array( '_yoast_wpseo_primary_category' => '5' );
$GLOBALS['stc_mundo']['cookie']         = 7;
ob_start();
STC_Rotas::injetar();
confere( 'equipe não recebe o script', ob_get_clean(), '' );

$_POST = array( 'stc_acao' => 'gerar', 'stc_nonce' => 'n', 'stc_anterior' => '' );
delete_option( 'stc_chave_criada' );
@STC_Ajustes::processar();
ob_start();
STC_Ajustes::tela();
$tela = ob_get_clean();
preg_match( '~value="([0-9a-f]{64})"~', $tela, $m );
confere( 'chave aparece uma vez e só o hash fica', array( hash( 'sha256', $m[1] ) === get_option( 'stc_chave_hash' ), (int) um( "SELECT COUNT(*) FROM wp_options WHERE option_value LIKE '%{$m[1]}%'" ) ), array( true, 0 ) );
$h = get_option( 'stc_chave_hash' );
@STC_Ajustes::processar();
confere( 'recarregar não troca a chave', get_option( 'stc_chave_hash' ), $h );
list( $regras, $erros ) = STC_Ajustes::validar_regras( array(
	array( 'nome' => 'Loja', 'tipo' => 'afiliado', 'modo' => 'clique', 'padrao' => 'https://www.Loja.com/x?y=1' ),
	array( 'nome' => 'Fim', 'tipo' => 'newsletter', 'modo' => 'pagina', 'padrao' => 'https://exemplo.test/obrigado/' ),
	array( 'nome' => 'Tudo', 'tipo' => 'newsletter', 'modo' => 'pagina', 'padrao' => '/' ),
	array( 'nome' => '', 'padrao' => '' ),
) );
confere( 'regras limpas', array( array_column( $regras, 'id' ), array_column( $regras, 'padrao' ), count( $erros ) ), array( array( 101, 102 ), array( 'loja.com/x', '/obrigado/' ), 1 ) );

/* Página ao vivo */
$GLOBALS['stc_mundo']['cookie'] = 0;
em( '2027-02-10 00:03' );
vista( '/materia/', array( 'r' => 'www.google.com' ), srv( '50.0.0.1' ) );
em( '2027-02-10 00:20' );
$_SERVER = array( 'REQUEST_URI' => '/painel-ao-vivo/', 'HTTPS' => 'on' );
STC_Vivo::atender();
confere( 'vivo: sem senha não existe', STC_Vivo::ligada(), false );
$pede = static function ( $post = null, $cookie = '', $get = array(), $mais = array() ) {
	return STC_Vivo::resposta( $mais + srv( '60.0.0.1' ) + array( 'REQUEST_METHOD' => null === $post ? 'GET' : 'POST' ), $get, (array) $post, array( 'stc_vivo' => $cookie ) );
};
confere( 'vivo: sem senha ninguém entra', $pede( array( 'senha' => '' ) )['status'], 401 );
confere( 'vivo: senha curta', array( '' !== STC_Vivo::definir_senha( 'curta', 'curta' ), '' !== STC_Vivo::definir_senha( 'senha-comprida-1', 'senha-comprida-2' ), STC_Vivo::ligada() ), array( true, true, false ) );
confere( 'vivo: senha aceita', STC_Vivo::definir_senha( 'senha\\comprida"1', 'senha\\comprida"1' ), '' );
confere( 'vivo: só o hash fica', (int) um( "SELECT COUNT(*) FROM wp_options WHERE option_value LIKE '%comprida%'" ), 0 );
$r = $pede();
confere( 'vivo: porta não traz números', array( $r['status'], strpos( $r['corpo'], 'name="senha"' ) > 0, strpos( $r['corpo'], '<script' ), $r['cabecalhos']['Cache-Control'] ), array( 200, true, false, 'no-store, private' ) );
confere( 'vivo: dados sem sessão', array( $pede( null, '', array( 'dados' => '1' ) )['status'], $pede( null, '', array( 'dados' => '1' ) )['corpo'] ), array( 401, '{"erro":"senha"}' ) );
confere( 'vivo: senha errada', array( $pede( array( 'senha' => 'errada-errada' ) )['status'], $pede( array( 'senha' => 'errada-errada' ) )['cookie'] ), array( 401, null ) );
confere( 'vivo: outro site não envia', $pede( array( 'senha' => 'senha\\comprida"1' ), '', array(), array( 'HTTP_ORIGIN' => 'https://mau.net' ) )['status'], 403 );
$r  = $pede( array( 'senha' => 'senha\\comprida"1' ) );
$ck = $r['cookie'];
confere( 'vivo: entra e volta por leitura', array( $r['status'], $r['cabecalhos']['Location'], strpos( $pede( null, $ck )['corpo'], '<script' ) > 0 ), array( 303, 'https://exemplo.test/painel-ao-vivo/', true ) );
$falso = ( (int) $ck + 9 ) . substr( $ck, 10 );
confere( 'vivo: sessão mexida', $pede( null, $falso, array( 'dados' => '1' ) )['status'], 401 );
$pede( array( 'senha' => 'x' ) );
confere( 'vivo: 6ª tentativa no minuto, mesmo certa', $pede( array( 'senha' => 'senha\\comprida"1' ) )['status'], 429 );
confere( 'vivo: outra rede segue livre', $pede( array( 'senha' => 'senha\\comprida"1' ), '', array(), array( 'REMOTE_ADDR' => '60.0.0.2' ) )['status'], 303 );
em( '2027-02-10 00:21' );
for ( $i = 0; $i < 60; $i++ ) {
	em( '2027-02-10 ' . sprintf( '%02d:%02d', 1 + intdiv( $i, 60 ), $i ) );
	$fim = $pede( array( 'senha' => 'x' ) )['status'];
}
confere( 'vivo: teto do dia', $fim, 429 );
$_SERVER['HTTPS'] = '';
confere( 'vivo: exige https', $pede( null, $ck )['status'], 403 );
$_SERVER['HTTPS'] = 'on';

em( '2027-02-10 02:20' );
vista( '/materia/', array(), srv( '50.0.0.1' ) );
em( '2027-02-10 02:58' );
vista( '/materia/', array( 'r' => 'www.google.com' ), srv( '50.0.0.2', UA2 ) );
vista( '/outra/', array(), srv( '50.0.0.2', UA2 ), '12|post|3|7|/outra/' );
em( '2027-02-10 03:00:30' );
vista( '/', array(), srv( '172.71.3.4', UA1, array( 'HTTP_CF_CONNECTING_IP' => '8.8.8.8', 'HTTP_CF_IPCOUNTRY' => 'BR' ) ), '0|home|0|0|/' );
$j = json_decode( $pede( null, $ck, array( 'dados' => '1' ) )['corpo'], true );
confere( 'vivo: cada pessoa uma vez, na última página', array( $j['pessoas'], array_sum( array_column( $j['paginas'], 'n' ) ), array_sum( array_column( $j['origens'], 'n' ) ), array_sum( array_column( $j['paises'], 'n' ) ) ), array( 2, 2, 2, 2 ) );
$p = array_column( $j['paginas'], 'titulo', 'caminho' );
ksort( $p );
confere( 'vivo: títulos', $p, array( '/' => null, '/outra/' => 'Dois' ) );
confere( 'vivo: origem', array_column( $j['origens'], 'canal', 'nome' ), array( '' => 'direto', 'Google' => 'busca' ) );
confere( 'vivo: minutos', array( $j['por_minuto'][29], $j['por_minuto'][27], array_sum( $j['por_minuto'] ), $j['meia_hora'], $j['antes'] ), array( 1, 2, 3, 3, 1 ) );
confere( 'vivo: hoje', $j['hoje'], array( 'vistas' => 5, 'visitantes' => 3 ) );
confere( 'vivo: nenhum código de visitante sai', array_keys( $j['paginas'][0] ), array( 'titulo', 'caminho', 'n' ) );
em( '2027-02-10 03:10' );
confere( 'vivo: janela', array( STC_Vivo::dados( 5 )['pessoas'], STC_Vivo::dados( 30 )['pessoas'] ), array( 0, 2 ) );
$j = json_decode( $pede( null, $ck, array( 'dados' => '1', 'janela' => '1440' ) )['corpo'], true );
$h = json_decode( $pede( null, $ck, array( 'dados' => '1', 'janela' => '7' ) )['corpo'], true );
confere( 'vivo: períodos, pessoas', array_column( $j['periodos'], 'pessoas', 'min' ), array( 5 => 0, 30 => 2, 60 => 3, 240 => 3, 1440 => (int) um( 'SELECT COUNT(DISTINCT vis) FROM ' . STC_Banco::t( 'vistas' ) . ' WHERE ult>' . ( $relogio - 86400 ) . ' AND ts>=' . ( $relogio - 86400 - 7200 ) ) ) );
confere( 'vivo: períodos, visualizações', array_column( $j['periodos'], 'vistas', 'min' ), array( 5 => 0, 30 => 3, 60 => 4, 240 => 5, 1440 => (int) um( 'SELECT COUNT(*) FROM ' . STC_Banco::t( 'vistas' ) . ' WHERE ts>' . ( $relogio - 86400 ) ) ) );
confere( 'vivo: número grande igual ao do período', array( $j['janela'], $j['pessoas'], $j['vistas'], array_sum( array_column( $j['paginas'], 'n' ) ) ), array( 1440, $j['periodos'][4]['pessoas'], $j['periodos'][4]['vistas'], $j['periodos'][4]['pessoas'] ) );
confere( 'vivo: período desconhecido vira 5', $h['janela'], 5 );
/* Dias fechados: quinta 10/12 (instalação) a quarta 23/12/2026 */
$guarda = array( get_option( 'stc_inicio' ), get_option( 'stc_fechado_ate' ) );
$diario = STC_Banco::t( 'diario' );
$wpdb->query( "CREATE TABLE copia_diario AS SELECT * FROM $diario" );
$wpdb->query( "DELETE FROM $diario" );
for ( $i = 0; $i < 14; $i++ ) {
	$wpdb->query( "INSERT INTO $diario (dim,dia,item,vistas,visitantes,sessoes) VALUES (0,'" . STC_Banco::mais( '2026-12-10', $i ) . "',0," . ( 100 + 10 * $i ) . ',' . ( 50 + $i ) . ',60)' );
}
update_option( 'stc_inicio', '2026-12-10' );
update_option( 'stc_fechado_ate', '2026-12-23' );
em( '2026-12-24 02:00' );
$f = STC_Fechados::dados();
confere( 'fechados: ontem e comparações', array( $f['fim'], $f['eh_ontem'], $f['dia']['vistas'], $f['dia']['visitantes'], $f['dia']['vespera'], $f['dia']['semana'] ), array( '2026-12-23', true, 230, 63, 220, 160 ) );
confere( 'fechados: todos os dias, hoje fora', array( count( $f['dias'] ), $f['dias'][0]['parcial'], $f['dias'][1]['parcial'], end( $f['dias'] )['de'] ), array( 14, true, false, '2026-12-23' ) );
confere( 'fechados: semanas de segunda a domingo', array( array_column( $f['semanas'], 'vistas', 'de' ), array_column( $f['semanas'], 'aberto' ), array_column( $f['semanas'], 'parcial' ) ), array( array( '2026-12-07' => 460, '2026-12-14' => 1190, '2026-12-21' => 660 ), array( false, false, true ), array( true, false, false ) ) );
confere( 'fechados: semana aberta contra os mesmos dias', array( $f['semanas'][2]['vistas_dia'], $f['semanas'][2]['antes_dia'], $f['semanas'][2]['melhor'] ), array( 220, 150, array( 'dia' => '2026-12-23', 'vistas' => 230 ) ) );
confere( 'fechados: sem comparar com semana medida em parte', array( $f['semanas'][1]['antes_dia'], $f['semanas'][0]['vistas_dia'] ), array( null, 120 ) );
confere( 'fechados: semanas e meses somam os dias', array( array_sum( array_column( $f['semanas'], 'vistas' ) ), array_column( $f['meses'], 'vistas' ) ), array( array_sum( array_column( $f['dias'], 'vistas' ) ), array( 2310 ) ) );
confere( 'fechados: mês em andamento', array( $f['meses'][0]['de'], $f['meses'][0]['ate'], $f['meses'][0]['aberto'], $f['meses'][0]['dias'] ), array( '2026-12-01', '2026-12-31', true, 14 ) );
confere( 'fechados: sem sessão não sai', $pede( null, '', array( 'dados' => 'dias' ) )['corpo'], '{"erro":"senha"}' );
confere( 'fechados: com sessão sai', json_decode( $pede( null, $ck, array( 'dados' => 'dias' ) )['corpo'], true )['fim'], '2026-12-23' );
update_option( 'stc_fechado_ate', '' );
confere( 'fechados: nada fechado ainda', STC_Fechados::dados(), array( 'fim' => null ) );
$wpdb->query( "DELETE FROM $diario" );
$wpdb->query( "INSERT INTO $diario SELECT * FROM copia_diario" );
$wpdb->query( 'DROP TABLE copia_diario' );
update_option( 'stc_inicio', $guarda[0] );
update_option( 'stc_fechado_ate', $guarda[1] );

STC_Vivo::definir_senha( 'outra-senha-longa', 'outra-senha-longa' );
confere( 'vivo: trocar a senha derruba', $pede( null, $ck, array( 'dados' => '1' ) )['status'], 401 );
confere( 'vivo: sair apaga', $pede( array( 'sair' => '1' ), $ck )['cookie'], '' );

/* 14: desinstalar */
$GLOBALS['stc_desativar']();
confere( 'desativar guarda os dados', (int) um( 'SELECT COUNT(*) FROM wp_stc_diario' ) > 0 && false !== get_option( 'stc_chave_hash' ) );
STC_Banco::conferir_versao();
define( 'WP_UNINSTALL_PLUGIN', 'space-today-coletor' );
require dirname( __DIR__ ) . '/space-today-coletor/uninstall.php';
confere( '14 sem rastro', array( $wpdb->get_col( "SHOW TABLES LIKE '%stc%'" ), $wpdb->get_col( "SELECT option_name FROM wp_options WHERE option_name LIKE '%stc%'" ) ), array( array(), array() ) );

echo $falhas ? "$falhas de $feitos conferências falharam.\n" : "Tudo certo: $feitos conferências (visualização: $comum consultas no caso comum, $pior no pior).\n";
exit( $falhas ? 1 : 0 );
