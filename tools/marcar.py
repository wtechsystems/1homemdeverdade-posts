"""Marca um item da agenda. Uso: python3 tools/marcar.py <id> publicado <media_id>
                               python3 tools/marcar.py <id> erro "<mensagem>\""""
import json, os, sys, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(ROOT, "agenda", "agenda.json")
A = json.load(open(p))
iid, st = sys.argv[1], sys.argv[2]
info = sys.argv[3] if len(sys.argv) > 3 else ""
for a in A:
    if a["id"] == iid:
        a["status"] = st
        a["media_id" if st == "publicado" else "erro"] = info
        a["registrado_em"] = dt.datetime.utcnow().isoformat(timespec="seconds") + "Z"
        break
else:
    sys.exit(f"id não encontrado: {iid}")
json.dump(A, open(p, "w"), ensure_ascii=False, indent=1)
print("ok", iid, st)
