# Verified BBj Capabilities

Caracteristicas BBj verificadas por documentacion oficial BASIS o por evidencia reproducible.

## Registro
| Capacidad | Version BBj | Estado verificacion | Fuente | Notas |
|---|---|---|---|---|
| Integracion con clases Java via use/declare | 20+ (pendiente confirmar detalle) | observada en codigo | Programas de referencia del usuario | Verificar documentacion oficial por version |

| `setAllColumnsUserSortable(1)` en una grilla | 22.14 | probada en produccion | Servidor del usuario (CON214 0020, 6037) + doc BBjStandardGrid | Se usa como `Grid!.setAllColumnsUserSortable(1,ERR=*NEXT)`. Documentado como `setAllColumnsUserSortable(boolean)` desde BBj 6.00. Apagar con (0) no deshace el orden aplicado |
| `ON_GRID_MOUSE_DOWN` / `ON_GRID_MOUSE_UP` / `ON_GRID_SELECT_COLUMN` | 22.14 | probada en produccion | Logs del usuario (CON214) | Registrados en la grilla disparan en filas, **no** en el encabezado (para el encabezado ver `getColumnHeader`) |
| `Grid!.setCallback(Grid!.ON_GRID_MOUSE_UP,...)` + `getLastEvent().getRow()` para marcar con un clic | 22.14 | probada en servidor | AUTCARGA 0027, 2005-2050 | La casilla debe ser NO editable (`setCellEditable(f,0,0)`, `setGridEditable(0)`); si no, cambia dos veces. Validar `FILA<0 OR FILA>=N` (clic fuera de los datos). Con la grilla ordenada ver `bbj-language.md`, "Cuando se ordena una grilla" |
| `Header!=Grid!.getColumnHeader()` + `Header!.setCallback(Header!.ON_GRID_MOUSE_UP,...)` y `getColumn()` | 22.14 | probada en servidor | AUTCARGA 0028, 19195; autcarga.arc `COLUMNHEAD 34, 7004` | Clic en el encabezado; requiere id de encabezado en el `.arc`. Sin casilla de check en el encabezado: texto `"[X] Todas"` / `"[  ] Todas"` |
| `Header!.setToolTipText(col,texto)` | 22.14 | probada en servidor | AUTCARGA 19195 | |
| `Grid!.setToolTipText(fila,col,texto)` con HTML (`<html><font size='5'><b>..</b><br>..`) | 22.14 | probada en servidor | AUTCARGA 1090, 1185 | HTML no documentado para tooltips de grilla, pero funciona (comillas simples dentro del string). Tooltip por celda documentado desde BBj 9.00. No hay metodo para fuente, color o demora del tooltip |
| Cambiar texto e icono de un boton de menu en ejecucion (`setText`, `setImage`) | 22.14 | probada en servidor | AUTCARGA 9455-9487 | Un boton con funcion distinta segun la vista |
| `'LISTCLR'` para vaciar un `LISTBUTTON` | 22.14 | codigo del usuario | GPERIODO.bbj 0040-0055 | `LISTCLEAR` no se uso. Agregar: `'LISTADD'(id,-1,texto)`; seleccionar: `'LISTSEL'(id,n)` |
| `java.util.ArrayList`/`TreeMap` desde BBj | 22.14 | probada en produccion | CON214 6014, defcomp | `new java.util.ArrayList()`, `get`, `add`, `size` |
| Ventana `INVISIBLE` en `.arc` + `setVisible(1)` | 22.14 | probada en produccion | con214.arc, adq160.arc | Evita ver como se dibuja la pantalla |
| `Window!.getControl(n).setVisible(0/1)` para mostrar u ocultar un panel de controles | 22.14 | probada en servidor | MAE330 8000-9240 | Panel de copia en la misma ventana, funciona |
| `GZOOMLH.bbj` con MAEPROD en pantalla grafica | 22.14 | probada en servidor | ADQ160 2821, MAE330 0915 | Funciona en MAE330 |
| `BBTranslator` / `getTranslation` | - | **no funciona** (deprecado) | Dicho por el usuario | No usar en ningun programa |
| `GEXCEL.bbj` (Apache POI HSSF) para generar `.xls` desde un MKEYED con plantilla `DIM CAMPOS$:PLA$` | 22.14 | probada en servidor | MAE330 31030 | `LLAVE__` no se exporta; reintentar si `SALXLS=1` |
| `java.awt.Desktop@.getDesktop().open(new java.io.File@(ruta))` para abrir el Excel generado | 22.14 | probada en servidor | MAE330 31065-31070 | Abre en la maquina del usuario |

