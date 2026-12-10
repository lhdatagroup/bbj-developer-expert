# Workflow: Configurar BBj local con la licencia del servidor

## Cuando usarlo
Cuando alguien del equipo instala BBj en su equipo (Mac, Linux o Windows) y quiere usarlo con la licencia de la empresa: para `bbjcpl -N` y para probar fragmentos con `tools/bbj_probar.py`. Lo pide con algo como "configura mi BBj local".

Como funciona: el BBj local no tiene licencia propia; pide la del servidor de licencias (BLS, puerto 27000 del servidor) por un tunel SSH. El tunel usa una llave **propia de cada persona**, restringida en el servidor para que solo pueda reenviar `localhost:27000` (no abre consola ni ejecuta comandos). No se guarda ni se pide ninguna clave.

## Antes de empezar
- Proponer el plan y esperar el "si" (REVIEW FIRST): se toca `cfg/blsclient.conf` de BBj y `~/.ssh/config` del usuario.
- Pedir al usuario: IP o nombre del servidor y puerto SSH. **No escribirlos en la skill** (el repo esta en GitHub): solo van al `~/.ssh/config` del usuario.
- Confirmar que la persona tiene autorizacion para usar la licencia: cada equipo conectado ocupa un usuario de la licencia de produccion.
- BBj debe estar instalado. Si la carpeta no es la estandar (`/Applications/bbx`, `/usr/local/basis`, `C:\bbx`), usar la variable `BBJ_HOME`.
- Windows: necesita el cliente OpenSSH (viene en Windows 10/11; `ssh -V` en PowerShell). La parte Windows de `bbj_local.py` esta **sin probar**: revisar cada paso con el usuario la primera vez y corregir la herramienta con lo que se aprenda.

## Pasos
1. **Configurar el equipo** (lo hace Claude, con el "si"):
   `python tools/bbj_local.py configurar --servidor <IP> --puerto-ssh <N> [--usuario <U>]`
   - Respalda `cfg/blsclient.conf` en `blsclient.conf.original` y lo apunta a `localhost:27100` (el 27000 local lo ocupa el servicio de licencias propio de BBj, sin licencia).
   - Crea la llave `~/.ssh/bbj_licencia` si no existe.
   - Agrega el alias `bbj-licencia` a `~/.ssh/config` (si ya existe no lo toca).
   - Muestra lo que falta hacer a mano. Repetirlo es seguro: no cambia lo que ya esta hecho.
   - En Windows, si no puede escribir `blsclient.conf`, repetir desde una consola de administrador.
2. **Autorizar la llave en el servidor** (lo hace quien administre el servidor): pegar el bloque `echo 'restrict,...' >> ~/.ssh/authorized_keys` que mostro el paso 1. Solo se comparte la parte publica (`.pub`); la llave privada nunca se copia ni se pide.
   Si el servidor tiene OpenSSH anterior a 7.2 y no acepta `restrict`, usar `no-pty,no-agent-forwarding,no-X11-forwarding,permitopen="localhost:27000",command="/bin/false"`.
3. **Traer el certificado** (lo hace el usuario, con su usuario del servidor): el `scp` que mostro el paso 1. Debe ser el `certificate.bls` que usa BBj en el servidor (`<BBjHome>/cfg/certificate.bls`; el `BBjHome` se ve con `ps -ef | grep -o 'basis.BBjHome=[^ ]*'`). Una copia guardada en otra carpeta puede ser de otra licencia.
4. **Levantar y comprobar**: `python tools/bbj_local.py iniciar`. Debe terminar con "Licencia: conectada".
5. **Probar**: `python tools/bbj_probar.py -` con `SALIDA!.write("ok"+$0A$)`.
6. **Opcional, solo Mac: tunel automatico** (con el "si" del usuario): `python tools/bbj_local.py autotunel activar`. Crea el agente de launchd `local.bbj-licencia` (`~/Library/LaunchAgents/local.bbj-licencia.plist`) que abre el tunel al iniciar sesion y lo reabre unos 20 s despues de un corte (reposo, cambio de red); BBjServices recupera la licencia solo. Contra: ocupa un usuario de la licencia todo el tiempo que el equipo este prendido. Se quita con `autotunel desactivar`. Errores del agente en `~/Library/Logs/bbj-licencia.log`. En Windows lo equivalente seria una tarea programada (pendiente).

## Si algo falla (ver `log/Debug.log.*` de BBj)
| Mensaje | Causa | Que hacer |
|---|---|---|
| `Permission denied (publickey...)` al abrir el tunel | La llave no esta autorizada en el servidor | Repetir el paso 2 |
| `E1006 ... certificate.bls` | Falta el certificado | Paso 3 |
| `Serial Number (A) does not match server Serial Number (B)` | Certificado de otra licencia | Traer el de `<BBjHome>/cfg` del servidor (paso 3) |
| `E1013 ... Connection refused ... 27100`, o aviso `E1001 No hay conexion para licencia` | Tunel cerrado (reposo, cambio de red) | `bbj_local.py iniciar`; en Mac, para que no se repita, `autotunel activar` |
| Ventana "Error de licencia o de registro" que pide escribir un texto | BBjServices arranco sin licencia | No escribir el texto: cerrarla, `bbj_local.py estado`, corregir y reiniciar con `detener` + `iniciar` |
| Ventana "Stop BBj Services" pidiendo servidor y clave (Mac) | Se uso `bin/stopbbjservices` | Cancelar; usar `bbj_local.py detener` |

## Quitar el acceso
Borrar en el servidor la linea de la llave de esa persona en `~/.ssh/authorized_keys` (termina en `tunel licencia bbj <usuario>`). En el equipo, `blsclient.conf.original` permite volver a la configuracion inicial.
