"""Orquestração: baixar → transcrever → analisar → cortar → empacotar."""

from __future__ import annotations

import json
import shutil
import threading
import time
import traceback
import uuid
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

from . import baixador, cortador, ia, legendas, legendas_youtube, midia, pacote
from . import momentos as mod_momentos
from . import transcritor
from .config import config

# Peso de cada etapa no progresso geral (só as ativas são normalizadas).
PESOS = {"download": 45.0, "transcricao": 32.0, "analise": 5.0, "cortes": 18.0}
STATUS_FINAIS = {"concluido", "erro", "cancelado"}


@dataclass
class Job:
    id: str
    url: str
    modo: str = "transcricao"
    transcrever: bool = True
    gerar_cortes: bool = True
    usar_ia: bool = False
    idioma: str = "auto"
    modelo_whisper: str = ""
    altura_max: int | None = None
    qtd_cortes: int = 8
    dur_min: float = 30.0
    dur_max: float = 60.0

    status: str = "na_fila"
    etapa: str = "na fila"
    progresso: float = 0.0
    detalhe: str = ""
    erro: str = ""
    avisos: list[str] = field(default_factory=list)
    registro: list[dict] = field(default_factory=list)

    titulo: str = ""
    canal: str = ""
    duracao: float = 0.0
    thumb: str = ""
    id_video: str = ""

    arquivo_principal: str = ""
    tamanho_principal: int = 0
    tem_video: bool = False
    tem_audio: bool = False
    transcricao: dict = field(default_factory=dict)
    momentos: list[dict] = field(default_factory=list)
    cortes: list[dict] = field(default_factory=list)
    palavras_chave: list[str] = field(default_factory=list)

    pacote: dict = field(default_factory=dict)
    pacote_status: str = ""
    pacote_progresso: float = 0.0
    pacote_detalhe: str = ""
    pacote_erro: str = ""
    precisa_login: bool = False

    criado_em: float = field(default_factory=time.time)
    atualizado_em: float = field(default_factory=time.time)
    _cancelar: bool = field(default=False, repr=False)
    _cancelar_pacote: bool = field(default=False, repr=False)

    @property
    def diretorio(self) -> Path:
        return config.dir_job(self.id)

    @property
    def finalizado(self) -> bool:
        return self.status in STATUS_FINAIS

    def para_dict(self, *, resumido: bool = False) -> dict:
        d = {k: v for k, v in asdict(self).items() if not k.startswith("_")}
        d["finalizado"] = self.finalizado
        if resumido:
            for chave in ("transcricao", "momentos", "cortes", "registro", "pacote"):
                d.pop(chave, None)
            d["qtd_momentos"], d["qtd_cortes"] = len(self.momentos), len(self.cortes)
        return d


