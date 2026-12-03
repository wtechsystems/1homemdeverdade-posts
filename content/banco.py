# Banco de conteúdo do @1homemdeverdade_
# Formato FRASES: (id, pilar, frase até 20 palavras, palavra_destaque que aparece na frase)
# Pilares: P=pai, L=liderança da casa, M=mulher/casamento, C=caráter/disciplina, B=pertencimento
# HISTORICAS: (id, frase, autor) — só citações de autoria verificada, tradução livre
# CARROSSEIS: (id, pilar, título, subtítulo, [5 itens curtos], legenda_opcional)
# REELS: (id, citação de impacto, autor, expressão_destaque) — veja a lista REELS no fim do arquivo
# Novos ids continuam a numeração (P18, L15, M17, C24, B11, H16, R22, K08...). Nunca reutilize um id.
import json, os

FRASES = [
 # PAI (P)
 ("P01","P","Seus filhos não vão lembrar do que você disse. Vão lembrar do que você fez.","fez"),
 ("P02","P","Pai de verdade cansa, mas não desiste. Chega em casa e ainda sorri.","sorri"),
 ("P03","P","O maior legado de um homem não fica no banco. Fica no caráter dos filhos.","caráter"),
 ("P04","P","Ninguém aplaude o pai que acorda às cinco. Mas a casa inteira depende dele.","depende"),
 ("P05","P","Seja o homem que você queria que seu filho tivesse como exemplo.","exemplo"),
 ("P06","P","Seu filho não precisa de um herói. Precisa de um pai que apareça.","apareça"),
 ("P07","P","O tempo que você não dá hoje, seu filho não vai cobrar amanhã. Vai só se acostumar.","acostumar"),
 ("P08","P","Quinze minutos de atenção inteira valem mais que um domingo inteiro no mesmo sofá.","atenção"),
 ("P09","P","Filho aprende a ser homem olhando como o pai trata a mãe.","olhando"),
 ("P10","P","Um dia ele vai parar de pedir para você brincar. Não deixe esse dia chegar cedo.","brincar"),
 ("P11","P","Pai presente não é o que está em casa. É o que está inteiro em casa.","inteiro"),
 ("P12","P","A filha aprende com o pai o que esperar de um homem.","esperar"),
 ("P13","P","Criança não lembra do presente caro. Lembra do pai que estava lá.","lá"),
 ("P14","P","O celular pode esperar. A infância do seu filho, não.","infância"),
 ("P15","P","Peça desculpas ao seu filho quando errar. Você está ensinando que homem assume.","assume"),
 ("P16","P","Pai firme corrige o erro. Pai sábio nunca ataca o valor do filho.","valor"),
 ("P17","P","Você é o primeiro homem que seu filho admira. Faça valer.","admira"),
 # LIDERANÇA (L)
 ("L01","L","Liderar a casa não é mandar. É ser o primeiro a servir e o último a reclamar.","servir"),
 ("L02","L","Um homem de verdade protege a família até de si mesmo.","protege"),
 ("L03","L","Quando tudo desaba, a família olha pra você. Esteja de pé.","pé"),
 ("L04","L","Seu lar é o reflexo da sua disciplina.","disciplina"),
 ("L05","L","Não é sobre ser o rei da casa. É sobre ser o alicerce dela.","alicerce"),
 ("L06","L","Líder de verdade assume o erro antes de procurar culpados.","assume"),
 ("L07","L","Grito não é autoridade. Exemplo é.","Exemplo"),
 ("L08","L","Quem lidera a casa é o primeiro a baixar o tom, não o último a calar.","baixar"),
 ("L09","L","A família não precisa de um chefe. Precisa de um homem que dê a direção.","direção"),
 ("L10","L","Decisão difícil é trabalho de homem. Não deixe o peso cair só nas costas dela.","peso"),
 ("L11","L","Homem que sabe para onde vai leva a família junto.","junto"),
 ("L12","L","Proteger a casa começa por proteger a paz dentro dela.","paz"),
 ("L13","L","Não espere ser cobrado. Homem de verdade vê o que precisa ser feito e faz.","faz"),
 ("L14","L","Insegurança com voz grossa não é liderança.","liderança"),
 # MULHER (M)
 ("M01","M","Mulher bem tratada não precisa pedir respeito. Ela simplesmente recebe.","respeito"),
 ("M02","M","Homem forte levanta a voz pela esposa, nunca contra ela.","pela"),
 ("M03","M","Ela não precisa de um príncipe. Precisa de um homem que cumpra a palavra.","palavra"),
 ("M04","M","Fidelidade não é falta de opção. É escolher a mesma mulher todo dia.","escolher"),
 ("M05","M","A forma como você trata sua esposa ensina sua filha o que aceitar.","ensina"),
 ("M06","M","Casamento não acaba numa grande traição. Acaba em mil pequenos descuidos.","descuidos"),
 ("M07","M","O que você fazia para conquistá-la é o que mantém ela ao seu lado.","mantém"),
 ("M08","M","Escutar sem olhar o celular é a forma mais rara de amor.","Escutar"),
 ("M09","M","Em público, você é o escudo dela. Nunca a piada.","escudo"),
 ("M10","M","Lavar a louça não é ajudar. É a sua parte.","parte"),
 ("M11","M","Elogie sua mulher na frente dos seus filhos. Eles estão aprendendo.","Elogie"),
 ("M12","M","Se você esconderia dela, já sabe a resposta.","esconderia"),
 ("M13","M","O silêncio num casamento é mais perigoso que a briga.","silêncio"),
 ("M14","M","Ela não quer um homem perfeito. Quer um homem presente.","presente"),
 ("M15","M","A última conversa do dia deveria ser com ela, não com a tela.","ela"),
 ("M16","M","Volte a namorar a sua esposa. Ela ainda é a mulher que você escolheu.","namorar"),
 # CARÁTER (C)
 ("C01","C","Palavra de homem não precisa de contrato.","contrato"),
 ("C02","C","Disciplina é fazer o certo quando ninguém está olhando.","ninguém"),
 ("C03","C","Homem que controla a raiva já venceu a batalha mais difícil.","raiva"),
 ("C04","C","Seja firme como pedra e justo como balança.","justo"),
 ("C05","C","Chorar não te faz fraco. Abandonar quem depende de você, sim.","Abandonar"),
 ("C06","C","Cada promessa quebrada consigo mesmo ensina que sua palavra não vale nada.","palavra"),
 ("C07","C","Disciplina não é força de vontade. É decidir antes para não negociar depois.","decidir"),
 ("C08","C","Prometa menos. Cumpra mais.","Cumpra"),
 ("C09","C","Falhou um dia? Não falhe dois.","dois"),
 ("C10","C","O homem que não domina a si mesmo não domina nada.","domina"),
 ("C11","C","Força serve para proteger os fracos, nunca para humilhá-los.","proteger"),
 ("C12","C","Honra não é nunca errar. É assumir quando erra.","assumir"),
 ("C13","C","Quem fala dos outros para você vai falar de você para os outros.","você"),
 ("C14","C","Você se torna parecido com os homens com quem anda.","anda"),
 ("C15","C","Cuidar do corpo não é vaidade. É dever com quem depende de você.","dever"),
 ("C16","C","Uma vitória antes das 8h muda o resto do dia.","vitória"),
 ("C17","C","Homem cansado é homem irritado. Durma como quem tem uma família para cuidar.","Durma"),
 ("C18","C","Seu valor não está no seu salário. Está na forma como você trabalha.","trabalha"),
 ("C19","C","Avise antes de falhar. Nunca depois.","antes"),
 ("C20","C","A emoção pode ir no carro. Só não deixe ela pegar o volante.","volante"),
 ("C21","C","Nada que vale a pena dizer precisa ser dito no calor da raiva.","raiva"),
 ("C22","C","Trabalhe para viver. Não viva só para trabalhar.","viver"),
 ("C23","C","Construa algo que dure mais do que você.","dure"),
 # PERTENCIMENTO (B)
 ("B01","B","Se você é o primeiro a acordar e o último a dormir, esse post é pra você.","você"),
 ("B02","B","Homem que trabalha calado e sustenta a casa sem reclamar: eu te vejo.","vejo"),
 ("B03","B","Comenta \"presente\" se você está construindo algo que vai durar mais que você.","presente"),
 ("B04","B","Ninguém viu o quanto você aguentou este ano. Mas sua família está de pé por sua causa.","pé"),
 ("B05","B","Para o pai que chega cansado e ainda pergunta: \"como foi seu dia?\"","cansado"),
 ("B06","B","Se você teve que aprender a ser homem sozinho, você está quebrando um ciclo.","ciclo"),
 ("B07","B","Para quem não teve pai presente e jurou ser diferente: continue.","continue"),
 ("B08","B","Você não é o homem que seu pai foi. É o homem que decidiu ser.","decidiu"),
 ("B09","B","Marca aqui um homem que cumpre o que promete.","cumpre"),
 ("B10","B","Tem homem que não fala de amor. Mostra todo dia, às cinco da manhã.","Mostra"),
]

