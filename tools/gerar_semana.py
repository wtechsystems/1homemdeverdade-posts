"""Gera artes + agenda (manifesto) de lançamento e da semana 1."""
import json, os, sys, random
sys.path.insert(0, os.path.dirname(__file__))
import render as R

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/wtechsystems/1homemdeverdade-posts/main/"
B = json.load(open(os.path.join(ROOT, "content", "banco.json")))
FR = {f["id"]: f for f in B["frases"]}
HI = {h["id"]: h for h in B["historicas"]}
KA = {k["id"]: k for k in B["carrosseis"]}

TAGS = {
 "P": "#paidefamilia #pai #paternidade #homemdeverdade #familia",
 "L": "#homemdeverdade #lideranca #familia #paidefamilia #masculinidade",
 "M": "#casamento #homemdeverdade #marido #familia #relacionamento",
 "C": "#disciplina #homemdeverdade #carater #masculinidade #autocontrole",
 "B": "#homemdeverdade #paidefamilia #familia #masculinidade #motivacao",
 "H": "#homemdeverdade #estoicismo #sabedoria #disciplina #masculinidade",
}
HOOK = {
 "P": ["Pra você que é pai. 🤝", "Isso é pra todo pai que chega cansado em casa.", "Leia isso antes de pegar o celular hoje à noite."],
 "L": ["Liderar a casa é outra coisa. 🤝", "Pra você que carrega a família nas costas.", "Isso separa o chefe do líder."],
 "M": ["Pra você que é marido. 🤝", "Ela percebe tudo. Inclusive isso.", "Casamento se cuida nos detalhes."],
 "C": ["Caráter não se anuncia. Se mostra. 🤝", "Lembrete para hoje.", "Homem de verdade se prova no que repete todos os dias."],
 "B": ["Se você se identificou, esse é o seu lugar. 🤝", "Pra você que ninguém aplaude.", "Esse post é pra você."],
 "H": ["Escrito há séculos. Válido até hoje. 🏛️", "Os grandes homens já sabiam disso.", "Sabedoria que atravessou o tempo."],
}
BODY = {
 "P": ["Seu filho não precisa de um herói. Precisa de presença, exemplo e palavra cumprida.", "Criança grava tudo: como você fala, como você trata a mãe dela, como você lida com o erro."],
 "L": ["Liderar não é mandar. É assumir o peso, dar a direção e ser o primeiro a servir.", "A família não segue ordens. Segue exemplo."],
 "M": ["A maioria dos casamentos não acaba numa grande traição. Acaba em mil pequenos descuidos.", "O que você fazia para conquistá-la é o que mantém ela ao seu lado."],
 "C": ["Disciplina é decidir antes, para não negociar depois.", "Cada promessa cumprida consigo mesmo devolve o respeito que você tinha perdido."],
 "B": ["Você não é o homem que seu pai foi. É o homem que decidiu ser.", "Ninguém vê o quanto você aguenta. Mas sua família está de pé por sua causa."],
 "H": ["Os problemas mudaram de roupa. Continuam os mesmos.", "Os homens que deixaram legado viviam isso todos os dias."],
}
CTA = ["Comenta \"presente\" se você é esse homem.", "Marca um homem que precisa ler isso.", "Salva esse post para reler amanhã cedo.", "Manda para um amigo que está nessa luta."]
PROTO = "📘 Protocolo 1 Homem de Verdade: 30 dias de ações práticas para se tornar o homem que sua família precisa. Link na bio."

KCAP = {
 "K01": "Ela não precisa pedir. Homem de verdade percebe. 🤝",
 "K02": "Seu filho está te observando agora. O que ele está aprendendo? 🤝",
 "K03": "Dá para estar em casa e ainda assim estar ausente. A boa notícia: 15 minutos por dia já mudam isso. 🤝",
 "K04": "Toda explosão em casa deixa marca. Salva esse método para a próxima vez que a raiva subir. 🤝",
 "K05": "Palavra de homem não precisa de contrato. Quantas dessas você cumpre hoje? 🤝",
 "K06": "Casamento não esfria de uma vez. E também não esquenta de uma vez. Comece hoje. 🤝",
 "K07": "Nada de extraordinário. Só o básico, feito todo dia. É isso que quase ninguém faz. 🤝",
}

rnd = random.Random(7)


def caption(pilar, extra=None):
    h = rnd.choice(HOOK[pilar]); b = rnd.choice(BODY[pilar]); c = rnd.choice(CTA)
    parts = [h, extra, b, c, PROTO, TAGS[pilar]] if extra else [h, b, c, PROTO, TAGS[pilar]]
    return "\n\n".join(parts)


