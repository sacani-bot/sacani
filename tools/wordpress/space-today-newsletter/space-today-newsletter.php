<?php
/**
 * Plugin Name:       Space Today Newsletter
 * Plugin URI:        https://spacetoday.com.br/newsletter-astrobiologia/
 * Description:       Publica a newsletter diária de astrobiologia do Space Today, como ela é, numa seção do site em /newsletter-astrobiologia/. As páginas e os recursos chegam pela API REST do plugin, enviados pelo programa de envio da newsletter.
 * Version:           1.0.0
 * Requires at least: 6.0
 * Requires PHP:      7.4
 * Author:            Space Today
 * Author URI:        https://spacetoday.com.br/
 * License:           GPL-2.0-or-later
 * License URI:       https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain:       space-today-newsletter
 * Update URI:        false
 *
 * Como funciona
 * -------------
 * Os arquivos da seção (páginas .html e recursos: imagens, fontes e folhas de estilo) ficam em
 * wp-content/uploads/space-today-newsletter/, cada um gravado com o sufixo neutro .stn (index.html fica
 * em disco como index.html.stn: o nginx, que ignora o .htaccess, entrega .stn sem tipo, e no Apache, que
 * ainda reconheceria o .html do nome, o .htaccess da pasta bloqueia o acesso direto; assim nenhuma página
 * sai como text/html fora da caixa de areia abaixo), e são entregues pelo
 * próprio WordPress em https://<site>/newsletter-astrobiologia/<caminho>. O nome lógico, sem o sufixo, é o
 * do manifesto, da API e do endereço público. O pedido é reconhecido pelo caminho real (REQUEST_URI),
 * no filtro "request", e não depende da regra de reescrita nem de parâmetro da consulta:
 *   - "" e caminhos terminados em "/" entregam o index.html da pasta;
 *   - pasta sem a barra final recebe 301 para a versão com barra;
 *   - o que não existe dá 404 (a página 404 do tema; nos recursos, uma resposta 404 curta).
 * A entrega acontece no template_redirect, prioridade 0 (antes do redirect_canonical), com
 * DONOTCACHEPAGE (cache de página nenhum guarda o HTML), Content-Type pela extensão, Content-Length,
 * nosniff, Cache-Control com no-transform (html: 5 minutos; recursos/: um ano, imutável) e Expires
 * coerente, ETag (do caminho, do tamanho, da data e do inode do arquivo) e Last-Modified com resposta 304,
 * e HEAD.
 * As páginas .html saem com "Content-Security-Policy: sandbox ..." (origem opaca: o script da página não
 * alcança os cookies nem a API do site); as fontes saem com "Access-Control-Allow-Origin: *".
 *
 * API REST (namespace space-today-newsletter/v1; só para quem tem manage_options e unfiltered_html, por
 * senha de aplicativo, que o próprio WordPress só aceita em pedidos de API, nunca nas páginas do site):
 *   GET  /estado    versão, seção, URL pública, limites, bytes usados e o manifesto {caminho: {tamanho, sha256}}
 *   POST /arquivo   ?caminho=&sha256=&tamanho=&parte=&partes=  corpo = bytes crus de uma parte;
 *                   quando todas as partes chegam, o arquivo é montado, conferido (tamanho e sha256) e
 *                   gravado de forma atômica junto com a atualização do manifesto
 *   POST /remover   JSON {"caminhos": [...]}
 * As partes ficam em uploads/space-today-newsletter/.partes/ (fora do alcance público) até a montagem;
 * partes de um envio anterior dividido de outro jeito são descartadas quando passam do tamanho anunciado;
 * na primeira parte, o disco tem de ter livres o dobro do tamanho do arquivo mais 1 MiB (senão, 507), e
 * uma montagem que falha por espaço descarta as partes. Partes abandonadas há mais de um dia são
 * apagadas no envio seguinte. Desativar ou desinstalar o plugin não apaga nenhum arquivo. Teto opcional
 * do espaço total da seção, em bytes, no wp-config.php:
 *   define( 'SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL', 2147483648 ); // 2 GiB
 *
 * @package Space_Today_Newsletter
 */

defined( 'ABSPATH' ) || exit;

/**
 * O plugin inteiro: seção pública, API REST e a página em Ferramentas.
 */
final class Space_Today_Newsletter {

	const VERSAO         = '1.0.0';
	const SECAO          = 'newsletter-astrobiologia';
	const PASTA          = 'space-today-newsletter';
	const NAMESPACE_REST = 'space-today-newsletter/v1';
	const VAR_SECAO      = 'stn_secao';
	const LIMITE_PARTE   = 4194304;  // 4 MiB por parte (menos, se o post_max_size do PHP for menor).
	const LIMITE_ARQUIVO = 67108864; // 64 MiB por arquivo.
	const MAX_PARTES     = 4096;
	const MAX_REMOVER    = 20000;
	const PRAZO_PARTES   = 86400;    // partes sem movimento há mais de um dia são apagadas.
	const MANIFESTO      = '.manifesto.json';
	const TRAVA          = '.manifesto.lock';
	const PASTA_PARTES   = '.partes';
	const SUFIXO         = '.stn';    // sufixo neutro dos arquivos em disco (o nome lógico não o tem).
	const MARGEM_DISCO   = 1048576;  // 1 MiB livre além do que o arquivo precisa.

	/** Extensões aceitas e o Content-Type de cada uma. */
	const TIPOS = array(
		'html'  => 'text/html; charset=utf-8',
		'css'   => 'text/css; charset=utf-8',
		'png'   => 'image/png',
		'jpg'   => 'image/jpeg',
		'jpeg'  => 'image/jpeg',
		'webp'  => 'image/webp',
		'gif'   => 'image/gif',
		'woff2' => 'font/woff2',
	);

	/** .htaccess das pastas internas: nada é servido direto (o plugin entrega), sem listagem, sem PHP. */
	const HTACCESS = "# Space Today Newsletter: estes arquivos são entregues pelo plugin em /newsletter-astrobiologia/.\n"
		. "# Acesso direto bloqueado, sem listagem de pasta e sem execução de scripts.\n"
		. "Options -Indexes\n"
		. "<IfModule mod_authz_core.c>\n\tRequire all denied\n</IfModule>\n"
		. "<IfModule !mod_authz_core.c>\n\tOrder allow,deny\n\tDeny from all\n</IfModule>\n"
		. "<IfModule mod_php.c>\n\tphp_flag engine off\n</IfModule>\n"
		. "<IfModule mod_php7.c>\n\tphp_flag engine off\n</IfModule>\n";

	/** Manifesto lido neste pedido (o arquivo só muda por escrita atômica). */
	private static $manifesto = null;

