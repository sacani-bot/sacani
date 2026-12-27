<?php
/**
 * Substituto mínimo do WordPress, só para teste. Banco de verdade (MariaDB/MySQL), resto imitado.
 *
 * Variáveis: STC_BD_SOCKET ou STC_BD_HOST/STC_BD_PORTA, STC_BD_USUARIO, STC_BD_SENHA.
 * Usa sempre o banco "stc_teste", que é apagado e refeito pelos testes.
 */

if ( ! in_array( PHP_SAPI, array( 'cli', 'cli-server' ), true ) ) {
	exit( 1 );
}

error_reporting( E_ALL );
set_error_handler(
	static function ( $n, $m, $a, $l ) {
		if ( ! ( error_reporting() & $n ) ) {
			return false;
		}
		throw new ErrorException( $m, 0, $n, $a, $l );
	}
);

define( 'ABSPATH', __DIR__ . '/abs/' );
define( 'DB_NAME', 'stc_teste' );
define( 'ARRAY_A', 'ARRAY_A' );

$GLOBALS['stc_ganchos'] = array();
$GLOBALS['stc_mundo']   = array(
	'home'      => getenv( 'STC_CASA' ) ? getenv( 'STC_CASA' ) : 'https://exemplo.test',
	'fuso'      => 'America/Sao_Paulo',
	'ambiente'  => getenv( 'STC_AMBIENTE' ) ? getenv( 'STC_AMBIENTE' ) : 'production',
	'cookie'    => 0,
	'editores'  => array( 7 ),
	'pagina'    => array( 'tipo' => 'post', 'id' => 11, 'url' => '/materia/', 'cat' => array( 5, 3 ), 'autor' => 7 ),
	'permalink' => '/%postname%/',
	'rotas'     => array(),
);

function stc_mundo( $k ) {
	return $GLOBALS['stc_mundo'][ $k ];
}

/* ---------- Banco ---------- */

class STC_WPDB_Falso {
	public $prefix     = 'wp_';
	public $posts      = 'wp_posts';
	public $terms      = 'wp_terms';
	public $users      = 'wp_users';
	public $options    = 'wp_options';
	public $charset    = 'utf8mb4';
	public $insert_id  = 0;
	public $last_error = '';
	public $consultas  = 0;
	public $registro   = array();
	private $m;
	private $mudo = false;

	public function __construct( $criar ) {
		mysqli_report( MYSQLI_REPORT_OFF );
		$this->m = mysqli_init();
		$socket  = getenv( 'STC_BD_SOCKET' );
		$ok      = $this->m->real_connect(
			$socket ? 'localhost' : ( getenv( 'STC_BD_HOST' ) ? getenv( 'STC_BD_HOST' ) : '127.0.0.1' ),
			getenv( 'STC_BD_USUARIO' ) ? getenv( 'STC_BD_USUARIO' ) : 'root',
			(string) getenv( 'STC_BD_SENHA' ),
			null,
			(int) getenv( 'STC_BD_PORTA' ),
			$socket ? $socket : null
		);
		if ( ! $ok ) {
			fwrite( STDERR, "Sem banco de teste: confira STC_BD_SOCKET.\n" );
			exit( 2 );
		}
		if ( $criar ) {
			$this->m->query( 'DROP DATABASE IF EXISTS ' . DB_NAME );
			$this->m->query( 'CREATE DATABASE ' . DB_NAME . ' CHARACTER SET utf8mb4' );
		}
		$this->m->select_db( DB_NAME );
		$this->m->set_charset( 'utf8mb4' );
		// Mais severo que o WordPress, que tira estes modos.
		$this->m->query( "SET SESSION sql_mode='STRICT_TRANS_TABLES,ONLY_FULL_GROUP_BY,NO_ZERO_DATE,NO_ZERO_IN_DATE'" );
		if ( $criar ) {
			$this->m->multi_query(
				'CREATE TABLE wp_options (option_name VARCHAR(191) PRIMARY KEY, option_value LONGTEXT, autoload VARCHAR(20));
				CREATE TABLE wp_posts (ID BIGINT PRIMARY KEY, post_title TEXT, post_date DATETIME, post_status VARCHAR(20), post_author BIGINT);
				CREATE TABLE wp_terms (term_id BIGINT PRIMARY KEY, name VARCHAR(200));
				CREATE TABLE wp_users (ID BIGINT PRIMARY KEY, display_name VARCHAR(250), user_login VARCHAR(60));'
			);
			while ( $this->m->more_results() ) {
				$this->m->next_result();
			}
		}
	}