| `REMOVE (canal,KEY=clave$,DOM=linea)` para borrar un solo registro de un archivo keyed | 22.14 | codigo del usuario; flujo completo OK, sin prueba dedicada | ACT155.bbj 4520 | Clave completa del registro leido (`CLAVE$`) |
| `ENTER ...,ERR=*next` para parametros opcionales (clave de 14 caracteres en `LLAMADA$`) | 22.14 | probada en servidor | ACT150.bbj / ACT155.bbj | Sin parametro el programa pide la clave |

| Hook `Stop` en Windows: `python -c` con `os.path.expanduser('~/.claude/skills/...')`, barras normales y `os.path.isfile(p) and runpy.run_path(...)` | Windows 11, Python 3.14 | probada en la maquina del usuario | `~/.claude/settings.json` | Con rutas de Windows escritas con barras invertidas el JSON generado por un script se dana (`\b` y `\t` pasan a ser caracteres de control). El `isfile` evita un error en cada respuesta si la skill aun no esta instalada |
| Volcar un JSON largo al log por trozos con `FOR ... STEP 300` y corte del ultimo trozo | 22.14 | probado en servidor | Uso real del usuario (2026-11-30) | Detalle en references/bbj-pitfalls.md |
| Emision de una guia de despacho al ERP (caso traslado, 1 linea) con valores supuestos | n/a (integracion) | probado en servidor | Emision real aceptada (2026-11-30) | Que lo acepte no prueba que los valores sean correctos; ver references/sales-integration-defontana.md |
| Descarga en el servidor del PDF de una guia con los servicios de factura | n/a (integracion) | probado en servidor | Descarga real (2026-11-30) | La copia al PC desde el menu queda sin verificar |

| `new java.util.ArrayList()` con nombre completo, sin `use`, en variable propia, para pasar una lista a un programa llamado | 22.14 | codigo de un programa en produccion | Llamada real de un programa que ya funciona (2026-12-03) | El ejemplo con `use` y nombre corto fallo con lista ausente; causa sin confirmar |
| Sintaxis `(A$+FILL(6))(1,6)` dentro de `STR` o `PRINT` | 22.14 | **rechazada** (error 20) | Servidor del usuario (2026-12-02) | Usar variable intermedia |

