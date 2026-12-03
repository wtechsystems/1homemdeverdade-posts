"""Gera as artes e acrescenta à agenda uma semana (7 dias) a partir de --inicio AAAA-MM-DD.

Grade diária (Brasília): 06h story frase | 09h feed frase | 12h story frase |
15h REEL "Um homem citou" (15 s, capa reels/capa-reel.jpg) | 18h story promo + REEL "Um homem citou" | 21h carrossel.

Usa só itens do banco que ainda não aparecem na agenda. Se faltar conteúdo,
sai com código 2 e a mensagem BANCO_BAIXO (escreva mais itens em content/banco.py,
rode `python3 content/banco.py` e tente de novo).
"""
import argparse, datetime as dt, json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import render as R
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/wtechsystems/1homemdeverdade-posts/main/"

TAGS = {  # Instagram aceita no máximo 5 hashtags: sempre #foryou #fy + 3 do nicho
 "P": "#foryou #fy #paidefamilia #paternidade #homemdeverdade",
 "L": "#foryou #fy #homemdeverdade #lideranca #familia",
 "M": "#foryou #fy #casamento #marido #homemdeverdade",
 "C": "#foryou #fy #disciplina #carater #homemdeverdade",
 "B": "#foryou #fy #homemdeverdade #paidefamilia #motivacao",
 "H": "#foryou #fy #homemdeverdade #estoicismo #sabedoria",
 "R": "#foryou #fy #homemdeverdade #frasesmotivacionais #reflexao",
}
REEL_HOOK = ["Um homem citou. 🏛️", "Leia de novo. Devagar. 🏛️", "Séculos depois, continua valendo. 🏛️", "Uma frase que muda o dia de um homem. 🏛️"]
REEL_BODY = ["{autor} deixou essa lição. Hoje ela cobra a mesma coisa de você.",
             "{autor} disse isso muito antes de você nascer. E continua sendo verdade.",
             "Os grandes homens não tinham atalhos. Tinham princípios. {autor} é prova disso.",
             "Guarda essa de {autor} para o dia em que você pensar em desistir."]
REEL_CTA = ["Comenta \"EU\" se essa frase é pra você.", "Marca um homem que precisa ouvir isso hoje.",
            "Salva para ouvir de novo amanhã cedo e manda para um amigo.", "Qual parte dessa frase mais pesou pra você? Comenta aqui."]
