# 1homemdeverdade-posts

Artes e agenda de publicação do Instagram @1homemdeverdade_ (hospedagem pública para publicação automática).

- `content/banco.py` / `banco.json`: banco de frases, citações históricas e carrosséis.
- `tools/render.py`: renderizador das artes (feed 4:5, story 9:16, carrossel, CTA).
- `tools/gerar_semana.py`: gera artes + `agenda/agenda.json`.
- `agenda/agenda.json`: cada item tem data, hora (Brasília), tipo, URLs das imagens, legenda e status (`pendente` / `publicado`).
