# Estatísticas do Space Today

Sistema próprio de audiência: sem mensalidade de terceiros, sem cookies e sem IP gravado. O painel fica **fora do WordPress**, numa página privada do dono no Claude.

```
leitor -> plugin no site (coleta e soma) -> script (lê os totais, com chave) -> banco da página privada -> painel
```

| Pasta | O que é |
|---|---|
| [`coletor/`](coletor/LEIAME.md) | plugin de WordPress. No site há só uma tela pequena: chave, regras, estado e texto de privacidade |
| [`sincroniza/`](sincroniza/LEIAME.md) | script que lê e confere os totais, e o texto da tarefa agendada |
| [`painel/`](painel/LEIAME.md) | a página privada, com gráficos, tabelas, exportação e simulador de receita |

## 1. Instalar o coletor
1. Faça uma cópia de segurança do site.
2. Em **Configurações > Geral**, confira se o fuso horário é São Paulo. Em UTC, o dia das estatísticas viraria às 21h de Brasília.
3. Use o arquivo `space-today-coletor.zip` entregue. Para gerar outro: `cd coletor && zip -r space-today-coletor.zip space-today-coletor` (só essa pasta, nunca `testes`).
4. No WordPress: **Plugins > Adicionar > Enviar plugin**, escolha o zip, instale e ative.
5. Limpe o cache do site e da CDN, para as páginas passarem a levar o rastreador.
6. Abra o site numa janela anônima, leia uma página e veja em **Configurações > Space Today Coletor** se "Última visita registrada" mudou. Quem edita o site não é contado.

Não desligue a ferramenta atual: use as duas por 30 dias e compare a tendência. Os números não serão iguais, porque cada uma conta de um jeito.

## 2. Gerar a chave
Na mesma tela, clique em **Gerar chave**. Ela aparece uma vez só. Cadastre-a no ambiente do Claude como segredo de rede do endereço exato do site, no cabeçalho `X-Spacetoday-Token`, sem prefixo. Não a cole em conversa, e-mail nem no painel. Se vazar, gere outra: a antiga para na hora. A chave só lê totais; não dá acesso ao WordPress.

## 3. Marcar o que gera dinheiro
No link, botão ou formulário:

```html
<a href="https://exemplo.com/assine" data-st-evento="assinatura">Assine</a>
<form data-st-evento="newsletter" action="...">...</form>
```

Tipos: `assinatura`, `afiliado`, `patrocinador`, `newsletter`. Sem mexer na página, crie uma regra na tela do plugin: "clique em link que começa com `loja.com/parceria`" ou "visita a `/obrigado/`". Marque antes de divulgar: a regra não vale para o passado.

- Clique não é venda. Só a página de obrigado indica ação concluída.
- Na página de obrigado conta uma ação por sessão, e o mérito vai para a última página lida antes dela. Assim o painel mostra qual matéria trouxe o assinante.
- Meça cada ação de um jeito só. Formulário marcado **e** página de obrigado contam a mesma inscrição duas vezes.
- Nos links da descrição dos vídeos, use `?utm_source=youtube&utm_medium=descricao&utm_campaign=nome-do-video`.

## 4. Ligar a sincronização
O painel não fala com o site. De tempos em tempos (no máximo de hora em hora; 4 a 6 vezes por dia é um bom começo), uma tarefa agendada do Claude roda `sincroniza.py`: ele lê os totais com a chave, confere campo por campo e grava no banco da página privada. Cada rodada consome uso do plano. O texto pronto da tarefa está em [`sincroniza/LEIAME.md`](sincroniza/LEIAME.md).

Ordem: liberar o endereço do site no ambiente e cadastrar a chave; publicar o painel com acesso só do dono; rodar uma vez; conferir; criar a tarefa. Se uma rodada falhar, o painel mantém os últimos números e diz o motivo.

## 5. Texto para a política de privacidade
O mesmo texto está na tela do plugin. Preencha os colchetes e, de preferência, peça revisão jurídica. O atalho `[spacetoday_nao_contar]` cria o link de oposição.

> Estatísticas de audiência. O Space Today mede a audiência com uma ferramenta própria, instalada no nosso site, para saber quais conteúdos são lidos, de onde vêm as visitas, corrigir erros e avaliar o resultado de assinaturas, parcerias e newsletter. Essa medição não usa cookies e não grava o seu endereço IP. A cada visita, o IP e a identificação do navegador são usados por um instante para gerar um código que muda todos os dias, com uma chave aleatória apagada em até 24 horas; ele serve para não contar a mesma pessoa duas vezes no mesmo dia e não permite acompanhar você de um dia para outro. Registramos dados como página visitada, site de origem, tipo de aparelho e navegador, tempo de leitura, rolagem, buscas feitas no site e cliques em links. Os registros detalhados são apagados em até [7] dias; depois ficam apenas totais estatísticos, por até [25] meses; textos raros, como uma busca feita por poucas pessoas, são eliminados desses totais depois de 28 dias sem uso. Somente totais, sem registro individual de visitantes, são enviados ao nosso painel privado, hospedado por um fornecedor que pode estar fora do Brasil. Não usamos essa medição para criar perfis nem para direcionar anúncios. A base legal é o legítimo interesse (art. 7º, IX, da LGPD). Você pode se opor ativando o sinal Global Privacy Control no navegador ou clicando em [Não contar minhas visitas]; essa escolha fica guardada no seu aparelho. Dúvidas e pedidos sobre seus dados: [e-mail de privacidade]. Este trecho trata apenas da nossa medição de audiência: a hospedagem pode manter registros técnicos de acesso, inclusive IP, por segurança e obrigação legal, e serviços de terceiros presentes no site, como vídeos e anúncios, seguem as regras descritas em [seção de cookies e terceiros].

## Limitações, sem rodeio
- **Não mostra o que está acontecendo no momento.** O painel mostra a última sincronização, com a hora. O primeiro dia completo aparece no dia seguinte, depois das 3h.
- **Não traz o passado.** A história começa na instalação. O primeiro dia é parcial e fica fora das médias.
- **Visitantes são por dia.** O código do leitor muda à meia-noite: a soma de vários dias não é número de pessoas. Pessoas na mesma rede, com aparelhos iguais, podem virar uma só; quem troca de rede vira duas.
- **Subconta quem bloqueia rastreadores**, desliga JavaScript ou pede para não ser contado. O tempo de leitura não chega de todas as visitas; o painel diz de quantas chegou.
- **Medição aberta pode ser forjada**, aqui como em qualquer ferramenta: o navegador de qualquer pessoa envia os dados. Assinatura das páginas, filtro de robôs, limite por visitante, limite de 300 envios por minuto e cota de textos novos por rede contêm o estrago de um emissor; muitos endereços ao mesmo tempo ainda conseguem inflar números. O painel avisa quando um limite diário estoura.
- **Grupos pequenos não aparecem**: páginas, categorias e autores com menos de 5 visitantes; origens, buscas, links e endereços quebrados com menos de 5 sessões. Busca ou link raro perde o texto após cerca de 28 dias parado.
- **Cliques em quadros de terceiros** (formulário do Substack, anúncio do Google) não são vistos. Receita de anúncio e de assinatura continua nas plataformas de pagamento.
- **Buscas podem ter dados pessoais.** E-mail, telefone e documento são escondidos; um nome próprio, não.
- **Não é auditada.** Para vender a patrocinador grande, talvez peçam também um relatório de terceiro.
- O que já foi e o que não foi testado está em [`coletor/LEIAME.md`](coletor/LEIAME.md#testes).