HOOK = {
 "P": ["Pra você que é pai. 🤝", "Isso é pra todo pai que chega cansado em casa.", "Leia isso antes de pegar o celular hoje à noite.", "Pai, esse é pra você."],
 "L": ["Liderar a casa é outra coisa. 🤝", "Pra você que carrega a família nas costas.", "Isso separa o chefe do líder.", "Lembrete para quem lidera uma casa."],
 "M": ["Pra você que é marido. 🤝", "Ela percebe tudo. Inclusive isso.", "Casamento se cuida nos detalhes.", "Lê isso e depois olha para ela."],
 "C": ["Caráter não se anuncia. Se mostra. 🤝", "Lembrete para hoje.", "Homem de verdade se prova no que repete todos os dias.", "Força de verdade é essa."],
 "B": ["Se você se identificou, esse é o seu lugar. 🤝", "Pra você que ninguém aplaude.", "Esse post é pra você.", "Se isso é você, você não está sozinho."],
 "H": ["Escrito há séculos. Válido até hoje. 🏛️", "Os grandes homens já sabiam disso.", "Sabedoria que atravessou o tempo.", "Uma lição que não envelheceu."],
}
BODY = {
 "P": ["Seu filho não precisa de um herói. Precisa de presença, exemplo e palavra cumprida.",
       "Criança grava tudo: como você fala, como você trata a mãe dela, como você lida com o erro.",
       "Quinze minutos de atenção inteira por dia mudam a infância de um filho.",
       "O tempo que você não dá hoje, ele não vai cobrar amanhã. Vai só se acostumar."],
 "L": ["Liderar não é mandar. É assumir o peso, dar a direção e ser o primeiro a servir.",
       "A família não segue ordens. Segue exemplo.",
       "Quem lidera a casa é o primeiro a baixar o tom e a buscar a paz.",
       "Decisão difícil é trabalho de homem. Não deixe o peso cair só nas costas dela."],
 "M": ["A maioria dos casamentos não acaba numa grande traição. Acaba em mil pequenos descuidos.",
       "O que você fazia para conquistá-la é o que mantém ela ao seu lado.",
       "Escutar sem olhar o celular ainda é a forma mais rara de amor.",
       "Em público, você é o escudo dela. Sempre."],
 "C": ["Disciplina é decidir antes, para não negociar depois.",
       "Cada promessa cumprida consigo mesmo devolve o respeito que você tinha perdido.",
       "Nada que vale a pena dizer precisa ser dito no calor da raiva.",
       "Palavra de homem vale mais do que qualquer contrato."],
 "B": ["Você não é o homem que seu pai foi. É o homem que decidiu ser.",
       "Ninguém vê o quanto você aguenta. Mas sua família está de pé por sua causa.",
       "Tem homem que não fala de amor. Mostra todo dia, cedo, indo trabalhar.",
       "Continue. Sua família está vendo, mesmo quando não fala."],
 "H": ["Os problemas mudaram de roupa. Continuam os mesmos.",
       "Os homens que deixaram legado viviam isso todos os dias.",
       "Ler é fácil. Viver isso é o trabalho de uma vida.",
       "Se valia para imperadores e filósofos, vale para quem lidera uma casa hoje."],
}
CTA = ["Comenta \"presente\" se você é esse homem.", "Marca um homem que precisa ler isso.",
       "Salva esse post para reler amanhã cedo.", "Manda para um amigo que está nessa luta."]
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
PROMOS = [
 ("Você trabalha o dia inteiro pela sua família. Mas está presente nela?", "presente"),
 ("30 dias. Uma ação por dia. Um homem diferente no final.", "diferente"),
 ("Seu filho vai lembrar do pai que você foi, não do que você prometeu ser.", "foi"),
 ("Não é um livro para ler. É um protocolo para viver.", "viver"),
 ("Disciplina, casamento, filhos, dinheiro e legado. Em ações práticas para o dia a dia.", "práticas"),
 ("Mais de 40 lições de homens que mudaram a história. No seu celular.", "história"),
 ("Comece hoje. O homem que sua família precisa não nasce pronto.", "hoje"),
]
ORDEM = ["P", "M", "L", "C", "B"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inicio", required=True)
    a = ap.parse_args()
    ini = dt.date.fromisoformat(a.inicio)
    B = json.load(open(os.path.join(ROOT, "content", "banco.json")))
    agpath = os.path.join(ROOT, "agenda", "agenda.json")
    agenda = json.load(open(agpath))
    datas = {x["data"] for x in agenda}
    dias = [(ini + dt.timedelta(days=i)).isoformat() for i in range(7)]
    if any(d in datas for d in dias):
        sys.exit(f"JA_EXISTE: a agenda já tem itens entre {dias[0]} e {dias[-1]}")
    usados = {x["ref"] for x in agenda}
    fr = [f for f in B["frases"] if f["id"] not in usados]
    hi = [h for h in B["historicas"] if h["id"] not in usados]
    ka = [k for k in B["carrosseis"] if k["id"] not in usados]
    rl = [r for r in B.get("reels", []) if r["id"] not in usados]
    by = {p: [f for f in fr if f["pilar"] == p] for p in ORDEM}
    if len(fr) < 21 or len(rl) < 14 or len(ka) < 7:
        print(f"BANCO_BAIXO: frases livres={len(fr)} (precisa 21), reels={len(rl)} (precisa 14), carrosséis={len(ka)} (precisa 7)")
        sys.exit(2)
    nprom = sum(1 for x in agenda if str(x["ref"]).startswith("PROMO"))
    cnt = {"i": len(agenda)}

    def pick():
        for _ in range(10):
            p = ORDEM[cnt["i"] % len(ORDEM)]; cnt["i"] += 1
            if by[p]:
                return by[p].pop(0)
        for p in ORDEM:
            if by[p]:
                return by[p].pop(0)
        sys.exit("BANCO_BAIXO")

    def caption(pil):
        k = cnt["i"]; cnt["i"] += 1
        return "\n\n".join([HOOK[pil][k % 4], BODY[pil][(k // 2) % 4], CTA[k % 4], PROTO, TAGS[pil]])

    seed = 500 + len(agenda)
    novos = []

    def add(data, hora, tipo, rels, leg, ref):
        novos.append(dict(id=f"{data}_{hora.replace(':','')}_{tipo}", data=data, hora=hora, tipo=tipo, ref=ref,
                          imagens=[RAW + r for r in rels], legenda=leg, status="pendente"))

    def card(item, fmt):
        nonlocal seed; seed += 1
        folder = "feed" if fmt == "feed" else "stories"
        rel = f"{folder}/{item['id']}-{fmt}.jpg"
        os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
        if item["pilar"] == "H":
            R.phrase_card(item["texto"], "", os.path.join(ROOT, rel), fmt, seed, author=item["autor"])
        else:
            R.phrase_card(item["texto"], item["destaque"], os.path.join(ROOT, rel), fmt, seed)
        return rel

    def reel(data, hora):
        rr = rl.pop(0)
        os.makedirs(os.path.join(ROOT, "reels"), exist_ok=True)
        vrel = f"reels/{rr['id']}.mp4"
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "reel.py"), rr["texto"], rr["autor"], os.path.join(ROOT, vrel),
                        "--destaque", rr["destaque"], "--seed", str(int(rr["id"][1:]))], check=True)
        k = cnt["i"]; cnt["i"] += 1
        leg = "\n\n".join([REEL_HOOK[k % 4], REEL_BODY[(k // 2) % 4].format(autor=rr["autor"]), REEL_CTA[k % 4], PROTO, TAGS["R"]])
        add(data, hora, "reel", [vrel, "reels/capa-reel.jpg"], leg, rr["id"])

    for d, data in enumerate(dias):
        s1, f1, s2 = pick(), pick(), pick()
        add(data, "06:00", "story", [card(s1, "story")], None, s1["id"])
        add(data, "09:00", "feed", [card(f1, "feed")], caption(f1["pilar"]), f1["id"])
        add(data, "12:00", "story", [card(s2, "story")], None, s2["id"])
        reel(data, "15:00")
        pi = (nprom + d) % len(PROMOS)
        prel = f"stories/promo-{data}.jpg"
        seed += 1
        R.story_promo(*PROMOS[pi], os.path.join(ROOT, prel), seed)
        add(data, "18:00", "story", [prel], None, f"PROMO-{data}")
        reel(data, "18:00")
        K = ka.pop(0)
        folder = f"carrossel/{K['id']}"
        os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
        seed += 1
        rels = [f"{folder}/01-capa.jpg"]
        R.carousel_cover(K["titulo"], K["subtitulo"], os.path.join(ROOT, rels[0]), seed)
        for n, it in enumerate(K["itens"], 1):
            r = f"{folder}/{n+1:02d}.jpg"; R.carousel_item(n, len(K["itens"]), it, os.path.join(ROOT, r), seed); rels.append(r)
        r = f"{folder}/{len(K['itens'])+2:02d}-cta.jpg"; R.cta_slide(os.path.join(ROOT, r), seed); rels.append(r)
        abre = K.get("legenda") or KCAP.get(K["id"]) or (K["titulo"] + ". 🤝")
        k = cnt["i"]; cnt["i"] += 1
        add(data, "21:00", "carrossel", rels, "\n\n".join([abre, CTA[k % 4], PROTO, TAGS[K["pilar"]]]), K["id"])

    agenda.extend(novos)
    json.dump(agenda, open(agpath, "w"), ensure_ascii=False, indent=1)
    print(f"OK: {len(novos)} itens de {dias[0]} a {dias[-1]}. Livres agora: frases={sum(len(v) for v in by.values())}, reels={len(rl)}, carrosséis={len(ka)}")


if __name__ == "__main__":
    main()
