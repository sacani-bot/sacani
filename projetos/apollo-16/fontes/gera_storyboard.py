"""Gera roteiros/storyboard.pdf e roteiros/storyboard.csv a partir de roteiros/video.md.
Uso: python3 fontes/gera_storyboard.py   (precisa de ffmpeg, Pillow e reportlab)
Cada plano começa na frase dada; o texto entre um começo e o seguinte sai do próprio roteiro."""
import csv, io, json, re, subprocess, sys
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

RAIZ = Path(__file__).resolve().parent.parent
PPM = 140
N, F, I, G, A, O = ("imagens/nasa/", "imagens/folheto/", "imagens/ilustracoes/", "imagens/infograficos/", "animacoes/", "originais/")

# (começo do trecho, arquivo, enquadramento (centro x, centro y, largura; frações) ou segundo da animação, movimento)
P = [
("Em 20 de abril de 1972", N+"casper_orbita_as16-113-18282.jpg", (.47,.62,.75), "Aproximação lenta até o Casper. Em \"balançar\", tremor leve de 2 a 3 px por 1 s."),
("Os dois colegas dele", N+"orion_apos_separacao_as16-118-18894.jpg", (.42,.42,.95), "Orion deriva da esquerda para o centro. Corte seco para o folheto."),
("Essa história está contada", A+"01_abertura.mp4", 13.5, "Animação inteira (15 s) a 1,35x, ou deixar o título final entrar 4 s no plano seguinte."),
("Na capa, John Young", F+"p1_young_rocha.jpg", (.5,.45,1), "Do capacete de Young, à esquerda, até o vão escuro debaixo da pedra."),
("O folheto é um retrato", O+"h_p8.jpg", (.5,.6,.95), "Página 8. Descer pela coluna de texto até a tabela e fechar na linha \"Lift-Off\"."),
("O folheto diz que o Saturno V", A+"02_trajetoria.mp4", 19, "Animação inteira (20 s), a 1,05x. A nota sobre 12h45 aparece no pé; a duração total fecha o plano."),
("Era 16 de abril de 1972", N+"lancamento_paisagem_s72-35347.jpg", (.5,.45,1), "Subida lenta, do reflexo na água ao foguete."),
("Young, o comandante", N+"tripulacao_0401440.jpg", (.5,.3,.95), "Fechar em Young (centro), Duke (direita) e Mattingly (esquerda), na ordem da fala."),
("Em 1970, Duke era reserva", N+"emblema_s71-56246.jpg", (.5,.76,.8), "Percorrer os nomes na borda: Mattingly e Duke lado a lado."),
("Menos de três horas depois", N+"lancamento_saturn_v_7029784.jpg", (.5,.3,1), "Subir pelo foguete até o terceiro estágio, sob a cápsula. Legenda: \"Lançamento, 16 de abril\"."),
("Logo no começo do percurso", N+"terra_as16-118-18885.jpg", (.5,.5,1), "Foto feita logo depois da partida. Afastar devagar. Não acrescentar partículas."),
("Em 19 de abril, a nave", N+"nascer_da_terra_as16-120-19187.jpg", (.45,.33,.9), "Foto da segunda volta. Subir do solo lunar até a Terra; ela chega em \"reapareceu\"."),
("No dia seguinte, as duas naves", G+"04_anatomia_casper_orion.png", (.5,.5,1), "Quadro inteiro. Realçar o Orion, depois o Casper, conforme a fala."),
("Entra aqui uma sigla", O+"e_p5.jpg", (.7,.15,.52), "Página 5. Realçar \"TVC controls the direction\"."),
("Havia dois sistemas para isso", A+"05_tvc.mp4", 10, "Primeira cena, de 0 a 11 s, a 50% da velocidade. Segurar o quadro com o reserva oscilando."),
("Aquele motor era o caminho", I+"06_modulo_de_comando_lado_oculto.jpg", (.62,.3,.6), "Fechar no motor. Selo \"Ilustração gerada por IA\" o tempo todo."),
("Mattingly avisou os colegas", N+"tripulacao_0401440.jpg", (.28,.18,.36), "Volta ao retrato, agora só com Mattingly, que fala. Frase em inglês e tradução na tela."),
("As duas naves voltaram", N+"decisao_pouso_s72-37009.jpg", (.5,.45,.95), "Panorâmica pelos rostos, da esquerda para a direita. Na tela: \"limite: 5 voltas, cerca de 10 horas\"."),
("O pouso foi liberado.", A+"05_tvc.mp4", 19, "Segunda cena, de 11,5 a 19,5 s, a 80%: a espera e \"Pouso liberado\". Nenhum quadro se repete."),
("A causa provável foi", G+"04_anatomia_casper_orion.png", (.27,.5,.5), "Volta ao desenho, só no módulo de serviço, a parte descartada."),
("A cautela cobrou um preço", G+"01_linha_do_tempo.png", (.5,.5,1), "Quadro inteiro; correr até os dias 24 a 27."),
("O Orion pousou às 9h23", N+"orion_jipe_as16-107-17436.jpg", (.52,.28,1), "Do Orion ao jipe. Na fala de Young, descer para o solo cheio de pedras."),
("A região de Descartes fica", N+"lunar_mapa.jpg", (.5,.45,.55), "Do lado visível inteiro até Descartes (9° S, 15,5° L), com um ponto marcado."),
("O endereço também completava", A+"03_locais_de_pouso.mp4", 16, "Animação inteira (17 s), a 70%, para o triângulo fechar em \"triângulo de escuta\"."),
("O folheto dizia que essa rede", N+"alsep_sismometro_as16-113-18347.jpg", (.5,.45,1), "Da estação central, atrás, ao sismômetro prateado, na frente. Na tela: \"13 mil eventos\"; em \"2011\", \"núcleo\"."),
("A montagem da estação", N+"young_alsep_as16-114-18388.jpg", (.5,.5,1), "Descer do rosto às botas de Young."),
("O cabo servia ao instrumento", G+"05_cabo_do_fluxo_de_calor.png", (.5,.5,1), "Do cabo às sondas; em \"A pergunta ficou\", deslizar para o gráfico das Apollo 15, 16 e 17."),
("A maior surpresa veio do chão", N+"salto_young_as16-113-18339.jpg", (.5,.42,1), "Abrir com o salto e recuar até a planície lisa em volta."),
("Foram três passeios", G+"02_tres_caminhadas.png", (.5,.5,1), "Revelar uma linha por vez."),
("E o que aparecia", N+"duke_junto_house_rock_as16-116-18653.jpg", (.5,.27,1), "Do ancinho à face da rocha. Legenda: \"Bloco vizinho da House Rock\"."),
("Na Lua, quem quebra", I+"02_impacto_e_ejeta.jpg", (.5,.5,1), "Recuar a partir do clarão. Selo de IA na tela."),
("O folheto conta essa surpresa", A+"06_lava_ou_brecha.mp4", 18, "Animação inteira (19 s). Segurar a lava (quadro dos 7 s) até \"erupções vulcânicas\"; soltar o impacto em \"O relatório\"."),
("A leitura atual é", N+"lunar_mapa.jpg", (.52,.45,.36), "Volta ao mapa: marcar Imbrium, seta até Descartes; em \"Nectaris\", marcar a segunda bacia."),
("Outra pista vulcânica", O+"c_p3.jpg", (.7,.66,.5), "Página 3. Realçar \"Crater Lobachevsky\"."),
("Nada disso torna", N+"astronauta_rastelo_as16-106-17340.jpg", (.4,.35,.8), "Descer pelo cabo até o rastelo. Legenda: \"John Young\" (o folheto diz Duke)."),
("A explicação mais aceita", I+"04_oceano_de_magma_lunar.jpg", (.5,.5,1), "Giro lento do globo. Selo de IA na tela."),
("Veio também a maior pedra", N+"big_muley_61016.jpg", (.5,.45,1), "Aproximação lenta. Legenda: \"Amostra 61016\"."),
("Era recorde, assim como", G+"03_numeros_da_missao.png", (.5,.5,1), "Fechar em 71h02 e 20h14. Selo \"até dezembro de 1972\"."),
("E a pedra da capa?", N+"young_shadow_rock_as16-106-17413.jpg", (.5,.4,1), "O original da capa. Fundir com a página 1, se quiser, e ir até o vão."),
("Foi junto da Shadow Rock", N+"young_north_ray_as16-117-18825.jpg", (.5,.25,1), "Do jipe até Young. Legenda: \"Área de North Ray\". Número 313 na tela."),
("Para comparar, o folheto", A+"08_campo_magnetico.mp4", 16.5, "Animação inteira (17,5 s), a 1,1x, do 313 até a barra da Terra."),
("O intrigante é haver", N+"duke_plum_as16-114-18423.jpg", (.5,.48,1), "A foto das páginas 2 e 3, em cor. Descer de Duke para o chão em \"guardada no chão\"."),
("A rocha guarda essa memória", I+"03_interior_lua_antiga_dinamo.jpg", (.5,.5,1), "Aproximar do núcleo. Selo de IA na tela."),
("De lá para cá, o problema", N+"big_muley_61016.jpg", (.5,.42,.4), "Textura de rocha em macro. Legenda: \"Rocha da Apollo 16, só para ilustrar\"; não é a amostra medida."),
("Um trabalho publicado em 2026", I+"03_interior_lua_antiga_dinamo.jpg", (.25,.5,.5), "Volta ao desenho: linhas do campo quase apagadas, com dois clarões breves. Selo de IA."),
("Em 23 de maio de 1972", O+"g_p7.jpg", (.5,.87,.9), "Página 7. Fechar no quadro sobre os morteiros."),
("As ondas de uma explosão", A+"07_morteiros_sismica.mp4", 17.5, "Animação inteira (18,5 s). Congelar aos 12 s; soltar em \"O folheto anunciou\", para os 100 m e os 12 m."),
("Abaixo disso vinha", N+"jipe_grand_prix_s72-37002.jpg", (.5,.45,1), "Descer do jipe para o solo. Na tela: \"medido: 250 m/s\" e \"lava: mais de 800 m/s\"."),
("Um estudo de setembro de 2026", F+"p6_orion_lrv.jpg", (.5,.6,1), "A foto do local como saiu no folheto. Do Orion para o chão; em \"três quartos\", recuar."),
("Enquanto os sismômetros", N+"camera_uv_as16-114-18439.jpg", (.5,.3,1), "Da bandeira à câmera dourada, no centro."),
("O folheto descreve a câmera", N+"camera_uv_as16-114-18439.jpg", (.36,.36,.42), "Continuação, em detalhe. Na tela: \"George Carruthers\". Em \"sombra\", descer para a área escura."),
("O filme voltou com 178", N+"terra_ultravioleta_s72-40821.jpg", (.5,.45,.9), "Imagem do próprio filme. Das estrelas até a Terra. Legenda: \"cores artificiais\"."),
("Ela se chama geocoroa", A+"09_camera_uv.mp4", 18.5, "Animação inteira (19,5 s), a 1,2x. \"10 raios da Terra\" entra em \"dez vezes o raio\"."),
("Um estudo de 2019", I+"07_geocoroa_da_terra.jpg", (.54,.5,.8), "Recuar sem parar, para o \"cem\". Selo de IA na tela. Em \"Carruthers\", nome e datas; melhor ainda, um retrato dele, que falta no pacote."),
("Em 23 de abril, o Orion", N+"decolagem_orion_s72-35613.jpg", (.5,.55,.95), "Quadro da TV. Abrir com 1 s parado e tremor na ignição."),
("No dia seguinte, já reunidos", N+"orion_reencontro_as16-122-19530.jpg", (.5,.5,1), "O Orion chega ao Casper. Aproximação lenta. Legenda: \"Antes da acoplagem\"; no fim, \"97 a 120 km\"."),
("Só que a Lua puxa", A+"04_subsatelite.mp4", 17, "Animação inteira (18 s). A queda coincide com \"o sinal sumiu\"; segurar o fim."),
("O próprio Orion também", N+"decolagem_orion_subindo_s72-35614.jpg", (.5,.5,1), "Subir com o clarão. Legenda: \"A subida, em 23 de abril\"."),
("O folheto previa quase um ano", O+"f_p6.jpg", (.3,.67,.5), "Página 6. Realçar \"nearly a year\". Depois, data \"29 de maio?\" com ponto de interrogação."),
("Na volta, em 25 de abril", N+"eva_mattingly_s72-37001.jpg", (.5,.5,1), "Do capacete de Duke até Mattingly, de listra vermelha."),
("O folheto esperava luz", O+"h_p8.jpg", (.68,.1,.5), "Página 8. Realçar \"fundamental processes of life\"."),
("Falta a laranjada.", A+"10_potassio.mp4", 18, "Animação inteira (19 s); o ritmo muda perto de \"falta de potássio\". Segurar o fim."),
("A saída foi encher", O+"h_p8.jpg", (.7,.34,.5), "Página 8. Realçar \"potassium-enriched orange drink\"."),
("Antes do primeiro passeio", N+"duke_plum_as16-114-18423.jpg", (.7,.33,.3), "Só o capacete de Duke, dono do suco vazado."),
("O folheto diz que não houve", N+"recepcao_ticonderoga_s72-36262.jpg", (.5,.45,1), "Aproximar dos três, no tablado azul. Legenda: \"No navio de resgate, 27 de abril\"."),
("E um dos astronautas da Apollo 15", O+"h_p8.jpg", (.7,.17,.42), "Página 8. Realçar \"Apollo 15 astronauts\". Sem rosto: nenhum nome é dito."),
("Em 27 de abril, a cápsula", N+"amerissagem_s72-36293.jpg", (.55,.42,1), "Descer dos paraquedas até o jato de água. Na tela: \"folheto: 0,6 milha\" e \"registros: cerca de 3\"."),
("O folheto acertou a maioria", G+"06_1972_e_hoje.png", (.5,.5,1), "Revelar a coluna \"Hoje\" linha a linha."),
("Tubos de solo colhidos", F+"p2_duke_plum_metade_esquerda.jpg", (.48,.46,.96), "Página 2 do folheto. Do jipe até a cratera; em \"vista de cima\", recuar."),
("O filme de Carruthers voltou", N+"camera_uv_as16-114-18439.jpg", (.5,.34,1), "Volta à câmera no plano final: recuar até o quadro inteiro. Fade lento na última frase."),
]


