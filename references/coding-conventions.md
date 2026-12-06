# Coding Conventions

Convenciones de estilo del codigo BBj de la empresa. Fuente: guia de estilo consolidada del equipo (2026-12-04) y revision de 45 programas `.bbj` de tres clientes (2026-12-05). Entorno: BBj 22.14, Linux, JVM 17.

Regla general: **copiar el estilo del programa que se esta editando**, aunque difiera de esta guia. Esta guia sirve para codigo nuevo y para decidir cuando el programa no da pista.

## 1. Forma de las lineas
| Convencion | Evidencia | Confianza |
|---|---|---|
| Cada linea lleva numero interno de 4 o 5 digitos (`0420`, `12000`), ascendente y sin repetidos | 40 de 45 programas; ~9900 lineas de 4 digitos y ~6500 de 5 | confirmada |
| Excepcion: programas de servicios y utilitarios sin numeracion, solo etiquetas (`INICIO:`, `salida:`) | `DAIRE_ERP.bbj`, `DAIRE_ERP_LOGIN.bbj`, `GEXCEL.bbj`, `linux_windows.bbj` | confirmada |
| Bloques por centenas/miles (0100 EVENTOS, 5000 PANTALLA, 12000 parametros); ver [estructura](./program-structure.md) | Programas graficos | confirmada |
| Etiquetas en mayusculas con dos puntos, en linea propia (`0500 CAJA_VENTA:`) o al inicio de una linea con codigo | Programas graficos | confirmada |
| Varias sentencias por linea separadas por `;`. `LET` opcional (frecuente en codigo antiguo). `?` = `PRINT` | Todos | confirmada |
| `FI` para cerrar un `IF` dentro de la linea: `IF LLAMADA=0 THEN BEGIN FI; GOSUB 12000` | 23 programas | confirmada |
| `IF ... THEN LET SW=0; EXIT` usa a proposito que lo que sigue al `THEN` es todo condicional | `RUTFECH.bbj` 0050, 6020 | confirmada |
| Mayusculas en verbos y variables en codigo antiguo; minusculas o mezcla en codigo nuevo y objetos (`editc_201!`, `Editc_201!`). BBj no distingue: respetar lo escrito | Todos | confirmada |
| Archivos `.bbj` y `.arc` en ASCII (o Windows-1252) con fin de linea LF; abrirlos como UTF-8 corrompe los acentos | Regla del usuario | confirmada |

## 2. Nombres
| Convencion | Ejemplo | Confianza |
|---|---|---|
| Sufijo `$` string, sin sufijo numero, `!` objeto. Mismo sufijo en `CALL` y en `ENTER` | `LLAMADA$`, `SALIDA`, `Window!` | confirmada |
| Controles: `<tipo>_<id>!` con el id del `.arc` | `Editc_201!`, `Tool_202!`, `static_203!`, `listbt_916!`, `Butt_131!`, `Grid_300!`, `menuButtonN!` | confirmada |
| Canales: variable con el nombre del archivo, asignada con `UNT` | `LET MAEPROD=UNT; OPEN (MAEPROD,ERR=10400)"MAEPROD"` | confirmada |
| Archivos por periodo: nombre + anio de apertura | `"MAECOST."+AP$` | confirmada |
| Variables de sesion compartidas: `STBL("!USUARIO_COD")`, `!PREF`, `!RUT`, `!NODO` | rutina `lee_parametros` | confirmada |
| Parametros de entrada de un programa grafico: `LLAMADA` y `LLAMADA$` | `0010 LET LLAMADA=0,LLAMADA$=""; ENTER LLAMADA,LLAMADA$,ERR=0011` | confirmada |
| Nomenclatura de variables de negocio | pendiente: no hay un patron unico entre programas | pendiente |

## 3. Comentarios y codigo desactivado
- `REM` al inicio de la linea o despues de `;`. Primera linea: `0001 REM NOMBRE DESCRIPCION` (o `0010 REM [NOMBRE] DESCRIPCION` en programas publicos).
- Para desactivar sin borrar: convertir la linea en `REM`, dejando la explicacion y el texto original al final. Nunca borrar una linea que puede ser destino de `GOTO`/`GOSUB`/`DOM=`/`ERR=`.
- Patron frecuente: `0012 REM SETESC ESCAPE;SETERR 11000;...` (de 24 programas con `SETERR` en el arranque, 12 lo tienen comentado; ver seccion 5).

## 4. Logs y depuracion
- Log: `java.lang.System.out.println("[DBG-PROGRAMA nnnn] texto")` con el nombre del programa y el numero de linea. Va al log del servidor con prefijo `SYSOUT`.
- Nunca `PRINT` de depuracion en pantallas graficas ni en programas llamados desde pantallas `@(x,y)`.
- Depuracion controlada: rutina `DEPURAR` (linea ~20040): `CALL "GQUIEBRE.bbj",PERMISO$; IF PERMISO$="OK" THEN ESCOFF; SETOPTS $08$; ESCAPE`. Un `ESCAPE` suelto fuera de esa rutina se quita antes de entregar.
- No loguear tokens ni payloads completos.

