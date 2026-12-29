"""Conexão com a conta Claude num clique: instala o Claude Code, se faltar, e abre o login no navegador."""
import os, re, subprocess, tempfile, threading

from . import claude, config

_trava = threading.Lock()
_vez, _proc = 0, None
ESTADO = {"fase": "parado", "texto": "", "link": ""}      # parado | instalando | entrando | pronto | erro
OCULTA = getattr(subprocess, "CREATE_NO_WINDOW", 0)
SEM_INSTALAR = "Não consegui instalar o Claude Code. Confira a internet e tente de novo."


def _instalador():
    if os.name == "nt":
        return ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", "irm https://claude.ai/install.ps1 | iex"]
    return ["bash", "-c", "set -o pipefail; curl -fsSL https://claude.ai/install.sh | bash"]


def conectado():
    """Há com o que trabalhar? Chave guardada ou conta com login feito."""
    if claude.motor() == "api":
        return bool(config.ler()["chave_anthropic"])
    exe = claude.achar_cli()
    if not exe:
        return False
    try:
        r = subprocess.run([exe, "auth", "status"], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           timeout=20, env=claude.ambiente(), creationflags=OCULTA)
        return bool(claude.json_do_texto(r.stdout).get("loggedIn"))
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return False


def _abre(args, vez):
    global _proc
    with _trava:
        if vez != _vez:
            return None
        _proc = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 cwd=tempfile.gettempdir(), env=claude.ambiente(), creationflags=OCULTA)
        return _proc


def _mostra(vez, **k):
    with _trava:
        if vez == _vez:
            ESTADO.update(k)


def _le(p, ao_ler=lambda t: None):
    """Lê aos pedaços: o pedido de código do login não termina em quebra de linha."""
    t = b""
    while True:
        parte = os.read(p.stdout.fileno(), 4096)
        if not parte:
            p.wait()
            return re.sub(r"\x1b\[[0-9;?]*[A-Za-z]", "", t.decode("utf-8", "replace"))
        t += parte
        ao_ler(t.decode("utf-8", "replace"))


def _trabalha(vez):
    try:
        if not claude.achar_cli():
            _mostra(vez, fase="instalando", texto="Instalando o Claude Code. Leva um ou dois minutos.")
            p = _abre(_instalador(), vez)
            if not p:
                return
            p.stdin.close()
            relogio = threading.Timer(900, p.kill)
            relogio.start()
            saida = _le(p)
            relogio.cancel()
            if p.returncode or not claude.achar_cli():
                return _mostra(vez, fase="erro", texto=f"{SEM_INSTALAR} {saida.strip()[-300:]}".strip())
        config.gravar({"motor": "assinatura"})
        if not conectado():
            _mostra(vez, fase="entrando", texto="Entre com a sua conta na página que abriu no navegador e clique em Autorizar.")
            p = _abre([claude.achar_cli(), "auth", "login", "--claudeai"], vez)
            if not p:
                return
            def link(t):
                m = re.search(r"https://\S+/authorize\S*(?=\s)", t)
                if m:
                    _mostra(vez, link=m[0])
            saida = _le(p, link)
            if not conectado():
                fim = saida.split("prompted >")[-1].strip()[-300:]
                return _mostra(vez, fase="erro", link="", texto=f"O login não foi concluído. {fim}".strip())
        _mostra(vez, fase="pronto", texto="Conta Claude conectada.", link="")
    except Exception as e:
        _mostra(vez, fase="erro", link="", texto=f"Não consegui conectar: {str(e)[:300]}")


def comeca():
    global _vez
    cancela()
    with _trava:
        ESTADO.update(fase="instalando", texto="Verificando o Claude Code…", link="")
        vez = _vez
    threading.Thread(target=_trabalha, args=(vez,), daemon=True).start()


def cancela():
    global _vez
    with _trava:
        _vez += 1
        if _proc and _proc.poll() is None:
            _proc.kill()
        ESTADO.update(fase="parado", texto="", link="")


def codigo(texto):
    """Plano B do login: a página mostra um código e a pessoa cola no aplicativo."""
    texto = texto.strip()
    if not texto or "\n" in texto or ESTADO["fase"] != "entrando" or not _proc or _proc.poll() is not None:
        raise ValueError("O login não está esperando um código. Clique em Entrar de novo.")
    _proc.stdin.write((texto + "\n").encode())
    _proc.stdin.flush()