OBS = [
("Na montagem", [
 "Os tempos supõem 140 palavras por minuto, sem pausas. Depois da gravação, ajuste cada corte pela voz.",
 "A animação 05 tem duas cenas separadas por um escurecimento. Cada uma entra uma vez, no seu trecho.",
 "Nos planos com mais de 20 segundos, use os dois tempos de movimento sugeridos.",
 "Páginas do folheto: escureça o resto da página e deixe claro só o trecho citado, com a tradução embaixo.",
 "Ilustrações: mantenha \"Ilustração gerada por IA\" na tela durante todo o plano.",
 "Animação 07 (plano 47): a camada de 100 metros é a do folheto. Os 12 metros precisam ficar na tela até o fim do plano.",
 "Animação 06 (plano 32): o impacto aparece ao lado do vale. Na narração, a bacia Imbrium fica a uns 1.600 quilômetros; o plano 33 mostra isso no mapa.",
]),
("Imagens que faltam", [
 "Retrato de George Carruthers (planos 51 e 54).",
 "Fotos reais do lançador de morteiros (plano 46) e do magnetômetro portátil (plano 40), se houver no arquivo da NASA.",
]),
]


def narracao():
    b = [" ".join(x.split()) for x in (RAIZ/"roteiros/video.md").read_text().split("\n\n") if x.strip()]
    assert b[0].startswith("# ")
    return b[0][2:], " ".join(b[1:])


