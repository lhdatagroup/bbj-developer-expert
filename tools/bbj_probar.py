"""Prueba un trozo de codigo BBj en el BBj instalado localmente y muestra su resultado.

Uso:  python bbj_probar.py fragmento.txt
      python bbj_probar.py - <<'EOF'
      A$="ABCDEF"
      SALIDA!.write("["+A$(3,-1)+"]"+$0A$)
      EOF

El fragmento son lineas BBj con o sin numero. Sin numero se numeran desde 0010 de 10 en 10;
con numero deben quedar entre 0010 y 8990. Para mostrar un valor escribirlo con
SALIDA!.write(texto+$0A$): no hay ventana, todo lo que se escriba ahi se imprime al final.
Si el fragmento falla se muestra "ERROR=n en linea m".

Hace, en una carpeta temporal y sin tocar nada mas:
  1. bbjcpl -N (solo sintaxis) e imprime lo que marque.
  2. bbj -q con limite de 60 segundos.
Si BBjServices o la licencia no estan arriba, los levanta con bbj_local.py iniciar. Carpeta de BBj y nombres de programas: los de bbj_local.py (Mac, Linux o Windows; Windows sin probar).
El resultado vale para la version local (por ejemplo 26.03), no prueba la del servidor (22.14).
"""
import os
import re
import socket
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bbj_local import BBJ, programa  # noqa: E402  (carpeta de BBj y nombres de programas por sistema)


def armar(lineas, salida):
    cuerpo, n = [], 10
    for l in lineas:
        if not l.strip():
            continue
        m = re.match(r"\s*(\d{1,5})\s+(.*)", l)
        if m:
            num, txt = int(m.group(1)), m.group(2)
            if not 10 <= num <= 8990:
                sys.exit(f"Linea {num} fuera del rango 0010-8990")
        else:
            num, txt = n, l.strip()
        cuerpo.append(f"{num:04d} {txt}")
        n = num + 10
    ruta = salida.replace('"', '""')
    return "\n".join(
        ["0001 SETERR 9000", f'0002 SALIDA!=new java.io.FileWriter("{ruta}")']
        + cuerpo
        + ["8999 SALIDA!.close(); RELEASE",
           '9000 SALIDA!.write("ERROR="+STR(ERR)+" en linea "+STR(TCB(5))+$0A$); GOTO 8999', ""])


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    texto = sys.stdin.read() if sys.argv[1] == "-" else open(sys.argv[1], encoding="utf-8").read()
    bbjcpl, bbj = programa("bbjcpl"), programa("bbj")
    if not bbjcpl or not bbj:
        sys.exit(f"No encuentro bbjcpl/bbj en {BBJ}/bin (definir BBJ_HOME)")
    local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bbj_local.py")
    chk = subprocess.run([sys.executable, "-I", local, "estado"], capture_output=True, text=True)
    if chk.returncode:
        print("BBj local o su licencia no estan arriba: ejecutando bbj_local.py iniciar")
        ini = subprocess.run([sys.executable, "-I", local, "iniciar"], capture_output=True, text=True)
        print(ini.stdout.strip())
        if ini.returncode:
            sys.exit("No se pudo levantar BBj con licencia; no se corre la prueba")
    try:
        socket.create_connection(("localhost", 2008), timeout=3).close()
    except OSError:
        sys.exit("BBjServices no responde en el puerto 2008")
    with tempfile.TemporaryDirectory() as tmp:
        prog = os.path.join(tmp, "prueba.txt")
        salida = os.path.join(tmp, "salida.txt")
        with open(prog, "w", encoding="ascii") as f:
            f.write(armar(texto.splitlines(), salida))
        cpl = subprocess.run([bbjcpl, "-N", prog],
                             capture_output=True, text=True, cwd=tmp)
        avisos = (cpl.stdout + cpl.stderr).strip()
        print("Compilador:", avisos.replace(prog, "prueba") if avisos else "sin observaciones")
        try:
            run = subprocess.run([bbj, "-q", prog],
                                 capture_output=True, text=True, cwd=tmp, timeout=60)
        except subprocess.TimeoutExpired:
            sys.exit("Sin respuesta en 60 s (aviso de licencia abierto o el fragmento espera una entrada)")
        if run.returncode and (run.stdout or run.stderr):
            print("bbj:", (run.stdout + run.stderr).strip())
        if os.path.isfile(salida):
            print("Resultado:")
            print(open(salida, encoding="utf-8", errors="replace").read().rstrip() or "(vacio)")
        else:
            print("Resultado: no se genero (el programa no llego a ejecutarse)")
            sys.exit(1)


if __name__ == "__main__":
    main()
