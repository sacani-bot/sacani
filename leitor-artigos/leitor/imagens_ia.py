"""Geração das imagens ultrarrealistas da apresentação (Gemini ou OpenAI, com a chave do usuário)."""
import base64, io

import httpx
from PIL import Image

from . import config

REGRAS = ("Ultra-realistic photograph, shot on a full-frame camera, natural physically plausible light, fine texture detail, "
          "cinematic wide 16:9 composition. Absolutely no text, letters, numbers, labels, logos, watermarks, charts or user interface. "
          "Not an illustration, not a 3D render look, no neon sci-fi glow. Scene: ")


class ErroImagem(RuntimeError):
    pass


def disponivel(cfg=None):
    cfg = cfg or config.ler()
    return cfg["imagens"] in ("gemini", "openai") and bool(cfg["chave_" + cfg["imagens"]])


def gerar(descricao, saida):
    cfg = config.ler()
    if not disponivel(cfg):
        raise ErroImagem("Nenhum gerador de imagens configurado em Ajustes.")
    prompt = REGRAS + descricao
    if cfg["imagens"] == "gemini":
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['modelo_gemini']}:generateContent"
        cab = {"x-goog-api-key": cfg["chave_gemini"]}
        corpo = {"contents": [{"parts": [{"text": prompt}]}],
                 "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "16:9", "imageSize": "2K"}}}
    else:
        url = "https://api.openai.com/v1/images/generations"
        cab = {"Authorization": f"Bearer {cfg['chave_openai']}"}
        corpo = {"model": cfg["modelo_openai"], "prompt": prompt, "size": "1536x864", "quality": "high", "n": 1}
    try:
        r = httpx.post(url, headers=cab, json=corpo, timeout=300)
    except httpx.HTTPError as e:
        raise ErroImagem(f"Sem conexão com o gerador de imagens ({type(e).__name__}).") from e
    try:
        d = r.json()
    except ValueError:
        d = {}
    if r.status_code != 200:
        msg = (d.get("error") or {}).get("message") if isinstance(d, dict) else ""
        raise ErroImagem(f"O gerador de imagens devolveu {r.status_code}: {str(msg or r.text)[:300]}")
    if cfg["imagens"] == "gemini":
        partes = [p for c in d.get("candidates", []) for p in (c.get("content") or {}).get("parts", [])]
        dado = next((p["inlineData"]["data"] for p in partes if p.get("inlineData")), None)
    else:
        dado = next((i.get("b64_json") for i in d.get("data", [])), None)
    if not dado:
        raise ErroImagem("O gerador não devolveu imagem (a descrição pode ter sido recusada). Edite o texto e tente de novo.")
    Image.open(io.BytesIO(base64.b64decode(dado))).convert("RGB").save(saida, quality=93)