HISTORICAS = [
 ("H01","Não perca mais tempo discutindo como deve ser um homem bom. Seja um.","Marco Aurélio"),
 ("H02","O preço da grandeza é a responsabilidade.","Winston Churchill"),
 ("H03","O maior remédio para a raiva é a demora.","Sêneca"),
 ("H04","Quem vence os outros é forte. Quem vence a si mesmo é poderoso.","Lao-Tsé"),
 ("H05","Se não é certo, não faça. Se não é verdade, não diga.","Marco Aurélio"),
 ("H06","Enquanto adiamos, a vida passa correndo.","Sêneca"),
 ("H07","Bem feito é melhor do que bem dito.","Benjamin Franklin"),
 ("H08","Se queres ser amado, ama.","Sêneca"),
 ("H09","Uma casa dividida contra si mesma não pode subsistir.","Abraham Lincoln"),
 ("H10","Primeiro, diga a si mesmo quem você quer ser. Depois, faça o que precisa ser feito.","Epicteto"),
 ("H11","Não é que tenhamos pouco tempo; é que desperdiçamos muito.","Sêneca"),
 ("H12","Vencer a si mesmo é a primeira e a melhor de todas as vitórias.","Platão"),
 ("H13","Não viva como se tivesse dez mil anos pela frente. Enquanto vive, enquanto pode, seja bom.","Marco Aurélio"),
 ("H14","O homem superior é modesto no falar, mas excede nas ações.","Confúcio"),
 ("H15","Longo é o caminho pelos preceitos; curto e eficaz, pelos exemplos.","Sêneca"),
]

