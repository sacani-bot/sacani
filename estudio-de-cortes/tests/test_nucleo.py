"""Rede de proteção: cada teste aqui guarda um defeito que já aconteceu."""

from __future__ import annotations

import inspect
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app import cortador, legendas, legendas_youtube, midia, momentos  # noqa: E402
from app.momentos import Fala  # noqa: E402


def falar(textos, passo=5.0):
    return [{"inicio": i * passo, "fim": (i + 1) * passo, "texto": t}
            for i, t in enumerate(textos)]


# --------------------------------------------------------------- legendas --

def test_timestamp_passa_de_uma_hora():
    assert legendas.formatar_timestamp(3661.234) == "01:01:01,234"
    assert legendas.formatar_relogio(95) == "01:35"


def test_srt_numera_do_um():
    srt = legendas.para_srt(falar(["um", "dois"]))
    assert srt.splitlines()[0] == "1"
    assert "-->" in srt


# ------------------------------------------------------------- stopwords --

@pytest.mark.parametrize("palavra", ["então", "não", "você", "and", "the", "that"])
def test_stopword_acentuada_e_inglesa_esta_normalizada(palavra):
    """O texto era normalizado e a lista não: 'então' virava palavra-chave.

    'and' simplesmente faltava na lista do inglês.
    """
    assert momentos.normalizar(palavra) in momentos.STOPWORDS


def test_palavras_chave_ignoram_enchimento():
    segs = falar(["então né pessoal", "o exoplaneta tem atmosfera de metano",
                  "então né", "a atmosfera do exoplaneta surpreendeu"] * 3)
    chaves = momentos.palavras_chave(segs)
    assert "entao" not in chaves and "ne" not in chaves
    assert any(c in chaves for c in ("exoplaneta", "atmosfera"))


# --------------------------------------------------------------- momentos --

def test_momentos_nao_se_sobrepoem():
    segs = falar([f"descoberta número {i} sobre a atmosfera do planeta" for i in range(40)])
    ms = momentos.encontrar_momentos(segs, quantidade=5, dur_min=30, dur_max=60)
    intervalos = sorted((m.inicio, m.fim) for m in ms)
    assert all(intervalos[i][1] <= intervalos[i + 1][0] for i in range(len(intervalos) - 1))


def test_nao_completa_com_enchimento():
    """Pedir 8 num vídeo fraco devolvia 8; agora devolve só o que se sustenta."""
    segs = falar(["é", "né", "então", "tá", "hum"] * 14)
    assert len(momentos.encontrar_momentos(segs, quantidade=8, dur_min=30, dur_max=60)) <= 4


def test_titulo_sai_de_frase_inteira():
    """Antes o título era uma fatia de tempo: 'Light years wide, making it'."""
    falas = [Fala(0, 0, 5, "anos-luz de largura, maior que a própria galáxia.", 1.0),
             Fala(1, 5, 12, "O rastro é uma trilha de estrelas deixada pelo buraco negro "
                            "que escapou da galáxia onde nasceu.", 2.0)]
    titulo = momentos._titulo_da_janela(falas)
    assert titulo.startswith("O rastro")


def test_titulo_sem_pontuacao_nao_quebra():
    falas = [Fala(0, 0, 5, "legenda automática sem ponto final nenhum", 1.0)]
    assert momentos._titulo_da_janela(falas).startswith("Legenda")


# ---------------------------------------------------------------- cortes ---

def test_corte_curto_demais_cresce():
    segs = falar([f"fala {i}" for i in range(30)], passo=4.0)
    m = momentos.Momento(1, 10.3, 21.7, 1.0, "t", "x", [])
    ajustado = cortador.ajustar_para_falas([m], segs, dur_min=30, dur_max=60)[0]
    assert ajustado.duracao >= 30


def test_corte_no_fim_do_video_puxa_o_comeco():
    """No fim não há para onde esticar: o começo é que recua."""
    segs = falar([f"fala {i}" for i in range(50)], passo=4.0)
    m = momentos.Momento(1, 175.0, 200.0, 1.0, "t", "x", [])
    ajustado = cortador.ajustar_para_falas([m], segs, dur_min=30, dur_max=60,
                                           duracao_video=200.0)[0]
    assert ajustado.duracao >= 30 and ajustado.fim <= 200.0


# --------------------------------------------------------------- arquivos --

def test_nome_seguro_tira_o_que_quebra_o_sistema():
    assert midia.nome_seguro("Ação — 2024 | Parte 1") == "Acao-2024-Parte-1"
    assert midia.nome_seguro("CON") != "CON"          # nome reservado no Windows
    assert "/" not in midia.nome_seguro("a/b")


