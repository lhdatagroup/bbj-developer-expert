"""Levanta el BBj local con la licencia del servidor (tunel SSH + BBjServices).

Uso:  python bbj_local.py estado | iniciar | detener

  estado   Muestra si estan arriba el tunel (puerto 27100), BBjServices (puerto 2008)
           y la licencia (ultima linea de licencia en log/Debug.log.*).
  iniciar  Abre el tunel si no esta (ssh -f -N bbj-licencia), arranca BBjServices si
           no corre y espera hasta 4 minutos a que la licencia quede conectada.
  detener  Cierra BBjServices y el tunel.

El tunel usa el alias `bbj-licencia` de ~/.ssh/config con una llave restringida en el
servidor (solo reenvia localhost:27000) y BatchMode: nunca pide ni guarda una clave.
Si la llave no esta instalada en el servidor, el tunel falla y se informa.
Carpeta de BBj: variable BBJ_HOME o /Applications/bbx. Sale con codigo 1 si algo no queda arriba.
"""
import glob
import os
import socket
import subprocess
import sys
import time

BBJ = os.environ.get("BBJ_HOME", "/Applications/bbx")
ALIAS = "bbj-licencia"
PUERTO_TUNEL = 27100
PUERTO_BBJ = 2008
CLASE = "com.basis.startup.BBjServices"


def abierto(puerto):
    try:
        socket.create_connection(("localhost", puerto), timeout=2).close()
        return True
    except OSError:
        return False


def pids(patron):
    r = subprocess.run(["pgrep", "-f", patron], capture_output=True, text=True)
    return [int(p) for p in r.stdout.split()]


def licencia():
    logs = sorted(glob.glob(os.path.join(BBJ, "log", "Debug.log.*")), key=os.path.getmtime)
    if not logs:
        return "sin log"
    ultima = ""
    with open(logs[-1], encoding="utf-8", errors="replace") as f:
        for l in f:
            if "Established connection with BLS" in l or "Acquired license connection" in l:
                ultima = "conectada " + l[1:9]
            elif ("rejected the connection" in l or "Unable to establish connection with BLS" in l
                  or "Lost License" in l or "Normal BBjServices license initialization" in l):
                ultima = "sin conectar " + l[1:9] + ": " + l[l.find(" ", 30) + 1:].strip()[:150]
    return ultima or "sin datos"


def estado():
    t, b = abierto(PUERTO_TUNEL), abierto(PUERTO_BBJ)
    lic = licencia()
    print(f"Tunel {PUERTO_TUNEL}: {'arriba' if t else 'abajo'}")
    print(f"BBjServices: {'arriba' if b else ('arrancando' if pids(CLASE) else 'abajo')}")
    print(f"Licencia: {lic}")
    return t and b and lic.startswith("conectada")


def iniciar():
    if not abierto(PUERTO_TUNEL):
        print("Abriendo tunel...")
        r = subprocess.run(["ssh", "-f", "-N", ALIAS], capture_output=True, text=True, timeout=40)
        if r.returncode or not abierto(PUERTO_TUNEL):
            print("No se pudo abrir el tunel:", (r.stderr or "").strip()[:300])
            print("Revisar que ~/.ssh/bbj_licencia exista y su .pub este en authorized_keys del servidor.")
            return False
    if not pids(CLASE):
        print("Arrancando BBjServices...")
        subprocess.run(["open", os.path.join(BBJ, "BBjServices.app")])
    fin = time.time() + 240
    while time.time() < fin:
        if abierto(PUERTO_BBJ) and licencia().startswith("conectada"):
            break
        time.sleep(5)
    return estado()


def detener():
    for p in pids(CLASE):
        os.kill(p, 15)
    for p in pids(f"ssh -f -N {ALIAS}"):
        os.kill(p, 15)
    time.sleep(5)
    print("Detenido" if not pids(CLASE) and not abierto(PUERTO_TUNEL) else "Algo sigue arriba")


def main():
    accion = sys.argv[1] if len(sys.argv) == 2 else ""
    if accion == "estado":
        sys.exit(0 if estado() else 1)
    if accion == "iniciar":
        sys.exit(0 if iniciar() else 1)
    if accion == "detener":
        detener()
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