	/**
	 * Liga os ganchos do plugin.
	 */
	public static function iniciar() {
		add_action( 'init', array( __CLASS__, 'registrar_regra' ), 0 );
		add_filter( 'request', array( __CLASS__, 'rotear' ), 9999 );
		add_filter( 'posts_pre_query', array( __CLASS__, 'sem_consulta_de_posts' ), 10, 2 );
		add_filter( 'pre_handle_404', array( __CLASS__, 'sem_404_automatico' ), 10, 2 );
		add_action( 'template_redirect', array( __CLASS__, 'entregar' ), 0 );
		add_action( 'rest_api_init', array( __CLASS__, 'registrar_rotas' ) );
		add_filter( 'wp_unique_post_slug_is_bad_flat_slug', array( __CLASS__, 'slug_reservado' ), 10, 2 );
		add_filter( 'wp_unique_post_slug_is_bad_attachment_slug', array( __CLASS__, 'slug_reservado' ), 10, 2 );
		add_filter( 'wp_unique_post_slug_is_bad_hierarchical_slug', array( __CLASS__, 'slug_reservado_hierarquico' ), 10, 4 );
		add_action( 'admin_menu', array( __CLASS__, 'menu_admin' ) );
		add_filter( 'plugin_action_links_' . plugin_basename( __FILE__ ), array( __CLASS__, 'links_do_plugin' ) );
	}

	/* ------------------------------------------------------------------ ativação */

	/**
	 * Ativação: registra a regra, regrava as regras de reescrita (só no banco; o .htaccess do site não
	 * é tocado) e prepara a pasta com os arquivos de proteção.
	 */
	public static function ativar() {
		self::registrar_regra();
		flush_rewrite_rules( false );
		self::preparar_pasta();
	}

	/**
	 * Desativação: tira a regra e regrava as regras de reescrita. Nenhum arquivo é apagado.
	 */
	public static function desativar() {
		global $wp_rewrite;
		if ( $wp_rewrite instanceof WP_Rewrite ) {
			unset( $wp_rewrite->extra_rules_top[ self::regex_da_regra() ] );
		}
		flush_rewrite_rules( false );
	}

	/** Expressão da regra de reescrita (o WordPress compara o caminho já sem as barras das pontas). */
	public static function regex_da_regra() {
		return '^' . self::SECAO . '(?:/(.*))?$';
	}

	/**
	 * Registra a regra de reescrita da seção, antes de todas as outras. Ela só poupa o WordPress de
	 * procurar páginas com esse caminho no banco: quem decide se o pedido é da seção é rotear().
	 */
	public static function registrar_regra() {
		add_rewrite_rule( self::regex_da_regra(), 'index.php?' . self::VAR_SECAO . '=1', 'top' );
	}

	/**
	 * Decide pelo caminho real do pedido se ele é da seção, sem confiar em parâmetro da consulta (stn_secao
	 * não é variável pública: ?stn_secao=... no endereço é ignorado) e sem depender da regra de reescrita
	 * estar no banco. Na seção, as variáveis da consulta principal viram só stn_secao=1; fora dela, a
	 * variável sai.
	 *
	 * @param array $vars Variáveis da consulta principal.
	 * @return array
	 */
	public static function rotear( $vars ) {
		if ( null !== self::resto_do_pedido() ) {
			return array( self::VAR_SECAO => '1' );
		}
		unset( $vars[ self::VAR_SECAO ] );
		return $vars;
	}

	/**
	 * O endereço da seção fica reservado: post, página ou anexo novo com esse slug ganha "-2".
	 *
	 * @param bool   $ruim O slug já é ruim.
	 * @param string $slug Slug proposto.
	 * @return bool
	 */
	public static function slug_reservado( $ruim, $slug ) {
		return $ruim || self::SECAO === $slug;
	}

	/**
	 * O mesmo, para tipos hierárquicos (páginas): só no primeiro nível, onde o endereço coincide.
	 *
	 * @param bool   $ruim O slug já é ruim.
	 * @param string $slug Slug proposto.
	 * @param string $tipo Tipo de post.
	 * @param int    $pai  Post pai.
	 * @return bool
	 */
	public static function slug_reservado_hierarquico( $ruim, $slug, $tipo, $pai ) {
		return $ruim || ( 0 === (int) $pai && self::SECAO === $slug );
	}

	/**
	 * Na seção, a consulta principal não busca posts no banco (a página não vem do banco).
	 *
	 * @param array|null $posts Resultado antecipado.
	 * @param WP_Query   $consulta Consulta.
	 * @return array|null
	 */
	public static function sem_consulta_de_posts( $posts, $consulta ) {
		if ( null === $posts && $consulta instanceof WP_Query && $consulta->is_main_query() && $consulta->get( self::VAR_SECAO ) ) {
			return array();
		}
		return $posts;
	}

	/**
	 * Na seção, quem decide entre 200, 301 e 404 é o plugin, não o WP::handle_404().
	 *
	 * @param bool     $pular Já tratado.
	 * @param WP_Query $consulta Consulta principal.
	 * @return bool
	 */
	public static function sem_404_automatico( $pular, $consulta ) {
		if ( $consulta instanceof WP_Query && $consulta->get( self::VAR_SECAO ) ) {
			return true;
		}
		return $pular;
	}

	/* ------------------------------------------------------------------ pastas e caminhos */

	/** Pasta base dos arquivos, sem barra final. */
	public static function pasta_base() {
		$up = wp_upload_dir( null, false );
		return untrailingslashit( (string) $up['basedir'] ) . '/' . self::PASTA;
	}

	/** URL pública da seção, com barra final. */
	public static function url_publica() {
		return home_url( '/' . self::SECAO . '/' );
	}

	/**
	 * Cria a pasta base e a das partes, com .htaccess e index.php de proteção.
	 *
	 * @return true|WP_Error
	 */
	public static function preparar_pasta() {
		$base = self::pasta_base();
		foreach ( array( $base, $base . '/' . self::PASTA_PARTES ) as $pasta ) {
			if ( ! wp_mkdir_p( $pasta ) ) {
				return new WP_Error( 'stn_pasta', 'Não foi possível criar a pasta de arquivos da newsletter (confira as permissões de wp-content/uploads).', array( 'status' => 500 ) );
			}
			if ( ! file_exists( $pasta . '/.htaccess' ) ) {
				file_put_contents( $pasta . '/.htaccess', self::HTACCESS );
			}
			if ( ! file_exists( $pasta . '/index.php' ) ) {
				file_put_contents( $pasta . '/index.php', "<?php\n// Silêncio.\n" );
			}
		}
		return true;
	}

	/**
	 * Confere um caminho relativo à seção: minúsculas, segmentos [a-z0-9][a-z0-9._-]* separados por
	 * "/", sem "..", sem barra inicial, no máximo 6 segmentos, extensão final aceita.
	 *
	 * @param mixed $caminho Caminho.
	 * @return true|WP_Error
	 */
	public static function validar_caminho( $caminho ) {
		if ( ! is_string( $caminho ) || '' === $caminho || strlen( $caminho ) > 1024 || false !== strpos( $caminho, '..' )
			|| ! preg_match( '#\A[a-z0-9][a-z0-9._-]{0,199}(?:/[a-z0-9][a-z0-9._-]{0,199}){0,5}\z#', $caminho ) ) {
			return new WP_Error(
				'stn_caminho_invalido',
				'Caminho inválido: use minúsculas, números, ".", "_" e "-", segmentos separados por "/", sem "..", sem barra inicial e no máximo 6 segmentos.',
				array( 'status' => 400 )
			);
		}
		if ( ! preg_match( '#\.(' . implode( '|', array_keys( self::TIPOS ) ) . ')\z#', $caminho ) ) {
			return new WP_Error(
				'stn_extensao_proibida',
				'Extensão não aceita. Aceitas: ' . implode( ', ', array_keys( self::TIPOS ) ) . '.',
				array( 'status' => 400 )
			);
		}
		return true;
	}

