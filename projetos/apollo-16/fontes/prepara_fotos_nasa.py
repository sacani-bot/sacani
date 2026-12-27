"""Reduz as fotos baixadas e escreve creditos.json. Uso: prepara_fotos_nasa.py <pasta_dos_downloads> <pasta_de_saida>"""
import sys, os, json
from PIL import Image
src, out = sys.argv[1:3]
N = 'https://images-assets.nasa.gov/image/{0}/{0}~orig.jpg'
C = 'https://commons.wikimedia.org/wiki/File:'
PD = 'Domínio público (obra do governo dos EUA)'
L = [
 ('duke_plum_as16-114-18423','as16-114-18423','Charles Duke junto à borda da cratera Plum, na Estação 1, com o jipe lunar ao fundo, à esquerda. Foto de John Young na primeira caminhada, em 21 de abril de 1972. É a foto das páginas 2 e 3 do folheto, inteira e em cor.'),
 ('young_shadow_rock_as16-106-17413','as16-106-17413','John Young diante de um grande bloco de rocha na Estação 13 (Shadow Rock), onde foi colhido solo permanentemente à sombra. Foto de Charles Duke, 23 de abril de 1972. É a foto da página 1 do folheto; o original é em preto e branco.'),
 ('astronauta_rastelo_as16-106-17340','as16-106-17340','Astronauta colhe amostras com o rastelo perto da cratera North Ray, na terceira caminhada, em 23 de abril de 1972; o jipe aparece entre os blocos ao fundo. É a foto da página 4 do folheto; o original é em preto e branco. O folheto diz que é Duke, mas o arquivo da NASA identifica John Young, fotografado por Duke.'),
 ('orion_jipe_as16-107-17436','as16-107-17436','Módulo lunar Orion e jipe lunar no local de pouso, com John Young atrás do jipe e a montanha Stone ao fundo, à esquerda. Foto de Charles Duke, 21 de abril de 1972. É a foto da página 6 do folheto, em cor.'),
 ('decolagem_orion_s72-35613','S72-35613','Início da decolagem do Orion da Lua, em 23 de abril de 1972 (horário da costa leste dos EUA), em quadro da transmissão de TV em cores da câmera montada no jipe. É a imagem da página 7 do folheto.'),
 ('decolagem_orion_subindo_s72-35614','S72-35614','Decolagem do Orion: o estágio de subida se separa do estágio de descida, que fica no solo, em quadro da transmissão de TV em cores da câmera do jipe, abril de 1972.'),
 ('lancamento_saturn_v_7029784','7029784','O Saturn V da Apollo 16 decola do Centro Espacial Kennedy, na Flórida, em 16 de abril de 1972.'),
 ('lancamento_paisagem_s72-35347','S72-35347','Lançamento da Apollo 16 visto de longe, com água e um tronco seco em primeiro plano, em 16 de abril de 1972.'),
 ('tripulacao_0401440','0401440','Retrato da tripulação da Apollo 16. Da esquerda para a direita: Thomas K. Mattingly II, John W. Young e Charles M. Duke Jr.'),
 ('emblema_s71-56246','S71-56246','Emblema oficial da missão Apollo 16.'),
 ('terra_as16-118-18885','as16-118-18885','A Terra fotografada pela tripulação cerca de uma hora e meia depois da partida rumo à Lua, em 16 de abril de 1972, com a América do Norte à vista.'),
 ('nascer_da_terra_as16-120-19187','as16-120-19187','A Terra no horizonte lunar, fotografada da Apollo 16 na segunda volta em torno da Lua, em 19 de abril de 1972.'),
 ('casper_orbita_as16-113-18282','as16-113-18282','O módulo de comando e serviço Casper sobre a Lua, visto do Orion pouco antes do reencontro final, em 23 de abril de 1972.'),
 ('salto_young_as16-113-18339','as16-113-18339','John Young salta enquanto presta continência à bandeira dos Estados Unidos, na primeira caminhada, em 21 de abril de 1972. À esquerda, o Orion e o jipe. Foto de Charles Duke.'),
 ('young_alsep_as16-114-18388','as16-114-18388','John Young no local da estação científica ALSEP, na primeira caminhada, em 21 de abril de 1972, com componentes do conjunto ao fundo.'),
 ('alsep_sismometro_as16-113-18347','as16-113-18347','Parte da estação científica ALSEP: o sismômetro passivo, sob a manta prateada, em primeiro plano, e a estação central atrás dele, em 21 de abril de 1972.'),
 ('camera_uv_as16-114-18439','as16-114-18439','A câmera e espectrógrafo de ultravioleta distante, dourada, à sombra do Orion, com Charles Duke atrás dela, em 22 de abril de 1972. Foto de John Young.'),
 ('terra_ultravioleta_s72-40821','S72-40821','A Terra em ultravioleta distante, em exposição de dez minutos feita da Lua em 21 de abril de 1972. As cores são artificiais; veem-se faixas de brilho atmosférico no lado noturno e auroras polares.'),
 ('jipe_grand_prix_s72-37002','S72-37002','John Young acelera o jipe lunar no teste apelidado de "Grand Prix", em quadro do filme de 16 mm feito por Charles Duke, em 21 de abril de 1972.'),
 ('young_north_ray_as16-117-18825','as16-117-18825','John Young, com o traje sujo de poeira, colhe amostras perto da cratera North Ray, em 23 de abril de 1972; o jipe está ao fundo, à esquerda.'),
 ('duke_junto_house_rock_as16-116-18653','as16-116-18653','Charles Duke junto a um grande bloco vizinho da House Rock, na área da cratera North Ray, em 23 de abril de 1972. A House Rock em si fica logo fora do quadro, à direita. Foto de John Young.'),
 ('eva_mattingly_s72-37001','S72-37001','Ken Mattingly na caminhada espacial durante a volta à Terra, em 25 de abril de 1972, quando recuperou os filmes das câmeras do módulo de serviço. Ele usa o capacete de Young; Duke o auxilia. Quadro de filme.'),
 ('amerissagem_s72-36293','s72-36293','O módulo de comando toca as águas do Pacífico central sob três paraquedas, em 27 de abril de 1972.'),
 ('recepcao_ticonderoga_s72-36262','S72-36262','Cerimônia de boas-vindas à tripulação da Apollo 16 no convés do porta-aviões USS Ticonderoga, em 27 de abril de 1972.'),
 ('decisao_pouso_s72-37009','S72-37009','Dirigentes da NASA reunidos no controle da missão, em Houston, antes da decisão de pousar ou abortar o pouso, em 20 de abril de 1972.'),
]
W = [
 ('big_muley_61016','f_muley','Amostra lunar 61016','Big Muley (amostra 61016), a maior rocha trazida da Lua pelo programa Apollo, fotografada em laboratório.','NASA','Lunar_Sample_61016_-_Big_Muley.jpg'),
 ('orion_apos_separacao_as16-118-18894','f_lmlrv','AS16-118-18894','O módulo lunar Orion em voo, antes do pouso, fotografado do Casper, com as pernas abertas e o jipe lunar dobrado ao lado, em 20 de abril de 1972.','NASA','Lunar_Module_"Orion"_with_attached_LRV_visible.jpg'),
 ('orion_reencontro_as16-122-19530','f_lmrend','AS16-122-19530','O estágio de subida do Orion se aproxima do Casper para o reencontro em órbita lunar, em abril de 1972.','NASA','LM_ascent_stage_approaching_for_rendezvous.jpg'),
 ('uss_ticonderoga_1972','f_tico','USS Ticonderoga (CVS-14)','O porta-aviões USS Ticonderoga, navio de resgate da Apollo 16, por volta de 29 de abril de 1972.','Marinha dos EUA','USS_Ticonderoga_(CVS-14)_underway_at_sea,_circa_29_April_1972.jpg'),
 ('lunar_mapa','o_mapa','CGI Moon Kit (SVS 4720)','Mapa global da Lua em cores, projeção cilíndrica simples, longitude 0° no centro, feito com dados da câmera LROC WAC da sonda LRO. Serve de textura para globo.','NASA/Scientific Visualization Studio (Ernie Wright, Noah Petro), dados LRO/LROC','CGI_Moon_Kit_-_Lroc_color_poles.tif'),
]
rows = [(a,'f_'+i,i,l,'NASA',N.format(i)) for a,i,l in L] + [(a,f,i,l,c,C+u.replace('"','%22')) for a,f,i,l,c,u in W]
os.makedirs(out, exist_ok=True); cred = []
for a,f,i,l,c,u in rows:
    im = Image.open(os.path.join(src, f+'.jpg')).convert('RGB'); im.thumbnail((3000,3000), Image.LANCZOS)
    im.save(os.path.join(out, a+'.jpg'), quality=88, optimize=True)
    cred.append(dict(arquivo=a+'.jpg', id=i.upper() if i.lower().startswith(('as16','s7')) else i, legenda_pt=l, credito=c, licenca=PD, url=u))
json.dump(cred, open(os.path.join(out,'creditos.json'),'w'), ensure_ascii=False, indent=1)
print(len(cred))
