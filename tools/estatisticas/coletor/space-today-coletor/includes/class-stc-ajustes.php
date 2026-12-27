<?php
/**
 * Configurações > Space Today Coletor: chave, regras de conversão, estado da coleta e privacidade.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Ajustes {

	const PAGINA = 'space-today-coletor';

	/** Chave recém-criada. Vive só neste pedido; no banco fica apenas o SHA-256. */
	private static $chave = '';

	private static $avisos = array();

	public static function menu() {
		$gancho = add_options_page( 'Space Today Coletor', 'Space Today Coletor', 'manage_options', self::PAGINA, array( __CLASS__, 'tela' ) );
		if ( $gancho ) {
			add_action( 'load-' . $gancho, array( __CLASS__, 'processar' ) );
		}
	}

	/** Roda antes de qualquer saída: a chave precisa sair com no-store e sem redirecionamento. */
	public static function processar() {
		if ( ! current_user_can( 'manage_options' ) ) {
			return;
		}
		nocache_headers();
		header( 'Cache-Control: no-store, private' );
		if ( empty( $_POST['stc_acao'] ) ) {
			return;
		}
		check_admin_referer( 'stc_ajustes', 'stc_nonce' );
		$acao = sanitize_key( wp_unslash( $_POST['stc_acao'] ) );
		if ( 'gerar' === $acao ) {
			$vista = isset( $_POST['stc_anterior'] ) ? sanitize_text_field( wp_unslash( $_POST['stc_anterior'] ) ) : '';
			self::gerar( $vista );
		} elseif ( 'revogar' === $acao ) {
			delete_option( 'stc_chave_hash' );
			delete_option( 'stc_chave_criada' );
			self::$avisos[] = array( 'success', 'Chave revogada. O painel deixa de receber números até você gerar outra.' );
		} elseif ( 'regras' === $acao ) {
			$enviadas = isset( $_POST['stc_regra'] ) && is_array( $_POST['stc_regra'] ) ? wp_unslash( $_POST['stc_regra'] ) : array(); // phpcs:ignore WordPress.Security.ValidatedSanitizedInput -- limpo em validar_regras.
			self::salvar_regras( $enviadas );
		} elseif ( 'vivo' === $acao ) {
			$s = array();
			foreach ( array( 'stc_senha', 'stc_senha2' ) as $campo ) {
				$s[] = isset( $_POST[ $campo ] ) && is_string( $_POST[ $campo ] ) ? wp_unslash( $_POST[ $campo ] ) : ''; // phpcs:ignore WordPress.Security.ValidatedSanitizedInput -- senha não se limpa: vai direto para o hash.
			}
			$erro           = STC_Vivo::definir_senha( $s[0], $s[1] );
			self::$avisos[] = '' === $erro ? array( 'success', 'Senha salva. A página ao vivo está ligada, e quem estava nela precisa entrar de novo.' ) : array( 'error', $erro );
		} elseif ( 'vivo_desligar' === $acao ) {
			delete_option( 'stc_vivo_senha' );
			self::$avisos[] = array( 'success', 'Página ao vivo desligada.' );
		}
	}

	/** @param string $vista Data da chave que a tela mostrava. Recarregar a página não pode trocar a chave de novo. */
	private static function gerar( $vista ) {
		if ( (string) get_option( 'stc_chave_criada', '' ) !== $vista ) {
			self::$avisos[] = array( 'warning', 'A chave já tinha sido trocada, e nada mudou agora. Se você não a copiou, gere outra.' );
			return;
		}
		self::$chave = bin2hex( random_bytes( 32 ) );
		update_option( 'stc_chave_hash', hash( 'sha256', self::$chave ), false );
		update_option( 'stc_chave_criada', STC_Banco::local( time() )->format( DATE_ATOM ), false );
	}

	/* ---------- Regras ---------- */

	private static function salvar_regras( array $enviadas ) {
		list( $regras, $erros ) = self::validar_regras( $enviadas );
		foreach ( $erros as $erro ) {
			self::$avisos[] = array( 'error', $erro );
		}
		if ( $erros ) {
			return;
		}
		update_option( 'stc_regras', $regras );
		STC_Leitura::esquecer();
		self::$avisos[] = array( 'success', 'Regras salvas. Elas valem para as visitas daqui em diante.' );
	}

	/** @return array array( regras, erros ) */
	public static function validar_regras( array $enviadas ) {
		$antigas = array_column( STC_Banco::regras_do_dono(), null, 'id' );
		$proximo = self::proximo_id( array_keys( $antigas ) );
		$regras  = array();
		$erros   = array();
		foreach ( $enviadas as $e ) {
			if ( ! is_array( $e ) || ! empty( $e['remover'] ) ) {
				continue;
			}
			$c = array();
			foreach ( array( 'id', 'nome', 'tipo', 'modo', 'padrao' ) as $campo ) {
				$c[ $campo ] = isset( $e[ $campo ] ) && is_string( $e[ $campo ] ) ? sanitize_text_field( $e[ $campo ] ) : '';
			}
			if ( '' === $c['nome'] && '' === $c['padrao'] ) {
				continue;
			}
			$nome = STC_Classifica::texto( $c['nome'], 80 );
			$tipo = in_array( $c['tipo'], STC_Banco::TIPOS_CONVERSAO, true ) ? $c['tipo'] : '';
			$modo = in_array( $c['modo'], array( 'clique', 'pagina' ), true ) ? $c['modo'] : '';
			$pad  = '' !== $modo ? self::padrao( $c['padrao'], $modo ) : '';
			if ( '' === $nome || '' === $tipo || '' === $pad ) {
				$erros[] = sprintf( 'Regra "%s" não foi aceita: preencha nome, tipo e endereço. Em página, use um caminho como /obrigado/ (a página inicial não serve).', '' !== $nome ? $nome : $c['padrao'] );
				continue;
			}
			$id = (int) $c['id'];
			// Trocar o tipo cria outra regra: o passado continua contado no tipo antigo.
			if ( ! isset( $antigas[ $id ] ) || $antigas[ $id ]['tipo'] !== $tipo ) {
				$id = $proximo++;
			}
			$regras[] = array( 'id' => $id, 'nome' => $nome, 'tipo' => $tipo, 'modo' => $modo, 'padrao' => $pad );
		}
		if ( count( $regras ) > 20 ) {
			$erros[] = 'O limite é de 20 regras.';
		}
		return array( $regras, $erros );
	}

	/** Número nunca usado, nem por regra já removida que tenha deixado contagem. */
	private static function proximo_id( array $ids ) {
		global $wpdb;
		$ids[] = 100;
		$ids[] = (int) $wpdb->get_var( 'SELECT MAX(item) FROM ' . STC_Banco::t( 'diario' ) . ' WHERE dim=20' );
		$ids[] = (int) $wpdb->get_var( 'SELECT MAX(regra) FROM ' . STC_Banco::t( 'eventos' ) );
		return max( $ids ) + 1;
	}

	/** Aceita o endereço colado inteiro. Devolve "host/caminho" (clique) ou "/caminho" (página). */
	private static function padrao( $texto, $modo ) {
		$texto = trim( preg_replace( '~[?#].*$~', '', $texto ) );
		$tem   = preg_match( '~^https?://~i', $texto );
		if ( 'pagina' === $modo ) {
			$caminho = $tem ? (string) wp_parse_url( $texto, PHP_URL_PATH ) : $texto;
			$caminho = '/' . ltrim( $caminho, '/' );
			return '/' === $caminho ? '' : STC_Banco::corta( $caminho, 200 );
		}
		$partes = explode( '/', preg_replace( '~^https?://~i', '', $texto ), 2 );
		$host   = STC_Classifica::sem_www( $partes[0] );
		if ( ! preg_match( '~^[a-z0-9\-]+(\.[a-z0-9\-]+)+$~D', $host ) ) {
			return '';
		}
		return STC_Banco::corta( $host . ( ! empty( $partes[1] ) ? '/' . $partes[1] : '' ), 200 );
	}

	/* ---------- Tela ---------- */

	public static function tela() {
		if ( ! current_user_can( 'manage_options' ) ) {
			return;
		}
		echo '<div class="wrap"><h1>Space Today Coletor</h1>';
		echo '<p>Este plugin só coleta e soma. Os gráficos ficam no seu painel privado, fora do WordPress.</p>';
		foreach ( self::$avisos as $a ) {
			printf( '<div class="notice notice-%s"><p>%s</p></div>', esc_attr( $a[0] ), esc_html( $a[1] ) );
		}
		self::bloco_vivo();
		self::bloco_chave();
		self::bloco_regras();
		self::bloco_estado();
		self::bloco_privacidade();
		echo '</div>';
	}

	private static function abrir( $acao ) {
		echo '<form method="post" action="' . esc_url( admin_url( 'options-general.php?page=' . self::PAGINA ) ) . '">';
		wp_nonce_field( 'stc_ajustes', 'stc_nonce' );
		echo '<input type="hidden" name="stc_acao" value="' . esc_attr( $acao ) . '">';
	}

	private static function bloco_vivo() {
		$ligada = STC_Vivo::ligada();
		echo '<h2>Página ao vivo</h2>';
		echo '<p>Mostra quem está no site agora, quase em tempo real, fora do WordPress e só com senha. ';
		if ( $ligada ) {
			echo 'Está ligada em <a href="' . esc_url( STC_Vivo::url() ) . '" target="_blank" rel="noopener">' . esc_html( STC_Vivo::url() ) . '</a></p>';
		} else {
			echo 'Está desligada: escolha uma senha para ligar.</p>';
		}
		self::abrir( 'vivo' );
		echo '<p><label for="stc-senha">' . ( $ligada ? 'Nova senha' : 'Senha' ) . ' (12 caracteres ou mais; não repita a do WordPress)</label><br><input id="stc-senha" name="stc_senha" type="password" class="regular-text" minlength="12" maxlength="72" required autocomplete="new-password"></p>';
		echo '<p><label for="stc-senha2">Repita a senha</label><br><input id="stc-senha2" name="stc_senha2" type="password" class="regular-text" minlength="12" maxlength="72" required autocomplete="new-password"></p>';
		echo '<p><button class="button button-primary">' . ( $ligada ? 'Trocar senha' : 'Salvar senha e ligar' ) . '</button></p></form>';
		if ( $ligada ) {
			self::abrir( 'vivo_desligar' );
			echo '<p><button class="button">Desligar página ao vivo</button></p></form>';
		}
	}

	private static function bloco_chave() {
		$criada = (string) get_option( 'stc_chave_criada', '' );
		$tem    = '' !== (string) get_option( 'stc_chave_hash', '' );
		echo '<h2>Chave de leitura</h2>';
		if ( '' !== self::$chave ) {
			echo '<div class="notice notice-warning inline"><p><strong>Copie agora: esta chave não será mostrada de novo.</strong></p>';
			echo '<p><label for="stc-chave">Chave</label><br><input id="stc-chave" type="text" readonly class="large-text code" autocomplete="off" onfocus="this.select()" value="' . esc_attr( self::$chave ) . '"></p>';
			echo '<p>Cadastre-a no ambiente do Claude, como segredo de rede deste site, no cabeçalho <code>X-Spacetoday-Token</code>. Não a cole em conversa, e-mail nem no painel.</p></div>';
		}
		echo '<p>' . ( $tem ? 'Chave ativa, criada em ' . esc_html( self::data( $criada ) ) . '.' : 'Nenhuma chave ativa. O painel ainda não consegue ler os números.' ) . '</p>';

		self::abrir( 'gerar' );
		echo '<input type="hidden" name="stc_anterior" value="' . esc_attr( $criada ) . '">';
		echo '<p><button class="button button-primary">Gerar chave</button> ' . ( $tem ? 'A chave atual deixa de funcionar na mesma hora.' : '' ) . '</p></form>';
		if ( $tem ) {
			self::abrir( 'revogar' );
			echo '<p><button class="button">Revogar chave</button></p></form>';
		}
	}

	private static function bloco_regras() {
		echo '<h2>Regras de conversão</h2>';
		echo '<p>Dizem o que conta como ação de receita. Valem para as visitas daqui em diante, não para o passado. <strong>Clique não é venda:</strong> só uma página de obrigado mostra que a ação foi concluída. Meça cada ação de um jeito só: marcar o formulário e também criar regra para a página de obrigado conta a mesma inscrição duas vezes.</p>';
		self::abrir( 'regras' );
		echo '<div style="overflow-x:auto"><table class="widefat striped"><thead><tr><th scope="col">Nome</th><th scope="col">Tipo</th><th scope="col">Quando conta</th><th scope="col">Endereço começa com</th><th scope="col">Remover</th></tr></thead><tbody>';
		$regras = STC_Banco::regras_do_dono();
		for ( $i = 0, $n = min( 20, count( $regras ) + 3 ); $i < $n; $i++ ) {
			self::linha_regra( $i, isset( $regras[ $i ] ) ? $regras[ $i ] : null );
		}
		echo '</tbody></table></div><p><button class="button button-primary">Salvar regras</button> Linhas vazias são ignoradas; salve para ganhar mais linhas.</p></form>';
		echo '<p>Para marcar um botão ou formulário direto na página, sem regra, use o atributo com um dos quatro tipos (assinatura, afiliado, patrocinador, newsletter):</p>';
		echo '<pre style="white-space:pre-wrap;overflow-wrap:anywhere"><code>' . esc_html( '<a href="https://exemplo.com/assine" data-st-evento="assinatura">Assine</a>' ) . '</code></pre>';
	}

	private static function linha_regra( $i, $regra ) {
		$r    = $regra ? $regra : array( 'id' => '', 'nome' => '', 'tipo' => 'assinatura', 'modo' => 'clique', 'padrao' => '' );
		$base = 'stc_regra[' . (int) $i . ']';
		echo '<tr><td><input type="hidden" name="' . esc_attr( $base . '[id]' ) . '" value="' . esc_attr( $r['id'] ) . '">';
		echo '<input type="text" maxlength="80" aria-label="Nome" name="' . esc_attr( $base . '[nome]' ) . '" value="' . esc_attr( $r['nome'] ) . '"></td><td>';
		self::escolha( $base . '[tipo]', 'Tipo', array_combine( STC_Banco::TIPOS_CONVERSAO, array_map( 'ucfirst', STC_Banco::TIPOS_CONVERSAO ) ), $r['tipo'] );
		echo '</td><td>';
		self::escolha( $base . '[modo]', 'Quando conta', array( 'clique' => 'Clique em link para outro site', 'pagina' => 'Visita a uma página daqui' ), $r['modo'] );
		echo '</td><td><input type="text" class="regular-text code" maxlength="200" aria-label="Endereço" placeholder="exemplo.com/loja ou /obrigado/" name="' . esc_attr( $base . '[padrao]' ) . '" value="' . esc_attr( $r['padrao'] ) . '"></td><td>';
		if ( $regra ) {
			echo '<input type="checkbox" aria-label="Remover" name="' . esc_attr( $base . '[remover]' ) . '" value="1">';
		}
		echo '</td></tr>';
	}

	private static function escolha( $nome, $rotulo, array $opcoes, $atual ) {
		echo '<select aria-label="' . esc_attr( $rotulo ) . '" name="' . esc_attr( $nome ) . '">';
		foreach ( $opcoes as $valor => $texto ) {
			echo '<option value="' . esc_attr( $valor ) . '"' . selected( $atual, $valor, false ) . '>' . esc_html( $texto ) . '</option>';
		}
		echo '</select>';
	}

	private static function bloco_estado() {
		global $wpdb;
		echo '<h2>Estado da coleta</h2>';
		$antes = $wpdb->suppress_errors( true );
		try {
			$c = STC_Leitura::estado( wp_unslash( $_SERVER ) )['coletor'];
		} catch ( Throwable $e ) {
			echo '<p>Não foi possível ler as tabelas do plugin. Desative e ative o plugin para refazê-las.</p>';
			return;
		} finally {
			$wpdb->suppress_errors( $antes );
		}
		$descartes = array();
		$nomes     = array( 'robo' => 'robôs', 'limite' => 'excesso', 'assinatura' => 'página não reconhecida', 'origem' => 'outro site', 'admin' => 'equipe', 'teto' => 'teto de itens novos', 'invalido' => 'formato inválido' );
		foreach ( $c['descartes_7d'] as $motivo => $n ) {
			$descartes[] = $nomes[ $motivo ] . ': ' . number_format_i18n( $n );
		}
		$cron   = array( 'ok' => 'Funcionando', 'atrasado' => 'Atrasado. A leitura do painel também faz a soma.', 'desligado' => 'Desligado no WordPress. A leitura do painel também faz a soma.' );
		$linhas = array(
			'Última visita registrada'       => self::data( $c['ultima_coleta'] ),
			'Última soma'                    => self::data( $c['ultima_agregacao'] ),
			'Fechado até'                    => $c['fechado_ate'] ? implode( '/', array_reverse( explode( '-', $c['fechado_ate'] ) ) ) : 'Nenhum dia ainda',
			'Dias aguardando'                => number_format_i18n( $c['dias_pendentes'] ),
			'Descartes nos últimos 7 dias'   => implode( '; ', $descartes ),
			'CDN'                            => array( 'cloudflare' => 'Cloudflare', 'outra' => 'Outra, não reconhecida', 'nenhuma' => 'Nenhuma detectada' )[ $c['cdn'] ],
			'Endereço real do leitor em uso' => $c['ip_real'] ? 'Sim' : 'Não: visitantes diferentes podem ser contados como um só. Veja o LEIAME.',
			'Tarefa de hora em hora'         => $cron[ $c['cron'] ],
			'Fuso horário do site'           => self::fuso(),
			'HTTPS'                          => STC_Rotas::https() ? 'Sim' : 'Não: a leitura pelo painel será recusada',
		);
		echo '<table class="widefat striped"><tbody>';
		foreach ( $linhas as $rotulo => $valor ) {
			echo '<tr><th scope="row">' . esc_html( $rotulo ) . '</th><td>' . esc_html( $valor ) . '</td></tr>';
		}
		echo '</tbody></table>';
	}

	/** O dia das estatísticas vira à meia-noite deste fuso. */
	private static function fuso() {
		$hora = STC_Banco::local( time() )->format( 'H:i' );
		$nome = wp_timezone_string();
		return in_array( $nome, array( 'UTC', '+00:00' ), true )
			? 'UTC, agora ' . $hora . '. Escolha São Paulo em Configurações > Geral antes de começar: em UTC o dia vira às 21h de Brasília.'
			: $nome . ', agora ' . $hora;
	}

	private static function data( $iso ) {
		return $iso ? STC_Banco::local( strtotime( $iso ) )->format( 'd/m/Y H:i' ) : 'Ainda não houve';
	}

	private static function bloco_privacidade() {
		echo '<h2>Privacidade</h2>';
		echo '<p>Texto sugerido para a sua política de privacidade. Preencha os colchetes e, de preferência, peça revisão jurídica. O atalho <code>[spacetoday_nao_contar]</code> cria o link "Não contar minhas visitas".</p>';
		echo '<textarea readonly rows="12" class="large-text" aria-label="Texto sugerido para a política de privacidade" onfocus="this.select()">' . esc_textarea( self::TEXTO_PRIVACIDADE ) . '</textarea>';
		echo '<p>As cópias de segurança do banco podem guardar a chave aleatória do dia e registros detalhados de até 7 dias. Se puder, deixe de fora da cópia as tabelas terminadas em <code>stc_sais</code>, <code>stc_vistas</code> e <code>stc_eventos</code>. O registro binário do MySQL, quando a hospedagem o liga, também guarda por alguns dias o que passou por essas tabelas.</p>';
		echo '<p><strong>Desinstalar o plugin apaga definitivamente todas as estatísticas guardadas no site.</strong> Desativar não apaga nada.</p>';
	}

	const TEXTO_PRIVACIDADE = 'Estatísticas de audiência. O Space Today mede a audiência com uma ferramenta própria, instalada no nosso site, para saber quais conteúdos são lidos, de onde vêm as visitas, corrigir erros e avaliar o resultado de assinaturas, parcerias e newsletter. Essa medição não usa cookies e não grava o seu endereço IP. A cada visita, o IP e a identificação do navegador são usados por um instante para gerar um código que muda todos os dias, com uma chave aleatória apagada em até 24 horas; ele serve para não contar a mesma pessoa duas vezes no mesmo dia e não permite acompanhar você de um dia para outro. Registramos dados como página visitada, site de origem, tipo de aparelho e navegador, tempo de leitura, rolagem, buscas feitas no site e cliques em links. Os registros detalhados são apagados em até [7] dias; depois ficam apenas totais estatísticos, por até [25] meses; textos raros, como uma busca feita por poucas pessoas, são eliminados desses totais depois de 28 dias sem uso. Somente totais, sem registro individual de visitantes, são enviados ao nosso painel privado, hospedado por um fornecedor que pode estar fora do Brasil. Não usamos essa medição para criar perfis nem para direcionar anúncios. A base legal é o legítimo interesse (art. 7º, IX, da LGPD). Você pode se opor ativando o sinal Global Privacy Control no navegador ou clicando em [Não contar minhas visitas]; essa escolha fica guardada no seu aparelho. Dúvidas e pedidos sobre seus dados: [e-mail de privacidade]. Este trecho trata apenas da nossa medição de audiência: a hospedagem pode manter registros técnicos de acesso, inclusive IP, por segurança e obrigação legal, e serviços de terceiros presentes no site, como vídeos e anúncios, seguem as regras descritas em [seção de cookies e terceiros].';
}
