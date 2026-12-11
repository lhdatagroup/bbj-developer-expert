"""BBj local con la licencia del servidor (tunel SSH + BBjServices), en Mac, Linux o Windows.

Uso:
  python bbj_local.py configurar --servidor IP --puerto-ssh N [--usuario U] [--cert-servidor RUTA]
  python bbj_local.py estado | iniciar | detener
  python bbj_local.py autotunel activar | desactivar     (solo Mac)

  configurar  Prepara este equipo una sola vez (no toca el servidor):
              respalda cfg/blsclient.conf y lo apunta a localhost:27100, crea la llave propia
              ~/.ssh/bbj_licencia, agrega el alias `bbj-licencia` a ~/.ssh/config y muestra
              la linea a pegar en el servidor y el scp del certificado. Repetirlo no cambia
              lo que ya esta hecho.
  estado      Muestra tunel (puerto 27100), BBjServices (puerto 2008) y licencia (log/Debug.log.*).
  iniciar     Abre el tunel si no esta, arranca BBjServices si no responde y espera hasta
              4 minutos a que la licencia quede conectada.
  detener     Cierra BBjServices y el tunel abierto por esta herramienta (no el del agente).
  autotunel   Agente de launchd que mantiene el tunel abierto: lo abre al iniciar sesion y lo
              reabre 10 s despues si se corta. Mientras este activo ocupa un usuario de la licencia.

El tunel usa una llave restringida en el servidor (solo reenvia localhost:27000) y BatchMode:
nunca pide ni guarda una clave. La IP del servidor no se guarda en la skill, solo en ~/.ssh/config.
Carpeta de BBj: variable BBJ_HOME, o /Applications/bbx (Mac), /usr/local/basis (Linux), C:\\bbx (Windows).
Windows: sin probar todavia. Sale con codigo 1 si algo no queda listo.
"""
import argparse
import glob
import os
import re
import socket
import subprocess
import sys
import tempfile
import time

WIN = os.name == "nt"
MAC = sys.platform == "darwin"
ALIAS = "bbj-licencia"
PUERTO_TUNEL = 27100
PUERTO_BBJ = 2008
CLASE = "com.basis.startup.BBjServices"
SSH_DIR = os.path.join(os.path.expanduser("~"), ".ssh")
LLAVE = os.path.join(SSH_DIR, "bbj_licencia")
PID_TUNEL = os.path.join(tempfile.gettempdir(), "bbj_licencia_tunel.pid")
AGENTE = "local.bbj-licencia"
PLIST = os.path.join(os.path.expanduser("~"), "Library", "LaunchAgents", AGENTE + ".plist")
RESTRICCION = 'restrict,port-forwarding,permitopen="localhost:27000",command="/bin/false"'


def bbj_home():
    if os.environ.get("BBJ_HOME"):
        return os.environ["BBJ_HOME"]
    for d in ([r"C:\bbx"] if WIN else ["/Applications/bbx"] if MAC else ["/usr/local/basis", "/opt/basis"]):
        if os.path.isdir(d):
            return d
    return r"C:\bbx" if WIN else "/Applications/bbx"


BBJ = bbj_home()


def programa(nombre):
    """Ruta de un programa de bin/ (en Windows con .exe/.bat/.cmd)."""
    for ext in ([".exe", ".bat", ".cmd", ""] if WIN else [""]):
        for n in (nombre, nombre.lower()):
            p = os.path.join(BBJ, "bin", n + ext)
            if os.path.isfile(p):
                return p
    return None


def abierto(puerto):
    try:
        socket.create_connection(("localhost", puerto), timeout=2).close()
        return True
    except OSError:
        return False


def procesos(patron):
    """PIDs cuya linea de comando contiene patron."""
    if WIN:
        cmd = ["powershell", "-NoProfile", "-Command",
               "Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -like '*%s*' } "
               "| ForEach-Object { $_.ProcessId }" % patron.replace("'", "''")]
    else:
        cmd = ["pgrep", "-f", patron]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return [int(p) for p in r.stdout.split() if p.isdigit() and int(p) != os.getpid()]


