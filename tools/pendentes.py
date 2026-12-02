"""Lista itens da agenda que devem ser publicados agora (Brasília).
Uso: python3 tools/pendentes.py [--janela-min 75]
Imprime JSON: lista de {id, tipo, imagens, legenda}. Itens 'pendente' com horário
entre (agora - janela) e (agora + 10 min). Itens mais antigos que isso ficam 'atrasado'."""
import json, os, sys, datetime as dt
from zoneinfo import ZoneInfo
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
jan = int(sys.argv[sys.argv.index("--janela-min") + 1]) if "--janela-min" in sys.argv else 75
now = dt.datetime.now(ZoneInfo("America/Sao_Paulo")).replace(tzinfo=None)
A = json.load(open(os.path.join(ROOT, "agenda", "agenda.json")))
out = []
for a in A:
    if a["status"] != "pendente" or ":" not in a["hora"]:
        continue
    t = dt.datetime.fromisoformat(f"{a['data']}T{a['hora']}")
    if now - dt.timedelta(minutes=jan) <= t <= now + dt.timedelta(minutes=10):
        out.append({k: a[k] for k in ("id", "tipo", "imagens", "legenda")})
print(json.dumps({"agora": now.isoformat(timespec="minutes"), "itens": out}, ensure_ascii=False, indent=1))
