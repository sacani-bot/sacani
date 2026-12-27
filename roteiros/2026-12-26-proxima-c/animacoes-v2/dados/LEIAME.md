# Dados reais para as animações

Extraídos dos vetores do PDF de Kervella et al. (2026), "Gaia Data Release 4: High-accuracy dynamics of the nearest stars" (arXiv 2612.03619). Cada arquivo tem `fonte`, `unidades`, `incerteza_da_extracao` e `dados`. Leia `unidades` antes de usar: ali está a ordem das colunas.

**Como carregar por `file://`:** `<script src="dados/fig12_proxima.js"></script>` e depois `DADOS['fig12_proxima'].dados`.

**Céu:** nas posições, x é positivo para leste, e leste fica à **esquerda**. Desenhe o eixo x invertido. y é positivo para o norte. 1 mas = 0,001 segundo de arco; 0,155 mas = 155 microssegundos de arco.

| Arquivo | O que há em `dados` |
|---|---|
| `fig12_proxima` | `periodograma` (curva de 219 pontos, `pico_marcado`, `limiar_tracejado` 0,02), `janela_de_observacao`, `orbita_fotocentro` (contorno, estrela em 2017,5, `orbita_com_data`), `observacoes` (1.409 medidas com data, resíduo, erro e, em 1.365 delas, posição no painel da órbita), `parametros` |
| `fig13_sistema_proxima` | massa e período de d, b, c (2020) e do sinal do DR4, com os extremos das barras de erro |
| `fig05_proxima_trajetoria` | caminho da Proxima no céu de 2014 a 2026 (`trajetoria_linha`, com data estimada), elipse de paralaxe, 1.390 épocas do Gaia, 47 pontos do Hubble, marcas de ano |
| `fig06_barnard_trajetoria` | o mesmo para a Estrela de Barnard, de 2014 a 2021 (491 épocas; sem Hubble) |
| `fig16_candidatas` | as 18 candidatas da tabela A.8 (todas as colunas úteis, com incertezas), as linhas DR4 (2.005 dias) e DR5 (3.827 dias) e as linhas de Terra, Netuno, Saturno e Júpiter |
| `fig07_luhman16` | duas anãs marrons: órbitas, trajetória no céu, 604 + 674 épocas |
| `fig11_gj1245` | sistema triplo: órbita externa (342 anos) e interna (17 anos), com data, e épocas das três estrelas |
| `fig14_epsilon_eridani`, `fig15_gj832` | mesma estrutura da `fig12_proxima` |
| `fig17_orbitas_selecionadas` | IL Aqr, TZ Ari e GJ 3512: periodograma, contorno da órbita, pontos do Gaia (sem data) |
| `fig18_tempo_da_luz` | Proxima e Barnard com e sem a correção do tempo de viagem da luz (sem data) |
| `estrelas10pc` | 96 sistemas com direção, distância e posição 3D (`xyz_pc`, Sol na origem) |

## Cuidados

- **Proxima c é candidata.** Mostre a margem de erro. A curva do periodograma fica quase plana à direita do pico: o período é mal determinado. O pico marcado na figura está em cerca de 1.939 dias; o ajuste final da órbita dá 2.106 ± 730 dias. Não são o mesmo número.
- **Resíduos da fig. 12 já descontam a órbita.** Para mostrar o balanço da estrela, use as colunas x e y de `observacoes` (posição) com `orbita_com_data`. O título do painel fala em "movimento uniforme", mas a legenda e a nossa conferência numérica indicam o modelo com órbita. Já os resíduos da fig. 5 são do modelo sem órbita.
- **Os pontos do painel da órbita** espalham-se por linhas porque o Gaia só mede com precisão na direção da varredura; não são posições completas da estrela.
- **`orbita_com_data`** é o modelo recalculado com os elementos impressos, e reproduz a elipse da figura em menos de 0,2% do semieixo. Fora de 2014,9 a 2020,0 é projeção.
- **Luhman 16:** na figura, a elipse maior é a de A, o que não combina com as massas (A é mais pesada) nem com a equação do artigo. Há duas versões: `orbita_com_data_figura` (como desenhado) e `orbita_com_data_equacao` (A na elipse menor; use esta na animação e não misture com as épocas de órbita).
- **GJ 1245:** no modelo, A é a estrela GJ 1245 B, B é a GJ 1245 A e C é a GJ 1245 C. O período de 342 anos foi fixado pelos autores.
- **`estrelas10pc`:** amostra parcial (faltam Alfa Centauri A e B, entre outras). O artigo não lista ascensão reta nem declinação: a direção foi decodificada do identificador Gaia (erro de até ~1 minuto de arco). Em 32 sistemas a paralaxe está no artigo (`distancia_tipo: "medida"`). Nos outros 64 a distância é `estimada`, com erro típico de 1 a 4% e até ~10% nas mais próximas: serve para o mapa, não para citar. Ross 440 está em 10,2 parsecs, logo fora do limite de 10.
- **Tabela A.8:** `massa_companheiro_Mterra_aprox` é conversão nossa. As cinco soluções espúrias e as quatro de período longo da tabela não entram em `fig16_candidatas`.