def matar(pid):
    if WIN:
        subprocess.run(["taskkill", "/PID", str(pid), "/T", "/F"], capture_output=True)
    else:
        os.kill(pid, 15)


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
    print(f"Sistema: {'Windows' if WIN else 'Mac' if MAC else 'Linux'}, BBj en {BBJ}")
    print(f"Tunel {PUERTO_TUNEL}: {'arriba' if t else 'abajo'}" + (" (agente automatico activo)" if agente_activo() else ""))
    print(f"BBjServices: {'arriba' if b else ('arrancando' if procesos(CLASE) else 'abajo')}")
    print(f"Licencia: {lic}")
    return t and b and lic.startswith("conectada")


def abrir_tunel():
    if WIN:
        flags = 0x00000008 | 0x00000200 | 0x08000000  # DETACHED, NEW_GROUP, NO_WINDOW
        p = subprocess.Popen(["ssh", "-N", ALIAS], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.PIPE, creationflags=flags)
        for _ in range(30):
            if abierto(PUERTO_TUNEL):
                with open(PID_TUNEL, "w") as f:
                    f.write(str(p.pid))
                return True, ""
            if p.poll() is not None:
                return False, p.stderr.read().decode(errors="replace")
            time.sleep(1)
        return False, "sin respuesta en 30 s"
    r = subprocess.run(["ssh", "-f", "-N", ALIAS], capture_output=True, text=True, timeout=40)
    return (r.returncode == 0 and abierto(PUERTO_TUNEL)), r.stderr


def arrancar_bbjservices():
    if MAC:
        # Directo con bin/bbjservices y no con BBjServices.app: la app es un lanzador
        # generico sin firma (el mismo binario en todas las apps de bbx) y macOS no le
        # guarda el permiso de la carpeta Documentos; pregunta cada vez que se abre algo.
        exe = os.path.join(BBJ, "bin", "bbjservices")
        if os.path.exists(exe):
            subprocess.Popen([exe], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)
        else:
            subprocess.run(["open", os.path.join(BBJ, "BBjServices.app")])
    elif WIN:
        q = subprocess.run(["sc", "query", "BBjServices"], capture_output=True, text=True)
        if q.returncode == 0:
            s = subprocess.run(["sc", "start", "BBjServices"], capture_output=True, text=True)
            if s.returncode not in (0, 1056):  # 1056 = ya estaba corriendo
                print("No se pudo iniciar el servicio BBjServices (puede requerir administrador):",
                      s.stdout.strip()[:200])
        else:
            exe = programa("BBjServices")
            if not exe:
                print("No encuentro bin\\BBjServices; iniciarlo a mano")
                return
            subprocess.Popen([exe, "-noservice"], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, creationflags=0x00000008 | 0x00000200)
    else:
        exe = programa("bbjservices")
        if exe:
            subprocess.Popen([exe], stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                             stderr=subprocess.DEVNULL, start_new_session=True)


def agente_activo():
    if not MAC:
        return False
    return subprocess.run(["launchctl", "print", f"gui/{os.getuid()}/{AGENTE}"],
                          capture_output=True).returncode == 0