	/**
	 * Caminho absoluto, em disco (com o sufixo .stn), de um arquivo da seção, se ele existir e estiver mesmo
	 * dentro da pasta base.
	 *
	 * @param string $rel Caminho relativo (lógico, sem o sufixo) já validado.
	 * @return string|null
	 */
	private static function arquivo_existente( $rel ) {
		$base_real = realpath( self::pasta_base() );
		if ( false === $base_real ) {
			return null;
		}
		$alvo = $base_real . '/' . $rel . self::SUFIXO;
		if ( ! is_file( $alvo ) ) {
			return null;
		}
		$real = realpath( $alvo );
		if ( false === $real || 0 !== strpos( $real, $base_real . '/' ) ) {
			return null;
		}
		return $real;
	}

	/**
	 * Erro 507 se o disco da pasta base não tem pelo menos $bytes livres; null se tem (ou se não dá para
	 * saber). A cota da assinatura da hospedagem não aparece aqui: ela só se mostra na gravação.
	 *
	 * @param int    $bytes  Espaço necessário.
	 * @param string $para_o Para que ("receber o arquivo", "montar o arquivo").
	 * @return WP_Error|null
	 */
	private static function sem_espaco( $bytes, $para_o ) {
		if ( ! function_exists( 'disk_free_space' ) ) {
			return null;
		}
		$livre = @disk_free_space( self::pasta_base() ); // phpcs:ignore WordPress.PHP.NoSilencedErrors.Discouraged -- pode estar desativada.
		if ( false === $livre || $livre >= $bytes ) {
			return null;
		}
		return new WP_Error(
			'stn_sem_espaco',
			sprintf( 'Sem espaço em disco no servidor para %s: são precisos %d bytes livres e há %d. Nada ficou guardado deste arquivo: libere espaço e reenvie.', $para_o, $bytes, (int) $livre ),
			array( 'status' => 507 )
		);
	}

	/* ------------------------------------------------------------------ manifesto */

	/**
	 * Lê o manifesto: {"versao": 1, "atualizado_em": ISO 8601 ou null, "arquivos": {caminho: {tamanho, sha256}}}.
	 *
	 * @param bool $de_novo Ignora a cópia guardada neste pedido.
	 * @return array
	 */
	public static function ler_manifesto( $de_novo = false ) {
		if ( null !== self::$manifesto && ! $de_novo ) {
			return self::$manifesto;
		}
		$m       = array(
			'versao'        => 1,
			'atualizado_em' => null,
			'arquivos'      => array(),
		);
		$arquivo = self::pasta_base() . '/' . self::MANIFESTO;
		if ( is_file( $arquivo ) ) {
			$dados = json_decode( (string) file_get_contents( $arquivo ), true );
			if ( is_array( $dados ) ) {
				if ( isset( $dados['atualizado_em'] ) && is_string( $dados['atualizado_em'] ) ) {
					$m['atualizado_em'] = $dados['atualizado_em'];
				}
				if ( isset( $dados['arquivos'] ) && is_array( $dados['arquivos'] ) ) {
					foreach ( $dados['arquivos'] as $c => $info ) {
						if ( is_array( $info ) && isset( $info['tamanho'], $info['sha256'] ) ) {
							$m['arquivos'][ (string) $c ] = array(
								'tamanho' => (int) $info['tamanho'],
								'sha256'  => (string) $info['sha256'],
							);
						}
					}
				}
			}
		}
		self::$manifesto = $m;
		return $m;
	}

	/**
	 * Muda o manifesto com a trava exclusiva (flock) e grava de forma atômica.
	 *
	 * @param callable $mudar Recebe o manifesto e devolve o manifesto mudado (ou null para não gravar).
	 * @return true|WP_Error
	 */
	private static function mudar_manifesto( $mudar ) {
		$base  = self::pasta_base();
		$trava = fopen( $base . '/' . self::TRAVA, 'c' );
		if ( false === $trava ) {
			return new WP_Error( 'stn_trava', 'Não foi possível abrir a trava do manifesto.', array( 'status' => 500 ) );
		}
		flock( $trava, LOCK_EX );
		$m    = call_user_func( $mudar, self::ler_manifesto( true ) );
		$erro = true;
		if ( is_array( $m ) ) {
			$m['versao']        = 1;
			$m['atualizado_em'] = gmdate( 'Y-m-d\TH:i:s\Z' );
			ksort( $m['arquivos'], SORT_STRING );
			$json = wp_json_encode( $m, JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE );
			$tmp  = $base . '/' . self::MANIFESTO . '.' . bin2hex( random_bytes( 6 ) ) . '.tmp';
			if ( false === $json || false === file_put_contents( $tmp, $json . "\n" ) || ! rename( $tmp, $base . '/' . self::MANIFESTO ) ) {
				if ( file_exists( $tmp ) ) {
					unlink( $tmp );
				}
				$erro = new WP_Error( 'stn_manifesto', 'Não foi possível gravar o manifesto.', array( 'status' => 500 ) );
			} else {
				self::$manifesto = $m;
			}
		}
		flock( $trava, LOCK_UN );
		fclose( $trava );
		return $erro;
	}

	/* ------------------------------------------------------------------ entrega pública */

	/**
	 * Entrega um arquivo da seção (ou 301, ou 404). Roda no template_redirect, prioridade 0.
	 */
	public static function entregar() {
		if ( ! get_query_var( self::VAR_SECAO ) ) {
			return;
		}
		if ( ! defined( 'DONOTCACHEPAGE' ) ) {
			define( 'DONOTCACHEPAGE', true ); // WP-Optimize, WP Super Cache, W3TC e outros não guardam a página.
		}
		$resto = self::resto_do_pedido();
		if ( null === $resto ) {
			return;
		}
		$metodo = isset( $_SERVER['REQUEST_METHOD'] ) ? strtoupper( (string) $_SERVER['REQUEST_METHOD'] ) : 'GET';
		if ( 'GET' !== $metodo && 'HEAD' !== $metodo ) {
			self::limpar_saida();
			status_header( 405 );
			header( 'Allow: GET, HEAD' );
			header( 'Content-Type: text/plain; charset=utf-8' );
			echo "Método não aceito.\n";
			exit;
		}
		if ( '' === $resto ) {
			self::redirecionar( '' );
		}
		$rel     = substr( $resto, 1 );
		$pasta   = ( '' === $rel || '/' === substr( $rel, -1 ) );
		$arquivo = $pasta ? $rel . 'index.html' : $rel;
		if ( true === self::validar_caminho( $arquivo ) ) {
			$real = self::arquivo_existente( $arquivo );
			if ( null !== $real ) {
				self::enviar_arquivo( $arquivo, $real, $metodo );
			}
		}
		if ( ! $pasta && true === self::validar_caminho( $rel . '/index.html' ) && null !== self::arquivo_existente( $rel . '/index.html' ) ) {
			self::redirecionar( $rel . '/' );
		}
		self::nao_encontrado( $metodo, ! $pasta && 1 === preg_match( '#\.(css|png|jpe?g|webp|gif|woff2?|svg|ico|js|json|txt|xml|map)\z#', $rel ) );
	}

