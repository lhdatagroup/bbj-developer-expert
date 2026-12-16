# Codigos de error BBj (!ERROR)

Fuente: lista oficial `usr/Errors/Errors.htm` y paginas `usr/Errors/_error_N.htm` (ver [bbj-official-docs.md](./bbj-official-docs.md)). La columna "Visto en produccion" viene de los proyectos del usuario.

Uso: ante un `ERROR=N` en un log, buscar aqui la causa probable y abrir la pagina `_error_N.htm` si hace falta el detalle. No suponer la causa sin leer la linea `TCB(5)` del error.

## Errores frecuentes
| N | Nombre oficial | Causas documentadas mas comunes | Visto en produccion |
|---|---|---|---|
| 0 | File, Record, or Device Busy | Registro bloqueado por otro (`EXTRACT` ajeno), espera `TIM=` (10 s por defecto) | |
| 1 | End of Record | `WRITE` con mas datos que el largo del registro; `READ` pidiendo mas campos de los que trae | |
| 2 | End of File | Fin del archivo al recorrer; se atrapa con `END=` | Patron normal de recorrido |
| 10 | Illegal File Name | Nombre de archivo invalido | |
| 11 | Missing or Duplicate Key | `READ`/`FIND`/`REMOVE` con clave inexistente, `WRITE ...,DOM=` con clave existente; se atrapa con `DOM=` | `READ (...,KEY=...,DOM=...)` en todos los programas |
| 12 | Missing or Duplicate File | `OPEN` de archivo inexistente; `MKEYED` de uno que ya existe | Archivos con sufijo de anio que no existen |
| 13 | Improper File/Device Access | Operacion no valida para ese tipo de archivo (por ejemplo `DIR=` en `INPUT` de keyed) | |
| 14 | Improper File/Device Usage | Canal no abierto o mal usado | |
| 17 | Invalid Parameter | `KNUM=` a una clave que no existe; en BBj tambien controles de GUI | `No control with id N in context 0` (contexto cambiado antes de un `CALL`) |
| 18 | Illegal Control Operation / Permissions | Permisos del sistema operativo | |
| 20 | Syntax Error | Verbo mal escrito; `REMOVE` sin `KEY=`; opcion de E/S repetida; plantilla mal formada; `DIM A(3)` en BBj; numero de argumentos de `FN` distinto | `INPUT` con expresion; `(A$+FILL(6))(1,6)` en `STR`/`PRINT` |
| 21 | Invalid Line Number/Label | `GOTO`/`GOSUB` a etiqueta inexistente; `CALL "prog::etiqueta"` sin la etiqueta; callback inexistente en `PROCESS_EVENTS` | |
| 26 | String/Number Mismatch | `NUM("100A")`; asignar string a numero o al reves | |
| 27 | Return, Retry, Loop Error | `RETURN` sin `GOSUB`; `RETRY` sin error previo; `EXITTO` sin pila; `WEND`/`UNTIL` sin inicio; `CONTINUE` sin bucle | `RETURN` en rutina de `SETERR` (consulta de detalle de compras) |
| 28 | Next Without For | `NEXT` sin `FOR` activo o con otra variable | |
| 29 | Mnemonic Error | Mnemonico no soportado por el dispositivo | `Duplicate ID` al crear ventana (id de `COLUMNHEAD` repetido en el `.arc`) |
| 36 | Call/Enter Mismatch | Cantidad o tipo distinto entre `CALL` y `ENTER`; `ENTER` ejecutado dos veces; misma variable dos veces en `ENTER` (BBj 16+) | Programa llamado varias veces sin `ERR=*next` en `ENTER` |
| 38 | Illegal Command in Public Program | `ESCAPE` o consola en un programa llamado sin `SETOPTS $08$` | |
| 39 | Untrapped Escape in Public Program | Escape no atrapado dentro de un programa llamado | |
| 40 | Numeric Overflow | Resultado fuera de rango | |
| 41 | Invalid Integer | Valor no entero donde se exige entero; `ON N GOTO` con `N` no entero; campo `I`/`U` de plantilla fuera de rango | |
| 42 | Nonexistent Numeric Subscript | Indice de arreglo fuera del `DIM` | |
| 43 | Format Mask Error | Mascara vacia; numero que no cabe en la mascara (no con `SETOPTS` byte 2 `$08$`, que usan los programas graficos); texto mas largo que una mascara de string o caracter que no calza (letra en `0`) | `Mask is empty` (mascara sin definir); mascara de `X` fijas con texto largo |
| 44 | Step Size of Zero | `FOR ... STEP 0` | |
| 46 | Invalid String Size | Largo de string invalido | |
| 47 | Substring Out of Range | `A$(i,n)` fuera del largo de `A$` (por ejemplo cortar un string vacio) | |
| 48 | Invalid Input | Entrada que no cumple la validacion del `INPUT`: fuera de `LEN=min,max`, o **sin `LEN=` y sin calzar con ningun literal** de la lista | |
| 49 | STBL Error | Problema con `STBL()` | |
| 60 | General I/O Error | Error de E/S no clasificado | |
| 63 | Uninitialized Variable (en BBj tambien: variable de namespace inexistente, sin importar `SETOPTS`) | Variable nunca asignada **solo si** `SETOPTS` byte 1 bit `$80$` esta activo | Los programas graficos lo dejan apagado (`SETOPTS $08$`) |
| 72 | Network Connection Lost | Conexion perdida con el servidor | |
| 77 | General SQL Error | Error de SQL (ver `SQLERR`) | |
| 127 | Escape | Interrupcion del usuario; se atrapa con `SETESC` | |
| 202 | Incorrect Usage of BBj Language Element | Uso incorrecto de un elemento propio de BBj | |
| 205 | Destroyed SysGui Object | Uso de un control o ventana ya destruidos | |
| 208 | Multi Thread Error | Objeto usado desde otro interprete | |
| 209 | Custom Object Error | Error en objeto propio (`CLASS`) | |
| 80 | Recordset Failure | Uso indebido de `BBjRecordSet` (campo inexistente, BLOB en control) | |
| 81 | Update Record Conflict | El registro cambio en disco antes del `update` del `BBjRecordSet` | |
| 92 | Clip Error | Error al usar el portapapeles | |
| 206 | SCALL BBj Argument Error | Linea de comandos invalida en un `SCALL` de BBj | |
| 207 | BBj State | El objeto no esta en un estado valido para esa accion | |
| 210 | BBj Embedded Java | El codigo Java del usuario lanzo una excepcion | |
| 253 | ClientObject Java Error | Excepcion de un objeto que corre **en el PC del cliente** (clases con `@`, por ejemplo `java.awt.Desktop@`) | |
| 252 | Embedded Java Error | Excepcion Java; texto con `ERRMES(-1)` | Excepciones en llamadas Java (JSON, HTTP) |