def autotunel(accion):
    if not MAC:
        print("autotunel solo esta hecho para Mac (en Windows seria una tarea programada; pendiente)")
        return False
    dominio = f"gui/{os.getuid()}"
    if accion == "desactivar":
        subprocess.run(["launchctl", "bootout", f"{dominio}/{AGENTE}"], capture_output=True)
        if os.path.isfile(PLIST):
            os.remove(PLIST)
        print("Agente desactivado (el tunel se cierra; se abre con `iniciar` cuando haga falta)")
        return True
    if accion != "activar":
        sys.exit("Uso: bbj_local.py autotunel activar | desactivar")
    ssh = subprocess.run(["which", "ssh"], capture_output=True, text=True).stdout.strip() or "/usr/bin/ssh"
    log = os.path.join(os.path.expanduser("~"), "Library", "Logs", "bbj-licencia.log")
    os.makedirs(os.path.dirname(PLIST), exist_ok=True)
    with open(PLIST, "w", encoding="utf-8") as f:
        f.write(f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>{AGENTE}</string>
  <key>ProgramArguments</key>
  <array><string>{ssh}</string><string>-N</string><string>{ALIAS}</string></array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>ThrottleInterval</key><integer>10</integer>
  <key>StandardErrorPath</key><string>{log}</string>
</dict>
</plist>
""")
    # cerrar un tunel abierto por `iniciar` para que el agente tome el puerto
    for p in procesos(f"ssh -f -N {ALIAS}"):
        matar(p)
    subprocess.run(["launchctl", "bootout", f"{dominio}/{AGENTE}"], capture_output=True)
    r = subprocess.run(["launchctl", "bootstrap", dominio, PLIST], capture_output=True, text=True)
    if r.returncode:
        print("launchctl fallo:", r.stderr.strip()[:200])
        return False
    for _ in range(20):
        if abierto(PUERTO_TUNEL):
            break
        time.sleep(1)
    print(f"Agente {AGENTE} activo; registro de errores en {log}")
    return estado() or abierto(PUERTO_TUNEL)


def iniciar():
    if not abierto(PUERTO_TUNEL) and agente_activo():
        print("Esperando al agente del tunel...")
        for _ in range(20):
            if abierto(PUERTO_TUNEL):
                break
            time.sleep(1)
    if not abierto(PUERTO_TUNEL):
        print("Abriendo tunel...")
        ok, err = abrir_tunel()
        if not ok:
            print("No se pudo abrir el tunel:", (err or "").strip()[:300])
            print("Revisar `bbj_local.py configurar` y que la llave .pub este autorizada en el servidor.")
            return False
    if not abierto(PUERTO_BBJ) and not procesos(CLASE):
        print("Arrancando BBjServices...")
        arrancar_bbjservices()
    fin = time.time() + 240
    while time.time() < fin:
        if abierto(PUERTO_BBJ) and licencia().startswith("conectada"):
            break
        time.sleep(5)
    return estado()


def detener():
    if WIN and subprocess.run(["sc", "query", "BBjServices"], capture_output=True).returncode == 0:
        subprocess.run(["sc", "stop", "BBjServices"], capture_output=True)
    for p in procesos(CLASE):
        matar(p)
    if WIN:
        if os.path.isfile(PID_TUNEL):
            matar(int(open(PID_TUNEL).read().strip() or 0))
            os.remove(PID_TUNEL)
    else:
        for p in procesos(f"ssh -f -N {ALIAS}"):
            matar(p)
    time.sleep(5)
    print("Detenido" if not procesos(CLASE) and not abierto(PUERTO_TUNEL)
          else "Algo sigue arriba (un tunel abierto a mano no se cierra desde aqui)")


def configurar(a):
    listo = True
    print(f"Sistema: {'Windows' if WIN else 'Mac' if MAC else 'Linux'}, BBj en {BBJ}")
    # 1. blsclient.conf
    conf = os.path.join(BBJ, "cfg", "blsclient.conf")
    if not os.path.isfile(conf):
        print(f"[falta] No existe {conf}: instalar BBj o definir BBJ_HOME")
        return False
    texto = open(conf, encoding="utf-8").read()
    if re.search(r'(?m)^\s*port\s*:\s*%d\b' % PUERTO_TUNEL, texto):
        print("[ok] blsclient.conf ya apunta a localhost:%d" % PUERTO_TUNEL)
    else:
        m = re.search(r'(?m)^(\s*)host\s*:\s*"[^"]*"\s*,?\s*$', texto)
        if not m:
            print("[falta] No encuentro la linea host en blsclient.conf: editarla a mano")
            return False
        nuevo = texto[:m.start()] + f'{m.group(1)}host : "localhost",\n{m.group(1)}port : {PUERTO_TUNEL}' + texto[m.end():]
        respaldo = conf + ".original"
        try:
            if not os.path.exists(respaldo):
                with open(respaldo, "w", encoding="utf-8") as f:
                    f.write(texto)
            with open(conf, "w", encoding="utf-8") as f:
                f.write(nuevo)
            print(f"[hecho] blsclient.conf apunta a localhost:{PUERTO_TUNEL} (respaldo en blsclient.conf.original)")
        except PermissionError:
            print("[falta] Sin permiso para escribir blsclient.conf: repetir como administrador")
            listo = False
    # 2. llave propia
    os.makedirs(SSH_DIR, exist_ok=True)
    if not WIN:
        os.chmod(SSH_DIR, 0o700)
    if os.path.isfile(LLAVE + ".pub"):
        print("[ok] Llave ~/.ssh/bbj_licencia ya existe")
    else:
        usuario_local = os.environ.get("USERNAME") or os.environ.get("USER") or "usuario"
        r = subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-f", LLAVE, "-N", "",
                            "-C", f"tunel licencia bbj {usuario_local}"], capture_output=True, text=True)
        if r.returncode:
            print("[falta] ssh-keygen fallo:", r.stderr.strip()[:200])
            return False
        print("[hecho] Llave creada en ~/.ssh/bbj_licencia (la privada no se copia ni se comparte)")
    # 3. alias en ~/.ssh/config
    cfg = os.path.join(SSH_DIR, "config")
    previo = open(cfg, encoding="utf-8").read() if os.path.isfile(cfg) else ""
    if re.search(r"(?m)^\s*Host\s+%s\s*$" % ALIAS, previo):
        print(f"[ok] ~/.ssh/config ya tiene el alias {ALIAS} (no se modifica)")
    else:
        bloque = (f"\n# Tunel a la licencia BBj (skill bbj-developer-expert, tools/bbj_local.py)\n"
                  f"Host {ALIAS}\n    HostName {a.servidor}\n    Port {a.puerto_ssh}\n    User {a.usuario}\n"
                  f"    IdentityFile ~/.ssh/bbj_licencia\n    IdentitiesOnly yes\n    BatchMode yes\n"
                  f"    LocalForward {PUERTO_TUNEL} localhost:27000\n    ExitOnForwardFailure yes\n"
                  f"    ServerAliveInterval 30\n    ServerAliveCountMax 3\n")
        with open(cfg, "a", encoding="utf-8") as f:
            f.write(bloque)
        if not WIN:
            os.chmod(cfg, 0o600)
        print(f"[hecho] Alias {ALIAS} agregado a ~/.ssh/config")
    # 4. lo que falta hacer a mano
    pub = open(LLAVE + ".pub", encoding="utf-8").read().strip()
    print("\n== En el servidor (quien lo administre), como el usuario %s ==" % a.usuario)
    print("mkdir -p ~/.ssh && chmod 700 ~/.ssh")
    print(f"echo '{RESTRICCION} {pub}' >> ~/.ssh/authorized_keys")
    print("chmod 600 ~/.ssh/authorized_keys")
    cert = os.path.join(BBJ, "cfg", "certificate.bls")
    if os.path.isfile(cert):
        print("\n[ok] cfg/certificate.bls ya existe (si la licencia lo rechaza, traer el del servidor)")
    else:
        listo = False
        print("\n== En este equipo, con el usuario y clave propios del servidor ==")
        print(f'scp -P {a.puerto_ssh} {a.usuario}@{a.servidor}:{a.cert_servidor} "{cert}"')
        print("(el certificado debe ser el que usa BBj en el servidor: <BBjHome>/cfg/certificate.bls)")
    print("\nDespues: python bbj_local.py iniciar")
    return listo


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "configurar":
        ap = argparse.ArgumentParser(prog="bbj_local.py configurar")
        ap.add_argument("--servidor", required=True)
        ap.add_argument("--puerto-ssh", type=int, default=22)
        ap.add_argument("--usuario", default="root")
        ap.add_argument("--cert-servidor", default="/usr/local/basis/cfg/certificate.bls")
        sys.exit(0 if configurar(ap.parse_args(sys.argv[2:])) else 1)
    accion = sys.argv[1] if len(sys.argv) == 2 else ""
    if accion == "estado":
        sys.exit(0 if estado() else 1)
    if accion == "iniciar":
        sys.exit(0 if iniciar() else 1)
    if len(sys.argv) == 3 and sys.argv[1] == "autotunel":
        sys.exit(0 if autotunel(sys.argv[2]) else 1)
    if accion == "detener":
        detener()
        return
    sys.exit(__doc__)


if __name__ == "__main__":
    main()
