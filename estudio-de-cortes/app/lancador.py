#!/usr/bin/env python3
"""Lançador — o que roda quando se dá dois cliques no ícone.

É o único arquivo executado pelo Python do sistema, então usa só a biblioteca
padrão. Ele sobe na hora uma página de progresso e abre o navegador nela,
prepara o ambiente em segundo plano informando cada etapa, e por fim inicia o
aplicativo e manda a página redirecionar. Assim a primeira execução, que leva
minutos, nunca parece travada.

Compatível com Python 3.9 em diante, que é o que vem no macOS.
"""

import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
import threading
import time
import webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PORTA_APP = int(os.environ.get("YTC_PORTA", "8000"))

ESTADO = {"etapa": "iniciando", "titulo": "Preparando o aplicativo",
          "mensagem": "Só um instante…", "pct": 2, "pronto": False, "erro": "",
          "detalhes": [], "porta_app": PORTA_APP, "sem_ffmpeg": False}
_trava = threading.Lock()


def anotar(titulo=None, mensagem=None, pct=None, etapa=None, detalhe=None):
    with _trava:
        for chave, valor in (("titulo", titulo), ("mensagem", mensagem),
                             ("pct", pct), ("etapa", etapa)):
            if valor is not None:
                ESTADO[chave] = valor
        if detalhe:
            ESTADO["detalhes"].append(detalhe)
            del ESTADO["detalhes"][:-40]


def falhar(mensagem, detalhe=""):
    with _trava:
        ESTADO.update(erro=mensagem, etapa="erro",
                      titulo="Não consegui preparar o aplicativo", mensagem=mensagem)
        if detalhe:
            ESTADO["detalhes"].append(detalhe)


# ---------------------------------------------------------- onde as coisas --


def raiz_do_codigo():
    return Path(__file__).resolve().parent.parent


def pasta_de_apoio():
    """Ambiente virtual e downloads ficam fora do pacote, que é só leitura."""
    if sys.platform == "darwin":
        base = Path.home() / "Library" / "Application Support" / "EstudioDeCortes"
    elif os.name == "nt":
        base = Path(os.environ.get("LOCALAPPDATA", Path.home())) / "EstudioDeCortes"
    else:
        base = Path(os.environ.get("XDG_DATA_HOME",
                                   Path.home() / ".local" / "share")) / "estudio-de-cortes"
    base.mkdir(parents=True, exist_ok=True)
    return base


def python_do_ambiente(venv):
    return venv / ("Scripts" if os.name == "nt" else "bin") / (
        "python.exe" if os.name == "nt" else "python")


def porta_livre(preferida):
    for porta in range(preferida, preferida + 40):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind(("127.0.0.1", porta))
                return porta
            except OSError:
                continue
    return preferida


def versao_em_execucao(porta):
    """Versão do aplicativo que já responde nessa porta, se houver algum."""
    import urllib.request

    try:
        with urllib.request.urlopen(
                f"http://127.0.0.1:{porta}/api/config", timeout=2.5) as resposta:
            return json.loads(resposta.read().decode("utf-8")).get("versao", "?")
    except Exception:
        return None


def versao_deste_pacote():
    try:
        for linha in (raiz_do_codigo() / "app" / "__init__.py").read_text(
                encoding="utf-8").splitlines():
            if "__version__" in linha:
                return linha.split("=")[-1].strip().strip('"\'')
    except OSError:
        pass
    return "?"


def assinatura(arquivo):
    """Impressão digital do arquivo de requisitos.

    A marca de "já instalado" precisa mudar quando a lista muda; senão uma
    versão nova herda o ambiente antigo e pula a instalação do que acabou de
    ser acrescentado.
    """
    try:
        return hashlib.sha256(Path(arquivo).read_bytes()).hexdigest()[:16]
    except OSError:
        return ""


def precisa_instalar(marcador, arquivo):
    try:
        return marcador.read_text(encoding="utf-8").strip() != assinatura(arquivo)
    except OSError:
        return True


