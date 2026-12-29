"""Conversa com o Claude por dois caminhos com a mesma interface.

- assinatura: o programa `claude` (Claude Code) já conectado à conta do usuário;
- api: SDK oficial da Anthropic, com chave ou com o login do `ant`.
"""
import json, os, re, shutil, subprocess, tempfile, threading
from pathlib import Path

from . import config

PRECO = {"fable": (8, 40, .2), "opus": (4, 20, .2), "sonnet": (2, 10, .1), "haiku": (.1, .5, .01)}   # US$/milhão: entrada, saída, cache lido


class ErroClaude(RuntimeError):
    pass


SEM_CONTA = "A conta Claude não está conectada. Volte a Todos os artigos, clique em Entrar com a minha conta Claude e depois em Continuar a leitura."


class Cancelado(RuntimeError):
    pass


# --- esquemas curtos -------------------------------------------------------
S = {"type": "string"}
I = {"type": "integer"}
B = {"type": "boolean"}
def um(*vals): return {"type": "string", "enum": list(vals)}
def lista(x): return {"type": "array", "items": x}
def obj(**p): return {"type": "object", "properties": p, "required": list(p), "additionalProperties": False}


class _Vagas:
    """Limite de conversas ao mesmo tempo, relido a cada pedido."""
    def __init__(self):
        self.cond, self.uso = threading.Condition(), 0

    def entra(self, cancelado):
        with self.cond:
            while self.uso >= config.ler()["paralelo"]:
                if cancelado.is_set():
                    raise Cancelado()
                self.cond.wait(.5)
            self.uso += 1

    def sai(self):
        with self.cond:
            self.uso -= 1
            self.cond.notify()


_vagas = _Vagas()


def achar_cli():
    casa = Path.home()
    achado = shutil.which("claude")
    if achado:
        return achado
    for p in (casa / ".local/bin/claude", casa / ".local/bin/claude.exe", casa / ".claude/local/claude",
              Path("/opt/homebrew/bin/claude"), Path("/usr/local/bin/claude")):
        if p.exists():
            return str(p)
    return None


def motor(cfg=None):
    cfg = cfg or config.ler()
    if cfg["motor"] != "auto":
        return cfg["motor"]
    if cfg["chave_anthropic"]:
        return "api"
    return "assinatura"


def ambiente():
    """Ambiente do Claude Code sem chaves soltas: vale a conta da pessoa."""
    return {k: v for k, v in os.environ.items() if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "CLAUDECODE")}


def valida(valor, esquema, onde="resposta"):
    """Confere o básico do esquema (o motor já restringe; isto pega o que escapar)."""
    t = esquema.get("type")
    if t == "object":
        if not isinstance(valor, dict):
            raise ValueError(f"{onde}: esperava um objeto")
        for k, sub in esquema["properties"].items():
            if k not in valor:
                raise ValueError(f"{onde}: falta {k}")
            valida(valor[k], sub, f"{onde}.{k}")
    elif t == "array":
        if not isinstance(valor, list):
            raise ValueError(f"{onde}: esperava uma lista")
        for i, v in enumerate(valor):
            valida(v, esquema["items"], f"{onde}[{i}]")
    elif t == "string" and not isinstance(valor, str):
        raise ValueError(f"{onde}: esperava texto")
    elif t == "integer" and (not isinstance(valor, int) or isinstance(valor, bool)):
        raise ValueError(f"{onde}: esperava número inteiro")
    elif t == "boolean" and not isinstance(valor, bool):
        raise ValueError(f"{onde}: esperava verdadeiro ou falso")
    if "enum" in esquema and valor not in esquema["enum"]:
        raise ValueError(f"{onde}: valor fora da lista ({valor})")
    return valor


def json_do_texto(t):
    a, b = t.find("{"), t.rfind("}")
    if a < 0 or b < a:
        raise ValueError("a resposta não trouxe JSON")
    return json.loads(t[a:b + 1])


def pedir(sistema, blocos, esquema=None, esforco="medium", cancelado=None, progresso=None, gasto=None):
    """Faz um pedido e devolve texto (sem esquema) ou o objeto validado (com esquema)."""
    cancelado = cancelado or threading.Event()
    progresso = progresso or (lambda n: None)
    gasto = gasto or (lambda usd: None)
    cfg = config.ler()
    fn = _api if motor(cfg) == "api" else _cli
    for tentativa in range(3):
        progresso(-1)                  # na fila
        _vagas.entra(cancelado)
        progresso(0)
        try:
            if cancelado.is_set():
                raise Cancelado()
            r = fn(cfg, sistema, blocos, esquema, esforco, cancelado, progresso, gasto)
            if esquema:
                return valida(json_do_texto(r) if isinstance(r, str) else r, esquema)
            if r.strip():
                return r
            raise ValueError("resposta vazia")
        except ValueError as e:        # inclui JSONDecodeError
            if tentativa == 2:
                raise ErroClaude(f"O Claude respondeu fora do formato três vezes ({e}).") from e
        finally:
            _vagas.sai()


def _instrucao_json(esquema):
    return ("\n\nResponda SOMENTE com um objeto JSON válido, sem comentários e sem cercas de código, "
            "que siga este esquema:\n" + json.dumps(esquema, ensure_ascii=False))