| `IF c THEN a FI; b` cierra el IF en la misma linea (`b` corre siempre) | todas | documentacion oficial | IF Verb | No visto en programas del usuario: usar solo si el programa ya usa `FI` |
| `EXITTO` saca una entrada de la pila FOR/GOSUB/WHILE | todas | documentacion oficial | EXITTO Verb | Explica `EXITTO PRINCIPAL` en callbacks (GOSUB implicito) |
| `SETERR` vuelve a 0 tras el primer salto | todas | documentacion oficial | Error Trapping Rules | Un segundo error no lo atrapa si no se reejecuta `SETERR` |
| `WRITE` sobre clave existente sobrescribe; con `DOM=` salta | todas | documentacion oficial | WRITE Verb | Usar `DOM=` para altas que no deben pisar |
| `FIND` con clave inexistente no mueve el puntero; `READ` lo deja en la siguiente | todas | documentacion oficial | FIND / READ Verb | |
| `ERRMES(-1)` devuelve el ultimo mensaje de error | BBj | documentacion oficial | ERRMES - BBj | Incluye el texto de excepciones Java |
| Sufijo `@` en clase Java = objeto en el PC del cliente | 8.00+ | documentacion oficial + probado | DECLARE Verb, MAE330 | `java.awt.Desktop@` abre archivos en el PC del usuario |
| `ERR=*NEXT` salta al resto de la **linea siguiente**; `ERR=*PROCEED` sigue en la **misma linea** | 26.03 | probada en BBj local | `tools/bbj_probar.py` (2026-12-08) | Coincide con la doc; falta confirmar en 22.14 |
| `FID(0)(1,1)`: cortar el resultado de una funcion | 26.03 | probada en BBj local | `tools/bbj_probar.py` (2026-12-08) | Cortar una expresion entre parentesis no: ver bbj-language.md seccion 8 |
| Lineas fuera de orden o con numero repetido dan **error 20** al llegar a ellas (y `bbjcpl -N` las marca) | 26.03 | probada en BBj local | `tools/bbj_probar.py` (2026-12-08); ADQ140 2890 y 33665-33675 marcadas por `bbjcpl` | Refuerza la regla de numeracion ascendente |
| `FOR I=1 TO 0` corre una vez; `SWITCH` con texto; `A$(3,-1)` = resto del texto; variable numerica sin asignar vale 0 | 26.03 | probada en BBj local | `tools/bbj_probar.py` (2026-12-08) | El FOR ya estaba probado en [prod] |
| Variable cuyo nombre empieza con `FN` (`fNorm!`) | 26.03 | probada en BBj local (falla) | EXI210 19199; `bbj_probar` 2026-12-16 | No compila (error 20): BBj la toma como funcion `DEF FN`. Usar otro nombre |
| `MKEYED f$,13,0,300` (largo de clave como numero) | 26.03 | probada en BBj local (falla) | EXI210 5685/5687; `bbj_probar` 2026-12-16 | El archivo queda con `0D` en el byte 2 del `FID` y todo `WRITE` da ERROR=2. Con `[1:1:13]` graba bien (patron ARE210 40020) |
| `FID(canal)(9)` = ruta completa del archivo abierto | 26.03 | probada en BBj local | EXI210 5682 | Para crear archivos nuevos en la misma carpeta |
| Grilla en edicion: Enter llega por `ON_GRID_ENTER_KEY` (no por `ON_GRID_SPECIAL_KEY`); F2=12, F3=13, F4=14 por `SPECIAL_KEY` | 26.03 (teclas F tambien 22.14) | traza en BBj local; F3/F4 en produccion | ARE210; ADQ160 6310 | Detalle en references/metacaracter-to-graphic-grid.md seccion 3 |
| Row header (`getRowHeader()`): `ON_GRID_MOUSE_DOWN` y `setToolTipText` si; `ON_GRID_KEYPRESS` no (ERROR=17) | 26.03 | probada en BBj local | ARE210 | |
| `setGridEditable(1)` vuelve editable una celda con `setCellEditable(f,c,0)`; bloquear con `setColumnEditable(c,0)` despues | 26.03 | observada en BBj local | ARE210; CON101/BAN210 | |
| `.arc` `JUSTIFICATION` 8192/16384/32768 validos; 1 o 2 dan ERROR=17 `Invalid alignment` al crear la ventana | 26.03 | probada en BBj local | ARE210 | |
| Ids de `ROWHEAD` repetidos entre dos grillas del `.arc` dan ERROR=29 al crear la ventana (igual que `COLUMNHEAD`) | 26.03 | probada en BBj local | EXI210 GRID 400/410 | El error no dice el control |
| Leer un registro viejo con un campo mas al final lo deja vacio; `WRITE` mas largo que el registro da ERROR=1 | 26.03 | probada en BBj local | ARE210 | |

## Reglas de lenguaje probadas en produccion (proyecto de compras, 2026-11)
Cada una se comprobo con el programa corriendo en el servidor del usuario. Su explicacion segun la documentacion esta en `references/bbj-language.md`.

| Tema | Regla | Evidencia |
|---|---|---|
| Condicional | `IF cond THEN a; b` hace **condicional tambien a `b`**. Para un `ELSE` claro, partir en lineas numeradas distintas. | CON214 7120-7170, ADQ160 5407-5409 |
| Bucle FOR | El cuerpo se ejecuta **una vez aunque el limite este superado**. Proteger con `IF N=0 THEN ...` antes. | defcomp op 7, op 8 |
| SETERR | Salta como un GOTO: **no vuelve** a la rutina que fallo. No usar `RETURN` tras un error atrapado con SETERR. | consulta_detalle_compra, error ERR=27 |
| ENTER | `ENTER ...,ERR=*next` absorbe parametros de mas: permite llamar con firmas ampliadas sin romper llamadores antiguos. | ADQ160 0007 (`LLAMADA`, `LLAMADA$`) |
| CALL a programas ajenos | **No poner `ERR=` al final** de un `CALL` a un programa que no es tuyo: oculta errores reales. | CALL "GDIGVE" (regla del usuario) |
| STBL | `STBL("!VAR")` comparte variables entre programas; se usa para interruptores de prueba. | consulta_compras 3016 |
| Mascaras | Usar una mascara de `STR(x:M$)` sin haberla definido da **ERROR=43 (Mask is empty)**. Definirla al iniciar. | CON214 0009 |

## Politica
- No promover una hipotesis a capacidad verificada sin fuente confiable.
- Distinguir claramente evidencia de codigo vs documentacion oficial.
