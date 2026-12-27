=== Space Today Newsletter ===
Contributors: spacetoday
Tags: newsletter, astrobiologia, astronomia, páginas estáticas
Requires at least: 6.0
Tested up to: 7.2
Requires PHP: 7.4
Stable tag: 1.0.0
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html

Publica a newsletter diária de astrobiologia do Space Today, como ela é, numa seção do site: /newsletter-astrobiologia/.

== Description ==

O plugin cria a seção **/newsletter-astrobiologia/** do site e entrega ali as páginas da newsletter diária de astrobiologia do Space Today exatamente como elas são montadas: a capa, a capa de cada edição e cada matéria, com as imagens e as fontes em arquivos separados na pasta `recursos/`.

Os arquivos não passam pela biblioteca de mídia nem viram posts. Eles ficam em `wp-content/uploads/space-today-newsletter/`, cada um gravado com o sufixo neutro `.stn` (a capa `index.html` fica no disco como `index.html.stn`), e chegam pela API REST do plugin, enviados pelo programa de envio da newsletter, que manda só o que falta ou mudou. O sufixo só existe no disco: o manifesto, a API e os endereços públicos usam o nome sem ele.

**Endereços**

* `/newsletter-astrobiologia/` entrega a capa (o `index.html` da pasta).
* Um endereço terminado em `/` entrega o `index.html` daquela pasta; sem a barra final, o visitante é redirecionado (301) para a versão com barra.
* O que não existe dá 404: a página 404 do tema, ou uma resposta curta no caso de imagens, fontes e estilos.
* O pedido é reconhecido pelo caminho real do endereço, não por parâmetro da consulta nem pela regra de reescrita guardada no banco: a seção continua no ar mesmo que outro plugin ou o WP-CLI regrave as regras sem este plugin carregado.
* O endereço fica reservado: post, página ou anexo novo com o slug `newsletter-astrobiologia` recebe `-2` no fim.

**Cabeçalhos**

* Páginas: `Cache-Control: public, max-age=300, no-transform` (cinco minutos).
* Recursos (`recursos/`, nomes com o hash do conteúdo): `Cache-Control: public, max-age=31536000, immutable, no-transform`.
* `Expires` coerente com o `max-age` (assim o `mod_expires` do Apache não acrescenta o dele).
* `no-transform` pede à CDN que não mexa nos bytes: o Cloudflare não reescreve links, não injeta scripts (Web Analytics, ofuscação de e-mail, Rocket Loader) e não recomprime imagens nessas respostas. Ele também deixa de comprimir o HTML; a compressão fica com o servidor (veja "Depois de instalar").
* Páginas: `Content-Security-Policy: sandbox allow-scripts allow-popups allow-popups-to-escape-sandbox allow-top-navigation-by-user-activation`. A página roda numa origem opaca: o script dela funciona, mas não alcança cookies, armazenamento nem a API do site. Fontes: `Access-Control-Allow-Origin: *` (pedidas por essa origem opaca).
* `Content-Type` pela extensão, `Content-Length`, `X-Content-Type-Options: nosniff`, `ETag` (do caminho, do tamanho, da data e do inode do arquivo, que muda a cada troca: duas versões de mesmo tamanho gravadas no mesmo segundo não se confundem) e `Last-Modified`, com resposta 304 quando o navegador já tem a versão. `HEAD` é aceito.
* A seção define `DONOTCACHEPAGE`: plugins de cache de página (WP-Optimize e outros) não guardam essas páginas; o cache fica com o navegador e com a CDN, pelos cabeçalhos acima.

**API REST** (namespace `space-today-newsletter/v1`)

Só para usuários com as permissões `manage_options` e `unfiltered_html` (administradores; as páginas têm script, por isso um site com `DISALLOW_UNFILTERED_HTML` recusa o envio), autenticados por senha de aplicativo (HTTP Basic). A regra é a do próprio WordPress, que o plugin não muda: a senha de aplicativo só vale em pedidos de API, nunca no login (`wp-login.php`), no painel, no `admin-ajax.php` nem nas páginas do site.

* `GET /wp-json/space-today-newsletter/v1/estado`: versão do plugin, seção, URL pública, limites (`limite_parte`, `limite_arquivo`, `limite_total`, 0 = sem teto), `bytes_usados` e o manifesto `{caminho: {tamanho, sha256}}`.
* `POST /wp-json/space-today-newsletter/v1/arquivo?caminho=…&sha256=…&tamanho=…&parte=…&partes=…` com o corpo cru de uma parte (`Content-Type: application/octet-stream`). Quando a última parte chega, o arquivo é montado, o tamanho e o sha256 são conferidos e ele é gravado de uma vez (renomeação atômica, feita junto com a atualização do manifesto). Partes podem chegar fora de ordem e ser reenviadas. Partes guardadas de um envio interrompido que foi dividido de outro jeito (outro tamanho de parte) são descartadas quando passam do tamanho anunciado, e a resposta diz quais partes faltam.
* `POST /wp-json/space-today-newsletter/v1/remover` com JSON `{"caminhos": [...]}`.

Caminhos aceitos: minúsculas, números, `.`, `_` e `-`, segmentos separados por `/`, sem `..`, sem barra inicial, no máximo 6 segmentos e extensão `html`, `css`, `png`, `jpg`, `jpeg`, `webp`, `gif` ou `woff2`. Cada parte tem no máximo 4 MiB (ou o `post_max_size` do PHP, se for menor); cada arquivo, 64 MiB.

Teto opcional do espaço total da seção, em bytes, no `wp-config.php`: `define( 'SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL', 2147483648 );` (2 GiB). Passou do teto, o envio é recusado com 507. Também dá 507 quando o disco não tem espaço livre para o arquivo: na primeira parte, o plugin pede o dobro do tamanho dele mais 1 MiB (as partes e o arquivo montado ocupam o disco ao mesmo tempo); na montagem, o tamanho mais 1 MiB. Nesse caso, e quando a montagem falha na gravação (por exemplo, com a cota da assinatura esgotada, que o espaço livre do disco não mostra: erro 500 `stn_montagem`), as partes recebidas são apagadas, para devolver o espaço. Hoje a seção ocupa cerca de 13 MB por edição.

== Installation ==

1. Em Plugins > Adicionar novo > Enviar plugin, envie o arquivo `space-today-newsletter.zip` e ative.
2. Confira se os links permanentes estão ligados (Configurações > Links permanentes, qualquer opção que não seja "Simples").
3. Em Usuários > Perfil, crie uma senha de aplicativo para o administrador que fará o envio (por exemplo, "Envio da newsletter"). Ela é usada só pelo programa de envio.
4. Rode o programa de envio da newsletter. Em Ferramentas > Newsletter Space Today aparecem o número de arquivos, a última atualização e o endereço da seção; na lista de plugins, o link "Ver a newsletter" abre a seção.

= Depois de instalar (servidor e Cloudflare) =

* **nginx do Plesk:** imagens, fontes e páginas da seção têm extensão de arquivo estático, mas não existem no disco nesse endereço: o nginx tem de repassá-las ao WordPress. Em Sites e domínios > Configurações do Apache e nginx, deixe ligado o "Processamento inteligente de arquivos estáticos" e confira que nenhuma diretiva extra para `jpg`, `png`, `woff2`, `css` ou `html` fica sem `try_files $uri @fallback;`. Teste: `curl -sI https://<site>/newsletter-astrobiologia/recursos/<um recurso>` tem de dar 200 com `Cache-Control: public, max-age=31536000, immutable, no-transform` e uma `ETag` de 32 dígitos hexadecimais; 404 com `server: nginx` é o nginx respondendo sozinho.
* **Cabeçalhos do .htaccess:** se o .htaccess tiver um bloco de cache do navegador (WP-Optimize e outros) com `Header set Cache-Control` para `.php`, ele troca o Cache-Control de toda a seção, porque ela é servida pelo `index.php`. Confira com `curl -sI` na capa (`max-age=300, no-transform`) e num recurso (`immutable, no-transform`).
* **Compressão:** com `no-transform`, o Cloudflare não comprime o HTML da seção. Confira com `curl -sI -H 'Accept-Encoding: gzip' https://<site>/newsletter-astrobiologia/` se vem `content-encoding: gzip`; se não vier, ligue a compressão gzip do nginx no Plesk.
* **Cloudflare:** crie uma regra de cache (Caching > Cache Rules) para "URI Path começa com /newsletter-astrobiologia/": elegível para cache, Edge TTL e Browser TTL "usar o cabeçalho Cache-Control da origem". Sem ela, toda visita a uma página passa pelo PHP. No plano Free, o Bot Fight Mode não aceita exceção: desligue-o (Security > Bots) durante o envio, ou o programa de envio recebe desafio.
* **Senha de aplicativo e Authorization:** com PHP-FPM atrás do Apache, o cabeçalho Authorization só chega ao PHP com a linha `RewriteRule .* - [E=HTTP_AUTHORIZATION:%{HTTP:Authorization}]` no .htaccess (o WordPress a escreve ao salvar Configurações > Links permanentes) ou com `CGIPassAuth On`. O All-In-One Security pode desligar as senhas de aplicativo: elas têm de ficar ligadas.
* **Espaço:** confira a cota da assinatura no Plesk e o tamanho dos backups; se quiser, defina o teto `SPACE_TODAY_NEWSLETTER_LIMITE_TOTAL`.

== Frequently Asked Questions ==

= Os arquivos ficam acessíveis pelo endereço de uploads? =

Não como páginas. Quem entrega os arquivos é o plugin, no endereço da seção, com os cabeçalhos dele (inclusive a caixa de areia das páginas). No Apache, a pasta recebe um `.htaccess` que bloqueia o acesso direto (sem listagem e sem execução de scripts) e um `index.php` vazio. O nginx não lê `.htaccess`, mas os arquivos ficam no disco com o sufixo `.stn` (`index.html.stn`, `recursos/<hash>.jpg.stn`), que o nginx não associa a tipo nenhum (o Apache ainda reconheceria o `.html` do nome, e por isso nele a proteção é o `.htaccess`, que responde 403): no Plesk, com os arquivos estáticos servidos direto pelo nginx (o padrão), o acesso direto a `/wp-content/uploads/space-today-newsletter/…` só devolve arquivos `.stn` sem tipo (`application/octet-stream`, que o navegador baixa em vez de abrir), nunca uma página que rode no site fora da caixa de areia. O manifesto `.manifesto.json`, que só lista caminhos, tamanhos e sha256, também fica legível. Se quiser fechar a pasta de vez (recomendado, mas opcional), acrescente em Configurações do Apache e nginx > Diretivas adicionais do nginx: `location ^~ /wp-content/uploads/space-today-newsletter/ { deny all; }`. As páginas têm link canônico para a seção, então os buscadores ficam com o endereço certo de qualquer jeito.

= As visitas à newsletter aparecem no WP Statistics? =

Não. As páginas da seção saem como são, sem os scripts do tema e dos plugins, então o rastreamento do WP Statistics pelo navegador não roda nelas. As visitas aparecem nas estatísticas do Cloudflare.

= O que acontece se eu desativar ou desinstalar o plugin? =

A seção sai do ar (o endereço volta a dar 404), mas nenhum arquivo é apagado. Ao ativar de novo, tudo volta como estava.

= Existe uma página do WordPress com o mesmo endereço. =

A seção tem prioridade sobre ela. A página em Ferramentas > Newsletter Space Today avisa quando isso acontece. Posts, páginas e anexos criados depois da ativação não recebem esse endereço (o WordPress acrescenta `-2`).

== Changelog ==

= 1.0.0 =
* Primeira versão: seção /newsletter-astrobiologia/, API REST de envio por partes com conferência de sha256 e página de estado em Ferramentas.