def _cli(cfg, sistema, blocos, esquema, esforco, cancelado, progresso, gasto):
    exe = achar_cli()
    if not exe:
        raise ErroClaude(SEM_CONTA)
    em_lote = exe.lower().endswith((".cmd", ".bat"))     # no Windows, .cmd estraga aspas: sistema e esquema vão no texto
    blocos = [{k: v for k, v in b.items() if k != "cache_control"} for b in blocos]
    args = [exe, "-p", "--tools", "", "--strict-mcp-config", "--no-session-persistence", "--safe-mode",
            "--model", cfg["modelo"], "--effort", esforco, "--input-format", "stream-json",
            "--output-format", "stream-json", "--include-partial-messages", "--verbose"]
    if em_lote:
        blocos = [{"type": "text", "text": sistema}] + blocos
        if esquema:
            blocos = blocos + [{"type": "text", "text": _instrucao_json(esquema)}]
    else:
        args += ["--system-prompt", sistema]
        if esquema:
            args += ["--json-schema", json.dumps(esquema)]
    entrada = json.dumps({"type": "user", "message": {"role": "user", "content": blocos}}) + "\n"
    amb = ambiente()
    amb.setdefault("CLAUDE_CODE_MAX_OUTPUT_TOKENS", "64000")
    with tempfile.TemporaryDirectory(prefix="leitor-") as pasta, tempfile.TemporaryFile("w+", encoding="utf-8") as erros:
        p = subprocess.Popen(args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=erros, cwd=pasta, env=amb,
                             text=True, encoding="utf-8", creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        fim = threading.Event()

        def vigia():
            while not fim.wait(.4):
                if cancelado.is_set():
                    p.kill()
                    return

        def escreve():
            try:
                p.stdin.write(entrada)
                p.stdin.close()
            except OSError:
                pass
        threading.Thread(target=vigia, daemon=True).start()
        threading.Thread(target=escreve, daemon=True).start()
        res, n = None, 0
        try:
            for linha in p.stdout:
                try:
                    ev = json.loads(linha)
                except ValueError:
                    continue
                if ev.get("type") == "stream_event":
                    d = ev["event"].get("delta") or {}
                    n += len(d.get("text") or d.get("partial_json") or "")
                    progresso(n)
                elif ev.get("type") == "result":
                    res = ev
            p.wait()
        finally:
            fim.set()
            if p.poll() is None:
                p.kill()
        if cancelado.is_set():
            raise Cancelado()
        erros.seek(0)
        err = erros.read().strip()
    if not res:
        raise ErroClaude("O Claude Code parou sem responder. " + (err[-400:] or "Abra um terminal, rode `claude` e confira o login."))
    gasto(res.get("total_cost_usd") or 0)
    if res.get("is_error") or res.get("subtype", "success") != "success":
        if re.search(r"not logged in|/login|authenticat", str(res.get("result") or res.get("errors")), re.I):
            raise ErroClaude(SEM_CONTA)
        raise ErroClaude("Claude Code: " + str(res.get("result") or res.get("errors") or res.get("subtype"))[:400])
    if esquema and res.get("structured_output") is not None:
        return res["structured_output"]
    return res.get("result") or ""


def _api(cfg, sistema, blocos, esquema, esforco, cancelado, progresso, gasto):
    import anthropic
    try:
        cli = anthropic.Anthropic(max_retries=4, **({"api_key": cfg["chave_anthropic"]} if cfg["chave_anthropic"] else {}))
        config_saida = {"effort": esforco}
        if esquema:
            config_saida["format"] = {"type": "json_schema", "schema": esquema}
        extra = {}
        if not cfg["modelo"].startswith("claude-haiku"):
            extra = {"betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default"}
        n = 0
        with cli.beta.messages.stream(model=cfg["modelo"], max_tokens=64000, system=sistema,
                                      messages=[{"role": "user", "content": blocos}],
                                      output_config=config_saida, **extra) as fluxo:
            for ev in fluxo:
                if cancelado.is_set():
                    raise Cancelado()
                if ev.type == "content_block_delta" and ev.delta.type == "text_delta":
                    n += len(ev.delta.text)
                    progresso(n)
            m = fluxo.get_final_message()
    except anthropic.AuthenticationError as e:
        raise ErroClaude("A chave da API da Anthropic foi recusada. Confira em Ajustes.") from e
    except anthropic.RateLimitError as e:
        raise ErroClaude("Limite de uso da API atingido. Espere um pouco e clique em Tentar de novo.") from e
    except anthropic.APIStatusError as e:
        raise ErroClaude(f"A API da Anthropic devolveu o erro {e.status_code}: {str(e.message)[:300]}") from e
    except anthropic.APIConnectionError as e:
        raise ErroClaude("Sem conexão com a API da Anthropic.") from e
    except (TypeError, anthropic.AnthropicError) as e:      # sem credencial nenhuma
        raise ErroClaude(f"Não consegui falar com a API da Anthropic: {str(e)[:300]}") from e
    pin, pout, pc = next((v for k, v in PRECO.items() if k in cfg["modelo"]), PRECO["opus"])
    u = m.usage
    gasto((u.input_tokens * pin + (u.cache_creation_input_tokens or 0) * pin * 1.25 + (u.cache_read_input_tokens or 0) * pc + u.output_tokens * pout) / 1e6)
    if m.stop_reason == "refusal":
        raise ErroClaude("O Claude recusou este pedido por segurança. Tente refazer a etapa com outra instrução.")
    if m.stop_reason == "max_tokens":
        raise ErroClaude("A resposta ficou longa demais e foi cortada.")
    if m.stop_reason != "end_turn":
        raise ValueError(f"parada inesperada: {m.stop_reason}")
    textos = [b.text for b in m.content if b.type == "text"]
    return (textos[-1] if esquema else "".join(textos)) if textos else ""
