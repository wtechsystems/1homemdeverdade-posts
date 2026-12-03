# Operação automática do @1homemdeverdade_

Conta Instagram no Windsor.ai: conector `instagram`, account `17841471973143861` (1homemdeverdade_).
Fuso: America/Sao_Paulo. Todas as horas da agenda estão em horário de Brasília.

## Publicar (tarefa agendada de publicação)
1. Rode `python3 tools/pendentes.py`. Ele lista os itens `pendente` cujo horário caiu nos últimos 75 min (ou nos próximos 10).
2. Para cada item, em ordem de horário, chame o Windsor `execute_action` (connector `instagram`, account `17841471973143861`):
   - `tipo` = `feed` → action `create_image_post`, params `{image_url: imagens[0], caption: legenda}`
   - `tipo` = `carrossel` → action `create_carousel_post`, params `{image_urls: imagens, caption: legenda}`
   - `tipo` = `story` → action `create_story`, params `{image_url: imagens[0]}`
   - `tipo` = `reel` → action `create_video_post`, params `{video_url: imagens[0], cover_url: imagens[1], caption: legenda, share_to_feed: true}`. Se falhar com erro claro de download/formato (nada publicado), tente uma única vez trocando o prefixo `https://raw.githubusercontent.com/wtechsystems/1homemdeverdade-posts/main/` por `https://wtechsystems.github.io/1homemdeverdade-posts/`.
   - Não passe `is_ai_generated` (as artes não são feitas por IA generativa).
   - **Nunca repita a chamada de um item que pode ter sido publicado.** Se a resposta vier ambígua, marque como `erro` e não tente de novo.
3. Depois de cada sucesso: `python3 tools/marcar.py <id> publicado <media_id>`. Em caso de falha: `python3 tools/marcar.py <id> erro "<mensagem>"`.
4. Commit e push de `agenda/agenda.json` (mensagem: `Publicado <ids>`).
5. Se não houver itens, encerre sem fazer nada.

## Gerar a próxima semana (tarefa agendada semanal)
1. Descubra a última data da agenda (`agenda/agenda.json`). A próxima semana começa no dia seguinte.
   Só gere se faltarem 3 dias ou menos para a agenda acabar.
2. Rode `python3 tools/gerar_proxima_semana.py --inicio AAAA-MM-DD`.
3. Se sair `BANCO_BAIXO`, escreva conteúdo novo em `content/banco.py` (continuando a numeração dos ids), rode `python3 content/banco.py` e tente de novo. Para uma semana são necessários pelo menos 21 frases livres, 14 citações de Reel (lista REELS, 2 Reels por dia) e 7 carrosséis livres; escreva o suficiente para 2 semanas.
4. Confira 3 ou 4 artes geradas abrindo as imagens. Depois faça commit e push de tudo (artes + agenda + banco).

## Grade diária
06h story de frase · 09h feed frase · 12h story de frase · **15h Reel "Um homem citou"** · 18h story promo + **Reel "Um homem citou"** · 21h carrossel.

## Reels "Um homem citou" (padrão aprovado pelo usuário em 02/12/2026)
- 15 s, 9:16, gerado por `tools/reel.py`: só o fundo com névoa até 0,3 s; a frase surge da névoa aos 0,3 s; o autor ("— AUTOR —", dourado) surge 1 s depois, junto com a marca d'água @1homemdeverdade_ logo abaixo; trilha original (piano/cordas, sem músicas de terceiros).
- Uma expressão de impacto da citação em dourado (campo destaque).
- Capa sempre `reels/capa-reel.jpg`: logotipo 1H + título "Um homem citou" ("Um homem" em dourado). Nunca prévia da frase na capa.
- Só citações de impacto com autoria verificada.

## Legendas (obrigatório)
- Toda legenda tem CTA de engajamento (comentar, marcar, salvar, compartilhar) + a linha do Protocolo com "Link na bio".
- **Hashtags: exatamente 5 (limite do Instagram), sempre começando por `#foryou #fy`** + 3 do nicho.

## Regras de conteúdo (obrigatórias)
- Frases com até 20 palavras, em português do Brasil, gerando identificação e pertencimento.
- Tom: "homem que protege e honra". Nunca desprezo pela mulher, dominação, machismo ou "red pill".
- Pilares: pai presente, liderança da casa pelo exemplo (servir, assumir, dar direção), respeito/fidelidade à esposa, caráter/disciplina/palavra, pertencimento ("esse post é pra você").
- A `palavra_destaque` precisa existir na frase (fica em dourado).
- Citações históricas: só de autoria verificada e com fonte conhecida (Marco Aurélio, Sêneca, Epicteto, Aristóteles, Platão, Confúcio, Lao-Tsé, Franklin, Lincoln, T. Roosevelt, Churchill, Provérbios). Na dúvida, não use. Nada de frases de atribuição duvidosa.
- Carrossel: título-gancho, subtítulo curto, 5 itens práticos (até ~25 palavras cada), legenda de abertura de 1 a 2 frases terminando com 🤝.
- Toda arte leva o @1homemdeverdade_ como marca d'água logo abaixo da frase (o renderizador já faz isso).
- O CTA de venda (Protocolo 1 Homem de Verdade, link na bio, checkout https://pay.kiwify.com.br/r2Jz4AZ) já vai nas legendas, no último slide dos carrosséis e no story das 18h.
