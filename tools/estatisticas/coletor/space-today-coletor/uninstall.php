<?php
/**
 * Remove tudo o que o plugin gravou: tabelas, opções, chave e agendamento.
 */

if ( ! defined( 'WP_UNINSTALL_PLUGIN' ) ) {
	exit;
}

require_once __DIR__ . '/includes/class-stc-banco.php';

if ( is_multisite() ) {
	$stc_sites = get_sites(
		array(
			'fields' => 'ids',
			'number' => 0,
		)
	);
	foreach ( $stc_sites as $stc_site ) {
		switch_to_blog( $stc_site );
		STC_Banco::apagar_tudo();
		restore_current_blog();
	}
} else {
	STC_Banco::apagar_tudo();
}