CARROSSEIS = [
 ("K01","M","5 coisas que um homem de verdade faz pela esposa", "sem ela precisar pedir", [
   "Manda mensagem no meio do dia sem pedir nada. Só para dizer que pensou nela.",
   "Faz a parte dele da casa sem anunciar. Não é ajuda. É obrigação.",
   "Elogia ela na frente dos filhos. Eles estão aprendendo o que é amor.",
   "Larga o celular quando ela fala. Escutar é a forma mais rara de respeito.",
   "Defende ela em público, sempre. Nunca a transforma em piada."]),
 ("K02","P","O que seu filho aprende te observando", "sem você dizer uma palavra", [
   "Como tratar uma mulher: olhando como você trata a mãe dele.",
   "Como lidar com a raiva: olhando o que você faz quando explode.",
   "Se palavra tem valor: olhando quantas promessas você cumpre.",
   "O que é prioridade: olhando para onde vai o seu tempo.",
   "Como um homem erra: olhando se você pede desculpas."]),
 ("K03","P","5 sinais de que você virou um pai ausente", "mesmo estando dentro de casa", [
   "Você chega e vai direto para a tela.",
   "\"Agora não\" virou sua resposta padrão.",
   "Você não sabe o nome do melhor amigo do seu filho.",
   "Você só aparece para corrigir, nunca para brincar.",
   "O jantar é em silêncio, cada um no seu celular."]),
 ("K04","C","Como não explodir dentro de casa", "o método P.A.R.A.", [
   "PARE. Não fale nada por alguns segundos. Nada que vale a pena precisa ser dito na hora.",
   "AFASTE-SE. \"Vou dar uma volta e já conversamos.\" Sair também é atitude de homem.",
   "RESPIRE. Inspire em 4 segundos, segure 4, solte em 6. Repita 5 vezes.",
   "AJA. Volte e trate do problema, não da pessoa.",
   "Raiva controlada é força. Raiva descontrolada é destruição."]),
 ("K05","C","As 5 regras da palavra de um homem", "que quase ninguém cumpre", [
   "Prometa menos e cumpra mais. Se não tem certeza, não diga \"pode deixar\".",
   "Avise antes de falhar. Nunca depois do prazo.",
   "Não fale mal de quem não está presente.",
   "Chegue antes do horário. Pontualidade é respeito.",
   "Admita quando errar. Honra não é nunca errar."]),
 ("K06","M","Seu casamento esfriou?", "comece por aqui", [
   "Reconheça a sua parte sem acusar: \"a gente se afastou e eu quero mudar.\"",
   "Volte a namorar. Um encontro por semana, nem que seja um café.",
   "Abraço de 20 segundos ao sair e ao chegar.",
   "Celular fora da cama. A última conversa do dia é com ela.",
   "Pergunte: \"O que eu posso fazer para você se sentir amada?\" E faça."]),
 ("K07","L","A rotina do homem que lidera a casa", "simples, e por isso rara", [
   "Acorda no mesmo horário. Sem soneca, sem negociar.",
   "Conquista uma vitória antes das 8h.",
   "Trabalha com dedicação, e tem hora para parar.",
   "Dá 15 minutos de atenção inteira para cada filho.",
   "Termina o dia conversando com ela, não com a tela."]),
]