def divide(txt):
    pos, cur = [], 0
    for ini, *_ in P:
        assert txt.count(ini) == 1, (ini, txt.count(ini))
        i = txt.index(ini)
        assert i >= cur, ini
        pos.append(i); cur = i
    assert pos[0] == 0
    return [txt[a:b].strip() for a, b in zip(pos, pos[1:] + [len(txt)])]


def credito(arq, base):
    if arq.startswith(I): return "Ilustração gerada por IA"
    if arq.startswith((F, O)): return "NASA, folheto MR-11 (1972)"
    if arq.startswith(G): return "Infográfico: Space Today"
    if arq.startswith(A):
        n = Path(arq).stem[:2]
        if n == "01": return "Animação: Space Today; páginas do folheto: NASA"
        if n in ("02", "09"): return "Animação: Space Today; imagens da Terra e da Lua: NASA" if n == "02" else "Animação: Space Today; imagem da Terra: NASA"
        if n in ("03", "04", "05"): return "Animação: Space Today; mapa da Lua: NASA"
        if n == "08": return "Animação: Space Today; imagens da Terra e da Lua: NASA"
        return "Animação: Space Today"
    c = base[Path(arq).name]
    return "NASA/SVS, dados LRO" if "Scientific" in c["credito"] else f'{c["credito"]}, {c["id"]}'