def test_comando_de_corte_busca_antes_de_abrir():
    comando = midia.montar_comando_corte("ffmpeg", Path("e.mp4"), Path("s.mp4"),
                                         10.0, 40.0, tem_video=True)
    assert comando.index("-ss") < comando.index("-i")


# --------------------------------------------------------------- legendas --

def test_srv1_respeita_duracao_e_desescapa_duas_vezes():
    xml = ('<transcript><text start="1.0" dur="2.5">o &amp;quot;buraco&amp;quot; '
           'negro</text></transcript>')
    segs = legendas_youtube._ler_srv(xml)
    assert segs[0]["fim"] == pytest.approx(3.5)
    assert '"buraco"' in segs[0]["texto"]


def test_idioma_da_familia_vem_antes_da_variante():
    """'en' chegava antes de 'pt-BR-x-auto' numa transcrição pedida em pt."""
    ordem = legendas_youtube._ordenar_idiomas(["en", "pt-BR-x-auto", "es"])
    assert ordem[0].startswith("pt")


def test_legenda_manual_ganha_da_automatica():
    info = {"subtitles": {"pt": [{"ext": "json3", "url": "u-manual"}]},
            "automatic_captions": {"pt": [{"ext": "json3", "url": "u-auto"}]}}
    codigo, endereco, automatica = legendas_youtube.escolher_faixa(info, "pt")
    assert endereco == "u-manual" and automatica is False


# --------------------------------------------------------------- download --

def test_erro_de_cookie_nao_sequestra_a_mensagem():
    """O usuário lia o erro do plano B e ia procurar defeito no navegador."""
    from app.baixador import _erro_mais_util

    escolhido = _erro_mais_util([
        ("", Exception("Sign in to confirm you're not a bot")),
        ("cookies do Chrome", Exception("Could not copy Chrome cookie database"))])
    assert "bot" in str(escolhido)


@pytest.mark.parametrize("texto", [
    "Could not copy Chrome cookie database",      # o erro real do usuário
    "could not find chrome cookies database",     # a variante que eu filtrava
    "Permission denied reading Safari cookies",
    "unsupported browser: opera",
])
def test_falha_de_navegador_nao_e_veredito_sobre_o_video(texto):
    """Este é o defeito que derrubou o teste do usuário.

    Ler cookies do navegador é plano B, e falha quase sempre: o banco do Chrome
    fica travado enquanto o Chrome está aberto — e ele está aberto justamente
    para usar o aplicativo. Antes esse erro passava por recusa definitiva do
    YouTube, abortava a busca pelos caminhos restantes e ainda aparecia como a
    explicação final.
    """
    from app.baixador import _falha_do_plano_b, _vale_tentar_de_novo

    erro = Exception(texto)
    assert _falha_do_plano_b(erro), "tem de ser reconhecido como falha do plano B"
    # o teste de continuar vinha só daqui, e era aqui que a busca morria
    assert _falha_do_plano_b(erro) or _vale_tentar_de_novo(erro)


def test_mensagem_perde_cores_e_erros_repetidos():
    from app.baixador import limpar_mensagem

    cru = "\x1b[0;31mERROR:\x1b[0m \x1b[0;31mERROR:\x1b[0m Could not copy"
    assert limpar_mensagem(cru) == "Could not copy"


def test_arquivo_de_cookies_vem_antes_do_navegador(tmp_path, monkeypatch):
    """A saída de emergência tem de ser tentada antes do plano que quase sempre falha."""
    from app import baixador

    arquivo = tmp_path / "cookies.txt"
    arquivo.write_text("# Netscape HTTP Cookie File\n", encoding="utf-8")
    monkeypatch.setattr(baixador, "arquivo_de_cookies", lambda: arquivo)
    rotulos = [r for r, _ in baixador._estrategias()]
    assert any("arquivo" in r for r in rotulos)
    assert rotulos.index(next(r for r in rotulos if "arquivo" in r)) <= 2


def test_sem_ffmpeg_nao_pede_formato_que_precisa_dele():
    """Pedir '+' sem ffmpeg fazia o yt-dlp abortar em vez de baixar algo."""
    from app.baixador import _seletor_formato

    assert "+" not in _seletor_formato("ambos", None, tem_ffmpeg=False)
    assert "+" in _seletor_formato("ambos", None, tem_ffmpeg=True)


# --------------------------------------------------------------- cookies --

def test_cookies_recusam_texto_que_nao_e_cookie(tmp_path, monkeypatch):
    from app import cookies

    monkeypatch.setattr(cookies, "caminho", lambda: tmp_path / "cookies.txt")
    for lixo in ("", "   ", "isso não é cookie", "# só comentário"):
        with pytest.raises(cookies.CookiesInvalidos):
            cookies.gravar(lixo)