	/**
	 * O caminho pedido depois de "/newsletter-astrobiologia" ("" , "/" ou "/x/y"), já decodificado;
	 * null se o pedido não for da seção.
	 *
	 * @return string|null
	 */
	private static function resto_do_pedido() {
		$uri     = isset( $_SERVER['REQUEST_URI'] ) ? (string) wp_unslash( $_SERVER['REQUEST_URI'] ) : '/';
		$caminho = rawurldecode( (string) wp_parse_url( $uri, PHP_URL_PATH ) );
		$home    = rtrim( (string) wp_parse_url( home_url( '/' ), PHP_URL_PATH ), '/' );
		if ( '' !== $home ) {
			if ( 0 !== strpos( $caminho, $home . '/' ) ) {
				return null;
			}
			$caminho = substr( $caminho, strlen( $home ) );
		}
		if ( 0 === strpos( $caminho, '/index.php/' ) ) {
			$caminho = substr( $caminho, strlen( '/index.php' ) );
		}
		$prefixo = '/' . self::SECAO;
		if ( $caminho === $prefixo ) {
			return '';
		}
		if ( 0 === strpos( $caminho, $prefixo . '/' ) ) {
			return substr( $caminho, strlen( $prefixo ) );
		}
		return null;
	}

	/**
	 * Fecha os buffers de saída abertos por outros (cache de página, minificação, output_buffering)
	 * e desliga a compressão do PHP, para que os bytes saiam como estão e o Content-Length valha.
	 */
	private static function limpar_saida() {
		while ( ob_get_level() > 0 ) {
			if ( ! @ob_end_clean() ) { // phpcs:ignore WordPress.PHP.NoSilencedErrors.Discouraged -- buffer que não pode ser fechado.
				break;
			}
		}
		if ( ini_get( 'zlib.output_compression' ) ) {
			ini_set( 'zlib.output_compression', '0' ); // phpcs:ignore WordPress.PHP.IniSet.Risky
		}
	}

	/**
	 * Redireciona (301) para um caminho da seção, mantendo a query string.
	 *
	 * @param string $rel Caminho relativo à seção ("" para a capa).
	 */
	private static function redirecionar( $rel ) {
		$url = home_url( '/' . self::SECAO . '/' . $rel );
		$qs  = isset( $_SERVER['QUERY_STRING'] ) ? (string) wp_unslash( $_SERVER['QUERY_STRING'] ) : '';
		if ( '' !== $qs ) {
			$url .= '?' . $qs;
		}
		self::limpar_saida();
		self::cabecalhos_de_cache( 300, false );
		header_remove( 'Pragma' );
		wp_safe_redirect( $url, 301, 'Space Today Newsletter' );
		exit;
	}

	/**
	 * 404. Página: a 404 do tema (o template loader continua). Recurso: resposta curta, sem tema.
	 *
	 * @param string $metodo  Método HTTP.
	 * @param bool   $recurso O pedido parece um recurso (imagem, fonte, estilo).
	 */
	private static function nao_encontrado( $metodo, $recurso ) {
		/**
		 * Filtra se a 404 de páginas da seção usa o tema (true) ou uma resposta curta (false).
		 *
		 * @param bool $usar_tema Padrão true.
		 */
		if ( $recurso || ! apply_filters( 'space_today_newsletter_404_do_tema', true ) ) {
			self::limpar_saida();
			status_header( 404 );
			nocache_headers();
			header( 'Content-Type: text/plain; charset=utf-8' );
			header( 'X-Content-Type-Options: nosniff' );
			if ( 'HEAD' !== $metodo ) {
				echo "404: arquivo não encontrado.\n";
			}
			exit;
		}
		global $wp_query;
		$wp_query->set_404();
		status_header( 404 );
		nocache_headers();
		// Sem chute de "você quis dizer" do WordPress para endereços da seção.
		remove_action( 'template_redirect', 'redirect_canonical' );
		remove_action( 'template_redirect', 'wp_old_slug_redirect' );
	}

	/**
	 * Cache-Control com no-transform (a CDN não mexe nos bytes: nada de reescrita de links, scripts injetados
	 * ou recompressão de imagens) e Expires coerente (assim o mod_expires do Apache não põe o seu).
	 *
	 * @param int  $segundos Validade.
	 * @param bool $imutavel Acrescenta immutable.
	 */
	private static function cabecalhos_de_cache( $segundos, $imutavel ) {
		header( 'Cache-Control: public, max-age=' . $segundos . ( $imutavel ? ', immutable' : '' ) . ', no-transform' );
		header( 'Expires: ' . gmdate( 'D, d M Y H:i:s', time() + $segundos ) . ' GMT' );
	}

	/**
	 * Normaliza uma ETag para comparação: sem W/, sem aspas e sem o sufixo que o mod_deflate e o
	 * mod_brotli do Apache acrescentam ("-gzip", "-br").
	 *
	 * @param string $etag ETag.
	 * @return string
	 */
	private static function normalizar_etag( $etag ) {
		$etag = trim( $etag );
		if ( 0 === strpos( $etag, 'W/' ) ) {
			$etag = substr( $etag, 2 );
		}
		$etag = trim( $etag, '"' );
		return (string) preg_replace( '#-(gzip|br|deflate|zstd)\z#', '', $etag );
	}

	/**
	 * O cliente já tem esta versão? (If-None-Match tem precedência sobre If-Modified-Since.)
	 *
	 * @param string $etag  ETag do arquivo.
	 * @param int    $mtime Data de modificação.
	 * @return bool
	 */
	private static function nao_modificado( $etag, $mtime ) {
		if ( isset( $_SERVER['HTTP_IF_NONE_MATCH'] ) ) {
			$alvo = self::normalizar_etag( $etag );
			foreach ( explode( ',', (string) wp_unslash( $_SERVER['HTTP_IF_NONE_MATCH'] ) ) as $item ) {
				$item = trim( $item );
				if ( '*' === $item || self::normalizar_etag( $item ) === $alvo ) {
					return true;
				}
			}
			return false;
		}
		if ( isset( $_SERVER['HTTP_IF_MODIFIED_SINCE'] ) ) {
			$quando = strtotime( (string) wp_unslash( $_SERVER['HTTP_IF_MODIFIED_SINCE'] ) );
			return false !== $quando && $quando >= $mtime;
		}
		return false;
	}

