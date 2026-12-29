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

Precisa do [Python 3.10 ou mais novo](https://www.python.org/downloads/) e, de preferência, do Google Chrome.

- **Mac:** dois cliques em `iniciar.command`. Se o Mac bloquear na primeira vez: Ajustes do Sistema, Privacidade e Segurança, Abrir Mesmo Assim.
- **Windows:** dois cliques em `iniciar.bat`.
- **Linux:** `./iniciar.sh`

A primeira abertura instala os componentes e demora alguns minutos. Depois o aplicativo abre no navegador, em http://localhost:8765.

## Conectar (botão Ajustes)

- **Claude, obrigatório.** Com o [Claude Code](https://code.claude.com) instalado e com login feito, não precisa de mais nada: o aplicativo usa a sua assinatura e o limite dela. A alternativa é uma chave da API da Anthropic, cobrada por uso.
- **Imagens ultrarrealistas, opcional.** O Claude não gera fotografias. Escolha Google Gemini ou OpenAI e cole a sua chave. Sem isso, cada slide traz a descrição pronta da foto, para você gerar onde quiser e enviar pelo botão "Enviar a minha".

"Salvar e testar" confere o Claude e o navegador. Os nomes dos modelos de imagem mudam com o tempo; se um for recusado, troque o nome em Ajustes.

## Bom saber

- O PDF precisa ter texto selecionável. Digitalização tem de passar por OCR antes.
- Tudo fica na pasta `dados/`, só na sua máquina. Para trabalhar, o texto e as páginas do artigo são enviados ao Claude; as descrições das fotos, ao gerador de imagens escolhido.
- "Refazer com um pedido" refaz uma parte com a sua orientação. Se o aplicativo for fechado no meio, abra o artigo e clique em "Continuar a leitura".
- Confira os números antes de publicar. Os agentes revisam uns aos outros contra o artigo, mas podem errar. As figuras do artigo pertencem aos autores ou à revista: veja a licença.

## Para quem for mexer no código

`servidor.py` (rotas) · `leitor/projeto.py` (estado e ordem das etapas) · `leitor/etapas.py` (os agentes de cada etapa) · `leitor/prompts.py` (o que se pede a cada um) · `leitor/claude.py` (assinatura ou API) · `leitor/pdf.py` · `leitor/slides.py` · `leitor/navegador.py` (PDF, mapa e vídeo) · `web/` (interface, mapa, slides e animações).

Testes, sem IA e sem custo: `.venv/bin/python testes/teste.py`
