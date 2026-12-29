# Leitor de Artigos

Aplicativo que roda na sua máquina. Você solta o PDF de um artigo científico e os agentes entregam, parte por parte, no próprio aplicativo:

| Parte | O que sai | Exporta em |
|---|---|---|
| Artigo grifado | o PDF original com marca-texto em cinco cores, nota e tradução em cada grifo | PDF, MD |
| Imagens do artigo | todas as figuras e tabelas recortadas em alta, com legenda e explicação em português | PNG, ZIP |
| História do artigo | os grifos costurados num texto contínuo; cada parágrafo aponta os grifos que usou | DOCX, PDF, MD |
| Mapa mental | mapa interativo, com detalhe e página em cada item | PNG, PDF, SVG, OPML, MD |
| Roteiros de podcast e de vídeo | oito partes; o de vídeo já marca onde entra cada animação | DOCX, PDF, MD |
| Storyboard e animações | a câmera vai ao trecho e o marca-texto passa; a câmera explora cada figura; ilustrações animadas dos conceitos | MP4 em 1920x1080 |
| Apresentação | 30 slides com todas as imagens do artigo, fotografias de IA e o que dizer em cada slide | PPTX, PDF |

As partes rodam ao mesmo tempo sempre que dá. Enquanto umas rodam, você já lê e exporta as outras.

## Abrir

Não precisa instalar nada antes. Se faltar o Python, o aplicativo baixa uma cópia só para ele.

- **Mac:** dois cliques em `iniciar.command`. Se o Mac bloquear na primeira vez: Ajustes do Sistema, Privacidade e Segurança, Abrir Mesmo Assim.
- **Windows:** dois cliques em `iniciar.bat`. Se aparecer um aviso azul: Mais informações, Executar assim mesmo.
- **Linux:** `./iniciar.sh`

A primeira abertura demora alguns minutos. Depois o aplicativo abre no navegador, em http://localhost:8765.

**Versão nova:** descompacte e abra. Ela fecha a antiga, traz os artigos e os ajustes e apaga o programa velho que estava ligado ou na pasta ao lado. Arquivos seus que estejam lá não são apagados.

## Entrar

Clique em **Entrar com a minha conta Claude** e faça o login na página que abrir. É a conta do claude.ai, em um plano pago; o uso sai do limite da assinatura. Não precisa de chave. Se faltar o Claude Code, o aplicativo instala.

**Fotos ultrarrealistas, opcional.** O Claude não gera fotografias. Em Ajustes dá para colar uma chave do Google Gemini ou da OpenAI. Sem isso, cada slide sai com um fundo de cor e a descrição pronta da foto, para você gerar onde quiser e enviar pelo botão "Enviar a minha".

Quem preferir a API da Anthropic, paga por uso, põe a chave em Ajustes, Avançado.

## Bom saber

- O PDF precisa ter texto selecionável. Digitalização tem de passar por OCR antes.
- Tudo fica na pasta `Leitor de Artigos`, dentro da sua pasta de usuário, só na sua máquina. Para trabalhar, o texto e as páginas do artigo são enviados ao Claude; as descrições das fotos, ao gerador de imagens escolhido.
- "Refazer com um pedido" refaz uma parte com a sua orientação. Se o aplicativo for fechado no meio, abra o artigo e clique em "Continuar a leitura".
- Confira os números antes de publicar. Os agentes revisam uns aos outros contra o artigo, mas podem errar. As figuras do artigo pertencem aos autores ou à revista: veja a licença.

## Para quem for mexer no código

`servidor.py` (rotas) · `leitor/projeto.py` (estado e ordem das etapas) · `leitor/etapas.py` (os agentes de cada etapa) · `leitor/prompts.py` (o que se pede a cada um) · `leitor/claude.py` (assinatura ou API) · `leitor/conexao.py` (login) · `leitor/unica.py` (troca de versão; suba `VERSAO` a cada entrega) · `leitor/pdf.py` · `leitor/slides.py` · `leitor/navegador.py` (PDF, mapa e vídeo) · `web/` (interface, mapa, slides e animações).

Testes, sem IA e sem custo: `.venv/bin/python testes/teste.py`
