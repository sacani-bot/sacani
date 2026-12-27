<?php
/**
 * Classificação de navegador, aparelho e origem, e limpeza de texto livre. Só funções puras.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

class STC_Classifica {

	const CANAIS = array(
		1 => 'direto',
		2 => 'busca',
		3 => 'youtube',
		4 => 'redes',
		5 => 'ia',
		6 => 'newsletter',
		7 => 'indicacao',
		8 => 'campanha',
		// Visita que recomeça por um link do próprio site: virada do dia, pausa longa, troca de rede.
		9 => 'retomada',
	);

	const APARELHOS = array(
		1 => 'celular',
		2 => 'computador',
		3 => 'tablet',
	);

	const NAVEGADORES = array(
		1 => 'Chrome',
		2 => 'Safari',
		3 => 'Firefox',
		4 => 'Edge',
		5 => 'Samsung Internet',
		6 => 'Opera',
		7 => 'Navegador de aplicativo',
		8 => 'Outro',
	);

	/**
	 * Hosts conhecidos: canal, nome, domínios e apelidos usados em utm_source.
	 * Domínio terminado em ".*" aceita qualquer terminação de país. A ordem importa:
	 * gemini e mail.google.com vêm antes de google.*.
	 */
	const HOSTS = array(
		array( 5, 'ChatGPT', array( 'chatgpt.com', 'chat.openai.com' ), array( 'chatgpt', 'openai' ) ),
		array( 5, 'Claude', array( 'claude.ai' ), array( 'claude' ) ),
		array( 5, 'Gemini', array( 'gemini.google.com' ), array( 'gemini' ) ),
		array( 5, 'Perplexity', array( 'perplexity.ai' ), array( 'perplexity' ) ),
		array( 5, 'Copilot', array( 'copilot.microsoft.com' ), array( 'copilot' ) ),
		array( 5, 'DeepSeek', array( 'deepseek.com' ), array( 'deepseek' ) ),
		array( 5, 'Grok', array( 'grok.com' ), array( 'grok' ) ),
		array( 6, 'Substack', array( 'substack.com' ), array( 'substack' ) ),
		array( 6, 'Gmail', array( 'mail.google.com' ), array( 'gmail' ) ),
		array( 6, 'Outlook', array( 'outlook.live.com' ), array( 'outlook' ) ),
		array( 2, 'Google', array( 'google.*', 'com.google.android.googlequicksearchbox' ), array( 'google' ) ),
		array( 2, 'Bing', array( 'bing.com' ), array( 'bing' ) ),
		array( 2, 'DuckDuckGo', array( 'duckduckgo.com' ), array( 'duckduckgo' ) ),
		array( 2, 'Yahoo', array( 'yahoo.*' ), array( 'yahoo' ) ),
		array( 2, 'Ecosia', array( 'ecosia.org' ), array( 'ecosia' ) ),
		array( 2, 'Brave', array( 'search.brave.com' ), array( 'brave' ) ),
		array( 2, 'Yandex', array( 'yandex.*' ), array( 'yandex' ) ),
		array( 3, 'YouTube', array( 'youtube.com', 'youtu.be' ), array( 'youtube', 'yt' ) ),
		array( 4, 'Facebook', array( 'facebook.com', 'fb.com', 'fb.me' ), array( 'facebook', 'fb' ) ),
		array( 4, 'Instagram', array( 'instagram.com' ), array( 'instagram', 'ig' ) ),
		array( 4, 'Threads', array( 'threads.net', 'threads.com' ), array( 'threads' ) ),
		array( 4, 'X', array( 'x.com', 'twitter.com', 't.co' ), array( 'x', 'twitter' ) ),
		array( 4, 'TikTok', array( 'tiktok.com' ), array( 'tiktok' ) ),
		array( 4, 'LinkedIn', array( 'linkedin.com', 'lnkd.in' ), array( 'linkedin' ) ),
		array( 4, 'Reddit', array( 'reddit.com' ), array( 'reddit' ) ),
		array( 4, 'Pinterest', array( 'pinterest.*', 'pin.it' ), array( 'pinterest' ) ),
		array( 4, 'WhatsApp', array( 'whatsapp.com', 'wa.me' ), array( 'whatsapp', 'wpp' ) ),
		array( 4, 'Telegram', array( 't.me', 'telegram.org', 'telegram.me' ), array( 'telegram' ) ),
		array( 4, 'Bluesky', array( 'bsky.app' ), array( 'bluesky', 'bsky' ) ),
		array( 4, 'Discord', array( 'discord.com', 'discord.gg', 'discordapp.com' ), array( 'discord' ) ),
	);

	public static function robo( $ua ) {
		return '' === trim( $ua ) || preg_match( '~bot|crawl|spider|slurp|headless|lighthouse|preview|facebookexternalhit|curl|wget|python|java/|go-http|scrapy~i', $ua );
	}

	/** @param bool $toque iPad novo se apresenta como Mac, mas tem tela de toque. */
	public static function aparelho( $ua, $toque ) {
		if ( preg_match( '~iPad|Tablet|PlayBook|Silk(?!.*Mobile)~i', $ua ) || ( $toque && false !== strpos( $ua, 'Macintosh' ) ) ) {
			return 3;
		}
		if ( false !== stripos( $ua, 'Android' ) ) {
			return false !== stripos( $ua, 'Mobile' ) ? 1 : 3;
		}
		return preg_match( '~Mobi|iPhone|iPod~i', $ua ) ? 1 : 2;
	}

	public static function navegador( $ua ) {
		$testes = array(
			7 => '~FBAN|FBAV|FB_IAB|Instagram|WhatsApp|; wv\)|TikTok|musical_ly|BytedanceWebview|LinkedInApp|Twitter|Pinterest|GSA/|Snapchat~',
			4 => '~Edg(e|A|iOS)?/~',
			5 => '~SamsungBrowser~',
			6 => '~OPR/|Opera|OPT/|OPiOS~',
			3 => '~Firefox|FxiOS~',
			1 => '~Chrome|CriOS|Chromium~',
			2 => '~Version/.*Safari~',
		);
		foreach ( $testes as $codigo => $regra ) {
			if ( preg_match( $regra, $ua ) ) {
				return $codigo;
			}
		}
		// WebKit do iPhone sem "Safari" no nome: página aberta dentro de um aplicativo.
		return preg_match( '~iPhone|iPad~', $ua ) && false === strpos( $ua, 'Safari' ) ? 7 : 8;
	}

	/**
	 * Canal e nome da origem.
	 *
	 * @return array array( canal, nome ); nome vazio em tráfego direto.
	 */
	public static function origem( $r, $us, $um, $uc ) {
		$r    = self::sem_www( $r );
		$us   = self::minusculas( $us );
		$um   = self::minusculas( $um );
		$tab  = self::tabela( $r );
		$tab  = $tab ? $tab : self::tabela( $us );
		$nome = $tab ? $tab[1] : ( '' !== $r ? $r : $us );

		if ( in_array( $um, array( 'email', 'e-mail', 'newsletter' ), true ) || false !== strpos( $us, 'newsletter' ) || false !== strpos( $us, 'substack' ) ) {
			if ( false !== strpos( $us, 'substack' ) ) {
				$nome = 'Substack';
			} elseif ( ! $tab || 6 !== $tab[0] ) {
				$nome = 'Newsletter';
			}
			return array( 6, $nome );
		}
		if ( in_array( $um, array( 'cpc', 'ppc', 'paid', 'ads' ), true ) ) {
			return array( 8, '' !== $nome ? $nome : 'Campanha' );
		}
		if ( $tab ) {
			return array( $tab[0], $nome );
		}
		if ( '' !== $r ) {
			return array( 7, $nome );
		}
		if ( '' !== $us . $um . $uc ) {
			return array( 8, '' !== $nome ? $nome : 'Campanha' );
		}
		return array( 1, '' );
	}

	/** Canal habitual de uma origem já gravada pelo nome (o dicionário guarda só o nome). */
	public static function canal_do_nome( $nome ) {
		foreach ( self::HOSTS as $h ) {
			if ( $h[1] === $nome ) {
				return self::CANAIS[ $h[0] ];
			}
		}
		if ( 'Newsletter' === $nome ) {
			return 'newsletter';
		}
		return false !== strpos( $nome, '.' ) ? 'indicacao' : 'campanha';
	}

	private static function tabela( $texto ) {
		if ( '' === $texto ) {
			return null;
		}
		foreach ( self::HOSTS as $h ) {
			if ( in_array( $texto, $h[3], true ) ) {
				return $h;
			}
			foreach ( $h[2] as $dominio ) {
				if ( self::no_dominio( $texto, $dominio ) ) {
					return $h;
				}
			}
		}
		return null;
	}

	/** O host é o domínio ou um subdomínio dele. Nunca "contém". */
	public static function no_dominio( $host, $dominio ) {
		if ( '.*' === substr( $dominio, -2 ) ) {
			$base = preg_quote( substr( $dominio, 0, -2 ), '~' );
			return (bool) preg_match( '~(^|\.)' . $base . '\.([a-z]{2,3}|com?\.[a-z]{2})$~', $host );
		}
		return $host === $dominio || substr( $host, -strlen( $dominio ) - 1 ) === '.' . $dominio;
	}

	public static function sem_www( $host ) {
		return preg_replace( '~^www\.~', '', strtolower( trim( $host ) ) );
	}

	public static function minusculas( $texto ) {
		return function_exists( 'mb_strtolower' ) ? mb_strtolower( $texto, 'UTF-8' ) : strtolower( $texto );
	}

	/** Tira controles, junta espaços e corta. Texto que não é UTF-8 válido vira vazio. */
	public static function texto( $texto, $max ) {
		if ( ! is_string( $texto ) || ! preg_match( '//u', $texto ) ) {
			return '';
		}
		$texto = trim( preg_replace( '~[\p{Cc}\s\x{200B}\x{202A}-\x{202E}\x{2066}-\x{2069}\x{FEFF}]+~u', ' ', $texto ) );
		return STC_Banco::corta( $texto, $max );
	}

	/** Texto livre: o mesmo, e esconde por inteiro o que parecer e-mail, telefone ou documento. */
	public static function livre( $texto, $max ) {
		// Mede antes de cortar: um e-mail partido no meio escaparia do filtro.
		$inteiro = self::texto( $texto, 4096 );
		$aberto  = rawurldecode( $inteiro );
		if ( self::tem_email( $inteiro ) || self::email_partido( $inteiro ) || preg_match( '~\d(?:[\s.\-()]*\d){6}~', self::sem_datas( $aberto ) ) ) {
			return '(oculto)';
		}
		return trim( STC_Banco::corta( $inteiro, $max ) );
	}

	/** O rastreador corta o texto antes de enviar: "joao@gma" no fim já foi um e-mail. */
	private static function email_partido( $texto ) {
		return (bool) preg_match( '~[\p{L}\p{N}._%+\-]@[\p{L}\p{N}.\-]*(\s|$)~u', self::aberto( $texto ) );
	}

	/** Tira datas válidas (2026-12-20, 20/12/2026, 20261220): edição e matéria datada não são telefone. */
	private static function sem_datas( $texto ) {
		$texto = preg_replace_callback(
			'~(?<!\d)((?:19|20)\d\d)([\-./_]?)(\d\d)\2(\d\d)(?!\d)~',
			static function ( $p ) {
				return checkdate( (int) $p[3], (int) $p[4], (int) $p[1] ) ? ' x ' : $p[0];
			},
			$texto
		);
		return preg_replace_callback(
			'~(?<!\d)(\d\d)([\-./_])(\d\d)\2((?:19|20)\d\d)(?!\d)~',
			static function ( $p ) {
				return checkdate( (int) $p[3], (int) $p[1], (int) $p[4] ) ? ' x ' : $p[0];
			},
			$texto
		);
	}

	/** O caractere antes do @ precisa ser de nome: youtube.com/@canal.br não é e-mail. */
	public static function tem_email( $texto ) {
		return (bool) preg_match( '~[\p{L}\p{N}._%+\-]@[\p{L}\p{N}\-]+(\.[\p{L}\p{N}\-]+)*\.\p{L}{2,}~u', $texto . ' ' . self::aberto( $texto ) );
	}

	private static function aberto( $texto ) {
		$a = rawurldecode( $texto );
		return preg_match( '//u', $a ) ? $a : '';
	}
}