	public function get_charset_collate() {
		return 'DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_520_ci';
	}

	public function has_cap() {
		return true;
	}

	public function suppress_errors( $s = true ) {
		$antes      = $this->mudo;
		$this->mudo = $s;
		return $antes;
	}

	public function prepare( $sql, ...$args ) {
		$sql = str_replace( array( "'%s'", '"%s"' ), '%s', $sql );
		$sql = preg_replace( '/(?<!%)%f/', '%F', $sql );
		$n   = preg_match_all( '/%[sdF]/', $sql );
		if ( $n !== count( $args ) ) {
			throw new LogicException( "prepare: $n marcadores e " . count( $args ) . " valores em: $sql" );
		}
		$sql = preg_replace( '/(?<!%)%s/', "'%s'", $sql );
		return vsprintf( $sql, array_map( array( $this->m, 'real_escape_string' ), array_map( 'strval', $args ) ) );
	}

	public function query( $sql ) {
		$this->consultas++;
		$this->registro[] = $sql;
		$this->last_error = '';
		$r                = $this->m->query( $sql );
		if ( false === $r ) {
			$this->last_error = $this->m->error;
			if ( ! $this->mudo ) {
				fwrite( STDERR, "SQL: {$this->last_error}\n$sql\n" );
			}
			return false;
		}
		$this->insert_id = $this->m->insert_id;
		return $r instanceof mysqli_result ? $r : ( preg_match( '/^\s*(create|alter|drop)\b/i', $sql ) ? true : $this->m->affected_rows );
	}

	public function get_results( $sql, $modo = ARRAY_A ) {
		$r = $this->query( $sql );
		return $r instanceof mysqli_result ? $r->fetch_all( MYSQLI_ASSOC ) : null;
	}

	public function get_row( $sql, $modo = ARRAY_A ) {
		$r = $this->get_results( $sql );
		return $r ? $r[0] : null;
	}

	public function get_col( $sql ) {
		$r = $this->get_results( $sql );
		return array_map( 'current', $r ? $r : array() );
	}

	public function get_var( $sql ) {
		$r = $this->get_row( $sql );
		return $r ? reset( $r ) : null;
	}
}

/* ---------- Opções, sem cache: cada leitura vai ao banco ---------- */

function get_option( $n, $padrao = false ) {
	global $wpdb;
	if ( 'permalink_structure' === $n ) {
		return stc_mundo( 'permalink' );
	}
	$antes = $wpdb->consultas;
	$v     = $wpdb->get_var( $wpdb->prepare( 'SELECT option_value FROM wp_options WHERE option_name=%s', $n ) );
	$wpdb->consultas = $antes;
	return null === $v ? $padrao : unserialize( $v );
}
function update_option( $n, $v, $auto = null ) {
	global $wpdb;
	$wpdb->query( $wpdb->prepare( 'INSERT INTO wp_options VALUES (%s,%s,%s) ON DUPLICATE KEY UPDATE option_value=VALUES(option_value)', $n, serialize( $v ), false === $auto ? 'no' : 'yes' ) );
	return true;
}
function add_option( $n, $v = '', $obsoleto = '', $auto = null ) {
	return false === get_option( $n ) ? update_option( $n, $v, $auto ) : false;
}
function delete_option( $n ) {
	global $wpdb;
	return (bool) $wpdb->query( $wpdb->prepare( 'DELETE FROM wp_options WHERE option_name=%s', $n ) );
}
function dbDelta( $sql ) {
	global $wpdb;
	$wpdb->query( preg_replace( '/^CREATE TABLE /', 'CREATE TABLE IF NOT EXISTS ', $sql ) );
}

/* ---------- Ganchos e cron ---------- */

