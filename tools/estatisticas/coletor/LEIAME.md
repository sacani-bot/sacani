# Space Today Coletor

Plugin de WordPress que mede a audiência e entrega só totais ao painel. Exige WordPress 5.5, PHP 7.4 e MySQL ou MariaDB com InnoDB.

## Instalar
1. Faça uma cópia de segurança do site.
2. Em Configurações > Geral, confira se o fuso é São Paulo: o dia das estatísticas vira à meia-noite dele. Compacte **só** a pasta `space-today-coletor` (nunca `testes`): `cd coletor && zip -r space-today-coletor.zip space-today-coletor`.
3. No WordPress: Plugins > Adicionar > Enviar plugin. Ative.
4. Limpe o cache do site e da CDN, para as páginas passarem a levar o rastreador.
5. Abra o site numa janela anônima, leia uma página e confira "Última visita registrada" em Configurações > Space Today Coletor. Quem edita o site não é contado.
6. Clique em **Gerar chave** e cadastre-a no ambiente do Claude como segredo de rede do host exato do site, cabeçalho `X-Spacetoday-Token`, sem prefixo. Não a cole em conversa.

O primeiro dia aparece no dia seguinte, depois das 3h, medido só em parte: entra nos totais e fica fora das médias. Não há histórico anterior à instalação. Mantenha a ferramenta atual por 30 dias e compare a tendência; os números não serão iguais.

A leitura dos totais aceita a chave **ou** um administrador identificado pelo WordPress (senha de aplicativo). O ambiente do Claude guarda uma credencial por site: se a senha de aplicativo da newsletter ocupar esse lugar, o painel lê com ela e a chave deixa de ser necessária.

## Newsletter de astrobiologia
As páginas de `/newsletter-astrobiologia/` são entregues prontas pelo plugin Space Today Newsletter, fora do tema e em origem isolada. O coletor põe o rastreador na saída, só para navegador de leitor: robôs e o programa de envio, que confere cada página byte a byte, recebem o arquivo original. Como o navegador esconde a origem dessas páginas, cada envio leva a assinatura da página. O "Não contar minhas visitas" não alcança essa seção (página isolada não lê o que está guardado no aparelho); "Não rastrear" e GPC valem.

## Página ao vivo
Traz também os **dias fechados**: ontem (com a véspera e o mesmo dia da semana passada), dia a dia (31 dias), semanas de segunda a domingo e meses. O dia fecha depois das 3h; hoje nunca entra. O primeiro dia de contagem aparece listrado e não serve de comparação. Semana e mês mostram a média de visitantes por dia, porque a contagem de pessoas recomeça à meia-noite.

`https://<site>/painel-ao-vivo/` mostra quem está no site nos últimos 5 minutos, 30 minutos, 1 hora, 4 horas ou 24 horas, com pessoas e visualizações de cada período, o que lê e de onde veio, e se renova a cada 15 segundos. Fica fora do wp-admin e só existe depois que o dono escolhe uma senha (12 a 72 caracteres) na tela do plugin. O site guarda só o hash; a sessão dura 30 dias por aparelho, e trocar a senha derruba todas. Freio: 5 tentativas por minuto e 60 por dia por rede. A página recebe só contagens. Usa um cookie apenas para quem entra, nunca para o leitor.

Se o site já tiver uma página com esse endereço, a ao vivo toma o lugar dela enquanto estiver ligada. "Agora" é quem abriu página ou mandou sinal de leitura na janela; como o sinal sai aos 60 segundos e ao deixar a página, quem lê parado por mais tempo que a janela deixa de contar.

## Marcar ações de receita
Em links, botões ou formulários (no formulário, conta no envio):

```html
<a href="https://exemplo.com/assine" data-st-evento="assinatura">Assine</a>
<form data-st-evento="newsletter" action="...">...</form>
```

Valores: `assinatura`, `afiliado`, `patrocinador`, `newsletter`. Sem mexer na página, crie uma regra na tela do plugin: clique em link que começa com um endereço, ou visita a uma página de obrigado. Só a página de obrigado indica ação concluída. Escolha um jeito por ação: formulário marcado **e** regra para a página de obrigado contam a mesma inscrição duas vezes. Cliques dentro de quadros de terceiros (iframe do Substack, por exemplo) não são vistos.

`data-st-nome` é aceito e descartado: nenhum relatório o usa. Trocar o tipo de uma regra cria outra, para não misturar o passado.

A página de obrigado conta uma ação por sessão e regra. O mérito é da última página lida antes dela na mesma sessão; sem essa página (o leitor voltou da plataforma de pagamento depois de mais de 30 minutos parado, por exemplo), a ação entra só nos totais.

## Privacidade
O texto para a política está na tela do plugin (preencha os colchetes; o ideal é passar por revisão jurídica). O atalho `[spacetoday_nao_contar]` cria o link de oposição. IP e navegador completo nunca são gravados. As cópias de segurança podem conter a chave do dia e registros de até 7 dias: se possível, exclua `stc_sais`, `stc_vistas` e `stc_eventos` da cópia. Se a hospedagem mantém o registro binário do MySQL ligado, ele também guarda essas linhas até expirar.