def mini(arq, q):
    if arq.endswith(".mp4"):
        b = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(q), "-i", str(RAIZ/arq), "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"], capture_output=True, check=True).stdout
        im = Image.open(io.BytesIO(b)).convert("RGB")
    else:
        im = Image.open(RAIZ/arq).convert("RGB")
        W, H = im.size
        w = q[2]*W; h = w*9/16
        if h > H: h = H; w = h*16/9
        x = min(max(q[0]*W-w/2, 0), W-w); y = min(max(q[1]*H-h/2, 0), H-h)
        im = im.crop((round(x), round(y), round(x+w), round(y+h)))
    im = im.resize((720, 405), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=85); b.seek(0)
    return ImageReader(b)


def mmss(s):
    s = round(s); return f"{s//60:02d}:{s%60:02d}"


def main():
    titulo, txt = narracao()
    tr = divide(txt)
    base = {c["arquivo"]: c for c in json.loads((RAIZ/N/"creditos.json").read_text())}
    ac, linhas, vistos = 0, [], Counter()
    for n, ((_, arq, q, mov), t) in enumerate(zip(P, tr), 1):
        k = len(t.split()); a = ac*60/PPM; ac += k; b = ac*60/PPM
        assert (RAIZ/arq).is_file(), arq
        linhas.append(dict(plano=n, inicio=mmss(a), fim=mmss(b), duracao_s=f"{k*60/PPM:.1f}".replace(".", ","), palavras=k, narracao=t, arquivo=arq, movimento=mov, credito=credito(arq, base), q=q))
        vistos[arq] += 1
    campos = [c for c in linhas[0] if c != "q"]
    saida = RAIZ/"roteiros/storyboard.csv"
    with saida.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, campos, delimiter=";", extrasaction="ignore"); w.writeheader(); w.writerows(linhas)
    # conferência a partir do CSV gravado
    lido = list(csv.DictReader(saida.open(encoding="utf-8-sig"), delimiter=";"))
    assert " ".join(r["narracao"] for r in lido) == txt, "a soma dos trechos não reproduz a narração"
    assert all((RAIZ/r["arquivo"]).is_file() for r in lido)
    anims = {str(p.relative_to(RAIZ)) for p in (RAIZ/A).glob("*.mp4")}
    assert anims <= set(vistos), anims - set(vistos)
    print(len(linhas), "planos;", ac, "palavras;", mmss(ac*60/PPM), "; maior", max(r["palavras"] for r in linhas))
    print("mais de uma vez:", {k: v for k, v in vistos.items() if v > 1})
    print("sem uso:", sorted(str(p.relative_to(RAIZ)) for d in (N, F, I, G) for p in (RAIZ/d).iterdir() if p.suffix in (".jpg", ".png") and str(p.relative_to(RAIZ)) not in vistos))

    fd = {}
    for ap, nome in (("R", "LiberationSans-Regular"), ("B", "LiberationSans-Bold")):
        pdfmetrics.registerFont(TTFont(ap, str(next(Path("/usr/share/fonts").rglob(nome+".ttf")))))
    LW, LH = landscape(A4); M = 34; tinta, cinza, lar = HexColor("#15181d"), HexColor("#5d6470"), HexColor("#b8501c")
    c = canvas.Canvas(str(RAIZ/"roteiros/storyboard.pdf"), pagesize=(LW, LH))
    c.setTitle("Storyboard: " + titulo); c.setAuthor("Space Today")
    est = lambda s, l, cor=tinta: ParagraphStyle("x", fontName="R", fontSize=s, leading=l, textColor=cor)
    def par(t, st, x, topo, larg, maxh):
        p = Paragraph(t, st); _, h = p.wrap(larg, 999); assert h <= maxh, (h, maxh, t[:50]); p.drawOn(c, x, topo-h); return h
    POR = 4; cab = 62; rh = (LH-cab-30)/POR; tot = -(-len(linhas)//POR)+1
    X1, X2, X3 = M, M+206, M+206+318; L2, L3 = 300, LW-M-X3
    for pg in range(tot-1):
        c.setFont("B", 11); c.setFillColor(tinta); c.drawString(M, LH-30, titulo)
        c.setFont("R", 8.5); c.setFillColor(cinza)
        c.drawRightString(LW-M, LH-30, f"Storyboard   {pg+1} de {tot}")
        for x, t in ((X1, "Plano e tempo"), (X2, "Narração"), (X3, "Arquivo, movimento e crédito")): c.drawString(x, LH-50, t)
        for i, r in enumerate(linhas[pg*POR:(pg+1)*POR]):
            y = LH-cab-i*rh
            c.setStrokeColor(HexColor("#c9cdd3")); c.setLineWidth(.6); c.line(M, y+4, LW-M, y+4)
            c.setFont("B", 12); c.setFillColor(lar); c.drawString(X1, y-10, str(r["plano"]))
            c.setFont("R", 9); c.setFillColor(tinta); c.drawString(X1+24, y-10, f'{r["inicio"]} a {r["fim"]}')
            c.setFillColor(cinza); c.drawRightString(X1+180, y-10, f'{r["duracao_s"]} s')
            tw, th = 180, 180*9/16
            c.drawImage(mini(r["arquivo"], r["q"]), X1, y-17-th, tw, th); c.setStrokeColor(HexColor("#c9cdd3")); c.rect(X1, y-17-th, tw, th)
            if r["arquivo"].endswith(".mp4"):
                c.setFillColor(lar); c.rect(X1, y-17-th, 50, 12, stroke=0, fill=1); c.setFillColor(HexColor("#ffffff")); c.setFont("B", 7.5); c.drawString(X1+5, y-13.5-th, "Animação")
            if r["arquivo"].startswith(I):
                c.setFillColor(HexColor("#15181d")); c.rect(X1, y-17-th, 96, 12, stroke=0, fill=1); c.setFillColor(HexColor("#ffffff")); c.setFont("B", 7.5); c.drawString(X1+5, y-13.5-th, "Ilustração gerada por IA")
            par(escape(r["narracao"]), est(9.2, 12), X2, y, L2, rh-8)
            h = par('<font name="B">'+escape(r["arquivo"])+"</font>", est(8.2, 10.5), X3, y, L3, 40)
            h += par(escape(r["movimento"]), est(9, 11.8), X3, y-h-5, L3, 80)+5
            par("Crédito: "+escape(r["credito"]), est(8.2, 10.5, cinza), X3, y-h-5, L3, 34)
        c.showPage()
    c.setFont("B", 11); c.setFillColor(tinta); c.drawString(M, LH-30, "Observações para a edição"); c.setFont("R", 8.5); c.setFillColor(cinza); c.drawRightString(LW-M, LH-30, f"Storyboard   {tot} de {tot}"); y = LH-58
    for cab_, itens in OBS:
        c.setFont("B", 10.5); c.setFillColor(lar); c.drawString(M, y-8, cab_); y -= 18
        for t in itens: y -= par(escape(t), est(9.8, 13.5), M, y, 620, 60)+6
        y -= 12
    assert y > 20, y
    c.showPage(); c.save()


if __name__ == "__main__":
    main()