function add_filter( $n, $f, $p = 10, $a = 1 ) {
	$GLOBALS['stc_ganchos'][ $n ][] = array( $f, $a );
}
function add_action( $n, $f, $p = 10, $a = 1 ) {
	add_filter( $n, $f, $p, $a );
}
function apply_filters( $n, $v, ...$r ) {
	foreach ( isset( $GLOBALS['stc_ganchos'][ $n ] ) ? $GLOBALS['stc_ganchos'][ $n ] : array() as $g ) {
		$v = $g[0]( ...array_slice( array_merge( array( $v ), $r ), 0, $g[1] ) );
	}
	return $v;
}
function do_action( $n, ...$r ) {
	foreach ( isset( $GLOBALS['stc_ganchos'][ $n ] ) ? $GLOBALS['stc_ganchos'][ $n ] : array() as $g ) {
		$g[0]( ...array_slice( $r, 0, $g[1] ) );
	}
}
function add_shortcode() {}
function register_activation_hook( $a, $f ) {
	$GLOBALS['stc_ativar'] = $f;
}
function register_deactivation_hook( $a, $f ) {
	$GLOBALS['stc_desativar'] = $f;
}
function wp_next_scheduled( $n ) {
	return get_option( 'cron_falso_' . $n );
}
function wp_schedule_event( $t, $r, $n ) {
	update_option( 'cron_falso_' . $n, $t );
}
function wp_clear_scheduled_hook( $n ) {
	delete_option( 'cron_falso_' . $n );
}

/* ---------- Página corrente ---------- */

function stc_eh( $tipos ) {
	return in_array( stc_mundo( 'pagina' )['tipo'], (array) $tipos, true );
}
function is_admin() { return false; }
function is_feed() { return false; }
function is_embed() { return false; }
function is_preview() { return false; }
function is_customize_preview() { return false; }
function is_multisite() { return false; }
function is_404() { return stc_eh( '404' ); }
function is_search() { return stc_eh( 'busca' ); }
function is_front_page() { return stc_eh( 'home' ); }
function is_singular() { return stc_eh( array( 'post', 'page' ) ); }
function is_page() { return stc_eh( 'page' ); }
function is_category() { return stc_eh( 'categoria' ); }
function is_tag() { return false; }
function is_tax() { return false; }
function is_author() { return false; }
function is_home() { return false; }
function is_post_type_archive() { return false; }
function is_day() { return false; }
function is_month() { return false; }
function is_year() { return false; }
function get_queried_object() { return null; }
function get_term_link() { return stc_mundo( 'home' ) . '/categoria/lua/'; }
function get_queried_object_id() { return stc_mundo( 'pagina' )['id']; }
function get_post_field() { return stc_mundo( 'pagina' )['autor']; }
function get_post_meta( $id, $k ) {
	$p = stc_mundo( 'pagina' );
	return isset( $p['meta'][ $k ] ) ? $p['meta'][ $k ] : '';
}
function get_permalink() { return stc_mundo( 'home' ) . stc_mundo( 'pagina' )['url']; }
function get_the_terms() {
	return array_map( static function ( $i ) { return (object) array( 'term_id' => $i ); }, stc_mundo( 'pagina' )['cat'] );
}
function wp_list_pluck( $l, $c ) {
	return array_map( static function ( $o ) use ( $c ) { return $o->$c; }, $l );
}

/* ---------- Usuário, URL, texto ---------- */

