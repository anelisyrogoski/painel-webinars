#!/usr/bin/env python3
"""Atualiza a agenda pública (index.html + webinars.json) a partir de um JSON com os webinars do painel.

Uso: python3 atualizar.py caminho/plano.json
plano.json = lista de objetos da coleção `plano` do Painel de Webinars.
Só os campos públicos abaixo são copiados; todo o resto (briefing, Jira, Drive,
material, métricas, observações) é descartado. Links fora da lista de domínios
permitidos são removidos.
"""
import json, re, sys, subprocess, pathlib
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

CAMPOS = ["data", "hora", "hora_confirmada", "titulo", "plataforma", "publico",
          "apresentadores", "status", "link_acesso", "link"]
DOMINIOS_OK = ("lps.ixcprovedor.com.br", "ixcprovedor.com.br", "www.ixcprovedor.com.br",
               "youtube.com", "www.youtube.com", "youtu.be", "zoom.us")
RASTREIO = re.compile(r"^(utm_.*|fbclid|gclid|igshid|mc_.*)$")

def limpa_url(v):
    v = (v or "").strip()
    try:
        p = urlsplit(v)
    except ValueError:
        return ""
    host = (p.hostname or "").lower()
    if p.scheme.lower() != "https" or not (host in DOMINIOS_OK or host.endswith(".zoom.us")):
        return ""
    q = urlencode([(k, x) for k, x in parse_qsl(p.query) if not RASTREIO.match(k)])
    return urlunsplit(("https", p.netloc.lower(), p.path, q, ""))

raiz = pathlib.Path(__file__).resolve().parent
docs = json.load(open(sys.argv[1], encoding="utf-8"))
W = []
for d in docs:
    d = d.get("data", d) if isinstance(d.get("data"), dict) else d
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", d.get("data") or "") or not (d.get("titulo") or "").strip():
        continue
    w = {k: d.get(k, "") for k in CAMPOS}
    w["hora_confirmada"] = bool(d.get("hora_confirmada"))
    for k in CAMPOS:
        if isinstance(w[k], str):
            w[k] = w[k].strip()
    w["link_acesso"] = limpa_url(w["link_acesso"])
    w["link"] = limpa_url(w["link"])
    W.append(w)
if not W:
    sys.exit("Nenhum webinar válido: nada foi alterado.")
W.sort(key=lambda w: (w["data"], w["hora"]))

arq = raiz / "index.html"
html = arq.read_text(encoding="utf-8")
novo = re.sub(r"const W=\[.*?\];", lambda m: "const W=" + json.dumps(W, ensure_ascii=False) + ";", html, count=1, flags=re.S)
arq.write_text(novo, encoding="utf-8")
subprocess.run([sys.executable, str(raiz / "gerar_json.py")], check=True)
print(f"index.html: {len(W)} webinars")