## 5. Errores y opciones de arranque
- Rutina de error comun en la linea 11000: `CALL "RUTEINC.bbj",ERR,TCB(5); GOTO 10700` (salida). Variante con log previo: `println("[PROG] ERROR "+STR(ERR)+" en linea "+STR(TCB(5)))`.
- `SETERR 11000` al inicio solo en la mitad de los programas que lo traen (12 de 24); en la otra mitad esta comentado y los errores no atrapados detienen el programa. No activarlo ni desactivarlo sin pedirlo: cambia el comportamiento ante cualquier error.
- Lecturas de maestros con `DOM=ERROR_OBJ` (limpia el campo, foco y `EXITTO PRINCIPAL`); conversiones con `NUM(X0$,ERR=ERROR_OBJ)`.
- Opciones al arrancar (`lee_parametros`, linea ~12202), en todos los programas graficos:
  `QQ$=OPTS; QQ$(2,1)=IOR(QQ$(2,1),$08$); QQ$(3,1)=IOR(QQ$(3,1),$40$); SETOPTS QQ$; SETOPTS $08$`
  Segun la documentacion oficial esto significa:
  - Byte 2 `$08$`: **un numero que no cabe en una mascara numerica no da error 43**; se imprime sin formato (mas ancho). El error 43 sigue ocurriendo con mascara vacia y con mascaras de string.
  - Byte 3 `$40$`: bloqueo consultivo: `EXTRACT` bloquea otro `EXTRACT` o `REMOVE`, pero un `READ` puede leer un registro que otro tiene extraido.
  - `SETOPTS $08$` final: reemplaza el byte 1 completo por `$08$` (consola y `ESCAPE` en programas llamados) y deja apagado el bit `$80$`, asi que **una variable sin asignar vale 0 o "" sin error**.
  *(significado documentado; efecto no probado aisladamente en el servidor)*

## 6. Idiomas frecuentes (copiar tal cual)
- Mensaje: `mj=msgbox("Texto",48+262144,"OBSERVACION")`. Confirmacion: `MJ=msgbox("Esta seguro ...?",4+32+262144,"Mensaje"); IF MJ=7 THEN ...` (7 = No).
- Habilitar y foco: `?(GUI)'ENABLE'(201,202),'FOCUS'(201)`; tambien `'DISABLE'(...)`, `'CLRTITLE'(...)`.
- Leer control: `CTRL(GUI,OBJ,1)`; seleccionado de un listbutton: `DEC(CTRL(GUI,916,2))`.
- Listas: `'LISTCLR'(id)` (no `LISTCLEAR`), `'LISTADD'(id,-1,texto)`, `'LISTSEL'(id,n)`.
- Tecla: `Tecla!=BBjAPI().getLastEvent(); Tecla=Tecla!.getKeyCode()` (13 Enter, 333 F3).
- Fecha de hoy: `DATE(0:"%Dz%Mz%Y")`; validar y formatear con `CALL "RUTFECH.bbj",FEC$,DFEC$,SF` (`SF=1` valida). ddmmaaaa a aaaammdd: `FEC$(5,4)+FEC$(3,2)+FEC$(1,2)`.
- Relleno: `STR(N:"0000000000")`, `FILL(10,"9")`; ceros a la izquierda en un codigo: `IF LEN(X0$)<9 THEN LET X0$="0"+X0$; GOTO <misma linea>`.
- Recorrer por prefijo: `READ (CH,KNUM=0,KEY=P$,DOM=sig)` y luego `READ (CH,END=fin)A$` + `IF A$(1,LEN(P$))>P$ THEN GOTO fin`. Saltar campos con `*`. Registro a arreglo: `DIM MAT$[1:28]` + `READ ...MAT$[ALL]`.
- Temporal por usuario: `ERASE STBL("!PREF")+"PASO"+STBL("!USUARIO_COD"),ERR=..; MKEYED ...; OPEN`.
- Salida: `IF TCB(13) THEN EXIT ELSE RELEASE` (41 de 45 programas usan `TCB(13)` para saber si fueron llamados).

## 7. Reglas del usuario que afectan el estilo
Ver [convenciones del usuario](../knowledge/user-conventions.md). Las principales: no usar `Translator`/`getTranslation`; no poner `ERR=` al final de un `CALL` a un programa ajeno; parametro nuevo de `ENTER` al final y con `ERR=*next`; etiquetas del `.arc` sin numeros; misma ayuda (GZOOM/GZOOMLH/GZOOM2) que el original.