def caminho_dos_certificados(python_venv):
    """Lista de autoridades certificadoras do ambiente virtual.

    O Python do python.org no macOS traz um OpenSSL próprio que ignora o cofre
    do sistema. Sem apontar o SSL para uma lista válida, toda conexão HTTPS
    falha com CERTIFICATE_VERIFY_FAILED — inclusive com o YouTube.
    """
    try:
        saida = subprocess.run([str(python_venv), "-c",
                                "import certifi; print(certifi.where())"],
                               capture_output=True, text=True, timeout=60,
                               encoding="utf-8", errors="replace")
        caminho = (saida.stdout or "").strip()
        if caminho and Path(caminho).is_file():
            return caminho
    except Exception:
        pass
    return ""


def procurar_ffmpeg():
    if shutil.which("ffmpeg"):
        return True
    # o Finder e o Explorador entregam ao aplicativo um PATH mínimo
    if os.name == "nt":
        candidatos = [Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "WinGet" / "Links",
                      Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "ffmpeg" / "bin",
                      Path("C:/ffmpeg/bin")]
        executavel = "ffmpeg.exe"
    else:
        candidatos = [Path(c) for c in ("/opt/homebrew/bin", "/usr/local/bin", "/opt/local/bin")]
        executavel = "ffmpeg"
    for caminho in candidatos:
        try:
            if (caminho / executavel).exists():
                os.environ["PATH"] = str(caminho) + os.pathsep + os.environ.get("PATH", "")
                return True
        except OSError:
            continue
    return False


# ------------------------------------------------------ página de progresso --

