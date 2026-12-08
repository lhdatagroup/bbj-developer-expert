"""Verifica un programa BBj con numeracion interna de linea escrita en el codigo.

Uso:  python check_bbj_numbering.py programa.bbj [otro.bbj ...]

Revisa:
  1. Numeracion ASCENDENTE (sin repetidos ni retrocesos).
  2. Solo caracteres ASCII.
  3. Todo destino de salto apunta a un numero de linea que existe:
     GOTO, GOSUB, EXITTO, SETERR, SETESC, DOM=, ERR=, END=, todos los destinos de
     ON ... GOTO/GOSUB y las listas de salto de INPUT ("E"=4400).
     No cuenta lo escrito despues de un REM ni dentro de un texto entre comillas.

No distingue los saltos rotos que ya traia el original: para eso, correrla tambien sobre
la copia original y comparar (ver workflows/verify-numbering-and-copies.md).
Sale con codigo 1 si encuentra un problema. No ejecuta ni modifica nada.
"""
import re
import sys

# Verbo u opcion seguido de uno o varios numeros separados por coma (ON X GOTO a,b,c).
SALTOS = re.compile(
    r"(?<![A-Z0-9_$!%])(?:GOSUB|GOTO|EXITTO|SETERR|SETESC|DOM=|ERR=|END=)\s*(\d+(?:\s*,\s*\d+)*)",
    re.I)
# Lista de salto de INPUT: "texto"=linea
LISTA_INPUT = re.compile(r'"\s*=\s*(\d+)')
LINEA = re.compile(r"(\d{4,5}) ")
REM = re.compile(r"REM\b", re.I)


def codigo(linea):
    """Devuelve la linea sin comentario REM y con el contenido de los textos en blanco
    (se conservan las comillas para reconocer las listas de INPUT)."""
    out, en_texto, i = [], False, 0
    while i < len(linea):
        c = linea[i]
        if c == '"':
            en_texto = not en_texto
            out.append(c)
        elif en_texto:
            out.append(" ")
        else:
            antes = linea[i - 1] if i else " "
            if not (antes.isalnum() or antes in "_$!%") and REM.match(linea, i):
                break
            out.append(c)
        i += 1
    return "".join(out)


def revisar(ruta):
    t = open(ruta, "rb").read().decode("latin-1")
    lineas = t.replace("\r", "").split("\n")
    prev, malo = -1, False
    for l in lineas:
        m = LINEA.match(l)
        if m:
            n = int(m.group(1))
            if n <= prev:
                print("  NO ASCENDENTE: %d despues de %d" % (n, prev))
                malo = True
            prev = n
        if any(ord(c) > 127 for c in l):
            print("  NO ASCII: " + l[:50])
            malo = True
    defin = set(int(m.group(1)) for l in lineas for m in [re.match(r"(\d+) ", l)] if m)
    usados = set()
    for l in lineas:
        cuerpo = codigo(re.sub(r"^\d+ ", "", l))
        for m in SALTOS.finditer(cuerpo):
            usados.update(int(x) for x in re.findall(r"\d+", m.group(1)))
        for m in LISTA_INPUT.finditer(cuerpo):
            usados.add(int(m.group(1)))
    usados.discard(0)  # SETERR 0 / SETESC 0 desactivan la trampa
    rotos = sorted(u for u in usados if u not in defin)
    if rotos:
        print("  SALTOS A LINEAS QUE NO EXISTEN: %s" % rotos)
        malo = True
    print("%s: %s" % (ruta, "ERROR" if malo else "ok"))
    return malo


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if any([revisar(p) for p in sys.argv[1:]]) else 0)
