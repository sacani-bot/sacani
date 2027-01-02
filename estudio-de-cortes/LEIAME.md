# 🎬 Estúdio de Cortes

Baixa vídeos do YouTube, transcreve a fala, encontra os momentos cruciais e
recorta clipes de 30 a 60 segundos. Roda na sua máquina, por duplo clique, com
a interface no navegador. Nada é enviado para servidor nenhum.

## Como abrir

| Sistema | Arquivo |
|---|---|
| **Windows** | dois cliques em `INICIAR.bat` |
| **Mac** | botão direito no app → **Abrir** (só na primeira vez) |

A primeira abertura prepara tudo sozinha e leva alguns minutos — o progresso
aparece no navegador. Depois abre em cerca de um segundo.

## Os quatro modos

- **📝 Só a transcrição** — não baixa vídeo. Pega a legenda do YouTube em
  segundos e devolve transcrição, momentos e os tempos de cada corte. É o modo
  mais confiável, porque não depende do download da mídia.
- **🎵 Só o áudio** — arquivo `.m4a`.
- **🎬 Só o vídeo** — trilha de imagem pura.
- **🎞️ Vídeo + áudio** — `.mp4` completo, com os cortes gerados em arquivo.

## O que sai

Transcrição em `.txt`, `.srt`, `.vtt` e `.json`; lista de momentos com a razão
de cada escolha; um arquivo por corte; e, com uma chave da Anthropic
cadastrada na própria tela, o **pacote completo de conteúdo** — artigo de
4.000 palavras, roteiro de YouTube, roteiro de podcast, 30 tags e texto de
divulgação, em DOCX e PDF.

## Se o YouTube recusar o download

O aplicativo tenta vários caminhos sozinho e a falha de um nunca interrompe os
outros. O que mais resolve é abrir o vídeo no navegador, entrar na sua conta,
assistir alguns segundos e tentar de novo.

Se o YouTube insistir em pedir login, o aplicativo avisa com um botão
**Resolver agora**, que leva a **Opções avançadas → Cookies do YouTube**. Lá
está o passo a passo: instalar a extensão *Get cookies.txt LOCALLY*, exportar
com o YouTube aberto e logado, e colar o conteúdo no campo. Não é preciso
achar pasta nenhuma. Isso funciona mesmo com o navegador aberto, ao contrário
da leitura automática — o Chrome mantém o banco de cookies travado enquanto
está em uso, e ele está em uso justamente para ver este aplicativo.

O modo **Só a transcrição** costuma funcionar mesmo quando o download falha.

## Para desenvolvedores

```bash
pip install -r requirements.txt
python -m uvicorn app.main:app --port 8000
python empacotar.py            # gera os zips em dist/
python -m pytest tests/ -q
```