PAGINA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Preparando o Estúdio de Cortes</title>
<style>
 :root{--fundo:#f2f3f6;--cartao:#fff;--tinta:#14181f;--fraca:#5a6371;
       --linha:#d4d9e1;--realce:#b45a06;--erro:#b3261e}
 @media(prefers-color-scheme:dark){:root{--fundo:#0f131a;--cartao:#161b23;
       --tinta:#e7ebf1;--fraca:#8a94a3;--linha:#2a323e;--realce:#f0a03c;--erro:#f2705f}}
 *{box-sizing:border-box}
 body{margin:0;min-height:100vh;display:grid;place-items:center;background:var(--fundo);
      color:var(--tinta);font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;padding:24px}
 .cartao{width:min(560px,100%);background:var(--cartao);border:1px solid var(--linha);
      border-radius:16px;padding:34px}
 .selo{width:40px;height:40px;border-radius:10px;background:var(--realce);
      display:grid;place-items:center;margin-bottom:22px}
 h1{font-size:22px;margin:0 0 6px;letter-spacing:-.02em}
 p.msg{color:var(--fraca);margin:0 0 22px;min-height:48px}
 .barra{height:8px;border-radius:99px;background:var(--fundo);overflow:hidden;
      border:1px solid var(--linha)}
 .barra>i{display:block;height:100%;width:2%;background:var(--realce);transition:width .45s}
 .log{margin-top:20px;max-height:172px;overflow-y:auto;font:12px/1.65 ui-monospace,Menlo,monospace;
      color:var(--fraca);background:var(--fundo);border:1px solid var(--linha);
      border-radius:9px;padding:11px 13px}
 .log div{padding:1px 0;word-break:break-word}
 .aviso,.erro{margin-top:18px;padding:13px 15px;border-radius:9px;font-size:14.5px}
 .aviso{background:color-mix(in srgb,var(--realce) 12%,transparent);
      border:1px solid color-mix(in srgb,var(--realce) 34%,transparent)}
 .erro{color:var(--erro);border:1px solid color-mix(in srgb,var(--erro) 40%,transparent);
      background:color-mix(in srgb,var(--erro) 10%,transparent)}
 .rodape{margin-top:20px;font-size:13.5px;color:var(--fraca)}
</style></head><body>
<div class="cartao">
 <div class="selo"><svg viewBox="0 0 24 24" width="22" height="22" fill="none"
   stroke="#fff" stroke-width="2.4" stroke-linecap="round">
   <path d="M4 5v14M20 5v14M4 9h16M4 15h16"/></svg></div>
 <h1 id="titulo">Preparando o aplicativo</h1>
 <p class="msg" id="mensagem">Só um instante…</p>
 <div class="barra"><i id="barra"></i></div>
 <div class="log" id="log"></div>
 <div id="extra"></div>
 <p class="rodape">Pode deixar esta aba aberta. Ela vira o aplicativo sozinha
    quando tudo estiver pronto.</p>
</div>
<script>
async function tique(){
  try{
    const e = await (await fetch('/estado',{cache:'no-store'})).json();
    titulo.textContent = e.titulo; mensagem.textContent = e.mensagem;
    barra.style.width = e.pct + '%';
    log.innerHTML = e.detalhes.map(d => '<div>' + d.replace(/[&<>]/g,
      c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c])) + '</div>').join('');
    log.scrollTop = log.scrollHeight;
    let x = '';
    if (e.erro) x += '<div class="erro">' + e.erro + '</div>';
    if (e.sem_ffmpeg) x += '<div class="aviso"><b>Sem o programa de vídeo.</b> ' +
      'O aplicativo funciona, mas não vai gerar os cortes até ele terminar de baixar.</div>';
    extra.innerHTML = x;
    if (e.pronto){ location.href = 'http://127.0.0.1:' + e.porta_app + '/'; return; }
  }catch(err){}
  setTimeout(tique, 700);
}
tique();
</script></body></html>
"""


class Manipulador(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802 - assinatura da biblioteca padrão
        if self.path.startswith("/estado"):
            with _trava:
                corpo = json.dumps(ESTADO).encode("utf-8")
            tipo = "application/json; charset=utf-8"
        else:
            corpo, tipo = PAGINA.encode("utf-8"), "text/html; charset=utf-8"
        self.send_response(200)
        self.send_header("Content-Type", tipo)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def log_message(self, *_):
        pass  # sem ruído no console


# -------------------------------------------------------------- preparação --


def rodar(comando, ao_sair=None):
    processo = subprocess.Popen(
        comando, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, bufsize=1,
        # o console do Windows não é UTF-8 por padrão: sem fixar a codificação,
        # um acento na saída do pip interrompe a leitura
        encoding="utf-8", errors="replace",
        env={**os.environ, "PYTHONUNBUFFERED": "1", "PIP_DISABLE_PIP_VERSION_CHECK": "1"})
    for linha in processo.stdout:
        linha = linha.rstrip()
        if linha and not linha.startswith(("  ", "\t")):
            anotar(detalhe=linha[:160])
        if ao_sair:
            ao_sair(linha)
    return processo.wait()


def instalar_o_resto(python_venv, codigo):
    """Transcrição e programa de vídeo, já com a interface no ar."""
    requisitos = codigo / "requirements.txt"
    marcador = python_venv.parent.parent / ".completo-ok"
    if not precisa_instalar(marcador, requisitos):
        return
    try:
        anotar(detalhe="preparando transcrição e vídeo em segundo plano…")
        if rodar([str(python_venv), "-m", "pip", "install", "-r", str(requisitos)]) == 0:
            marcador.write_text(assinatura(requisitos), encoding="utf-8")
            anotar(detalhe="transcrição e cortes prontos para usar")
        else:
            anotar(detalhe="não consegui preparar a transcrição desta vez")
    except Exception as erro:
        anotar(detalhe="transcrição indisponível: {}".format(erro))


def _subir_servidor(python_venv, codigo, ambiente, porta, registro):
    """Inicia o servidor guardando a saída dele num arquivo.

    A saída ia para o lixo. Quando o servidor morria ao iniciar, o motivo morria
    junto e sobrava "o aplicativo fechou sozinho", que não ajuda ninguém —
    nem quem usa, nem quem conserta.
    """
    try:
        registro.unlink()
    except OSError:
        pass
    saida = open(registro, "wb")
    return subprocess.Popen(
        [str(python_venv), "-m", "uvicorn", "app.main:app",
         "--host", "127.0.0.1", "--port", str(porta)],
        cwd=str(codigo), env=ambiente, stdout=saida, stderr=subprocess.STDOUT)


def _ler_registro(registro):
    try:
        return registro.read_text(encoding="utf-8", errors="replace").strip()
    except OSError:
        return ""


def _nucleo_saudavel(python_venv):
    """O essencial está realmente importável, ou só parece instalado?

    A marca de "já instalado" é gravada quando o pip termina; se o aplicativo
    for fechado durante a instalação de fundo, o ambiente pode ficar pela
    metade com a marca no lugar, e aí ninguém reinstala nada.
    """
    try:
        return subprocess.run(
            [str(python_venv), "-c",
             "import fastapi, uvicorn, pydantic, yt_dlp, certifi"],
            capture_output=True, timeout=120).returncode == 0
    except Exception:
        return False


def _reinstalar_nucleo(python_venv, codigo):
    requisitos = codigo / "requirements-nucleo.txt"
    marcador = python_venv.parent.parent / ".nucleo-ok"
    try:
        marcador.unlink()
    except OSError:
        pass
    ok = rodar([str(python_venv), "-m", "pip", "install", "--upgrade",
                "--force-reinstall", "-r", str(requisitos)]) == 0
    if ok and _nucleo_saudavel(python_venv):
        marcador.write_text(assinatura(requisitos), encoding="utf-8")
        return True
    return False


def preparar_e_iniciar():
    codigo, apoio = raiz_do_codigo(), pasta_de_apoio()
    venv = apoio / "ambiente"
    python_venv = python_do_ambiente(venv)

    try:
        if not python_venv.exists():
            anotar(titulo="Preparando o aplicativo",
                   mensagem="Criando o espaço isolado onde os componentes vão morar. "
                            "Isso acontece só na primeira vez.", pct=8, etapa="ambiente")
            if rodar([sys.executable, "-m", "venv", str(venv)]) != 0:
                shutil.rmtree(venv, ignore_errors=True)
                falhar("Não consegui criar o ambiente do Python.")
                return

        # O núcleo pesa poucos MB e já permite usar o aplicativo; a transcrição
        # passa de 120 MB. Instalar o núcleo primeiro tira o usuário da espera
        # em cerca de meio minuto, em vez de alguns minutos.
        requisitos_nucleo = codigo / "requirements-nucleo.txt"
        marcador_nucleo = venv / ".nucleo-ok"
        if precisa_instalar(marcador_nucleo, requisitos_nucleo):
            anotar(titulo="Baixando o essencial",
                   mensagem="São poucos MB. Em instantes o aplicativo abre.",
                   pct=18, etapa="nucleo")

            def acompanhar(linha):
                if "collecting " in linha.lower():
                    with _trava:
                        atual = ESTADO["pct"]
                    anotar(mensagem="Baixando " + linha.split("Collecting", 1)[-1].strip()[:46],
                           pct=min(atual + 3, 82))

            rodar([str(python_venv), "-m", "pip", "install", "--upgrade", "pip", "--quiet"])
            if rodar([str(python_venv), "-m", "pip", "install", "-r",
                      str(requisitos_nucleo)], ao_sair=acompanhar) != 0:
                falhar("Não consegui baixar os componentes. Verifique sua conexão "
                       "com a internet e abra o aplicativo de novo.")
                return
            marcador_nucleo.write_text(assinatura(requisitos_nucleo), encoding="utf-8")

        anotar(titulo="Quase lá", mensagem="Conferindo a instalação…", pct=86)
        if not _nucleo_saudavel(python_venv):
            anotar(mensagem="A instalação anterior ficou incompleta. Refazendo…",
                   pct=70, detalhe="ambiente incompleto; reinstalando o essencial")
            if not _reinstalar_nucleo(python_venv, codigo):
                falhar("Não consegui refazer a instalação. Verifique sua conexão "
                       "com a internet e abra o aplicativo de novo.")
                return

        anotar(titulo="Quase lá", mensagem="Conferindo os programas de vídeo…", pct=88)
        if not procurar_ffmpeg():
            with _trava:
                ESTADO["sem_ffmpeg"] = True

        # Uma instância antiga ainda no ar seria um problema silencioso: a nova
        # subiria noutra porta e o usuário continuaria olhando a tela velha.
        minha = versao_deste_pacote()
        ja_aberta = versao_em_execucao(PORTA_APP)
        if ja_aberta is not None and ja_aberta != minha:
            falhar(f"Já existe outra versão do aplicativo aberta (versão {ja_aberta}), "
                   f"e esta aqui é a {minha}. Feche a outra — a janela preta ou o "
                   f"ícone no Dock — e abra esta de novo.")
            return
        if ja_aberta == minha:
            anotar(detalhe=f"a versão {minha} já estava aberta; reaproveitando")
            with _trava:
                ESTADO.update(porta_app=PORTA_APP, pronto=True)
            return

        porta = porta_livre(PORTA_APP)
        with _trava:
            ESTADO["porta_app"] = porta
        anotar(titulo="Abrindo o aplicativo", mensagem="Ligando o servidor local…", pct=95)

        ambiente = dict(os.environ)
        ambiente["YTC_DIR_DADOS"] = str(apoio / "downloads")
        ambiente["PYTHONPATH"] = str(codigo)
        certificados = caminho_dos_certificados(python_venv)
        if not certificados:
            anotar(mensagem="Instalando os certificados de segurança…")
            rodar([str(python_venv), "-m", "pip", "install", "--quiet", "certifi"])
            certificados = caminho_dos_certificados(python_venv)
        if certificados:
            # o OpenSSL lê estas variáveis ao montar o contexto padrão
            ambiente["SSL_CERT_FILE"] = certificados
            ambiente["REQUESTS_CA_BUNDLE"] = certificados

        registro = apoio / "ultimo-erro.txt"
        servidor = _subir_servidor(python_venv, codigo, ambiente, porta, registro)

        for _ in range(240):
            if servidor.poll() is not None:
                # Uma tentativa de conserto antes de desistir: o ambiente pode
                # ter ficado pela metade se o aplicativo foi fechado durante a
                # instalação de fundo, que baixa mais de 150 MB.
                motivo = _ler_registro(registro)
                anotar(detalhe=motivo.splitlines()[-1][:160] if motivo else
                       "o servidor saiu sem dizer nada")
                # Reinstalar só serve para ambiente quebrado. Se o essencial
                # importa bem, o defeito é outro e refazer tudo só faz esperar.
                if _nucleo_saudavel(python_venv):
                    falhar("O aplicativo fechou sozinho ao iniciar. "
                           f"O motivo está em {registro} — me mande esse arquivo.",
                           motivo[-1200:] if motivo else "")
                    return
                anotar(titulo="Consertando a instalação",
                       mensagem="Algo no ambiente ficou incompleto. "
                                "Refazendo — leva um ou dois minutos.", pct=60)
                if _reinstalar_nucleo(python_venv, codigo):
                    servidor = _subir_servidor(python_venv, codigo, ambiente,
                                               porta, registro)
                    if servidor.poll() is None:
                        anotar(titulo="Abrindo o aplicativo",
                               mensagem="Conserto feito. Ligando…", pct=95)
                        continue
                    motivo = _ler_registro(registro)
                falhar("O aplicativo fechou sozinho ao iniciar. "
                       f"O motivo está em {registro} — me mande esse arquivo.",
                       motivo[-1200:] if motivo else "")
                return
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.4)
                if s.connect_ex(("127.0.0.1", porta)) == 0:
                    break
            time.sleep(0.5)
        else:
            falhar("O aplicativo demorou demais para responder.")
            return

        anotar(titulo="Pronto", mensagem="Abrindo…", pct=100, etapa="pronto")
        with _trava:
            ESTADO["pronto"] = True

        threading.Thread(target=instalar_o_resto, args=(python_venv, codigo),
                         daemon=True).start()
        servidor.wait()  # segura o processo enquanto o aplicativo estiver de pé

    except Exception as erro:
        falhar("Aconteceu um erro inesperado.",
               "{}: {}".format(type(erro).__name__, erro))


def main():
    porta_painel = porta_livre(PORTA_APP + 100)
    servidor = HTTPServer(("127.0.0.1", porta_painel), Manipulador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()

    endereco = "http://127.0.0.1:{}/".format(porta_painel)
    try:
        if sys.platform == "darwin":
            subprocess.Popen(["open", endereco])
        else:
            webbrowser.open(endereco)
    except Exception:
        pass
    try:
        print("Estudio de Cortes - painel em " + endereco)
    except Exception:
        pass

    preparar_e_iniciar()

    # Em caso de falha o processo NÃO pode encerrar aqui: a página de progresso
    # vive dentro dele e morreria junto, levando a mensagem de erro consigo — o
    # usuário veria apenas uma aba morta.
    with _trava:
        falhou = bool(ESTADO["erro"])
    if not falhou:
        return
    try:
        print("\n" + ESTADO["erro"] + "\n")
    except Exception:
        pass
    limite = time.time() + 1800
    try:
        while time.time() < limite:
            time.sleep(1.0)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