	/**
	 * Envia o arquivo com os cabeçalhos da seção e encerra o pedido.
	 *
	 * @param string $rel    Caminho relativo (lógico, validado).
	 * @param string $real   Caminho absoluto em disco (com o sufixo).
	 * @param string $metodo GET ou HEAD.
	 */
	private static function enviar_arquivo( $rel, $real, $metodo ) {
		$ext     = strtolower( (string) pathinfo( $rel, PATHINFO_EXTENSION ) );
		$tamanho = (int) filesize( $real );
		$mtime   = (int) filemtime( $real );
		// A ETag sai do caminho, do tamanho, da data e do inode, sem ler o manifesto. O arquivo só muda por
		// troca atômica (rename), e o novo sempre tem outro inode que o antigo: duas versões seguidas de mesmo
		// tamanho, gravadas no mesmo segundo, ainda assim têm ETags diferentes.
		$etag    = '"' . substr( hash( 'sha256', $rel . '|' . $tamanho . '|' . $mtime . '|' . (int) fileinode( $real ) ), 0, 32 ) . '"';
		$recurso = 0 === strpos( $rel, 'recursos/' );

		self::limpar_saida();
		foreach ( array( 'Pragma', 'Set-Cookie', 'X-Pingback', 'Link', 'Last-Modified' ) as $cabecalho ) {
			header_remove( $cabecalho );
		}
		header( 'X-Content-Type-Options: nosniff' );
		self::cabecalhos_de_cache( $recurso ? 31536000 : 300, $recurso );
		if ( 'html' === $ext ) {
			// Origem opaca: o script da página roda, mas não alcança cookies, armazenamento nem a API do site.
			header( 'Content-Security-Policy: sandbox allow-scripts allow-popups allow-popups-to-escape-sandbox allow-top-navigation-by-user-activation' );
		} elseif ( 'woff2' === $ext ) {
			// Página em origem opaca pede a fonte com CORS.
			header( 'Access-Control-Allow-Origin: *' );
		}
		header( 'ETag: ' . $etag );
		header( 'Last-Modified: ' . gmdate( 'D, d M Y H:i:s', $mtime ) . ' GMT' );
		if ( self::nao_modificado( $etag, $mtime ) ) {
			status_header( 304 );
			header_remove( 'Content-Type' );
			exit;
		}
		status_header( 200 );
		header( 'Content-Type: ' . self::TIPOS[ $ext ] );
		header( 'Content-Length: ' . $tamanho );
		if ( 'HEAD' !== $metodo ) {
			if ( function_exists( 'set_time_limit' ) ) {
				@set_time_limit( 0 ); // phpcs:ignore WordPress.PHP.NoSilencedErrors.Discouraged -- pode estar desativada.
			}
			readfile( $real );
		}
		exit;
	}

	/* ------------------------------------------------------------------ API REST */

	/** Registra as rotas da API. */
	public static function registrar_rotas() {
		register_rest_route(
			self::NAMESPACE_REST,
			'/estado',
			array(
				'methods'             => WP_REST_Server::READABLE,
				'callback'            => array( __CLASS__, 'rest_estado' ),
				'permission_callback' => array( __CLASS__, 'pode_gerenciar' ),
			)
		);
		register_rest_route(
			self::NAMESPACE_REST,
			'/arquivo',
			array(
				'methods'             => WP_REST_Server::CREATABLE,
				'callback'            => array( __CLASS__, 'rest_arquivo' ),
				'permission_callback' => array( __CLASS__, 'pode_gerenciar' ),
				'args'                => array(
					'caminho' => array(
						'type'     => 'string',
						'required' => true,
					),
					'sha256'  => array(
						'type'     => 'string',
						'required' => true,
					),
					'tamanho' => array(
						'type'     => 'integer',
						'required' => true,
						'minimum'  => 0,
					),
					'parte'   => array(
						'type'     => 'integer',
						'required' => true,
						'minimum'  => 0,
					),
					'partes'  => array(
						'type'     => 'integer',
						'required' => true,
						'minimum'  => 1,
					),
				),
			)
		);
		register_rest_route(
			self::NAMESPACE_REST,
			'/remover',
			array(
				'methods'             => WP_REST_Server::CREATABLE,
				'callback'            => array( __CLASS__, 'rest_remover' ),
				'permission_callback' => array( __CLASS__, 'pode_gerenciar' ),
			)
		);
	}

	/**
	 * Só quem administra o site e pode publicar HTML sem filtro (as páginas têm script) envia e remove
	 * arquivos. Com DISALLOW_UNFILTERED_HTML, ninguém pode.
	 */
	public static function pode_gerenciar() {
		return current_user_can( 'manage_options' ) && current_user_can( 'unfiltered_html' );
	}

	/** Teto do espaço total da seção, em bytes (SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL); 0 = sem teto. */
	public static function limite_total() {
		return defined( 'SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL' ) ? max( 0, (int) SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL ) : 0;
	}

	/** Maior parte aceita: 4 MiB, ou o post_max_size do PHP, se for menor. */
	public static function limite_parte() {
		$post = wp_convert_hr_to_bytes( (string) ini_get( 'post_max_size' ) );
		return $post > 0 ? min( self::LIMITE_PARTE, $post ) : self::LIMITE_PARTE;
	}

	/**
	 * GET /estado
	 *
	 * @return WP_REST_Response
	 */
	public static function rest_estado() {
		$m        = self::ler_manifesto();
		$arquivos = self::arquivos_no_disco( $m );
		$usados   = 0;
		foreach ( $arquivos as $info ) {
			$usados += $info['tamanho'];
		}
		return rest_ensure_response(
			array(
				'versao_plugin'  => self::VERSAO,
				'secao'          => self::SECAO,
				'url'            => self::url_publica(),
				'limite_parte'   => self::limite_parte(),
				'limite_arquivo' => self::LIMITE_ARQUIVO,
				'limite_total'   => self::limite_total(),
				'bytes_usados'   => $usados,
				'arquivos'       => (object) $arquivos,
				'atualizado_em'  => $m['atualizado_em'],
			)
		);
	}

	/**
	 * Entradas do manifesto que estão mesmo no disco (com o sufixo .stn), com o tamanho certo; o resto o
	 * cliente reenvia. Vale para o /estado e para o painel.
	 *
	 * @param array $m Manifesto.
	 * @return array {caminho: {tamanho, sha256}}, em ordem.
	 */
	private static function arquivos_no_disco( $m ) {
		$base     = self::pasta_base();
		$arquivos = array();
		foreach ( $m['arquivos'] as $c => $info ) {
			$f = $base . '/' . $c . self::SUFIXO;
			if ( true === self::validar_caminho( $c ) && is_file( $f ) && filesize( $f ) === $info['tamanho'] ) {
				$arquivos[ $c ] = $info;
			}
		}
		ksort( $arquivos, SORT_STRING );
		return $arquivos;
	}