Los numeros 0-255 son de BASIS; 256-1024 quedan para `THROW` del programador.

## Como leer un error
1. `ERR` da el numero; `TCB(5)` la linea; `TCB(11)` el ultimo canal con error; `ERRMES(-1)` el texto (incluye la excepcion Java).
2. Ubicar la linea por numeracion interna (`tools/check_bbj_numbering.py` si hay dudas de saltos).
3. Revisar el orden de captura (ver [lenguaje, seccion 6](./bbj-language.md)): un `ERR=` en un `CALL` puede estar mostrando el error de otro programa.
4. Un error que no corresponde a la linea suele venir de un salto a una linea inexistente o de un `SETERR` ya consumido (vuelve a 0 tras el primer salto).

## Manejo de errores en los programas del usuario
Reglas del lenguaje (orden de captura, `SETERR` que vuelve a 0, `SETESC`, `ERR=` en `CALL`, funciones utiles en la rutina de error): [lenguaje, seccion 6](./bbj-language.md). Aqui va lo visto en codigo real.

### Observacion inicial
En referencias vistas aparecen rutinas de error que retornan JSON en servlets y controlan errores de I/O/SQL.

### Errores vistos en un proyecto real (compras, 2026-11) y su causa
| Sintoma | Causa | Arreglo |
|---|---|---|
| ERROR=17 `No control with id N in context 0` | Contexto de ventana cambiado antes de un `CALL` a otra pantalla | No tocar el contexto antes del CALL; guardar y restaurar |
| ERROR=29 `Duplicate ID` al crear una ventana | Id de `COLUMNHEAD` o `ROWHEAD` repetido en el `.arc` | Ids unicos por grilla |
| ERROR=2 en todo `WRITE` a un archivo recien creado | `MKEYED` con el largo de clave como numero (26.03 local) | Crear con segmento `[1:1:largo]` |
| ERROR=1 en el `WRITE` tras agregar un campo | Registro mas largo que el largo del MKEYED (26.03 local) | Medir el largo antes de agregar |
| ERROR=17 `Invalid alignment` al crear la ventana | `JUSTIFICATION` 1 o 2 en el `.arc` (26.03 local) | 8192/16384/32768 |
| ERROR=17 al registrar `ON_GRID_KEYPRESS` en el row header | El row header no acepta ese evento (26.03 local) | Atender la tecla en la grilla principal |
| ERROR=20 en una linea con `fNorm!` | Nombre que empieza con `FN` (26.03 local) | Otro nombre |
| ERROR=43 `Mask is empty` | Mascara de `STR(x:M$)` sin definir | Definir al inicio |
| ERR=27 al mostrar una factura exenta | Lista de impuestos vacia + `RETURN` desde una rutina atrapada por `SETERR` | Guardas contra listas vacias y `GOTO` al cierre |
| La clave llegaba mas larga de lo esperado y la pantalla hija la descartaba | Una operacion devolvia mas campos y se tomaba "todo lo que sigue" | Cortar en el primer separador `CHR(9)` |
| Un aviso no salia | Un `GOTO` previo saltaba por encima del punto de aviso | Colocar el aviso en un punto por el que siempre se pasa |
| Salto a numero de linea inexistente tras limpiar | Se borro una linea que era destino de `DOM=`/`ERR=` | Verificar destinos antes de borrar |

### Al limpiar trazas de depuracion
Una traza (`println`) puede ser **destino de un `DOM=` o `ERR=`**. Antes de borrarla, buscar saltos a su numero; si existe, dejar la linea como `REM`.