function wp_validate_auth_cookie() {
	return isset( $_COOKIE['editor_falso'] ) ? 7 : stc_mundo( 'cookie' );
}
function user_can( $u ) { return in_array( (int) $u, stc_mundo( 'editores' ), true ); }
function current_user_can() { return user_can( wp_validate_auth_cookie() ); }
function home_url( $c = '' ) { return stc_mundo( 'home' ) . $c; }
function site_url( $c = '' ) { return stc_mundo( 'home' ) . $c; }
function admin_url( $c = '' ) { return stc_mundo( 'home' ) . '/wp-admin/' . $c; }
function rest_url( $c = '' ) { return stc_mundo( 'home' ) . '/wp-json/' . $c; }
function plugins_url( $c, $a ) { return stc_mundo( 'home' ) . '/wp-content/plugins/space-today-coletor/' . $c; }
function add_query_arg( $k, $v, $u ) { return $u . '?' . $k . '=' . $v; }
function wp_parse_url( $u, $c = -1 ) { return parse_url( $u, $c ); }
function get_bloginfo() { return 'Exemplo &amp; Cia'; }
function wp_timezone_string() { return stc_mundo( 'fuso' ); }
function wp_timezone() { return new DateTimeZone( stc_mundo( 'fuso' ) ); }
function wp_get_environment_type() { return stc_mundo( 'ambiente' ); }
function is_ssl() { return isset( $_SERVER['HTTPS'] ) && 'on' === $_SERVER['HTTPS']; }
function wp_unslash( $v ) { return is_array( $v ) ? array_map( 'wp_unslash', $v ) : ( is_string( $v ) ? stripslashes( $v ) : $v ); }
function wp_json_encode( $v, $o = 0 ) { return json_encode( $v, $o ); }
function wp_strip_all_tags( $t ) { return trim( strip_tags( $t ) ); }
function sanitize_text_field( $t ) { return trim( preg_replace( '/[\r\n\t ]+/', ' ', strip_tags( $t ) ) ); }
function sanitize_key( $t ) { return preg_replace( '/[^a-z0-9_\-]/', '', strtolower( $t ) ); }
function esc_url_raw( $u ) { return $u; }
function esc_url( $u ) { return htmlspecialchars( $u, ENT_QUOTES ); }
function esc_html( $t ) { return htmlspecialchars( (string) $t, ENT_QUOTES ); }
function esc_attr( $t ) { return htmlspecialchars( (string) $t, ENT_QUOTES ); }
function esc_textarea( $t ) { return htmlspecialchars( (string) $t, ENT_QUOTES ); }
function selected( $a, $b, $e = true ) { return $a === $b ? ' selected="selected"' : ''; }
function number_format_i18n( $n ) { return number_format( $n, 0, ',', '.' ); }
function nocache_headers() {}
function status_header( $c ) { http_response_code( $c ); }
function add_options_page() { return 'settings_page_space-today-coletor'; }
function wp_nonce_field() { echo '<input type="hidden" name="stc_nonce" value="n">'; }
function check_admin_referer( $a, $c ) {
	if ( ! isset( $_POST[ $c ] ) || 'n' !== $_POST[ $c ] ) {
		throw new RuntimeException( 'nonce' );
	}
}

/* ---------- REST ---------- */

class WP_Error {
	public $code;
	public $message;
	public $data;
	public function __construct( $c, $m, $d ) {
		$this->code    = $c;
		$this->message = $m;
		$this->data    = $d;
	}
}
class WP_REST_Response {
	public $data;
	public $status;
	public $headers = array();
	public function __construct( $d = null, $s = 200 ) {
		$this->data   = $d;
		$this->status = $s;
	}
	public function header( $k, $v ) {
		$this->headers[ $k ] = $v;
	}
}
class WP_REST_Request {
	private $rota;
	private $url;
	private $corpo;
	private $cab;
	public function __construct( $rota, $url = array(), $corpo = array(), $cab = array() ) {
		$this->rota  = $rota;
		$this->url   = $url;
		$this->corpo = $corpo;
		$this->cab   = array_change_key_case( $cab );
	}
	public function get_route() { return $this->rota; }
	public function get_body_params() { return $this->corpo; }
	public function get_param( $n ) { return isset( $this->corpo[ $n ] ) ? $this->corpo[ $n ] : ( isset( $this->url[ $n ] ) ? $this->url[ $n ] : null ); }
	public function get_header( $n ) {
		$n = strtolower( $n );
		return isset( $this->cab[ $n ] ) ? $this->cab[ $n ] : null;
	}
}
function register_rest_route( $e, $r, $a ) {
	$GLOBALS['stc_mundo']['rotas'][ '/' . $e . $r ] = $a;
}
/** Mesma ordem do WordPress: permissão, retorno, erro convertido, filtro final. */
function stc_despachar( WP_REST_Request $p ) {
	$rotas = stc_mundo( 'rotas' );
	if ( ! isset( $rotas[ $p->get_route() ] ) ) {
		$r = new WP_Error( 'rest_no_route', 'Rota não encontrada.', array( 'status' => 404 ) );
	} else {
		$a = $rotas[ $p->get_route() ];
		$r = '__return_true' === $a['permission_callback'] ? true : $a['permission_callback']( $p );
		$r = true === $r ? $a['callback']( $p ) : $r;
	}
	if ( $r instanceof WP_Error ) {
		$r = new WP_REST_Response( array( 'code' => $r->code, 'message' => $r->message, 'data' => $r->data ), $r->data['status'] );
	}
	return apply_filters( 'rest_post_dispatch', $r, null, $p );
}

$GLOBALS['wpdb']     = new STC_WPDB_Falso( 'cli' === PHP_SAPI && ! getenv( 'STC_MANTER' ) );
$GLOBALS['wp_query'] = (object) array( 'found_posts' => 0 );

require_once dirname( __DIR__ ) . '/space-today-coletor/space-today-coletor.php';
