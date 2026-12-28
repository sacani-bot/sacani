<?php
/**
 * Plugin Name:       Space Today Coletor
 * Description:       Mede a audiência do site sem cookies e sem gravar IP, e entrega só totais ao painel privado, por um endereço protegido por chave.
 * Version:           1.4.0
 * Requires at least: 5.5
 * Requires PHP:      7.4
 * Author:            Space Today
 * License:           GPL-2.0-or-later
 * Text Domain:       space-today-coletor
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'STC_VERSAO', '1.4.0' );
define( 'STC_VERSAO_BD', '1' );
define( 'STC_ARQUIVO', __FILE__ );
define( 'STC_ESPACO', 'spacetoday/v1' );

require_once __DIR__ . '/includes/class-stc-banco.php';
require_once __DIR__ . '/includes/class-stc-classifica.php';
require_once __DIR__ . '/includes/class-stc-coleta.php';
require_once __DIR__ . '/includes/class-stc-secao.php';
require_once __DIR__ . '/includes/class-stc-agrega.php';
require_once __DIR__ . '/includes/class-stc-leitura.php';
require_once __DIR__ . '/includes/class-stc-rotas.php';
require_once __DIR__ . '/includes/class-stc-fechados.php';
require_once __DIR__ . '/includes/class-stc-vivo.php';
require_once __DIR__ . '/includes/class-stc-ajustes.php';

register_activation_hook( __FILE__, array( 'STC_Banco', 'instalar' ) );
register_deactivation_hook( __FILE__, array( 'STC_Banco', 'desativar' ) );

add_action( 'init', array( 'STC_Banco', 'conferir_versao' ) );
add_action( 'init', array( 'STC_Vivo', 'atender' ), 20 );
add_action( 'stc_hora', array( 'STC_Agrega', 'pelo_cron' ) );
add_action( 'wp_footer', array( 'STC_Rotas', 'injetar' ), 99 );
add_action( 'template_redirect', array( 'STC_Secao', 'preparar' ), -10 );
add_action( 'rest_api_init', array( 'STC_Rotas', 'registrar' ) );
add_filter( 'rest_post_dispatch', array( 'STC_Rotas', 'cabecalhos' ), 99, 3 );
add_action( 'wp_ajax_stc_v', array( 'STC_Rotas', 'reserva' ) );
add_action( 'wp_ajax_nopriv_stc_v', array( 'STC_Rotas', 'reserva' ) );
add_action( 'admin_menu', array( 'STC_Ajustes', 'menu' ) );
add_shortcode( 'spacetoday_nao_contar', array( 'STC_Rotas', 'atalho_nao_contar' ) );

// Plugins de cache que adiam scripts até a primeira interação fariam sumir as visitas curtas.
add_filter( 'rocket_delay_js_exclusions', array( 'STC_Rotas', 'nao_adiar' ) );
add_filter( 'litespeed_optm_js_defer_exc', array( 'STC_Rotas', 'nao_adiar' ) );
