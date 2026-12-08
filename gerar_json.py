#!/usr/bin/env python3
"""Gera webinars.json a partir da agenda embutida em index.html (const W=[...]).

Rode depois de cada atualização da agenda:  python3 gerar_json.py
O formato está descrito no README. Mudanças no formato exigem aviso prévio
ao time do site e aumento de "versao_formato".
"""
import json, re, pathlib

VERSAO_FORMATO = 1
raiz = pathlib.Path(__file__).resolve().parent
html = (raiz / "index.html").read_text(encoding="utf-8")
W = json.loads(re.search(r"const W=(\[.*?\]);", html, re.S).group(1))

def url(v):
    v = (v or "").strip()
    return v if v.startswith("https://") else None

saida = []
for w in sorted(W, key=lambda x: (x["data"], x.get("hora") or "")):
    concluido = w.get("status") == "Concluído"
    link = url(w.get("link"))
    saida.append({
        "data": w["data"],
        "horario": w.get("hora") or None,
        "horario_confirmado": bool(w.get("hora_confirmada")),
        "titulo": w["titulo"],
        "plataforma": w.get("plataforma") or None,
        "publico": w.get("publico") or None,
        "link_inscricao": url(w.get("link_acesso")),
        "link_transmissao": None if concluido else link,
        "link_gravacao": link if concluido else None,
        "status": w.get("status") or "A definir",
    })

doc = {"versao_formato": VERSAO_FORMATO, "fuso_horario": "America/Sao_Paulo", "webinars": saida}
(raiz / "webinars.json").write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"webinars.json: {len(saida)} webinars")