	/**
	 * POST /arquivo: recebe uma parte; na última, monta, confere e grava o arquivo.
	 *
	 * @param WP_REST_Request $pedido Pedido.
	 * @return array|WP_Error
	 */
	public static function rest_arquivo( $pedido ) {
		$caminho = $pedido->get_param( 'caminho' );
		$valido  = self::validar_caminho( $caminho );
		if ( is_wp_error( $valido ) ) {
			return $valido;
		}
		$sha = strtolower( (string) $pedido->get_param( 'sha256' ) );
		if ( ! preg_match( '#\A[0-9a-f]{64}\z#', $sha ) ) {
			return new WP_Error( 'stn_sha256_invalido', 'sha256 tem de ter 64 dígitos hexadecimais.', array( 'status' => 400 ) );
		}
		$tamanho = (int) $pedido->get_param( 'tamanho' );
		$parte   = (int) $pedido->get_param( 'parte' );
		$partes  = (int) $pedido->get_param( 'partes' );
		$limite  = self::limite_parte();
		if ( $tamanho > self::LIMITE_ARQUIVO ) {
			return new WP_Error( 'stn_arquivo_grande', 'Arquivo maior que o limite de ' . self::LIMITE_ARQUIVO . ' bytes.', array( 'status' => 413 ) );
		}
		$minimo = max( 1, (int) ceil( $tamanho / $limite ) );
		if ( $partes > self::MAX_PARTES || $parte >= $partes || $partes < $minimo || ( $tamanho > 0 && $partes > $tamanho ) || ( 0 === $tamanho && 1 !== $partes ) ) {
			return new WP_Error(
				'stn_partes_invalidas',
				sprintf( 'Divisão em partes inválida: parte %d de %d para %d bytes (cada parte tem no máximo %d bytes; no máximo %d partes).', $parte, $partes, $tamanho, $limite, self::MAX_PARTES ),
				array( 'status' => 400 )
			);
		}
		$corpo     = (string) $pedido->get_body();
		$recebido  = strlen( $corpo );
		$anunciado = isset( $_SERVER['CONTENT_LENGTH'] ) && '' !== $_SERVER['CONTENT_LENGTH'] ? (int) $_SERVER['CONTENT_LENGTH'] : $recebido;
		if ( $recebido > $limite || $anunciado > $limite ) {
			return new WP_Error( 'stn_parte_grande', 'Parte maior que o limite de ' . $limite . ' bytes.', array( 'status' => 413 ) );
		}
		if ( $anunciado !== $recebido ) {
			return new WP_Error( 'stn_corpo_incompleto', sprintf( 'O corpo chegou com %d de %d bytes (confira o post_max_size do PHP).', $recebido, $anunciado ), array( 'status' => 400 ) );
		}
		if ( 0 === $recebido && $tamanho > 0 ) {
			return new WP_Error( 'stn_parte_vazia', 'Parte vazia.', array( 'status' => 400 ) );
		}

		$todas = range( 0, $partes - 1 );
		$base  = self::pasta_base();

		// O mesmo arquivo já está gravado (no manifesto e no disco, conferido pelo sha256): nada a fazer.
		$m     = self::ler_manifesto();
		$atual = self::arquivo_existente( $caminho );
		if ( isset( $m['arquivos'][ $caminho ] ) && $m['arquivos'][ $caminho ]['sha256'] === $sha && $m['arquivos'][ $caminho ]['tamanho'] === $tamanho
			&& null !== $atual && filesize( $atual ) === $tamanho && hash_file( 'sha256', $atual ) === $sha ) {
			return array(
				'caminho'          => $caminho,
				'completo'         => true,
				'partes_recebidas' => $todas,
			);
		}
		$teto = self::limite_total();
		if ( $teto > 0 ) {
			$usados = 0;
			foreach ( $m['arquivos'] as $c => $info ) {
				$usados += ( $c === $caminho ) ? 0 : $info['tamanho'];
			}
			if ( $usados + $tamanho > $teto ) {
				return new WP_Error(
					'stn_limite_total',
					sprintf( 'Sem espaço na seção: %d bytes usados + %d deste arquivo passam do teto de %d bytes (SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL).', $usados, $tamanho, $teto ),
					array( 'status' => 507 )
				);
			}
		}

		if ( $recebido > $tamanho ) {
			return new WP_Error( 'stn_tamanho_divergente', 'A parte tem mais bytes que o tamanho anunciado do arquivo.', array( 'status' => 400 ) );
		}

		$pronta = self::preparar_pasta();
		if ( is_wp_error( $pronta ) ) {
			return $pronta;
		}
		self::limpar_partes_velhas();

		$chave = substr( hash( 'sha256', $caminho . "\n" . $sha . "\n" . $tamanho . "\n" . $partes ), 0, 32 );
		$dir   = $base . '/' . self::PASTA_PARTES . '/' . $chave;
		$ja    = self::partes_no_disco( $dir );
		$soma  = $recebido;
		foreach ( $ja as $i => $bytes ) {
			if ( $i !== $parte ) {
				$soma += $bytes;
			}
		}
		if ( $soma > $tamanho ) {
			// As partes guardadas são de um envio anterior dividido de outro jeito (outro tamanho de parte, mesmo
			// número de partes): não servem mais. Fica só esta, e a resposta diz ao cliente quais faltam.
			self::apagar_pasta( $dir );
			$ja = array();
		}
		unset( $ja[ $parte ] );
		if ( ! $ja ) {
			// Primeira parte deste arquivo: as partes e o arquivo montado ocupam o disco ao mesmo tempo.
			$falta = self::sem_espaco( 2 * $tamanho + self::MARGEM_DISCO, 'receber o arquivo' );
			if ( null !== $falta ) {
				return $falta;
			}
		}
		// A pasta das partes só é criada depois das conferências: recusa nenhuma deixa pasta vazia.
		if ( ! wp_mkdir_p( $dir ) ) {
			return new WP_Error( 'stn_pasta', 'Não foi possível criar a pasta temporária das partes.', array( 'status' => 500 ) );
		}
		$tmp = $dir . '/' . $parte . '.' . bin2hex( random_bytes( 6 ) ) . '.tmp';
		if ( strlen( $corpo ) !== file_put_contents( $tmp, $corpo ) || ! rename( $tmp, $dir . '/' . $parte . '.parte' ) ) {
			if ( file_exists( $tmp ) ) {
				unlink( $tmp );
			}
			return new WP_Error( 'stn_gravacao', 'Não foi possível gravar a parte (disco cheio ou sem permissão?).', array( 'status' => 500 ) );
		}
		touch( $dir );

		$recebidas = array_keys( self::partes_no_disco( $dir ) );
		if ( count( $recebidas ) < $partes ) {
			return array(
				'caminho'          => $caminho,
				'completo'         => false,
				'partes_recebidas' => $recebidas,
			);
		}
		$montado = self::montar( $caminho, $sha, $tamanho, $partes, $dir );
		if ( is_wp_error( $montado ) ) {
			return $montado;
		}
		return array(
			'caminho'          => $caminho,
			'completo'         => true,
			'partes_recebidas' => $todas,
		);
	}

	/**
	 * Partes já gravadas numa pasta temporária: índice => bytes, em ordem.
	 *
	 * @param string $dir Pasta.
	 * @return array<int,int>
	 */
	private static function partes_no_disco( $dir ) {
		$partes = array();
		$nomes  = is_dir( $dir ) ? scandir( $dir ) : false;
		foreach ( is_array( $nomes ) ? $nomes : array() as $nome ) {
			if ( preg_match( '#\A(\d+)\.parte\z#', $nome, $m ) ) {
				$partes[ (int) $m[1] ] = (int) filesize( $dir . '/' . $nome );
			}
		}
		ksort( $partes );
		return $partes;
	}

	/**
	 * Junta as partes, confere tamanho e sha256, grava no destino (rename atômico, com o sufixo .stn) e
	 * atualiza o manifesto, os dois com a trava do manifesto. Com sha256 ou tamanho divergente, sem espaço
	 * ou com falha na montagem, as partes são descartadas.
	 *
	 * @param string $caminho Caminho relativo.
	 * @param string $sha     sha256 esperado.
	 * @param int    $tamanho Tamanho esperado.
	 * @param int    $partes  Número de partes.
	 * @param string $dir     Pasta temporária das partes.
	 * @return true|WP_Error
	 */
	private static function montar( $caminho, $sha, $tamanho, $partes, $dir ) {
		$base  = self::pasta_base();
		$trava = fopen( $dir . '.lock', 'c' );
		if ( false === $trava ) {
			self::apagar_pasta( $dir );
			return new WP_Error( 'stn_montagem', 'Não foi possível abrir a trava da montagem (disco cheio, cota da hospedagem esgotada ou pasta sem permissão de gravação). As partes foram descartadas: libere espaço e reenvie o arquivo.', array( 'status' => 500 ) );
		}
		flock( $trava, LOCK_EX );
		$resultado = self::montar_com_trava( $caminho, $sha, $tamanho, $partes, $dir, $base );
		if ( ! is_dir( $dir ) && file_exists( $dir . '.lock' ) ) {
			unlink( $dir . '.lock' ); // A montagem terminou (bem ou mal): a trava não serve mais.
		}
		flock( $trava, LOCK_UN );
		fclose( $trava );
		return $resultado;
	}

