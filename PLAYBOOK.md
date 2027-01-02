# Playbook do post diário

Instruções para a sessão automática que roda todo dia e publica um carrossel no Instagram.
Siga na ordem. Trabalhe sozinho: não há ninguém para responder perguntas.

## !! NOVA DIREÇÃO DE ARTE (aprovada pelo dono em 30/11) !!
O dono aprovou com entusiasmo os carrosséis feitos recriando a COMPOSIÇÃO de pins da pasta dele
(https://pin.it/VXyg2C4vh, "posts/social media"): `posts/2026-11-30-extra` (pensamentos intrusivos, ref. #9) e
`posts/2026-12-01` (Naruto/autoestima, ref. #16). Arquivos-fonte: `assets/novo_estilo/` (HTML + CSS).
Daqui pra frente os posts devem seguir ESSA direção: recriar fielmente a montagem de um pin de referência por post
(fundo de cena/papel, textura, recortes, xerox/retícula, janelas, fitas, post-its, laço, estrelas, tipografia condensada
+ cursiva), cada post com um estilo de referência diferente. NÃO voltar ao molde antigo (personagem centralizado + palavra
gigante + mesmo template). Até existir o gerador automático desse estilo, posts com `"manual": true` são montados à mão.

### REGRA DE RECORTE (pedido do dono: "cuida esses cortes")
Nenhum personagem recortado pode mostrar uma borda reta (cabelo, ombro ou corpo cortado pela foto original) no meio do slide.
Depois de recortar, confira em quais lados o recorte encosta na borda da imagem original (alpha > 0 nos 3 px da borda):
- se encosta embaixo → posicione com `bottom:0` (sai pela base do slide);
- se encosta num lado → esse lado precisa ficar colado na borda do slide (espelhe com `scaleX(-1)` se precisar);
- se encosta em cima (cabelo cortado) → **troque a imagem**; nunca use foto com a cabeça cortada.
Prefira imagens em que o personagem aparece inteiro (corpo inteiro ou meio corpo com cabeça completa).




## ROBÔ DE PUBLICAÇÃO NO GITHUB (04/12)
- ATUALIZAÇÃO 07/12: o agendamento do GitHub chega ~5h atrasado todo dia (rodou 23:42/00:02), então não serve pra postar às 18:40. A rotina do Claude agora roda às 18:38 e PUBLICA ela mesma; o robô do GitHub fica só como reserva manual (Run workflow) e nunca publica fora das 18h–22h.
- `.github/workflows/publicar.yml` roda todo dia às 18:40 (Brasília) e executa `tools/daily.py`: publica `posts/<hoje>/` se houver slides + legenda, sem `"segurar": true` e sem `published.json`; atualiza history.json, runs.json e o painel e faz commit. Usa o segredo do repositório `META_TOKEN`.
- Em 04/12 o agendamento do GitHub não disparou (comum no primeiro dia ou com o GitHub sobrecarregado); por isso há uma 2ª tentativa às 18:55. Antes de publicar como reserva, conferir que não há execução do robô na fila/rodando (`gh api 'repos/jacksonarcanjo/insta-carrosseis/actions/runs?per_page=5'`).
- O Claude roda às 19:10: faz `git pull`; se hoje já tem `published.json`, só confere. Se o robô falhou (sem segredo, erro de API), publica como reserva. Depois prepara o rascunho de AMANHÃ e envia ao dono.
- Para publicar manualmente pelo GitHub: aba Actions → "Publicar post do dia" → Run workflow.
- Segredo META_TOKEN configurado pelo dono em 04/12 e testado (ok). Para só testar o token sem publicar: Run workflow com "testar" marcado, ou `gh api -X POST repos/jacksonarcanjo/insta-carrosseis/actions/workflows/publicar.yml/dispatches -f ref=main -F "inputs[testar]=true"`. Localmente: `python3 tools/checktoken.py`.

## BIBLIOTECA DE REFERÊNCIAS (04/12)
- Além do board do dono (31 pins), há `refs/recomendados/` com ~50 recomendações do Pinterest baseadas nesse board (miniaturas + `indice.json` com o estilo de cada uma).
- A cada post: escolher 1 ou 2 referências que ainda não foram usadas (anotar em `spec.json` → `"refs": [...]`) e REMIXAR com o tema, nunca copiar. Para atualizar a biblioteca: BoardContentRecommendationResource do board 631770722667890933.

## PROIBIDO (dono, 03/12)
- Nada de imagem "colada como fotografia" (moldura/borda branca, polaroid, foto inclinada com sombra).
- Nada de retângulos/caixas de cor atrás do texto ou da imagem.
- REPROVADO (06/12, "ficou horrível"): post só de interface de celular (chamada/tela bloqueada) com fontes finas sobre cena escura. Muito limpo e sem arte. O dono quer colagem artística, recortes grandes, cor forte e elementos desenhados.
- SEM GRAÇA (06/12): "sempre um fundo de cor + uma imagem de anime + textos". Todo slide precisa de CAMADAS: textura no fundo (papel amassado, cena), elementos desenhados (rabiscos, brilhos, flores, grades, xadrez), palavras passando por trás/na frente do personagem, títulos escalonados e de tamanhos misturados (não só bloco alinhado à esquerda). Recortes com resolução boa (upscale) e sem halo branco (erodir o alfa).
- REGRA DE OURO (dono, 04/12): NUNCA repetir uma fórmula que deu certo. Pegar ELEMENTOS que o dono curtiu (ex.: textos explicativos e específicos, interface como metáfora, cena em tela cheia) e combinar de um jeito NOVO a cada post: outro fundo, outro tratamento de imagem, outros elementos gráficos. Nada de post-it repetido, nada de fundo chapado repetido.
- Referência de que o dono gostou (04/12): explicativo no estilo "pensamentos intrusivos" (30/11): cor única forte, personagem em xerox/meio-tom, janelinhas (erro, chat, notificação) que mostram o que passa na cabeça, faixa preta com a frase-chave, texto de psicologia ESPECÍFICO (nada genérico tipo "devagar também é viver"). Variar a cor e o tipo de janela a cada uso.
- FONTES: VARIAR a cada post (dono, 04/12). Não repetir a mesma dupla de fontes em 2 posts seguidos. Duplas para alternar (anotar a usada no spec, campo "fontes"):
  1. Poppins 800 minúsculo apertado + Caveat rosa (usada em 03/12 e 04/12)
  2. Playfair Display itálico grande + Poppins 400 pequeno sublinhado (estilo Solidão)
  3. Bebas Neue/Anton fino com MUITO espaçamento entre letras (não caixa-alta gigante colada) + Cormorant itálico
  4. Archivo Black em bloco, com palavra recortada/vazada só no contorno + Caveat branco
  5. Inter Tight leve, tudo minúsculo, estilo legenda de filme/cinema + uma palavra em serifa itálica
  Também variar a cor do script (rosa, amarelo-manteiga, branco, azul-claro) e o tipo de rabisco.
- Ser mais artístico: personagem sobrepondo a palavra gigante, rabiscos à mão (setas, estrelinhas), notas em Caveat tipo "(e quase ninguém repara)".
- Preferir: imagem de anime em tela cheia (ou fundindo suavemente na cor de fundo), texto direto sobre a área livre da imagem, palavra gigante atrás do personagem, script cursivo, grão de filme. Texto nunca em cima de rosto ou área poluída.

## 0. Preparar
```bash
cd <raiz deste repositório>
git pull --ff-only
bash setup.sh
DATE=$(TZ=America/Sao_Paulo date +%F); mkdir -p posts/$DATE
```
**FLUXO "UM DIA ANTES" (regra do dono):** o post de cada dia é preparado no dia anterior, mostrado ao dono na conversa
e só publicado no dia seguinte, para ele pedir alterações antes.
- Se `posts/$DATE/published.json` já existe, o post de hoje já saiu: pule para a etapa 6.
- Se `posts/$DATE/spec.json` existe e os `slide_*.jpg` estão lá (rascunho feito ontem), **publique esse post sem refazer nada**
  (etapa 5), a menos que o spec tenha `"segurar": true` (então NÃO publique: avise o dono e pule para a etapa 6).
  O dono pode ter mandado alterações: elas já foram aplicadas no rascunho antes deste horário.
- Se não existe rascunho, crie o post do zero (etapas 1 a 4) e publique.
- Depois de publicar, faça a **etapa 6: preparar o post de AMANHÃ**.

## 1. Escolher o tema
- **Primeiro olhe `planejamento.json`:** se a `fila` tiver itens, use o **primeiro** (tema + personagens sugeridos + `nota`, se houver — a `nota` é instrução do dono e deve ser seguida;
  pode trocar um personagem se não achar imagem boa). Depois remova esse item da fila e acrescente temas novos
  no final até a fila ter 7 itens (cada item: `{"tema": ..., "personagens": [5 nomes]}`), respeitando as regras abaixo.
- **Domingo é dia de post cristão** (a partir de 29/11/2026): todo domingo o tema deve ser cristão, no estilo
  @christversions (anime como ponte para falar do amor de Deus, fé, graça, perdão, esperança), com 1–2 versículos
  citados com referência exata e texto fiel, tom acolhedor, sem polêmica doutrinária, hashtags #jesus #fé #deus #cristão
  + anime. Nos outros dias, temas não religiosos. Ao completar a fila, posicione os itens cristãos (com `nota`
  explicando isso) nas posições que caem em domingo — a fila corresponde a dias consecutivos a partir do próximo post.
- Leia `history.json` (temas e personagens já usados). Não repita um tema dos últimos 30 dias,
  nem o mesmo personagem principal dos últimos 7 dias.
- Escolha um tema da lista abaixo (ou um parecido) e 5–7 personagens de anime que ilustrem bem o tema.
  Prefira animes populares no Brasil (Naruto, One Piece, Dragon Ball, MHA, Black Clover, HxH,
  Demon Slayer, Jujutsu Kaisen, Frieren, Haikyuu, Spy x Family, Attack on Titan, Violet Evergarden,
  Your Lie in April, Fullmetal Alchemist, Bleach, Chainsaw Man, Blue Lock, Solo Leveling…).

Temas: motivação, superação, amizade, ansiedade, autoestima, solidão, recomeços, saudade,
persistência, medo de falhar, comparação com os outros, família, luto, paciência consigo mesmo,
sonhos, disciplina, gratidão, coragem, ser gentil, aceitar ajuda, crescer, perdoar, propósito.

## 2. VARIE O FORMATO (regra do dono: não repetir "Você ... quando..." todo dia)
O gancho "Você **sabe que...** quando..." é só UM dos formatos. Antes de escrever, olhe `history.json` (campo `formato`)
e escolha um formato DIFERENTE dos 2 últimos posts. "Você ... quando" no máximo 1 vez por semana. Nunca comece
dois posts seguidos com a mesma palavra no gancho. Formatos (todos usam o mesmo layout/estilo do build; muda o texto):
1. **lista** — capa: `kicker` curto + `head` tipo "5 animes para ver quando precisar **chorar**". Slides: `kicker` = "1. Nome do anime"
   (em cada slide, diferente), `head` = 1 frase sobre por que vale. Último: pergunta "qual faltou?".
2. **personagem** — cada slide é um personagem: `kicker` = "o que o **Nome** ensinou sobre ..." e `head` = a lição, curta.
3. **pergunta** — `head` são perguntas que o leitor se faz ("e se você já for **suficiente**?"), sem kicker; o fecho responde.
4. **carta** — "Carta para quem está ...": slides são frases diretas, em sequência, como uma carta (kicker só no primeiro).
5. **frase** — uma frase marcante de personagem (parafraseada, nunca copiada literal) por slide, `kicker` = nome do personagem.
6. **serie** — "Você ... quando..." (limitado a 1 por semana).
Em cada formato o último slide fecha com virada + "Siga @darkgoodvibes". Registre o formato usado em `history.json` (`"formato"`).
Mude também o comprimento: posts de 5, 6, 7 ou 8 slides.

## 2-quater. VARIE O VISUAL ENTRE POSTS (regra do dono: "não é porque um ficou bom que é pra manter todos assim")
Cada post tem um visual PRÓPRIO. Nunca repita o mesmo visual em posts seguidos.
- **Tema visual** (`"tema"` no `spec.json`): `noir` (preto/amarelo, Anton), `sakura` (rosa, Bebas + Cormorant), `oceano` (azul, Archivo Black),
  `ocaso` (laranja, Bebas), `floresta` (verde, Archivo Black + Cormorant), `mono` (preto e branco, Anton + Cormorant).
  Ele troca paleta, fontes e a tonalidade das imagens. **Escolha um tema diferente dos 3 últimos posts** (veja `"tema"` em `history.json`)
  e combine com o assunto (ex.: descanso → oceano/floresta; saudade → ocaso/mono; amor/amizade → sakura; disciplina → noir/mono).
  Domingo cristão: `mono` ou `ocaso`.
- **Combinação de layouts diferente** da dos últimos 2 posts: a capa não pode ter o mesmo layout das 3 últimas capas, e o fechamento
  não precisa ser sempre `frase`. Alterne também a ordem (às vezes comece por `painel`, `quadro` ou `serie`).
- **Quantidade de slides** diferente (5 a 8) e **posição do texto** variando entre `top` e `bottom`.
- Registre `"tema"` e a lista de layouts usados em `history.json` ao publicar.

### Cuidados ao montar (aprendidos na prática)
- **Layout `fantasma`**: só use com personagem PEQUENO ou MÉDIO no quadro e fundo limpo. Se o rosto ocupa a foto toda (close), o recorte
  automático pega a foto inteira e esconde a palavra: nesse caso use o estilo simples (sem `layout`, com `"camadas": false`).
- **Polaroid (`quadro`)** não pode cobrir o rosto: se o rosto estiver centralizado, troque por estilo simples ou mude `side`.
- Depois do build, **abra `preview.jpg`** e confira CADA slide: texto legível, rosto livre, palavra-fantasma inteira.
- Para economizar uso: 5 slides bastam; busque imagens só dos personagens do post (4 a 5 buscas) e olhe cada `sheet.jpg` uma vez.

## 2-ter. LAYOUTS VARIADOS (pedido do dono: nada de moldura/enfeite igual em todos os slides)
Cada slide escolhe um `"layout"` no spec. **Misture pelo menos 3 layouts diferentes por post** e nunca use o mesmo
layout em mais de 2 slides seguidos. A moldura de cantos (`"moldura": true`) só pode aparecer em NO MÁXIMO 1 slide por post.
- `"fantasma"`: imagem inteira + **palavra gigante atrás do personagem** (`"word": "saudade"`, `"outline": true` deixa só
  o contorno, `"wcolor"` muda a cor, `"wk"` 0.6–0.9 = quanto da palavra fica ACIMA da cabeça: maior = mais legível; `"dim"` escurece o fundo, `"headroom": 230` abre espaço de cor em cima da imagem para a palavra ficar acima da cabeça — USE SEMPRE no layout fantasma). A palavra precisa ficar LEGÍVEL: se a cabeça esconder mais de 1 letra, aumente `wk` ou troque a imagem (prefira personagem que não ocupa a imagem toda). O personagem recortado passa NA FRENTE das letras. Legenda embaixo
  (`tag`, `head`, `body`; `"pos": "top"` leva para cima). Use em capas e em imagens com personagem grande no centro.
- `"painel"`: página de **revista/papel** (fundo creme): título condensado em caixa alta (`head`, palavra em `**negrito**`
  fica vermelha), **imagem pequena emoldurada** inclinada (`src`; `fy`/`fx` ajustam o recorte), opcionalmente uma
  **segunda imagem menor** sobreposta (`src2`) e parágrafo serifado justificado (`body`, ~30 a 40 palavras).
- `"quadro"`: imagem inteira + **foto emoldurada (polaroid) sobreposta** num canto (`"side": "left"|"right"`). Sem `src2`, a
  polaroid é um zoom no próprio frame (`zoom`, `zx`, `zy` escolhem o detalhe: olhos, mãos, objeto). Legenda embaixo.
- `"frase"`: imagem escurecida + **aspas gigantes** e frase em serifa itálica (`text`, `autor`). Use no fechamento.
- sem `layout` (ou `"serie"`): o estilo atual com gancho (`kicker`) + frase gigante + `body`. Texto sempre legível (já tem degradê).
Enfeites tipográficos usam fontes diferentes de propósito: Anton (condensada), Playfair (serifa itálica) e Poppins.
Ao escolher imagens para `fantasma`, prefira personagem grande e nítido (o recorte automático precisa separá-lo do fundo).

## 2-bis. Regras de riqueza visual (pedido do dono: menos genérico, mais texto, mais "enfeite")
- **Imagem ESPECÍFICA, nunca genérica:** cada slide mostra o personagem/cena citada (ex.: Frieren diante da estátua do
  Himmel, Luffy segurando o Ace). Busque "<personagem> <anime> <cena> screenshot". Proibido usar wallpaper genérico
  de "garoto olhando o pôr do sol" ou arte de IA sem personagem reconhecível. Só use cena genérica na capa/fechamento.
- **Mais texto:** todo slide (menos a capa) tem `tag` + `head` + `body`.
  - `tag`: etiqueta curta em caixa alta com anime e personagem ("Naruto · Jiraiya"); na capa, "5 histórias sobre ...".
  - `head`: 4 a 7 palavras, com 1 trecho em `**negrito**`.
  - `body`: 2 frases (20 a 35 palavras) com 1 ou 2 trechos em `**negrito**` (viram amarelo).
- **Enfeite opcional** (`"moldura": true`, máx. 1 slide por post): moldura dupla, cantos amarelos, @ no topo, contador 01/07, bolinhas de
  progresso, setinha →, divisor amarelo e degradê escuro atrás do texto. Não use em todos os slides.
- **Posição do texto:** `"pos": "top"` quando o rosto está embaixo; **`"pos": "bottom"` quando o rosto/personagem
  está na parte de cima da imagem** (o degradê escuro acompanha). Nunca deixe o texto cobrir o rosto.
- Com `body`, o efeito de camadas (texto atrás do personagem) é desligado sozinho; sem `body` ele continua valendo.
- Confira no preview: texto legível sobre qualquer fundo (se o fundo for claro e confuso, troque a imagem ou `pos`).

## 2a. Formato dos slides (estilo atual: "serie", inspirado em @psico.tsu)
- Layout "serie" (kicker + head gigante). No formato 6 o `"kicker"` fica no spec e se repete em todos os slides; nos outros
  formatos defina `kicker` slide a slide (ou nenhum). Exemplo do formato 6:
  "Você **sabe que perdeu** quando...", "Você **sabe que está crescendo** quando...", "Sinais de que **você está se curando**...".
  Use `**negrito**` em 2–4 palavras do meio do gancho (o resto sai em letra fina).
- Cada slide tem uma `"head"`: frase curta (3 a 7 palavras), minúscula, que completa o gancho e termina com ponto.
- Último slide: `"no_kicker": true`, `head` de virada ("mas você ainda não perdeu", "e se você tem alguém assim,")
  e `"body"` com 1–2 parágrafos curtos (use `**negrito**` em trechos) + "**Siga @darkgoodvibes** ...". Separe parágrafos com linha em branco (\n\n).
- **Referência aprovada pelo dono:** slide do Zoro amarrado no poste com o Luffy — texto LÁ EM CIMA, muito céu livre,
  e só um pedacinho do objeto/personagem passando na frente da última linha. **Reprovado:** texto descido para o meio
  da imagem, com céu vazio em cima; ou cabeça cobrindo metade de uma palavra.
- Todos os slides com `"pos": "top"`. O texto vai **atrás do personagem**: o build recorta o personagem e posiciona
  o texto sozinho no alto (entre 110 e 300 px do topo) e só ativa a camada se o personagem cobrir de 3% a 12% da
  última linha e nada das outras; senão o texto fica na frente.
- **Escolha de imagem é o mais importante:** personagem na METADE DE BAIXO, céu/fundo limpo em cima (cabeça mais ou menos
  no meio da imagem). Personagem que ocupa a imagem inteira até o topo não serve (o build desliga as camadas).
- Revise no preview: o efeito de camadas deve aparecer (cabeça/cabelo na frente de parte da última linha) e o texto
  continuar legível; se a cabeça cobrir mais de ~1/4 da frase, troque a imagem.

## 2b. Escrever o texto (tom: @christversions — segunda pessoa, acolhedor, sem clichê barato)
- Slides 2..N-1: um personagem por slide (ou uma ideia por slide), **um parágrafo de 18 a 28 palavras**,
  falando do personagem e conectando com quem lê. Nada de listas nem emojis no slide.
- Último slide: frase de fechamento que fica (ex.: "você não precisa resolver a vida às 3 da manhã.") + "salva…/siga…".
  **NUNCA terminar com pergunta ou "comenta aqui embaixo"** (regra do dono, 07/12). Nem no slide, nem na legenda.
- Total: 6 a 8 slides.
- Em cada texto de slide, marque 2 a 5 palavras-chave com `**assim**` (vira destaque amarelo).
- Legenda: siga a seção **"Como escrever a legenda"** abaixo. Português do Brasil correto, com acentos.

### Como escrever a legenda (1.300 a 2.000 caracteres; limite do Instagram: 2.200)
A legenda é onde o post ganha profundidade. **REGRA DO DONO: a legenda NÃO pode repetir o carrossel.**
Os slides contam os personagens; a legenda fala da **vida de quem lê**. Na legenda:
- não reconte as cenas dos slides nem copie frases deles; cite no máximo 1 personagem, de passagem, ou nenhum;
- traga um ângulo novo: uma situação do dia a dia, uma pergunta, um "por quê" psicológico, um conselho prático;
- antes de publicar, compare legenda e slides: se alguma frase da legenda parecer com algum slide, reescreva.
Estrutura:

1. **Gancho (1ª linha, até ~90 caracteres):** é o que aparece antes do "mais". Uma frase que dá vontade de abrir:
   uma verdade incômoda, uma pergunta ou uma cena. Termine com um emoji discreto (💭 🌙 🤍 🍃 ✨).
2. **Identificação (2–3 frases):** descreva o sentimento como a pessoa vive no dia a dia, em segunda pessoa,
   com detalhes concretos ("aquela noite em que você ficou olhando o teto…"). Nada de frase genérica de coach.
3. **Aprofundamento (2–3 parágrafos curtos):** por que esse sentimento acontece, como ele aparece na rotina,
   o que dá pra fazer com ele na prática. Linguagem simples, sem jargão, sem inventar estudo.
4. **Virada / reflexão (2–4 frases):** o que essas histórias ensinam que serve para a vida real. Humana e honesta:
   reconheça que é difícil, sem prometer solução mágica.
5. **Frase de fechamento em destaque:** uma linha sozinha, curta e marcante, que dê vontade de printar.
6. **Sem pergunta no final (regra do dono, 07/12):** nada de "qual…?", "me conta", "comenta aqui".
   Feche direto com: "Salva para reler…" + "Siga @darkgoodvibes…".
7. **Hashtags (8 a 12, numa linha separada no fim):** misture amplas (#anime #animes #otaku #animebrasil),
   do tema (#motivação #ansiedade #amizade…) e dos animes citados (#naruto #onepiece…). Nunca repita a mesma
   lista de um dia para o outro.

Recursos que funcionam nas referências do dono (@psico.tsu e @christversions) — use 2 ou 3 por legenda:
- **Contradição na abertura:** "Você pode passar anos tentando X e, no processo, perder justamente Y."
- **Frase isolada de impacto** entre parágrafos ("É uma contradição que passa despercebida.").
- **Base de psicologia em linguagem simples:** "Na psicologia, a gente sabe que…" (sem jargão, sem inventar estudo).
- **Nuance honesta:** "Isso não significa que… Significa reconhecer que…": evita soar como coach.
- **Cadência com "Talvez…"** em duas frases seguidas perto do fim.
- **Antítese no fechamento** (estilo @christversions): "Uma verdade que dói liberta, mas uma mentira aprisiona."
- **Chamada para seguir com propósito** no final: "Siga @darkgoodvibes para continuar encontrando nos animes reflexões sobre a sua própria história."

Nos posts cristãos de domingo, a legenda é mais curta (600 a 1.100 caracteres): título + 💭, 3 ou 4 parágrafos
que terminam com 💭, ✝️ ou ❤️, o versículo citado com a referência, e a última frase em antítese.

Formato: parágrafos de 1 a 3 frases separados por linha em branco; 1 emoji no fim de no máximo 4 parágrafos;
nada de listas com marcadores, nada de CAIXA ALTA, nada de travessão em excesso. Leia em voz alta antes de publicar.

Exemplo (tema "amizade"):
```
Tem gente que entra na nossa vida só pra provar que a gente não precisava enfrentar tudo sozinho 🤍

Talvez você conheça essa sensação: passar tanto tempo resolvendo tudo por conta própria que pedir ajuda parece fraqueza. Até que alguém aparece, senta do seu lado e fica, mesmo quando você não sabe explicar o que está sentindo.

O Naruto passou anos correndo atrás do Sasuke quando todo mundo já tinha desistido dele. Não porque fosse fácil, mas porque entendia uma solidão que ninguém mais via. E o Gon e o Killua mostraram o outro lado: às vezes amizade é deixar o outro seguir o próprio caminho, mesmo doendo 💭

Já o Luffy nunca pediu que o Zoro fosse menos do que era. Confiou nele inteiro, com as cicatrizes e os sonhos, e foi essa confiança que fez um caçador de piratas solitário virar família.

Amizade de verdade não te salva de tudo. Mas te lembra, nos piores dias, que você não está carregando o peso sozinho ✨

Quem chega fica. Quem fica cuida.

Qual dupla de anime te fez acreditar em amizade de verdade? Marca aqui aquela pessoa que é o seu Killua.
Salva para reler num dia difícil e manda para quem precisa ouvir isso hoje.

#anime #animes #animebrasil #otaku #amizade #naruto #sasuke #hunterxhunter #gonandkillua #onepiece #luffy #zoro
```

## 3. Achar as imagens (uma busca por slide)
```bash
.venv/bin/python -I tools/pinsearch.py "<personagem> anime screenshot aesthetic" posts/$DATE/search/s2
```
Abra `posts/$DATE/search/sN/sheet.jpg` com a ferramenta Read e escolha a melhor miniatura:
- **frame do anime oficial** (print limpo, cores vivas), não fan art pesada, sem marca d'água, sem texto escrito na imagem;
- personagem reconhecível; resolução ≥ 700 px de altura;
- para a capa: personagem olhando para cima/horizonte, céu bonito.
Use a URL `orig` do item escolhido em `items.json` como `src`.
Se nada servir, refaça a busca com outras palavras ("<personagem> <anime> scene", "<personagem> icon sky").

Estilo atual: **"tarja"** — a imagem aparece SEMPRE inteira (sem borrão/preenchimento) e o texto vai solto, branco
com sombra (sem tarja, sem borrão). Para cada slide escolha `pos`:
- `"top"` quando os rostos estão na metade de baixo; `"bottom"` quando os rostos estão em cima.
`fx` (0–1) desloca o recorte horizontal para centralizar o personagem. Faixas pretas de print são cortadas sozinhas.

## 4. Montar
Escreva `posts/$DATE/spec.json` (formato no topo de `tools/build.py`) e rode:
```bash
.venv/bin/python tools/build.py posts/$DATE
```
Abra `posts/$DATE/preview.jpg` com Read e confira **todos** os slides:
- texto não pode ficar em cima do rosto do personagem → troque `pos` (top/bottom) ou ajuste `fx`;
- nada de imagem borrada, cortada de forma estranha, com marca d'água ou texto da imagem;
- o texto deve ter no máximo 5 linhas e ficar legível; se o fundo atrás for muito claro e confuso, troque `pos` ou a imagem.
Corrija e rode de novo até ficar bom (no máximo 4 tentativas; se uma imagem não presta, troque-a).

## 5. Publicar
```bash
rm -rf posts/$DATE/work posts/$DATE/search
git add posts/$DATE && git commit -m "post $DATE" && git push origin main
sleep 20
python3 tools/publish.py posts/$DATE --dry-run && python3 tools/publish.py posts/$DATE
```
Depois:
1. atualize `history.json` com `{"date", "theme", "characters", "permalink"}`;
2. acrescente em `runs.json`: `{"data": "$DATE", "quando": "DD/MM/AAAA HH:MM", "status": "ok", "mensagem": "<tema>", "link": "<permalink>"}`;
3. coloque `"theme": "<tema>"` no `spec.json` do post;
4. rode `python3 tools/dashboard.py` (atualiza o painel em `docs/`);
5. `git add -A && git commit -m "painel $DATE" && git push origin main`.

## 6. Preparar o post de AMANHÃ (1 dia antes) e mostrar ao dono
Depois de publicar o de hoje (ou de decidir segurar), prepare o de amanhã:
```bash
TOM=$(TZ=America/Sao_Paulo date -d "+1 day" +%F); mkdir -p posts/$TOM
```
1. Repita as etapas 1 a 4 para a data `$TOM` (tema = primeiro item da `fila`; **domingo é cristão** — confira o dia da semana
   de `$TOM`; formato e layouts diferentes dos posts recentes). Remova o item usado da `fila` e reponha a fila.
2. Salve `"pronto": true` e `"theme"`/`"formato"` no `spec.json`, apague `work/` e `search/`, faça commit e push
   (`git add -A && git commit -m "rascunho $TOM" && git push origin main`). NÃO publique no Instagram.
3. **Envie ao dono, na conversa** (ferramenta SendUserFile): todos os `slide_*.jpg` de `$TOM` + `caption.txt`, com uma mensagem curta:
   tema, formato, e "sai amanhã às 19h; se quiser mudar algo, me avise antes".
4. Registre em `runs.json` uma linha de status `"rascunho"` para `$TOM`, rode `python3 tools/dashboard.py`, commit e push.
Se o dono pedir alterações (na conversa), aplique no `spec.json` de `$TOM`, rode `tools/build.py` de novo, mostre de novo e faça commit/push.
Se ele pedir para segurar, ponha `"segurar": true` no spec.

## Se algo der errado
**Sempre** registre a execução, mesmo com erro: acrescente em `runs.json`
`{"data": "$DATE", "quando": "...", "status": "erro" | "pulado", "mensagem": "<motivo curto>"}`,
rode `python3 tools/dashboard.py`, faça commit e push. O dono acompanha tudo pelo painel.

- Erro 190 / token inválido ou expirado da API (graph.facebook.com): não tente contornar. Termine relatando
  "TOKEN EXPIRADO — gere um novo token no painel da Meta e atualize o segredo do ambiente".
- Pinterest fora do ar: tente de novo em 2 min; se continuar, relate e pare (não publique nada improvisado).
- Nunca publique duas vezes no mesmo dia. Nunca publique conteúdo que você não conferiu no preview.

### REFEITO (07/12) — o que corrigiu "fundos / textos mal encaixados / imagem ruim"
- Fundo = a própria cena do anime em alta (upscale + nitidez), ocupando o slide todo. Nada de céu/papel desenhado no lugar da cena.
- Antes de escrever, mapear as áreas livres da cena (céu, mar, travesseiro, roupa escura) e encaixar o texto SÓ nelas, com margem fixa (50–70px).
- Título gigante atrás do personagem só quando a sobreposição cobre no máx. ~30% das letras; se cobrir mais, o texto vai na frente (ou recorta a máscara só na parte que atrapalha).
- Texto escuro em área clara com brilho branco suave; texto branco em área escura ou com degradê na base. Nunca retângulo.
- Conferir recorte em 100% antes de enviar (sem serrilhado, sem halo).
- 07/12 v2 (cenas claras full-bleed + texto) também reprovada ("sem graça, textos/fontes, imagens, cores"). Dono escolheu a direção ESCURO/CINEMA: frames reais escuros com color grading, slides como "cenas" com timecode, título de cinema, legenda amarela de filme, granulado. Fonte: assets/novo_estilo/descansar.html.
- 07/12 v3 (escuro/cinema) APROVADA ("agora sim"). Dono pediu mais 2 "totalmente diferentes" pra ajustar: 08/12 em estilo VHS (assets/novo_estilo/saudade_vhs.html) e 09/12 em estilo mangá P&B + vermelho (assets/novo_estilo/ansiedade_manga.html). Esperar o retorno do dono sobre esses dois antes de definir o padrão dos próximos.
- 07/12: VHS (08/12) e mangá (09/12) REPROVADOS ("odiei os dois"). PADRÃO OFICIAL a partir daqui = ESTILO ESCURO/CINEMA do 07/12 (assets/novo_estilo/descansar.html): frames reais escuros em alta com color grading (sombras azuladas, luz quente, vinheta), slides como "CENA 0X · horário · lugar" em mono, título grande condensado (Bebas) misturado com itálico serifado (Playfair), legenda amarela estilo filme, texto atrás do personagem quando couber, granulado/flare. Variar só cenas, personagens, cor de destaque e composição — não trocar o sistema.
- 07/12 (tarde): dono não curtiu fonte e posição dos textos do estilo cinema nos rascunhos 08/09, nem 4 alternativas de tipografia (Poppins/serifa/Montserrat/legenda). Pediu: "volta pra fórmula que eu tava gostando antes". O CINEMA DEIXA DE SER O PADRÃO. Padrão = fórmula de 01–06/12 (ver assets/novo_estilo/paz.html e saudade.html): fundo de cor forte com papel amassado, personagem recortado grande (frame real, sem cabeça cortada), título Poppins/Dela Gothic pesado no alto (palavra atrás do personagem quando couber), notas em letra cursiva (Caveat/Gloria), sol/raios/estrela/ondas/rabiscos, texto explicativo específico com 1 personagem por slide e a cena que ele viveu.
- 07/12: dono "curtiu bastante" o 08/12 na colagem colorida e pediu MAIS CRIATIVO com refs parecidas. Repertório que funcionou na v2 (assets/novo_estilo/saudade.html) — usar e variar: recorte com contorno branco de adesivo (filtro #stick), retícula de pontinhos dentro do sol/lua, título do anime em japonês na vertical, fita adesiva, bilhete/folha de caderno com lista (itens riscados), ficha/ticket temático da obra com carimbo, elemento icônico da obra virando gráfico (lua da Kiki, kanji do nome da Chihiro, cometa de Your Name), número/palavra gigante vazada atrás do personagem, balão de fala, código de barras + "vol.XX" na capa.
- 07/12 (noite): v2 com "efeitos" REPROVADA nos detalhes: o dono acha FEIO contorno branco de adesivo nos personagens, sol/raios atrás do personagem, texto japonês na vertical, "vol.08"/código de barras, linha pontilhada com tesoura e bilhetes/post-its ("coisa de IA"). Quer mais IMAGEM e criatividade de designer de verdade. Direção v3 (assets/novo_estilo/saudade.html), tirada de posts de psicólogas/designers no Pinterest (busca "post psicologia anime social media design"): papel creme/xadrez/verde/vermelho com textura leve; serifa elegante (DM Serif, itálico colorido) + script com contorno (Lobster) + sans (Bricolage); 1 trecho em etiqueta vermelha; CENAS REAIS do anime com borda de papel rasgado; passado em P&B com retícula e personagem colorido na frente; metade P&B / metade colorida pra "memória"; poucos enfeites (só estrelinhas). Antes de cada post, pesquisar refs desse tipo e remixar.
- 07/12 (noite 2): dono achou as refs "muito fera" e pediu pra fazer PARECIDO/IGUAL a elas. v4 (assets/novo_estilo/saudade.html) reconstrói a estrutura de cada ref slide a slide: props de FOTO REAL recortados (laço de cetim, selo de cera, estrela dourada 3D, flores azuis, orquídeas, buquê — buscar "<objeto> png" no Pinterest e recortar com rembg isnet-general-use), textura de papel dobrado (multiply), papel rosa amassado, fundo de estrelinhas, moldura vermelha grossa na cena, print P&B com retícula em lasca rasgada sobre papel vermelho, etiquetas de texto (bloco creme ou vermelho), capitular serifada, personagem grande saindo da área da cena. Fontes: Fraunces (serifa, itálico) + Nunito 800/900 (arredondada) + Lobster (script com contorno feito por text-shadow). Mudar a estrutura-ref a cada post; nunca copiar texto/arte de outro perfil.
- 07/12 (final): depois de v2 (efeitos), v3/v4 (cópia das refs de designers — dono: "só copiou e refez, e mal") e 3 capas novas (foto antiga, cena de cinema, P&B com cor) todas reprovadas, o dono escolheu ficar com a v1 da COLAGEM COLORIDA (só sem o sol atrás do personagem). Esse é o padrão: assets/novo_estilo/saudade.html. Evoluir aos poucos a partir dele, sem trocar o sistema inteiro de uma vez, e nunca copiar post de outro perfil.

## Fórmula nova (07/12, a partir do 09/12): "uma noite / uma cena", sem mesmice
- O design continua o mesmo (colagem colorida). Muda o roteiro: em vez de "capa → por quê → exemplo → 3 dicas → pergunta",
  o carrossel acompanha uma situação real do leitor do começo ao fim (ex.: 23h47 → por que acontece → a armadilha →
  o que fazer hoje → frase de fechamento).
- Um pouco mais de texto por slide (título + 2 parágrafos curtos de ~20–35 palavras), mantendo o minimalismo e muito respiro.
- Evitar lista numerada "3 dicas" em todo post; dicas podem vir em prosa curta.
- Nuance honesta num slide (ex.: "se acontece quase toda noite, vale conversar com um profissional").
- Último slide: frase de fechamento + salva/siga. **Sem pergunta, sem "comenta aqui embaixo".**
- 07/12: o dono excluiu o post "saudade de quem você era" (colagem v1) do Instagram duas vezes; NÃO republicar esse tema/esses slides.
  Também evitar repetir tema dos últimos dias (ex.: "ansiedade antes de dormir" ficou parecido com o de 06/12 "A paz que não faz sentido").


## Notas do dono (09/12)
- REPROVADO: fontes "sem graça" (Inter/sans genérica no corpo do slide) e QUALQUER caixa/cartão/moldura/polaroid/balão sobre a imagem. Também reprovou o estilo "conversa de celular" (balões iMessage + cartões de vidro).
- APROVADO (09/12, "amizade"): cena de anime em TELA CHEIA (frame real ampliado, sem recorte isolado), título GIGANTE em serifa branca (Gloock) ATRÁS dos personagens, com o recorte do personagem por cima para dar profundidade (cuidar para a palavra continuar legível); frases curtas à mão (Nanum Pen Script) e corpo em Fraunces direto na imagem, só com degradê escuro por baixo. Fonte: assets/novo_estilo/amizade_profundidade.html.
- O dono gosta de títulos enormes que ocupam a tela, mas não gostou do vermelho nem da Bebas no teste. Testar fontes com personalidade (fontsource via npm pack) em vez de Inter/Poppins.
- Não repetir o mesmo layout dois dias seguidos: variar a composição mantendo "sem caixas" e tipografia expressiva.

## Notas do dono (12/12)
- O rascunho "fim de ano" (Frieren, Fraunces editorial) foi reprovado: visual E texto.
- Funcionou melhor mostrar um quadro numerado de referências e deixar o dono escolher antes de montar.
- 1ª tentativa (pôster vermelho/amarelo, ref 9) reprovada: "n curti". Depois o dono escolheu as refs 6 + 7: cena em tela cheia com tom de cinema, serifa elegante + palavra manuscrita brilhando, rótulos pequenos nos cantos.
- Estilos 6 e 7 feitos separados (cada um com cenas próprias; reaproveitar as mesmas imagens nos dois foi criticado: "as imagens não combinam"). APROVADO o estilo 7 (pôster de filme: rostos grandes esmaecidos em cima + silhuetas embaixo, brilho/RGB/glitch, título manuscrito fino com glow e traços de luz, textinhos em máquina de escrever). Pedido do dono: tirar "salva pra mandar pro forte do grupo" do último slide.
- Lição: replicar a referência a fundo (posição de cada texto, efeito das fontes, edição da foto) e escolher imagens que sirvam pra aquele estilo específico.
- 13/12 APROVADO: estilo legenda de cinema (ref 3: 3 quadros empilhados + frase em faixa escura + nomes verticais), Look Back. Único ajuste pedido: quadro de baixo do último slide estava com as cabeças cortadas — conferir sempre se rosto/cabeça cabem inteiros no recorte 1080x450.
- 14/12 APROVADO sem ajustes: estilo "dicionário no escuro" (ref 10). Tratamento em `assets/novo_estilo/dicionario_escuro/tratamento.py`: P&B com curva forte, luz lateral (gmin .06), rim light fraco (rim forte vira borda de figurinha, que é proibida) e tons rosados clareados pra não virar mancha no nariz. Cortes com cabelo encostando na borda da imagem original foram descartados (cabeça sempre inteira).
- 15/12: estilo "silhueta no concreto" (ref 8). Dono curtiu a estética mas NÃO os textos espalhados da ref (parágrafo em versalete etc.); pediu personagem CENTRALIZADO e "brincar com o texto em profundidade" → palavra gigante atrás da cabeça + frase na frente do corpo (inversão de cor). APROVADO ("show, ta aprovado"). Tratamento em `assets/novo_estilo/silhueta_concreto/tratamento.py`: textura de concreto gerada (ruído + riscos + pintas), silhueta creme pela razão "luz/cor-base local" (só sombra forte do cel-shading vira escuro) com fechamento morfológico pra apagar o traço. Precisa de personagem com silhueta icônica (chapéu, cabelo espetado, espada, capa); close de rosto não funciona nesse estilo.
- ATENÇÃO fonte: a Cormorant Garamond do fontsource desenha o "ê" minúsculo com o acento flutuando alto (fica com cara de erro). Pra texto com "você"/"ê" use EB Garamond (fontsource-eb-garamond) ou a Cormorant SC (versalete).
- 16/12: o estilo "faixa do olhar" (tudo preto, painel de mangá) foi REPROVADO: "esse todo preto já saturou, faz algo mais colorido, destacado". Refeito no estilo "recorte colorido", também REPROVADO ("quero que tu pesquise no Pinterest"). Com a busca do Pinterest de volta, mostrei 8 refs coloridas e o dono escolheu a 7 (carrossel BR rosa/roxo em retícula). Feito no estilo "retícula rosa e roxo" (aguardando aprovação). 1ª versão: dono achou a "qualidade das imagens uma bosta" (retícula grossa de 9px + desfoque derretiam o traço). Correção: retícula fina (6px), traço do desenho preservado por cima como tinta sólida, todas as imagens passadas no upscaler de anime antes; preferir imagens com traço limpo (mangá/anime claro) e resolução ≥1000px, fontes em `assets/novo_estilo/reticula_rosa_roxo/`. Do "recorte colorido" ficou registrado: fundo de cor saturada diferente em cada slide + personagem recortado em cores + palavra gigante (Gloock) atrás da cabeça + frase em EB Garamond itálico com palavra destacada. Fontes em `assets/novo_estilo/recorte_colorido/`. Cuidados: recorte com cabelo cortado reto no topo da imagem original fica feio (trocar a imagem ou arredondar o topo); conferir se o "ç" da palavra gigante não some atrás da cabeça; sem borda branca no recorte (dar erosão na máscara quando o vídeo de origem tem glow).
- Busca de imagens: desde 12/2026 o Pinterest exige LOGIN pra buscar (sem login a API responde 403 código 6427 e a página de busca manda pro /login). `tools/pinsearch.py` agora usa o cookie `_pinterest_sess` de uma conta SECUNDÁRIA, guardado pelo dono na variável de ambiente `PINTEREST_SESS` (configurações do ambiente; nunca no repo, nunca no chat, nunca imprimir). Se voltar 403/6427, o cookie expirou: pedir pro dono gerar outro (F12 > Application > Cookies > br.pinterest.com > _pinterest_sess). `s.pinimg.com` foi liberado na rede. Alternativa sem login: miniaturas do YouTube via `tools/ytsearch.py` (muitas vêm com texto por cima, tipo TWIXTOR; escolher quadros limpos).
- Painel (15/12): 7 posts de novembro foram apagados do Instagram e a API devolvia 400 pra eles, o que abortava toda a busca de métricas. `tools/dashboard.py` agora pula post apagado.
- 18/12 APROVADO ("posta esse"): estilo "pôster mangá kraft" (feito pro 17/12, que ficou sem aprovação, e publicado em 18/12), tirado de pôsteres do Pinterest ("Ichigo" de Bleach e "I have no enemies" de Vinland Saga). Papel kraft claro, palavra gigante em Abril Fatface vermelha com tinta falhada, mangá P&B impresso em tinta (branco do desenho = papel, então cobre o título e dá profundidade), pincelada vermelha seca atrás da cabeça (no lugar do círculo vermelho da ref, que lembraria sol), bloco lateral com número, nome/obra e texto em Courier Prime. Fontes em `assets/novo_estilo/poster_manga_kraft/`. Cuidados: figura sempre encostando na base do slide (sem corte reto no meio); limpar sobras de fundo do recorte (cinza chapado, pedras); texto lateral nunca encostando no cabelo.
- 18/12: o segredo META_TOKEN do GitHub está VENCIDO desde 04/12 (erro 190/463), então o robô (Run workflow) não consegue publicar. Publicar sempre pela sessão do Claude (o proxy injeta o token válido). Pra o robô voltar a servir de reserva, o dono precisa colar um token novo em Settings > Secrets > Actions > META_TOKEN.
- 19/12: dono reprovou de vez a "retícula rosa e roxo" ("esse ficou feio"). O tema "Cansado de parecer bem" foi refeito pro 20/12 no estilo "tinta chapada verde" (ref do Pinterest: pôster "PLUS ULTRA"): fundo verde-menta chapado, mangá em tinta preta pura (o branco do desenho some e vira o fundo), meios-tons em linhas horizontais, falhas e glitch; palavra gigante branca em serifa (DM Serif Display) no alto, ATRÁS do personagem, e palavra gigante em Archivo 900 embaixo, NA FRENTE dele. Fontes em `assets/novo_estilo/tinta_chapada_verde/`. Cuidados: cabelo preto não pode cobrir mais que ~1/3 da palavra de cima; imagem com o topo da cabeça cortado só serve se o corte cair fora do slide; recorte de cabelo preto em fundo preto falha (trocar a imagem).
- 19/12 (noite): a versão "tinta chapada verde" do 20/12 também não convenceu; dono pediu "faz outro fora da caixa". 3ª versão = carrossel PANORÂMICO: os 6 slides formam uma imagem só (6480x1350, fatiada em 6), fundo em degradê laranja→rosa→roxo→azul (do cansaço à calma), um fio desenhado à mão que começa embolado na cabeça dos personagens e vai desenrolando até virar reta com um ponto no "siga"; palavras gigantes em Fraunces 900 itálico creme alternando em cima (atrás) e embaixo (na frente); rótulos "0X/06 · deslize →". Fontes em `assets/novo_estilo/panorama_fio/` (render: tela 6480 e fatiar). Aguardando aprovação.
- 20/12 (madrugada): panorama também reprovado ("faz dnv e tenta fazer de outro jeito os textos tbm, ta sempre a msm bosta"). Lição: o problema não era só o visual, era o PADRÃO DE TEXTO (palavra gigante + frase pequena em itálico) repetido em todo estilo. 4ª versão = "a versão que eu mando × a verdade": cenas COLORIDAS de anime em tela cheia (sem recorte, sem tinta), frase digitada em Instrument Serif creme que a gente fala pra parecer bem, corrigida à mão com caneta vermelha (Nanum Pen Script): palavra riscada com 2 passadas e a verdade escrita em cima, círculo, sublinhado duplo; último slide limpo, sem correção. Fontes em `assets/novo_estilo/versao_corrigida/`. Cuidados: acento circunflexo de inserção (^) em cima da palavra riscada parece acento ("bêm"), não usar; linha com correção em cima precisa de entrelinha 1.8. Aguardando aprovação.
- 20/12 18:38: sem aprovação da 4ª versão, nada publicado. Rascunho movido para posts/2026-12-21 (continua com "segurar": true).
- 21/12 18:38: ainda sem aprovação, nada publicado. Rascunho movido para posts/2026-12-22 (continua com "segurar": true).
- 22/12 18:38: ainda sem aprovação, nada publicado. Rascunho movido para posts/2026-12-23 (continua com "segurar": true). Terceiro dia seguido sem post.
- 22/12 (noite): mostrei 12 refs novas (`assets/novo_estilo/opcoes_2212/quadro.jpg`) e o dono escolheu 1, 2, 4 e 11. Feitos os quatro, cada um com imagens próprias, todos com "segurar": true AGUARDANDO APROVAÇÃO: 23/12 "Dá pra ir devagar" (`ceu_gigante`), 24/12 "Saudade de quem ainda tá vivo" (`duas_tintas`), 25/12 "O que eu quero de 2027" (`palavra_no_ceu`), 26/12 "Promessas que ninguém cumpre" (`palavra_susto`). O rascunho "Cansado de parecer bem" (nunca aprovado) foi pra 27/12. Cuidados: no céu gigante, o texto só lê bem em área lisa da nuvem ou do céu (frase em cima de textura some); na palavra no céu, escurecer o topo do céu quando houver nuvem branca atrás da palavra; em duas tintas, separar as cores por contorno do personagem (não por linha reta) quando os dois se tocam; na palavra susto, a cabeça cobre no máximo o terço de baixo das letras.
- 22/12 20:28: os QUATRO estilos (céu gigante, duas tintas, palavra no céu, palavra susto) APROVADOS sem ajustes ("aprovo os 4, pode postar o primeiro hj já"). "Dá pra ir devagar" adiantado do 23/12 pra 22/12; os outros três liberados pra 24, 25 e 26/12. O 23/12 ficou vazio.
- 22/12 (noite): dono achou estranho o "O que eu quero de 2027" no dia 25 e pediu um de Natal, "não literalmente, mas a ver com Natal". O de 2027 (já aprovado) foi pro 31/12. Feito "Sempre cabe mais um" pro 25/12 no estilo `pisca_pisca` (frases em lâmpadas acesas: esqueleto de fonte monolinha + lâmpada a cada 25px), AGUARDANDO APROVAÇÃO. Cuidados: uma cor de lâmpada por linha (misturar cor por lâmpada lava tudo pra branco); esqueletizar cada linha separada (as hastes se cruzam); topo da cena escuro pra luz aparecer. Lição: casar o tema com a data do post.
- 22/12 (noite): `pisca_pisca` REPROVADO ("não curti a fonte e nem as imagens dos personagens"): letra em lâmpadas/manuscrita e arte com cara de fanart brilhosa. Refeito com as mesmas frases no estilo `natal_bloco_cor`: bloco de cor + serifa alta (Playfair esticada) + cenas que todo mundo reconhece (One Piece, JJK, Demon Slayer, Naruto), personagem saindo da cena por cima do título. AGUARDANDO APROVAÇÃO. Lição: preferir cena de anime conhecida a ilustração genérica; montar as imagens como uma história (Naruto sozinho > Iruka > balcão cheio).
- 22/12 (noite): `natal_bloco_cor` também REPROVADO ("não curti", sem detalhe). Mostrei quadro com 10 refs de Natal/inverno (`assets/novo_estilo/opcoes_natal/quadro.jpg`) pro dono escolher. Lição reforçada: pra tema novo, mostrar quadro numerado ANTES de montar. O rascunho de 25/12 segue com "segurar": true.
- 22/12 (noite): dono escolheu 1, 2, 3 e 8 do quadro de Natal. Feitos os quatro, cada um com ideia, imagens e frases próprias, todos com "segurar": true AGUARDANDO APROVAÇÃO: 23/12 "Volta pra casa" (`natal_cartaz_filme`), 25/12 "O melhor presente nunca veio embrulhado" (`duplas_forma_cor`), 30/12 "Olha com quem você andou esse ano" (`pegadas_na_neve`) e reserva pro 25/12 "Mais um Natal" (`natal_titulo_curvas/post`). Cuidados: inicial com curvas não pode cruzar as letras da linha de cima; na trilha, pegada só atrás de quem anda e sem pincelada atrás do texto; em duplas, frase longa quebra em duas linhas.
- 22/12 (noite): dos quatro de Natal, o dono respondeu "1 só": aprovado SÓ o estilo 1, "Mais um Natal" (`natal_titulo_curvas`), que foi pra posts/2026-12-25 sem "segurar". Os outros três NÃO foram aprovados e saíram do calendário, guardados em `assets/novo_estilo/{natal_cartaz_filme,duplas_forma_cor,pegadas_na_neve}/post` (continuam com "segurar": true). 23/12 e 30/12 vazios.
- 23/12 18:38: dia vazio no calendário (o post dele foi adiantado pro 22/12), nada publicado. 24/12 "Saudade de quem ainda tá vivo" aprovado e pronto. 27/12 "Cansado de parecer bem" segue com "segurar": true; 28, 29 e 30/12 vazios.
- 23/12 (noite): 4ª versão de "Cansado de parecer bem" (`versao_corrigida`, caneta vermelha) REPROVADA ("eu não gostei desse, refaz"). 5ª versão feita do zero no estilo `carta_de_baralho` (ref: pôster do Coringa espelhado como carta): slide dividido na diagonal, personagem sorrindo em cima e o mesmo personagem cansado de cabeça pra baixo, mesma palavra na vertical nas duas pontas com frase diferente em cada lado, fundos chapados bem coloridos, Bricolage Grotesque. AGUARDANDO APROVAÇÃO ("segurar": true). Cuidados: conferir o slide nos DOIS sentidos; recorte com lado reto da cena original precisa sair pela borda do slide; quando a cena corta o topo do cabelo, completar as pontas à mão.
- 24/12 (madrugada): `carta_de_baralho` REPROVADA ("ficou ruim, pesquisa ref e faz dnv"). 6ª versão de "Cansado de parecer bem" no estilo `sombra_no_chao`, réplica do pôster de Perfect Blue achado no Pinterest: chão visto de cima em perspectiva 3D real (CSS), facho de luz na diagonal, personagem de pé sorrindo e a SOMBRA dele mostrando a cena triste em 3 tons + uma cor de destaque, frase pintada no chão. Um par de cores por slide, facho alternando de lado. Quadro com as outras refs em `sombra_no_chao/quadro_refs.jpg`. AGUARDANDO APROVAÇÃO ("segurar": true). Padrão observado: personagem recortado em fundo chapado (recorte colorido, tinta chapada, bloco de cor, carta) quase sempre é reprovado; réplica fiel de pôster do Pinterest, com cenário/luz, costuma passar. Cuidado: entrelinha apertada em maiúscula engole acento e cedilha.
- 24/12 18:39: publicado "Saudade de quem ainda tá vivo" (https://www.instagram.com/p/DhWME3PjVdo/). Amanhã 25/12 sai "Mais um Natal" (aprovado). O dono viu "Cansado de parecer bem" (`sombra_no_chao`) e o quadro de refs e respondeu "2,4,5,9,10"; os cinco estavam sendo feitos quando ele interrompeu, nada deles foi salvo aqui. 27/12 segue com "segurar": true.
- 24/12 (noite): o dono mandou terminar os cinco que escolheu no quadro (2, 4, 5, 9 e 10). Salvos com "segurar": true, AGUARDANDO APROVAÇÃO: 27/12 "Ficar em paz sozinho" (`andando_na_agua`), 28/12 "Pensar demais" (`impressao_uma_tinta`), 29/12 "Engole o choro" (`cinema_letra_a_mao`), 30/12 "Quem acreditou junto" (`frase_no_ceu`), 01/01 "Todas as versões de você" (`tres_versoes`). "Cansado de parecer bem" saiu do dia 27 e virou reserva em `assets/novo_estilo/sombra_no_chao/post`. Ele também pediu "Mais um Natal" às 00:00 de 25/12 (tarefa agendada); a rotina das 18:38 desse dia só confirma.
- 25/12 00:01: publicado "Mais um Natal" à meia-noite, a pedido do dono (https://www.instagram.com/p/DhWw56vFg3i/). A rotina das 18:38 de 25/12 só confirma. Próximo: 26/12 "Promessas que ninguém cumpre" (aprovado). 27 a 30/12 e 01/01 seguem travados até ele aprovar.
- 25/12 (madrugada): o dono APROVOU os cinco ("aprovo"): 27/12 "Ficar em paz sozinho", 28/12 "Pensar demais", 29/12 "Engole o choro", 30/12 "Quem acreditou junto", 01/01 "Todas as versões de você". Estilos aprovados: `andando_na_agua`, `impressao_uma_tinta`, `cinema_letra_a_mao`, `frase_no_ceu`, `tres_versoes`. Os cinco vieram de números que ele mesmo escolheu no quadro de refs: esse caminho segue sendo o que funciona.
- 26/12 18:39: publicado "Promessas que ninguém cumpre" (https://www.instagram.com/p/DhbVpfejazx/). Amanhã 27/12 sai "Ficar em paz sozinho" (aprovado).
- 27/12 18:39: publicado "Ficar em paz sozinho" (https://www.instagram.com/p/Dhd6cjFmE8s/). Amanhã 28/12 sai "Pensar demais" (aprovado).
- 28/12 18:39: publicado "Pensar demais" (https://www.instagram.com/p/DhgfNlKBxVf/). Amanhã 29/12 sai "Engole o choro" (aprovado).
- 29/12 18:39: publicado "Engole o choro" (https://www.instagram.com/p/DhjEACDNxts/). Amanhã 30/12 sai "Quem acreditou junto" (aprovado).
- 29/12 (noite): o dono pediu refs novas pra janeiro. Quadro com 12 opções do Pinterest em `assets/novo_estilo/opcoes_0201/quadro.jpg` (cada uma com sugestão de tema; links em refs.json). AGUARDANDO ELE ESCOLHER os números; nada montado ainda. Primeiro dia vazio: 02/01.
- 30/12 18:39: publicado "Quem acreditou junto" (https://www.instagram.com/p/DhloynZNI8w/). Amanhã 31/12 sai "O que eu quero de 2027" (aprovado). Dono ainda não escolheu os números do quadro de janeiro (`opcoes_0201`).
- 31/12 (UTC, noite do dia 30): do quadro de janeiro o dono escolheu 1, 2 e 10. Montados e salvos TRAVADOS (`segurar: true`), AGUARDANDO APROVAÇÃO: 02/01 "Gente que te mudou" (estilo `reflexo_na_agua`: na água aparece quem mudou o personagem), 03/01 "Se perder também é caminho" (estilo `frase_no_contorno`, cenas oficiais do Ghibli de ghibli.jp/gallery, 1920x1038) e 04/01 "O que eu queria ter ouvido antes" (estilo `letra_misturada_azul`, mangá em uma tinta).
- Técnica: pra estender céu com nuvem, usar nuvem de outra cena do mesmo filme em vez de espelhar (espelho repete o personagem e nuvem desenhada fica falsa).
- 31/12: dono APROVOU os três ("sim"): 02/01 "Gente que te mudou", 03/01 "Se perder também é caminho" e 04/01 "O que eu queria ter ouvido antes". Destravados. Primeiro dia vazio: 05/01.
- 31/12 18:39: publicado "O que eu quero de 2027" (https://www.instagram.com/p/DhoNluMFuiV/). Amanhã 01/01 sai "Todas as versões de você" (aprovado). Agenda aprovada até 04/01; primeiro dia vazio: 05/01.
- 01/01 18:39: publicado "Todas as versões de você" (https://www.instagram.com/p/Dhqya5ot7B0/). Amanhã 02/01 sai "Gente que te mudou" (aprovado). Agenda aprovada até 04/01; primeiro dia vazio: 05/01.
- 02/01 18:39: publicado "Gente que te mudou" (https://www.instagram.com/p/DhtXLtJN1c5/). Amanhã 03/01 sai "Se perder também é caminho" (aprovado). Agenda aprovada até 04/01; primeiro dia vazio: 05/01. Dono pediu o quadro de janeiro de novo pra escolher; sugeri 4, 8 e 11, AGUARDANDO os números.