PROMOS = [
 ("Você trabalha o dia inteiro pela sua família. Mas está presente nela?", "presente"),
 ("30 dias. Uma ação por dia. Um homem diferente no final.", "diferente"),
 ("Seu filho vai lembrar do pai que você foi, não do que você prometeu ser.", "foi"),
 ("Não é um livro para ler. É um protocolo para viver.", "viver"),
 ("Disciplina, casamento, filhos, dinheiro e legado. Em ações práticas para o dia a dia.", "práticas"),
 ("Mais de 40 lições de homens que mudaram a história. No seu celular.", "história"),
 ("Comece hoje. O homem que sua família precisa não nasce pronto.", "hoje"),
]

LAUNCH = ["C01", "M04", "H01", "P05", "L05", "C03", "M01", "L01", "P01"]
DIAS = ["2026-12-03", "2026-12-04", "2026-12-05", "2026-12-06", "2026-12-07", "2026-12-08", "2026-12-09"]
SEMANA_FEED = [("P06", "H02"), ("M06", "C07"), ("L07", "H03"), ("P11", "M09"), ("B04", "H04"), ("M14", "C09"), ("P14", "H06")]
SEMANA_STORY = [("C02", "B01"), ("P09", "L02"), ("M08", "C08"), ("B02", "L13"), ("P13", "C14"), ("M10", "B08"), ("L11", "C19")]

agenda = []
seed = [100]


def nxt():
    seed[0] += 1
    return seed[0]


def img_item(iid, fmt):
    folder = "feed" if fmt == "feed" else "stories"
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    rel = f"{folder}/{iid}-{fmt}.jpg"
    if iid.startswith("H"):
        h = HI[iid]
        R.phrase_card(h["texto"], "", os.path.join(ROOT, rel), fmt, nxt(), author=h["autor"])
        pil = "H"
    else:
        f = FR[iid]
        R.phrase_card(f["texto"], f["destaque"], os.path.join(ROOT, rel), fmt, nxt())
        pil = f["pilar"]
    return rel, pil


def add(data, hora, tipo, rels, legenda, ref):
    agenda.append(dict(id=f"{data}_{hora.replace(':','')}_{tipo}", data=data, hora=hora, tipo=tipo,
                       ref=ref, imagens=[RAW + r for r in rels], legenda=legenda, status="pendente"))


# Lançamento (publicar em sequência, na ordem)
for i, iid in enumerate(LAUNCH):
    rel, pil = img_item(iid, "feed")
    add("2026-12-02", f"lancamento-{i+1:02d}", "feed", [rel], caption(pil), iid)

for d, data in enumerate(DIAS):
    s1, s2 = SEMANA_STORY[d]
    a, b = SEMANA_FEED[d]
    k = f"K{d+1:02d}"
    rel, _ = img_item(s1, "story"); add(data, "06:00", "story", [rel], None, s1)
    rel, pil = img_item(a, "feed"); add(data, "09:00", "feed", [rel], caption(pil), a)
    rel, _ = img_item(s2, "story"); add(data, "12:00", "story", [rel], None, s2)
    rel, pil = img_item(b, "feed"); add(data, "15:00", "feed", [rel], caption(pil), b)
    # story promo 18h
    os.makedirs(os.path.join(ROOT, "stories"), exist_ok=True)
    prel = f"stories/promo-{d+1:02d}.jpg"
    t, hl = PROMOS[d]
    R.story_promo(t, hl, os.path.join(ROOT, prel), nxt())
    add(data, "18:00", "story", [prel], None, f"PROMO{d+1:02d}")
    # carrossel 21h
    K = KA[k]
    folder = f"carrossel/{k}"
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    rels = [f"{folder}/01-capa.jpg"]
    sd = nxt()
    R.carousel_cover(K["titulo"], K["subtitulo"], os.path.join(ROOT, rels[0]), sd)
    for n, item in enumerate(K["itens"], 1):
        r = f"{folder}/{n+1:02d}.jpg"
        R.carousel_item(n, len(K["itens"]), item, os.path.join(ROOT, r), sd)
        rels.append(r)
    r = f"{folder}/{len(K['itens'])+2:02d}-cta.jpg"
    R.cta_slide(os.path.join(ROOT, r), sd)
    rels.append(r)
    cap = "\n\n".join([KCAP[k], rnd.choice(CTA), PROTO, TAGS[K["pilar"]]])
    add(data, "21:00", "carrossel", rels, cap, k)

os.makedirs(os.path.join(ROOT, "agenda"), exist_ok=True)
json.dump(agenda, open(os.path.join(ROOT, "agenda", "agenda.json"), "w"), ensure_ascii=False, indent=1)
print(len(agenda), "itens na agenda")