	/**
	 * Parte de montar() que roda com a trava da montagem.
	 *
	 * @param string $caminho Caminho relativo.
	 * @param string $sha     sha256 esperado.
	 * @param int    $tamanho Tamanho esperado.
	 * @param int    $partes  Número de partes.
	 * @param string $dir     Pasta temporária das partes.
	 * @param string $base    Pasta base.
	 * @return true|WP_Error
	 */
	private static function montar_com_trava( $caminho, $sha, $tamanho, $partes, $dir, $base ) {
		$no_disco = self::partes_no_disco( $dir );
		if ( count( $no_disco ) < $partes ) {
			// Outro pedido montou primeiro (as partes já foram embora): vale o que está no manifesto.
			$m = self::ler_manifesto( true );
			if ( isset( $m['arquivos'][ $caminho ] ) && $m['arquivos'][ $caminho ]['sha256'] === $sha ) {
				return true;
			}
			return new WP_Error( 'stn_partes_faltando', 'Faltam partes; reenvie o arquivo.', array( 'status' => 409 ) );
		}
		$falta = self::sem_espaco( $tamanho + self::MARGEM_DISCO, 'montar o arquivo' );
		if ( null !== $falta ) {
			self::apagar_pasta( $dir ); // Devolve o espaço das partes: o envio seguinte recomeça do zero.
			return $falta;
		}
		$montagem = $dir . '/montagem.tmp';
		$saida    = fopen( $montagem, 'wb' );
		$ok       = false !== $saida;
		for ( $i = 0; $i < $partes && $ok; $i++ ) {
			$entrada = fopen( $dir . '/' . $i . '.parte', 'rb' );
			$ok      = false !== $entrada && false !== stream_copy_to_stream( $entrada, $saida );
			if ( false !== $entrada ) {
				fclose( $entrada );
			}
		}
		if ( false !== $saida ) {
			$ok = fclose( $saida ) && $ok;
		}
		clearstatcache( true, $montagem );
		if ( ! $ok ) {
			// Quase sempre é espaço (disco cheio ou cota da assinatura, que o disk_free_space não vê). As partes
			// saem, para devolver o espaço, e o código diz ao cliente que o arquivo tem de ir inteiro de novo.
			self::apagar_pasta( $dir );
			return new WP_Error( 'stn_montagem', 'Falha ao juntar as partes (disco cheio, cota da hospedagem esgotada ou pasta sem permissão de gravação). As partes foram descartadas: libere espaço e reenvie o arquivo.', array( 'status' => 500 ) );
		}
		$tamanho_real = (int) filesize( $montagem );
		if ( $tamanho_real !== $tamanho ) {
			self::apagar_pasta( $dir );
			return new WP_Error( 'stn_tamanho_divergente', sprintf( 'O arquivo montado tem %d bytes; o esperado era %d. As partes foram descartadas.', $tamanho_real, $tamanho ), array( 'status' => 400 ) );
		}
		$sha_real = hash_file( 'sha256', $montagem );
		if ( $sha_real !== $sha ) {
			self::apagar_pasta( $dir );
			return new WP_Error( 'stn_sha256_divergente', 'O sha256 do arquivo montado (' . $sha_real . ') não confere com o enviado. As partes foram descartadas.', array( 'status' => 400 ) );
		}

		// A troca do arquivo (rename) e o registro no manifesto acontecem juntos, com a trava do manifesto: com
		// dois envios do mesmo caminho, o disco e o manifesto ficam com o mesmo vencedor. A pasta de destino
		// também é criada com a trava, para a remoção (que apaga pastas vazias com ela) não a levar antes.
		$destino = $base . '/' . $caminho . self::SUFIXO;
		$erro    = null;
		$gravado = self::mudar_manifesto(
			function ( $m ) use ( $caminho, $tamanho, $sha, $montagem, $destino, $base, &$erro ) {
				$base_real  = realpath( $base );
				$pasta_real = wp_mkdir_p( dirname( $destino ) ) ? realpath( dirname( $destino ) ) : false;
				if ( false === $base_real || false === $pasta_real || ( $pasta_real !== $base_real && 0 !== strpos( $pasta_real, $base_real . '/' ) ) ) {
					$erro = new WP_Error( 'stn_conflito', 'Não foi possível criar a pasta de destino (há um arquivo com o nome de uma pasta do caminho?).', array( 'status' => 409 ) );
					return null;
				}
				if ( is_dir( $destino ) || ! rename( $montagem, $destino ) ) {
					$erro = new WP_Error( 'stn_conflito', 'Não foi possível gravar o arquivo no destino (há uma pasta com esse nome?).', array( 'status' => 409 ) );
					return null;
				}
				chmod( $destino, 0644 );
				$m['arquivos'][ $caminho ] = array(
					'tamanho' => $tamanho,
					'sha256'  => $sha,
				);
				return $m;
			}
		);
		self::apagar_pasta( $dir );
		return null !== $erro ? $erro : $gravado;
	}

	/**
	 * Apaga uma pasta temporária de partes (só arquivos soltos dentro dela).
	 *
	 * @param string $dir Pasta.
	 */
	private static function apagar_pasta( $dir ) {
		$nomes = is_dir( $dir ) ? scandir( $dir ) : false;
		foreach ( is_array( $nomes ) ? $nomes : array() as $nome ) {
			if ( '.' !== $nome && '..' !== $nome && is_file( $dir . '/' . $nome ) ) {
				unlink( $dir . '/' . $nome );
			}
		}
		if ( is_dir( $dir ) ) {
			rmdir( $dir );
		}
	}

	/** Apaga partes abandonadas (sem movimento há mais de um dia) e travas antigas. */
	private static function limpar_partes_velhas() {
		$raiz  = self::pasta_base() . '/' . self::PASTA_PARTES;
		$nomes = is_dir( $raiz ) ? scandir( $raiz ) : false;
		$prazo = time() - self::PRAZO_PARTES;
		foreach ( is_array( $nomes ) ? $nomes : array() as $nome ) {
			$p = $raiz . '/' . $nome;
			if ( ! preg_match( '#\A[0-9a-f]{32}(\.lock)?\z#', $nome ) || filemtime( $p ) >= $prazo ) {
				continue;
			}
			if ( is_dir( $p ) ) {
				self::apagar_pasta( $p );
			} elseif ( is_file( $p ) ) {
				unlink( $p );
			}
		}
	}

