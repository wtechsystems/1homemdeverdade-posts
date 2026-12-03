# Referência: @shelby.alfaa (analisado em 03/12/2026)

- Perfil: 541 mil seguidores, 2.385 posts. Bio: "Me responsabilizo em ajudá-los / Siga para receber os impactos diários".
- Amostra: os 6 posts mais recentes (28/11 a 02/12/2026). Ficou de fora o post fixado de 08/05/2026.
- Coleta feita sem login, pelas páginas de incorporação (embed) do Instagram. Os dados de desempenho são só curtidas e comentários; sem login não aparecem alcance nem visualizações.
- **Transcrição:** nenhum dos 6 é Reel com fala. Dois carrosséis têm música (ícone de som), mas não têm locução. Não houve o que transcrever.

## Fichas

| # | Post | Data | Formato | Imagem | Frase (tema) | Legenda | Curtidas / coment. |
|---|---|---|---|---|---|---|---|
| 1 | DgazTfJpJrG | 01/12 | Foto única 4:5, collab com @textosdereflexoes | Retrato P&B de homem sério (não famoso); frase grande em serifa branca na metade de baixo | Integridade: ser verdadeiro custa caro, mas a consciência limpa compensa | Curiosidade "Você sabia" sobre um mercado na Tailândia, sem ligação com a imagem, sem hashtags | **15.560 / 153** |
| 2 | DgdhW_BEhMU | 02/12 | Carrossel de 2 slides com música | Still P&B de Peaky Blinders (personagem apontando) + frase em serifa | Vingança com "juros" | Texto em inglês copiado de notícia de moda, sem ligação com a imagem | 3.372 / – |
| 3 | DgazPanpcSf | 01/12 | Foto única | Still de Peaky Blinders + frase em serifa + @ do perfil | Proteger a família a qualquer custo | Texto sobre o personagem e a família + "Siga @shelby.alfaa" + 5 hashtags | 2.536 / 9 |
| 4 | DgX1vj4kR5T | 30/11 | Carrossel com música, collab | Ilustração em lápis/IA: homem num caminho com placas "Fé / Foco / Paciência" | "Status de hoje": lista de imperativos curtos (amadureça, faça, ignore, levante) | Curiosidade sobre os EUA + 5 hashtags genéricas (#viral, #você) | 1.630 / 13 |
| 5 | Dgdh8zaJq-- | 02/12 | Foto vertical, collab | Pergaminho envelhecido + estrada de terra com caminhonete ao pôr do sol (IA) | Gratidão: saúde, família, Deus no coração | Curiosidade sobre ciclovias na Dinamarca + 5 hashtags | 1.499 / 10 |
| 6 | DgdhmYUkvXs | 02/12 | Carrossel de ~9 slides | Fotos escuras e cinematográficas (corvo, arqueiro, homem de terno, céu noturno, tempestade), uma frase curta por slide | Estoicismo: observar, calar, trabalhar em silêncio | História do celular + aviso de créditos/remoção | 1.130 / – |

Mediana dos 6: cerca de 2.100 curtidas, ou 0,4% dos seguidores. O melhor post (15,5 mil) teve cerca de 7 vezes a mediana.

## Padrões

1. **Só imagem estática.** Foto única ou carrossel, às vezes com música do Instagram. Nenhum Reel com fala na amostra.
2. **Fórmula visual:** foto escura ou P&B de um homem sério, com frase curta (10 a 25 palavras) em serifa branca, centralizada no terço de baixo. Sem moldura nem numeração; a marca d'água aparece só às vezes.
3. **Legenda desligada da imagem.** A legenda é um texto longo de curiosidade ("Você sabia que…", com emoji de bandeira) que não tem relação com a frase. Funciona como isca de tempo de leitura. Quase sem CTA.
4. **Collabs:** metade dos posts são em parceria com @textosdereflexoes, inclusive o melhor. O post aparece para as duas audiências.
5. **Ritmo:** de 2 a 3 posts por dia, publicados em sequência.

## O que diferencia os melhores
- O post de 15,5 mil (o melhor) junta três coisas: retrato real de um homem comum (não personagem), tema de **caráter e integridade** e uma frase só, grande e legível. Também é collab.
- Os 2 piores são o carrossel longo de 9 slides com frases genéricas e o post com estética de pergaminho, mais "fofo".
- Os posts de Peaky Blinders ficam no meio da tabela. A série atrai, mas não é o que gera pico.

## O que serve para o @1homemdeverdade_

**Adotar**
- Reforçar o pilar C (caráter, integridade, palavra): foi o tema do pico.
- Uma frase por arte, grande, ocupando a metade de baixo. Já é o nosso padrão; mantém.

**Adaptar**
- **Arte "foto + frase":** foto P&B de homem comum (pai, trabalhador), com nossa frase em Playfair, traço e destaque dourados e o @. Isso daria uma variação do feed das 09h. As fotos precisam ser próprias, de banco com licença ou geradas, e nunca stills de séries ou filmes.
- **Legenda com mais corpo:** um parágrafo curto de reflexão ou história real ligada à frase (não curiosidade aleatória), antes do CTA, da linha do Protocolo e das 5 hashtags. Aumenta o tempo no post sem enganar o leitor.
- **Collab** com um perfil parceiro do nicho (pai, família, fé) em alguns posts por semana.

**Não copiar**
- Stills de Peaky Blinders ou de qualquer série/filme (direito autoral, risco de derrubada).
- Legenda sem relação com a imagem ou copiada de outro site.
- Tom de vingança ("tudo tem juros"): não combina com "homem que protege e honra".
- Música do Instagram de terceiros (nossa regra é trilha original).

**A implementar** (o código ainda não gera)
- `tools/render.py`: modo "foto + frase" com imagem de fundo P&B, vinheta e frase no terço de baixo.
- Banco de fotos licenciadas ou geradas, em `content/fotos/`.
- Collab: ver se o Windsor `create_image_post` aceita `collaborators`. A API do Instagram aceita; falta confirmar no conector.