class GerenciadorJobs:
    """Guarda os jobs em memória, executa em background e persiste em disco."""

    def __init__(self, workers: int | None = None) -> None:
        self._jobs: dict[str, Job] = {}
        self._trava = threading.RLock()
        self._pool = ThreadPoolExecutor(max_workers=max(1, workers or config.workers),
                                        thread_name_prefix="job")
        self._carregar_do_disco()

    # -- ciclo de vida -----------------------------------------------------

    def criar(self, **campos: Any) -> Job:
        job = Job(id=uuid.uuid4().hex[:12], **campos)
        job.diretorio.mkdir(parents=True, exist_ok=True)
        with self._trava:
            self._jobs[job.id] = job
        self._salvar(job)
        self._pool.submit(self._executar, job)
        return job

    def obter(self, id_job: str) -> Job | None:
        with self._trava:
            return self._jobs.get(id_job)

    def listar(self) -> list[Job]:
        with self._trava:
            return sorted(self._jobs.values(), key=lambda j: j.criado_em, reverse=True)

    def cancelar(self, id_job: str) -> bool:
        job = self.obter(id_job)
        if not job or job.finalizado:
            return False
        job._cancelar = True
        self._anotar(job, "cancelamento solicitado…")
        return True

    def remover(self, id_job: str) -> bool:
        job = self.obter(id_job)
        if not job:
            return False
        job._cancelar = True
        with self._trava:
            self._jobs.pop(id_job, None)
        shutil.rmtree(job.diretorio, ignore_errors=True)
        return True

    def encerrar(self) -> None:
        for job in self.listar():
            if not job.finalizado:
                job._cancelar = True
        self._pool.shutdown(wait=False, cancel_futures=True)

    # -- progresso e registro ---------------------------------------------

    def _pesos_ativos(self, job: Job) -> dict[str, float]:
        if job.modo == "transcricao":
            ativos = {"transcricao": PESOS["transcricao"], "analise": PESOS["analise"]}
        else:
            ativos = {"download": PESOS["download"]}
            if job.transcrever:
                ativos["transcricao"] = PESOS["transcricao"]
                ativos["analise"] = PESOS["analise"]
                if job.gerar_cortes:
                    ativos["cortes"] = PESOS["cortes"]
        total = sum(ativos.values()) or 1.0
        return {k: v / total * 100.0 for k, v in ativos.items()}

    def _atualizar(self, job: Job, *, status: str | None = None, etapa: str | None = None,
                   detalhe: str | None = None, etapa_pct: float | None = None,
                   etapa_atual: str | None = None) -> None:
        if status:
            job.status = status
        if etapa:
            job.etapa = etapa
        if detalhe is not None:
            job.detalhe = detalhe
        if etapa_atual is not None and etapa_pct is not None:
            pesos = self._pesos_ativos(job)
            ordem = [k for k in ("download", "transcricao", "analise", "cortes")
                     if k in pesos]
            concluidas = (sum(pesos[k] for k in ordem[:ordem.index(etapa_atual)])
                          if etapa_atual in ordem else 0.0)
            job.progresso = round(min(100.0, concluidas
                                      + pesos.get(etapa_atual, 0.0) * (etapa_pct / 100.0)), 1)
        job.atualizado_em = time.time()
        self._salvar(job)

    def _anotar(self, job: Job, mensagem: str, nivel: str = "info") -> None:
        job.registro.append({"em": time.time(), "nivel": nivel, "mensagem": mensagem})
        job.registro[:] = job.registro[-200:]
        job.atualizado_em = time.time()

    def _cancelado(self, job: Job):
        return lambda: job._cancelar

    # -- persistência ------------------------------------------------------

    def _salvar(self, job: Job) -> None:
        try:
            job.diretorio.mkdir(parents=True, exist_ok=True)
            destino = job.diretorio / "job.json"
            temporario = destino.with_suffix(".json.tmp")
            temporario.write_text(json.dumps(job.para_dict(), ensure_ascii=False, indent=2),
                                  encoding="utf-8")
            temporario.replace(destino)  # gravação atômica
        except OSError:
            pass

    def _carregar_do_disco(self) -> None:
        if not config.dir_dados.exists():
            return
        campos = {f for f in Job.__dataclass_fields__ if not f.startswith("_")}
        for arquivo in sorted(config.dir_dados.glob("*/job.json")):
            try:
                dados = json.loads(arquivo.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                continue
            dados.pop("finalizado", None)
            job = Job(**{k: v for k, v in dados.items() if k in campos})
            if not job.finalizado:
                # o processo morreu no meio: o job não anda sozinho
                job.status = "erro"
                job.erro = job.erro or "Interrompido: o aplicativo foi reiniciado."
            self._jobs[job.id] = job

    # -- pipeline ----------------------------------------------------------

    def _executar(self, job: Job) -> None:
        try:
            if job.modo == "transcricao":
                self._pipeline_transcricao(job)
            else:
                self._pipeline_completo(job)
        except (baixador.DownloadCancelado, transcritor.TranscricaoCancelada,
                cortador.CorteCancelado):
            job.status, job.etapa = "cancelado", "cancelado"
            self._anotar(job, "Job cancelado.", "aviso")
            self._salvar(job)
        except baixador.PrecisaLogin as exc:
            job.status, job.etapa = "erro", "erro"
            job.erro, job.precisa_login = str(exc), True
            self._anotar(job, "O YouTube pediu login para este vídeo.", "aviso")
            self._salvar(job)
        except Exception as exc:
            job.status, job.etapa = "erro", "erro"
            job.erro = str(exc) or exc.__class__.__name__
            self._anotar(job, f"Erro: {job.erro}", "erro")
            self._anotar(job, traceback.format_exc(limit=4), "debug")
            self._salvar(job)

    def _transcricao_do_youtube(self, job: Job) -> dict | None:
        """Legendas do próprio YouTube: instantâneas e sem baixar mídia."""
        self._atualizar(job, status="transcrevendo",
                        etapa="buscando a transcrição no YouTube",
                        etapa_atual="transcricao", etapa_pct=20.0,
                        detalhe="nenhum vídeo é baixado nesta etapa")
        try:
            transcricao = legendas_youtube.obter_transcricao(job.url, job.idioma)
        except legendas_youtube.SemLegendas as motivo:
            self._anotar(job, f"Sem legendas no YouTube ({motivo}).", "aviso")
            return None
        except Exception as erro:
            self._anotar(job, f"Não consegui ler as legendas: {erro}", "aviso")
            return None

        self._anotar(job, f"Transcrição obtida do YouTube: "
                          f"{len(transcricao['segmentos'])} falas, "
                          f"idioma {transcricao['idioma']} ({transcricao['modelo']})")
        self._atualizar(job, etapa_atual="transcricao", etapa_pct=100.0)
        return transcricao

    def _pipeline_transcricao(self, job: Job) -> None:
        """Modo enxuto: só a transcrição e os momentos, sem baixar nada."""
        dir_saida = job.diretorio
        try:
            info = baixador.obter_info(job.url)
            job.titulo = info.get("titulo") or ""
            job.canal = info.get("canal") or ""
            job.duracao = float(info.get("duracao") or 0.0)
            job.thumb = info.get("thumb") or ""
            job.id_video = info.get("id") or ""
        except baixador.PrecisaLogin:
            raise                    # caso próprio: tem solução e tela própria
        except baixador.ErroDownload as erro:
            self._anotar(job, f"Não consegui ler os dados do vídeo: {erro}", "aviso")

        transcricao = self._transcricao_do_youtube(job)
        if transcricao is None:
            transcricao = self._transcrever_pelo_audio(job, dir_saida)

        job.transcricao = transcricao
        job.duracao = job.duracao or transcricao.get("duracao", 0.0)
        self._gravar_transcricao(job, dir_saida / "transcricao", transcricao)
        self._analisar_e_concluir(job, dir_saida, transcricao, principal=None)

    def _transcrever_pelo_audio(self, job: Job, dir_saida: Path) -> dict:
        """Sem legendas: baixa só o áudio e transcreve localmente."""
        if not transcritor.disponivel():
            raise RuntimeError(
                "Este vídeo não tem legendas no YouTube e o motor de transcrição "
                "ainda não está pronto. Tente de novo em alguns minutos.")
        self._anotar(job, "Sem legendas: vou baixar só o áudio para transcrever.")
        resultado = baixador.baixar(
            job.url, dir_saida / "trabalho", modo="audio",
            ao_progredir=lambda p, d: self._atualizar(job, etapa="baixando o áudio",
                                                      detalhe=d),
            cancelado=self._cancelado(job))
        job.titulo = job.titulo or resultado.titulo
        job.duracao = job.duracao or resultado.duracao

        audio = resultado.caminho
        if config.tem_ffmpeg:
            try:
                audio = midia.extrair_audio_para_transcricao(
                    resultado.caminho, dir_saida / "trabalho" / "audio-16k.wav")
            except midia.ErroFFmpeg:
                pass
        return transcritor.transcrever(
            audio, tamanho=job.modelo_whisper or None, idioma=job.idioma,
            duracao_total=job.duracao,
            ao_progredir=lambda p, d: self._atualizar(job, etapa_atual="transcricao",
                                                      etapa_pct=p, detalhe=d),
            cancelado=self._cancelado(job))

    def _pipeline_completo(self, job: Job) -> None:
        dir_saida = job.diretorio
        self._atualizar(job, status="baixando", etapa="baixando do YouTube",
                        etapa_atual="download", etapa_pct=0.0, detalhe="conectando…")
        self._anotar(job, f"Baixando ({job.modo}): {job.url}")

        resultado = baixador.baixar(
            job.url, dir_saida / "original", modo=job.modo, altura_max=job.altura_max,
            ao_progredir=lambda p, d: self._atualizar(job, etapa_atual="download",
                                                      etapa_pct=p, detalhe=d),
            cancelado=self._cancelado(job))

        principal = baixador.renomear_para_titulo(resultado.caminho, resultado.titulo)
        job.titulo, job.canal = resultado.titulo, resultado.canal
        job.duracao, job.thumb = resultado.duracao, resultado.url_thumb
        job.id_video = resultado.id_video
        job.arquivo_principal = str(principal.relative_to(dir_saida))
        job.tamanho_principal = principal.stat().st_size
        job.tem_video, job.tem_audio = resultado.tem_video, resultado.tem_audio
        self._anotar(job, f"Arquivo pronto: {principal.name} "
                          f"({job.tamanho_principal / 1_048_576:.1f} MB)")
        self._atualizar(job, etapa_atual="download", etapa_pct=100.0, detalhe="")

        if not job.transcrever:
            self._concluir(job)
            return

        # legendas do YouTube são instantâneas; o Whisper é o plano B
        transcricao = self._transcricao_do_youtube(job)
        if transcricao is None:
            if not transcritor.disponivel():
                job.avisos.append("Transcrição pulada: o motor ainda não está pronto.")
                self._anotar(job, job.avisos[-1], "aviso")
                self._concluir(job)
                return
            audio = self._preparar_audio(job, principal, resultado)
            if audio is None:
                self._concluir(job)
                return
            self._atualizar(job, status="transcrevendo", etapa="transcrevendo o áudio",
                            etapa_atual="transcricao", etapa_pct=0.0)
            transcricao = transcritor.transcrever(
                audio, tamanho=job.modelo_whisper or None, idioma=job.idioma,
                duracao_total=job.duracao,
                ao_progredir=lambda p, d: self._atualizar(job, etapa_atual="transcricao",
                                                          etapa_pct=p, detalhe=d),
                cancelado=self._cancelado(job))

        job.transcricao = transcricao
        self._gravar_transcricao(job, dir_saida / "transcricao", transcricao)
        self._analisar_e_concluir(job, dir_saida, transcricao, principal)

    def _preparar_audio(self, job: Job, principal: Path,
                        resultado: baixador.ResultadoDownload) -> Path | None:
        """WAV 16 kHz para o Whisper, mesmo no modo 'só vídeo'."""
        dir_trabalho = job.diretorio / "trabalho"
        dir_trabalho.mkdir(parents=True, exist_ok=True)
        origem = principal

        if not resultado.tem_audio:
            # trilha de vídeo pura não tem som: busca o áudio só para transcrever
            self._anotar(job, "Modo 'só vídeo': baixando o áudio apenas para transcrever.")
            try:
                origem = baixador.baixar(job.url, dir_trabalho, modo="audio",
                                         cancelado=self._cancelado(job)).caminho
            except baixador.DownloadCancelado:
                raise
            except baixador.ErroDownload as exc:
                job.avisos.append(f"Transcrição pulada: {exc}")
                self._anotar(job, job.avisos[-1], "aviso")
                return None

        if not config.tem_ffmpeg:
            return origem
        try:
            return midia.extrair_audio_para_transcricao(
                origem, dir_trabalho / "audio-16k.wav")
        except midia.ErroFFmpeg as exc:
            job.avisos.append(f"Transcrição pulada: {exc}")
            self._anotar(job, job.avisos[-1], "aviso")
            return None

    def _analisar_e_concluir(self, job: Job, dir_saida: Path, transcricao: dict,
                             principal: Path | None) -> None:
        segmentos = transcricao["segmentos"]
        if not segmentos:
            job.avisos.append("Nenhuma fala encontrada — sem momentos nem cortes.")
            self._anotar(job, job.avisos[-1], "aviso")
            self._concluir(job)
            return

        self._atualizar(job, status="analisando",
                        etapa="procurando os momentos cruciais",
                        etapa_atual="analise", etapa_pct=20.0)
        lista = self._analisar(job, segmentos)
        job.momentos = [m.para_dict() for m in lista]
        job.palavras_chave = mod_momentos.palavras_chave(segmentos)
        (dir_saida / "transcricao").mkdir(parents=True, exist_ok=True)
        (dir_saida / "transcricao" / "momentos.json").write_text(
            json.dumps({"palavras_chave": job.palavras_chave, "momentos": job.momentos},
                       ensure_ascii=False, indent=2), encoding="utf-8")
        self._anotar(job, f"{len(lista)} momentos identificados.")
        self._atualizar(job, etapa_atual="analise", etapa_pct=100.0)

        if principal is None or not job.gerar_cortes or not lista:
            self._concluir(job)
            return
        if not config.tem_ffmpeg:
            job.avisos.append("Cortes pulados: o programa de vídeo ainda não está pronto.")
            self._anotar(job, job.avisos[-1], "aviso")
            self._concluir(job)
            return

        self._atualizar(job, status="cortando", etapa="gerando os cortes",
                        etapa_atual="cortes", etapa_pct=0.0)
        job.cortes = cortador.gerar_cortes(
            principal, lista, dir_saida / "cortes", prefixo_titulo=job.titulo,
            ao_progredir=lambda p, d: self._atualizar(job, etapa_atual="cortes",
                                                      etapa_pct=p, detalhe=d),
            cancelado=self._cancelado(job))
        (dir_saida / "cortes" / "cortes.json").write_text(
            json.dumps(job.cortes, ensure_ascii=False, indent=2), encoding="utf-8")
        self._anotar(job, f"{len(job.cortes)} cortes gerados.")
        self._concluir(job)

    def _analisar(self, job: Job, segmentos: list[dict]) -> list[mod_momentos.Momento]:
        """A heurística local é sempre calculada; a IA, quando pedida, refina."""
        locais = mod_momentos.encontrar_momentos(
            segmentos, quantidade=job.qtd_cortes, dur_min=job.dur_min,
            dur_max=job.dur_max, duracao_video=job.duracao or None)
        if not job.usar_ia:
            return locais
        if not ia.disponivel():
            job.avisos.append("IA não usada: cadastre a chave da Anthropic. "
                              "Foram usados os momentos da análise local.")
            self._anotar(job, job.avisos[-1], "aviso")
            return locais

        self._atualizar(job, detalhe="consultando a IA para ranquear os momentos…")
        try:
            refinados = ia.refinar_momentos(segmentos, titulo=job.titulo,
                                            duracao=job.duracao, quantidade=job.qtd_cortes,
                                            dur_min=job.dur_min, dur_max=job.dur_max)
        except Exception as exc:
            job.avisos.append(f"IA indisponível ({exc}). Usei a análise local.")
            self._anotar(job, job.avisos[-1], "aviso")
            return locais

        ajustados = cortador.ajustar_para_falas(
            refinados, segmentos, dur_min=job.dur_min, dur_max=job.dur_max,
            duracao_video=job.duracao or None)
        if not ajustados:
            job.avisos.append("A IA não devolveu momentos válidos; usei a análise local.")
            self._anotar(job, job.avisos[-1], "aviso")
            return locais
        self._anotar(job, f"IA selecionou {len(ajustados)} momentos.")
        return ajustados[:job.qtd_cortes]

    def _gravar_transcricao(self, job: Job, destino: Path, transcricao: dict) -> None:
        destino.mkdir(parents=True, exist_ok=True)
        segmentos = transcricao["segmentos"]
        base = midia.nome_seguro(job.titulo, limite=48) or "transcricao"
        for nome, conteudo in {
            f"{base}.txt": legendas.para_texto(segmentos),
            f"{base}-com-tempo.txt": legendas.para_texto_com_tempo(segmentos),
            f"{base}.srt": legendas.para_srt(segmentos),
            f"{base}.vtt": legendas.para_vtt(segmentos),
            f"{base}.json": json.dumps(transcricao, ensure_ascii=False, indent=2),
        }.items():
            (destino / nome).write_text(conteudo, encoding="utf-8")

    def _concluir(self, job: Job) -> None:
        job.status, job.etapa = "concluido", "concluído"
        job.progresso, job.detalhe = 100.0, ""
        self._anotar(job, "Job concluído.")
        self._salvar(job)

    # -- pacote de conteúdo ------------------------------------------------

    def gerar_pacote(self, id_job: str) -> bool:
        job = self.obter(id_job)
        if not job or job.pacote_status == "gerando":
            return False
        if not (job.transcricao or {}).get("segmentos"):
            return False
        job.pacote_status, job.pacote_progresso = "gerando", 0.0
        job.pacote_detalhe, job.pacote_erro = "começando", ""
        job._cancelar_pacote = False
        self._salvar(job)
        self._pool.submit(self._executar_pacote, job)
        return True

    def cancelar_pacote(self, id_job: str) -> bool:
        job = self.obter(id_job)
        if not job or job.pacote_status != "gerando":
            return False
        job._cancelar_pacote = True
        return True

    def _executar_pacote(self, job: Job) -> None:
        def progresso(pct: float, mensagem: str) -> None:
            job.pacote_progresso = round(min(100.0, pct), 1)
            job.pacote_detalhe = mensagem
            job.atualizado_em = time.time()
            self._salvar(job)

        try:
            self._anotar(job, "Gerando o pacote de conteúdo…")
            job.pacote = pacote.gerar_pacote(
                job.transcricao, titulo_video=job.titulo,
                destino=job.diretorio / "pacote", ao_progredir=progresso,
                cancelado=lambda: job._cancelar_pacote)
            job.pacote_status, job.pacote_progresso = "pronto", 100.0
            job.pacote_detalhe = ""
            self._anotar(job, f"Pacote pronto: "
                              f"{sum(job.pacote['contagens'].values())} palavras em "
                              f"{len(job.pacote['arquivos'])} arquivos.")
        except pacote.PacoteCancelado:
            job.pacote_status, job.pacote_detalhe = "cancelado", ""
            self._anotar(job, "Geração do pacote cancelada.", "aviso")
        except Exception as erro:
            job.pacote_status = "erro"
            job.pacote_erro = str(erro) or erro.__class__.__name__
            job.pacote_detalhe = ""
            self._anotar(job, f"Falha ao gerar o pacote: {job.pacote_erro}", "erro")
        finally:
            self._salvar(job)


gerenciador = GerenciadorJobs()