	/**
	 * POST /remover: apaga arquivos da seção e tira-os do manifesto.
	 *
	 * @param WP_REST_Request $pedido Pedido com JSON {"caminhos": [...]}.
	 * @return array|WP_Error
	 */
	public static function rest_remover( $pedido ) {
		$dados = $pedido->get_json_params();
		if ( ! is_array( $dados ) ) {
			$dados = json_decode( (string) $pedido->get_body(), true );
		}
		if ( ! is_array( $dados ) || ! isset( $dados['caminhos'] ) || ! is_array( $dados['caminhos'] ) ) {
			return new WP_Error( 'stn_parametro_invalido', 'Envie JSON {"caminhos": ["...", ...]}.', array( 'status' => 400 ) );
		}
		if ( count( array_filter( $dados['caminhos'], 'is_string' ) ) !== count( $dados['caminhos'] ) ) {
			return new WP_Error( 'stn_caminho_invalido', 'Todo caminho tem de ser texto.', array( 'status' => 400 ) );
		}
		$caminhos = array_values( array_unique( $dados['caminhos'] ) );
		if ( count( $caminhos ) > self::MAX_REMOVER ) {
			return new WP_Error( 'stn_parametro_invalido', 'No máximo ' . self::MAX_REMOVER . ' caminhos por pedido.', array( 'status' => 400 ) );
		}
		foreach ( $caminhos as $c ) {
			$valido = self::validar_caminho( $c );
			if ( is_wp_error( $valido ) ) {
				$valido->add_data(
					array(
						'status'  => 400,
						'caminho' => $c,
					)
				);
				return $valido;
			}
		}
		$base = self::pasta_base();
		if ( ! is_dir( $base ) ) {
			return array( 'removidos' => array() );
		}
		$removidos = array();
		$gravado   = self::mudar_manifesto(
			function ( $m ) use ( $caminhos, $base, &$removidos ) {
				foreach ( $caminhos as $c ) {
					$existia = isset( $m['arquivos'][ $c ] );
					unset( $m['arquivos'][ $c ] );
					$real = self::arquivo_existente( $c );
					if ( null !== $real && unlink( $real ) ) {
						$existia = true;
						self::apagar_pastas_vazias( dirname( $real ), $base );
					}
					if ( $existia ) {
						$removidos[] = $c;
					}
				}
				return $m;
			}
		);
		if ( is_wp_error( $gravado ) ) {
			return $gravado;
		}
		return array( 'removidos' => $removidos );
	}

	/**
	 * Sobe a partir de uma pasta apagando as que ficaram vazias, sem nunca passar da pasta base.
	 *
	 * @param string $pasta Pasta inicial.
	 * @param string $base  Pasta base.
	 */
	private static function apagar_pastas_vazias( $pasta, $base ) {
		$base_real = realpath( $base );
		while ( false !== $base_real && 0 === strpos( $pasta, $base_real . '/' ) ) {
			$nomes = scandir( $pasta );
			if ( ! is_array( $nomes ) || count( $nomes ) > 2 || ! rmdir( $pasta ) ) {
				break;
			}
			$pasta = dirname( $pasta );
		}
	}

	/* ------------------------------------------------------------------ painel */

	/** Ferramentas > Newsletter Space Today. */
	public static function menu_admin() {
		add_management_page( 'Newsletter Space Today', 'Newsletter Space Today', 'manage_options', self::PASTA, array( __CLASS__, 'pagina_admin' ) );
	}

	/**
	 * Links na lista de plugins.
	 *
	 * @param string[] $links Links.
	 * @return string[]
	 */
	public static function links_do_plugin( $links ) {
		array_unshift( $links, '<a href="' . esc_url( self::url_publica() ) . '">Ver a newsletter</a>' );
		$links[] = '<a href="' . esc_url( admin_url( 'tools.php?page=' . self::PASTA ) ) . '">Estado</a>';
		return $links;
	}

	/** Página simples de estado. */
	public static function pagina_admin() {
		if ( ! current_user_can( 'manage_options' ) ) {
			return;
		}
		$m        = self::ler_manifesto();
		$arquivos = self::arquivos_no_disco( $m ); // O que está mesmo publicado (no disco, com o sufixo).
		$n        = count( $arquivos );
		$bytes    = 0;
		$paginas  = 0;
		foreach ( $arquivos as $c => $info ) {
			$bytes += $info['tamanho'];
			if ( '.html' === substr( $c, -5 ) ) {
				++$paginas;
			}
		}
		$quando = 'nunca';
		if ( $m['atualizado_em'] ) {
			$t = strtotime( $m['atualizado_em'] );
			if ( false !== $t ) {
				$quando = wp_date( get_option( 'date_format' ) . ' H:i', $t );
			}
		}
		$avisos = array();
		if ( '' === (string) get_option( 'permalink_structure' ) ) {
			$avisos[] = 'Os links permanentes estão desligados (Configurações > Links permanentes): a seção só funciona com eles ligados.';
		}
		if ( get_page_by_path( self::SECAO ) ) {
			$avisos[] = 'Há uma página com o endereço /' . self::SECAO . '/ (de antes do plugin); ela fica escondida pela seção da newsletter. Posts, páginas e anexos novos não recebem mais esse endereço.';
		}
		$base = self::pasta_base();
		if ( ( is_dir( $base ) && ! wp_is_writable( $base ) ) || ( ! is_dir( $base ) && ! wp_is_writable( dirname( $base ) ) ) ) {
			$avisos[] = 'A pasta de arquivos não aceita gravação: o envio vai falhar até as permissões serem corrigidas.';
		}
		$url = self::url_publica();
		echo '<div class="wrap"><h1>Newsletter Space Today</h1>';
		foreach ( $avisos as $aviso ) {
			echo '<div class="notice notice-warning inline"><p>' . esc_html( $aviso ) . '</p></div>';
		}
		if ( 0 === $n ) {
			echo '<div class="notice notice-info inline"><p>Nenhum arquivo enviado ainda.</p></div>';
		}
		echo '<table class="widefat striped" style="max-width:52em;margin-top:1em"><tbody>';
		echo '<tr><th scope="row">Endereço</th><td><a href="' . esc_url( $url ) . '">' . esc_html( $url ) . '</a></td></tr>';
		echo '<tr><th scope="row">Arquivos</th><td>' . esc_html( number_format_i18n( $n ) . ' (' . number_format_i18n( $paginas ) . ' páginas), ' . size_format( $bytes, 1 ) ) . '</td></tr>';
		echo '<tr><th scope="row">Última atualização</th><td>' . esc_html( $quando ) . '</td></tr>';
		echo '<tr><th scope="row">Pasta</th><td><code>' . esc_html( str_replace( wp_normalize_path( ABSPATH ), '', wp_normalize_path( $base ) ) ) . '/</code></td></tr>';
		echo '<tr><th scope="row">API de envio</th><td><code>' . esc_html( rest_url( self::NAMESPACE_REST . '/' ) ) . '</code></td></tr>';
		echo '<tr><th scope="row">Versão do plugin</th><td>' . esc_html( self::VERSAO ) . '</td></tr>';
		$teto = self::limite_total();
		echo '<tr><th scope="row">Teto de espaço</th><td>' . esc_html( $teto > 0 ? size_format( $teto, 1 ) . ' (SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL)' : 'nenhum (o espaço é o da hospedagem)' ) . '</td></tr>';
		echo '</tbody></table>';
		echo '<p>Os arquivos chegam pelo programa de envio da newsletter, autenticado com uma senha de aplicativo de um administrador (Usuários &gt; Perfil &gt; Senhas de aplicativo). Desativar ou desinstalar o plugin não apaga os arquivos.</p>';
		echo '</div>';
	}
}

register_activation_hook( __FILE__, array( 'Space_Today_Newsletter', 'ativar' ) );
register_deactivation_hook( __FILE__, array( 'Space_Today_Newsletter', 'desativar' ) );
Space_Today_Newsletter::iniciar();