# REELS: citações de impacto para os Reels "Um homem citou" — (id, frase, autor, expressão_destaque)
# Só autoria verificada, tradução livre. A expressão de destaque precisa existir na frase.
REELS = [
 ("R01","Não perca mais tempo discutindo como deve ser um homem bom. Seja um.","Marco Aurélio","Seja um."),
 ("R02","Sofremos mais na imaginação do que na realidade.","Sêneca","imaginação"),
 ("R03","A melhor vingança é não ser como quem te feriu.","Marco Aurélio","não ser como quem te feriu."),
 ("R04","Ver o que é certo e não fazê-lo é falta de coragem.","Confúcio","falta de coragem."),
 ("R05","O preço da grandeza é a responsabilidade.","Winston Churchill","responsabilidade."),
 ("R06","Quem domina o próprio espírito é melhor do que quem conquista uma cidade.","Rei Salomão","domina o próprio espírito"),
 ("R07","Não é que tenhamos pouco tempo; é que desperdiçamos muito.","Sêneca","desperdiçamos muito."),
 ("R08","O crédito pertence ao homem que está de fato na arena.","Theodore Roosevelt","na arena."),
 ("R09","Quem vence os outros é forte. Quem vence a si mesmo é poderoso.","Lao-Tsé","vence a si mesmo"),
 ("R10","Se não é certo, não faça. Se não é verdade, não diga.","Marco Aurélio","não diga."),
 ("R11","Enquanto adiamos, a vida passa correndo.","Sêneca","passa correndo."),
 ("R12","Uma casa dividida contra si mesma não pode subsistir.","Abraham Lincoln","não pode subsistir."),
 ("R13","Vencer a si mesmo é a primeira e a melhor de todas as vitórias.","Platão","Vencer a si mesmo"),
 ("R14","Primeiro, diga a si mesmo quem você quer ser. Depois, faça o que precisa ser feito.","Epicteto","faça o que precisa ser feito."),
 ("R15","Se queres ser amado, ama.","Sêneca","ama."),
 ("R16","Bem feito é melhor do que bem dito.","Benjamin Franklin","Bem feito"),
 ("R17","O maior remédio para a raiva é a demora.","Sêneca","demora."),
 ("R18","Ensina a criança no caminho em que deve andar, e mesmo quando envelhecer não se desviará dele.","Rei Salomão","Ensina a criança"),
 ("R19","Não viva como se tivesse dez mil anos pela frente. Enquanto vive, enquanto pode, seja bom.","Marco Aurélio","seja bom."),
 ("R20","O maior prêmio que a vida oferece é a chance de trabalhar duro num trabalho que vale a pena.","Theodore Roosevelt","trabalhar duro"),
 ("R21","Nenhum homem é livre se não é senhor de si mesmo.","Epicteto","senhor de si mesmo."),
 ("R22","Nenhum vento é favorável para quem não sabe a que porto se dirige.","Sêneca","a que porto"),
 ("R23","Não é porque as coisas são difíceis que não ousamos. É porque não ousamos que elas são difíceis.","Sêneca","não ousamos"),
 ("R24","A arte de viver se parece mais com a luta do que com a dança.","Marco Aurélio","a luta"),
 ("R25","As consequências da raiva são muito mais graves do que as suas causas.","Marco Aurélio","mais graves"),
 ("R26","Não são as coisas que perturbam os homens, mas os julgamentos que fazem sobre elas.","Epicteto","os julgamentos"),
 ("R27","Nenhuma grande coisa é criada de repente.","Epicteto","de repente."),
 ("R28","O homem superior exige de si mesmo. O homem pequeno exige dos outros.","Confúcio","exige de si mesmo."),
 ("R29","O homem superior primeiro age, e depois fala de acordo com o que fez.","Confúcio","primeiro age"),
 ("R30","Tornamo-nos justos praticando atos justos, e corajosos praticando atos de coragem.","Aristóteles","praticando"),
 ("R31","Mais vale o bom nome do que muitas riquezas.","Rei Salomão","bom nome"),
 ("R32","A resposta branda desvia o furor, mas a palavra dura suscita a ira.","Rei Salomão","resposta branda"),
 ("R33","Mulher virtuosa, quem a achará? O seu valor muito excede o de rubis.","Rei Salomão","muito excede"),
 ("R34","Como o ferro afia o ferro, assim o homem afia o seu amigo.","Rei Salomão","afia o seu amigo."),
 ("R35","Você ama a vida? Então não desperdice o tempo, pois é dele que a vida é feita.","Benjamin Franklin","não desperdice o tempo"),
 ("R36","Nunca ceda. Nunca, nunca, nunca.","Winston Churchill","Nunca ceda."),
 ("R37","Uma jornada de mil léguas começa com um único passo.","Lao-Tsé","um único passo."),
 ("R38","Não é pobre quem tem pouco, mas quem deseja mais.","Sêneca","deseja mais."),
]

if __name__ == "__main__":
    out = {
        "frases": [dict(id=i, pilar=p, texto=t, destaque=d) for i, p, t, d in FRASES],
        "historicas": [dict(id=i, pilar="H", texto=t, autor=a) for i, t, a in HISTORICAS],
        "reels": [dict(id=i, pilar="R", texto=t, autor=a, destaque=d) for i, t, a, d in REELS],
        "carrosseis": [dict(id=c[0], pilar=c[1], titulo=c[2], subtitulo=c[3], itens=c[4], legenda=(c[5] if len(c) > 5 else None)) for c in CARROSSEIS],
    }
    for f in out["frases"]:
        assert len(f["texto"].split()) <= 20, f
        assert f["destaque"].lower() in f["texto"].lower(), f
    for r in out["reels"]:
        assert r["destaque"].lower() in r["texto"].lower(), r
    path = os.path.join(os.path.dirname(__file__), "banco.json")
    json.dump(out, open(path, "w"), ensure_ascii=False, indent=1)
    print(len(out["frases"]), "frases,", len(out["historicas"]), "históricas,", len(out["reels"]), "reels,", len(out["carrosseis"]), "carrosséis")
