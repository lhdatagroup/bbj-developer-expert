#!/usr/bin/env python3
"""Consulta la documentacion oficial BASIS (WebHelp) sin navegador.

Uso:
  python3 tools/bbj_doc.py buscar <texto> [<texto> ...]   # busca en los titulos del indice
  python3 tools/bbj_doc.py pagina <ruta_relativa>          # baja una pagina y la muestra como texto

Ejemplos:
  python3 tools/bbj_doc.py buscar sortByColumn
  python3 tools/bbj_doc.py buscar "error trapping"
  python3 tools/bbj_doc.py pagina commands/bbj-commands/call_verb_bbj.htm

El indice (Data/Tocs/basishelp_Chunk0..N.js, formato MadCap Flare) se guarda en
~/.cache/bbj-doc/ para no bajarlo en cada consulta. Solo usa la biblioteca estandar.
El indice NO trae todas las paginas (por ejemplo, los metodos de cada objeto):
si no aparece, abrir la pagina del objeto y seguir sus enlaces (ver
references/bbj-official-docs.md).
"""
import json
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

BASE = "https://documentation.basis.cloud/BASISHelp/WebHelp/"
CACHE = os.path.join(os.path.expanduser("~"), ".cache", "bbj-doc")
UA = {"User-Agent": "bbj-doc-reader"}


def bajar(ruta):
    req = urllib.request.Request(BASE + ruta.lstrip("/"), headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", errors="replace")


def indice():
    os.makedirs(CACHE, exist_ok=True)
    archivo = os.path.join(CACHE, "indice.json")
    if os.path.exists(archivo):
        with open(archivo, encoding="utf-8") as f:
            return json.load(f)
    toc = bajar("Data/Tocs/basishelp.js")
    m = re.search(r"numchunks:(\d+),prefix:'([^']+)'", toc)
    if not m:
        sys.exit("No se pudo leer Data/Tocs/basishelp.js (cambio el formato?)")
    paginas = {}
    for i in range(int(m.group(1))):
        texto = bajar("Data/Tocs/%s%d.js" % (m.group(2), i))
        for p in re.finditer(r"'(/[^']+\.htm)':\{i:\[[^\]]*\],t:\[([^\]]*)\]", texto):
            titulos = re.findall(r"'((?:[^'\\]|\\.)*)'", p.group(2))
            paginas[p.group(1).lstrip("/")] = " | ".join(t for t in titulos if t)
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(paginas, f)
    return paginas


class Texto(HTMLParser):
    BLOQUE = {"p", "div", "br", "tr", "h1", "h2", "h3", "h4", "li", "pre"}

    def __init__(self):
        super().__init__()
        self.partes, self.saltar = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "nav", "head"):
            self.saltar += 1
        if tag in self.BLOQUE:
            self.partes.append("\n")
        if tag in ("h1", "h2", "h3", "h4"):
            self.partes.append("#" * int(tag[1]) + " ")
        if tag == "li":
            self.partes.append("- ")
        if tag in ("td", "th"):
            self.partes.append(" | ")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "nav", "head"):
            self.saltar -= 1

    def handle_data(self, data):
        if not self.saltar:
            self.partes.append(data)


def pagina(ruta):
    p = Texto()
    p.feed(bajar(ruta))
    t = "".join(p.partes)
    t = re.sub(r"[ \t\xa0]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n\n", t)
    i = t.find("\n# ")
    print((t[i:] if i >= 0 else t).strip())
    print("\nURL: " + BASE + ruta.lstrip("/"))


def main():
    if len(sys.argv) < 3 or sys.argv[1] not in ("buscar", "pagina"):
        sys.exit(__doc__)
    if sys.argv[1] == "pagina":
        pagina(sys.argv[2])
        return
    palabras = [w.lower() for w in sys.argv[2:]]
    hallados = [(r, t) for r, t in indice().items()
                if all(w in (r + " " + t).lower() for w in palabras)]
    for r, t in sorted(hallados):
        print("%s\t%s" % (r, t))
    if not hallados:
        print("Sin resultados en el indice. Probar el patron de URL de references/bbj-official-docs.md.")


if __name__ == "__main__":
    main()