O prazo de 7 dias depende da tarefa de hora em hora ou da leitura do painel: com as duas paradas, nada é apagado. Buscas, endereços quebrados, destinos, origens e campanhas que não juntaram 5 sessões perdem o texto após 28 dias parados; a contagem vai para "(outros)".

## Freios contra abuso
Até 30 visualizações por minuto por visitante, 20 eventos por visualização, 300 envios por minuto por rede (dez vezes mais se o IP real não chega ao site) e, por rede e por dia, 20 origens, 20 campanhas e 40 buscas, destinos ou endereços novos. A rede é guardada como código com a chave do dia, em `stc_ritmo`, e some no dia seguinte. Escola ou empresa grande atrás de um só IP: aumente com `add_filter( 'stc_teto_rede', fn() => 1000 );`. Nada disso impede quem controla muitos endereços.

Autor cujo nome de exibição é igual ao login aparece como "Autor N". Para ver o nome, troque "Exibir o nome publicamente como" no perfil dele.

## Se algo não funcionar
| Sinal | O que fazer |
|---|---|
| Nenhuma visita registrada | Limpar o cache; excluir `r.js` do "adiar JavaScript"; ver se um plugin de segurança bloqueia `/wp-json/spacetoday/v1/v` e `admin-ajax.php` |
| "Endereço real do leitor: não" | O site está atrás de um serviço não reconhecido. Peça à hospedagem para corrigir `REMOTE_ADDR`, ou use os filtros abaixo |
| Painel diz que a proteção do site recusou a leitura | Criar exceção para `/wp-json/spacetoday/v1/` no firewall ou no plugin que fecha a REST a visitantes. Nesse caso a coleta continua, pela reserva; só a leitura para |
| Tarefa "desligada" | Não impede: cada leitura do painel também soma os dados |

```php
// Só com as faixas oficiais do seu serviço: quem estiver nelas pode informar qualquer IP.
add_filter( 'stc_faixas_proxy', fn( $f ) => array_merge( $f, array( '203.0.113.0/24' ) ) );
add_filter( 'stc_cabecalho_ip', fn() => 'HTTP_X_REAL_IP' );
```

## Remover
Desativar para a coleta e guarda tudo. Excluir o plugin apaga tabelas, chave e opções, sem volta. O banco do painel e a chave no ambiente do Claude são apagados à parte.

## Escolhas onde o contrato deixava margem
- `serie.sessoes` em `hoje` vem com 24 nulos: sessão não é contada por hora.
- Sessão recomeça depois de 30 minutos sem visita, pulso de leitura ou clique. Se ela recomeça por link do próprio site, o canal é `retomada`, não `direto`.
- `90d` são 91 dias (13 semanas), para comparar o mesmo número de fins de semana.
- Páginas com uma visita no dia passam, depois de 190 dias, para o dia 1º do mês. O total não muda; na borda de um período de 12 meses pode haver diferença de poucas visitas por página.
- `dados_ate` traz o instante do corte de `hoje`; nos outros períodos é nulo.
- Dia anterior ao início da coleta é `null` na série e no calor, não zero.
- Descarte conta visualizações, não pulsos do mesmo robô. Envio que chega depois do fechamento do dia é ignorado sem contar.
- `regras` traz também as que ainda têm zero; regra removida segue só nos totais.
- Busca, 404, "(outros)" e páginas de obrigado não entram em "tráfego sem conversão".
- Com mais de 29 origens (ou 19 países), a última linha junta o resto.
- Página com vários `<article>`: a rolagem usa o mais alto; em listas, usa `main`.
- `r.js` tem 7,7 KB legível e cerca de 3 KB comprimido; a meta de 4 KB só vale com a compressão do servidor ligada.

## Testes
```bash
export STC_BD_SOCKET=/caminho/mysqld.sock     # banco de teste; apaga e refaz "stc_teste"
php testes/testa.php                          # critérios de aceite A
node testes/testa_rastreador.js               # r.js no navegador; precisa do Playwright
php testes/carga.php                          # 1 milhão de visualizações; só MariaDB
# Um de cada vez: todos usam o mesmo banco "stc_teste", não rode ao mesmo tempo.
```

**O que já foi testado:** estes roteiros usam um substituto do WordPress (`testes/wp-falso.php`) sobre MariaDB 10.11 e PHP 8.3. À parte, em 27/12/2026, o plugin foi instalado pelo envio do zip no wp-admin de um WordPress 7.2 de teste, removido sem deixar restos, e lido até o painel, com visitas por navegador e números conferidos. **Falta testar** no site real, com PHP 7.4, MySQL, multisite, Safari, Firefox e plugins de cache.

Medido em máquina de teste, em 27/12/2026: visualização com 6 consultas no caso comum e 16 no pior; rajada de 50 pedidos/s por 20 s sem perda, mediana de 16 ms e 95% em até 19 ms num WordPress sem outros plugins (no site real será mais); 1 milhão de visualizações em 30 dias atrasados somadas em 55 s, e 1 a 2 s por rodada normal; 13 meses a cerca de 1 milhão por mês, com os seis documentos somando 121 KB e todos os totais iguais aos de uma conta feita à parte.
