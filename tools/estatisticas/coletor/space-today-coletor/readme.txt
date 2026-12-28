=== Space Today Coletor ===
Tags: statistics, analytics, privacy
Requires at least: 5.5
Tested up to: 7.2
Requires PHP: 7.4
Stable tag: 1.4.0
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html

Mede a audiência do site sem cookies e sem gravar IP, e entrega só totais, por um endereço protegido por chave.

== Description ==

O plugin coleta e soma. Os gráficos ficam num painel privado, fora do WordPress.

* Páginas, origens, canais, campanhas, aparelhos, horários, tempo de leitura e rolagem.
* Ações de receita: cliques e confirmações de assinatura, afiliado, patrocinador e newsletter.
* Buscas no site, endereços quebrados e links de saída.
* Funciona com páginas em cache: a contagem é feita pelo navegador do leitor.

A única tela é Configurações > Space Today Coletor: senha da página ao vivo, chave, regras de conversão, estado da coleta e texto para a política de privacidade.

== Installation ==

1. Confira o fuso horário em Configurações > Geral.
2. Em Plugins > Adicionar > Enviar plugin, escolha o arquivo zip, instale e ative.
3. Limpe o cache do site e da CDN.
4. Leia uma página em janela anônima e confira "Última visita registrada" na tela do plugin.
5. Clique em Gerar chave e guarde-a no ambiente do Claude, no cabeçalho X-Spacetoday-Token.

Para contar um botão, link ou formulário, acrescente o atributo data-st-evento com um destes valores: assinatura, afiliado, patrocinador ou newsletter.

== Frequently Asked Questions ==

= O que é gravado sobre o leitor? =

O IP e a identificação do navegador não são gravados. Eles geram um código que muda todos os dias, com uma chave aleatória apagada em até 24 horas. Os registros detalhados saem em até 7 dias; ficam só totais, por até 25 meses.

= Como o leitor pede para não ser contado? =

Com o sinal Global Privacy Control do navegador, ou pelo link criado com o atalho [spacetoday_nao_contar].

= Por que minhas próprias visitas não aparecem? =

Quem pode editar o site não é contado. Use uma janela anônima para testar.

= O que acontece se eu desativar ou excluir? =

Desativar para a coleta e guarda tudo. Excluir apaga todas as estatísticas, de forma definitiva.

== Changelog ==

= 1.4.0 =
* Página ao vivo mostra os dias fechados: ontem, dia a dia, semana e mês.

= 1.3.0 =
* Conta também as páginas da newsletter de astrobiologia, que são entregues fora do tema.
* A leitura dos totais aceita a chave ou um administrador identificado pelo WordPress.

= 1.2.3 =
* Página ao vivo: logo com o fundo de estrelas, ícone na aba e céu estrelado ao fundo.

= 1.2.1 =
* Página ao vivo: logo do Space Today.

= 1.2.0 =
* Página ao vivo: pessoas e visualizações em 5 minutos, 30 minutos, 1 hora, 4 horas e 24 horas.

= 1.1.0 =
* Página ao vivo em /painel-ao-vivo/, protegida por senha própria.

= 1.0.0 =
* Primeira versão.