def test_cookies_exigem_dominio_do_youtube(tmp_path, monkeypatch):
    """Exportar a aba errada é o engano mais provável; melhor avisar na hora."""
    from app import cookies

    monkeypatch.setattr(cookies, "caminho", lambda: tmp_path / "cookies.txt")
    outro = ".exemplo.com\tTRUE\t/\tTRUE\t1800000000\tNOME\tvalor"
    with pytest.raises(cookies.CookiesInvalidos, match="YouTube"):
        cookies.gravar(outro)


def test_cookies_validos_sao_guardados_so_para_o_dono(tmp_path, monkeypatch):
    from app import cookies

    alvo = tmp_path / "cookies.txt"
    monkeypatch.setattr(cookies, "caminho", lambda: alvo)
    bom = (".youtube.com\tTRUE\t/\tTRUE\t1800000000\tLOGIN_INFO\tabc\n"
           ".youtube.com\tTRUE\t/\tTRUE\t1800000000\tSID\tdef")
    assert cookies.gravar(bom)["total"] == 2
    assert alvo.read_text(encoding="utf-8").startswith("# Netscape HTTP Cookie File")
    assert alvo.stat().st_mode & 0o077 == 0        # é credencial
    assert cookies.remover()["configurado"] is False


def test_recusa_por_login_tem_caso_proprio():
    """A mensagem crua do yt-dlp despeja dois endereços do GitHub no usuário."""
    from app.baixador import MENSAGEM_LOGIN, e_recusa_por_login

    assert e_recusa_por_login(
        "ERROR: [youtube] X: Sign in to confirm you're not a bot. "
        "Use --cookies-from-browser or --cookies for the authentication.")
    assert not e_recusa_por_login("HTTP Error 404: Not Found")
    assert "github" not in MENSAGEM_LOGIN.lower()


def test_recusa_por_login_nao_aborta_antes_dos_cookies():
    """A tentativa com cookies existe para resolver justamente essa recusa.

    Abortar no primeiro "sign in to confirm" fazia o arquivo de cookies nunca
    ser usado: o usuário instalava a extensão, salvava, tentava de novo e
    recebia a mesma mensagem.
    """
    from app import baixador

    erro = Exception("Sign in to confirm you're not a bot")
    assert baixador._vale_tentar_de_novo(erro), "tem de seguir para o caminho seguinte"
    fonte = inspect.getsource(baixador.obter_info_bruta) + inspect.getsource(baixador.baixar)
    assert "raise PrecisaLogin" not in fonte.split("if info is None")[0], (
        "nenhum aborto por login antes de esgotar os caminhos")


def test_cookies_salvos_destravam_o_video(tmp_path, monkeypatch):
    """O teste que prova a função inteira, do arquivo salvo ao vídeo liberado."""
    import types

    from app import baixador

    arquivo = tmp_path / "cookies.txt"
    arquivo.write_text("# Netscape HTTP Cookie File\n"
                       ".youtube.com\tTRUE\t/\tTRUE\t1800000000\tSID\tx\n",
                       encoding="utf-8")
    monkeypatch.setattr(baixador, "arquivo_de_cookies", lambda: arquivo)
    tentadas = []

    class FalsoYDL:
        def __init__(self, opcoes):
            self.opcoes = opcoes

        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def extract_info(self, url, download=False):
            com_cookies = "cookiefile" in self.opcoes
            tentadas.append("cookies" if com_cookies else "sem cookies")
            if com_cookies:
                return {"id": "X", "title": "liberado", "duration": 60, "formats": []}
            raise Exception("ERROR: Sign in to confirm you're not a bot")

    monkeypatch.setattr(baixador, "_importar_ytdlp",
                        lambda: types.SimpleNamespace(YoutubeDL=FalsoYDL))
    assert baixador.obter_info_bruta("https://youtu.be/X")["title"] == "liberado"
    assert "cookies" in tentadas, "a tentativa com cookies tem de ser alcançada"


def test_sem_saida_explica_o_login_em_vez_de_despejar_o_yt_dlp(tmp_path, monkeypatch):
    import types

    from app import baixador

    monkeypatch.setattr(baixador, "arquivo_de_cookies", lambda: None)

    class SempreRecusa:
        def __init__(self, _):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def extract_info(self, url, download=False):
            raise Exception("ERROR: Sign in to confirm you're not a bot. "
                            "See https://github.com/yt-dlp/yt-dlp/wiki/FAQ")

    monkeypatch.setattr(baixador, "_importar_ytdlp",
                        lambda: types.SimpleNamespace(YoutubeDL=SempreRecusa))
    with pytest.raises(baixador.PrecisaLogin) as capturado:
        baixador.obter_info_bruta("https://youtu.be/X")
    assert "github" not in str(capturado.value).lower()
