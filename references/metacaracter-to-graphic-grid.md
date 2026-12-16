# Receta: ingresador con grilla (tipo 2) de metacaracter a grafico

Origen: conversion de ARE210 (ingreso de movimiento de contratistas: encabezado de planilla + lineas de detalle con 8 columnas y 5 ayudas) y de EXI210 (OTE, dos grillas en una ventana), 2026-12-09/10. Patrones tomados de MAE320 (mantenedor con grilla, EDIT_STOP + startEdit probado en servidor) y ADQ160 (ingresador de compras en produccion).

**Estado:** el ingresador completo esta **sin verificar en el servidor** (probado en BBj 26.03 local del usuario). Teclas F2/F3/F4: documentacion oficial + produccion (ADQ160 6310). Lo marcado "26.03 local" se probo con `tools/bbj_probar.py` o con trazas en el Mac; no prueba 22.14.

Aplica a pantallas con un encabezado (una vez por documento) y un detalle de varias lineas que en metacaracter se capturaba linea por linea. Clasificar primero el tipo en [convertir de metacaracter a grafico](../workflows/convert-metacaracter-to-graphic.md); lo comun con el tipo 1 (reutilizar lecturas y escrituras, botones, `MSGBOX`, sin `BBTranslator`) esta en [mantenedor simple](./metacaracter-to-graphic-simple.md).

## 1. Disposicion de la ventana
- Encabezado con `EDIT`/`LISTBUTTON` como en el tipo 1; detalle en una **grilla solo con codigos** (angosta).
- Descripciones de la fila seleccionada en un panel bajo la grilla (2 lineas) y **totales en un `STATICTEXT` aparte** (no dentro de la grilla: ver [patrones de interfaz](./ui-patterns.md), "Totales fuera de la grilla").
- Secuencia de la linea en el **encabezado de filas** (row header); si una columna debe existir pero no verse, `setColumnWidth(col,0)` en vez de quitarla (no corre los indices).
- Mascaras de pantalla **mas anchas** que las del listado: `STR(x:mascara)` con un numero que no cabe da error 43; con `SETOPTS` byte 2 `$08$` el numero sale sin formato (las dos cosas probadas en 26.03 local). Revisar que opciones tiene el programa ([lenguaje BBj](./bbj-language.md) seccion 11). No cambia lo grabado.

## 2. Flujo de captura (equivale al INPUT linea por linea)
1. `ON_GRID_EDIT_STOP` valida la celda y hace `startEdit` en la columna siguiente.
2. La **ultima columna graba la linea al instante** (como el metacaracter, que grababa cada linea al terminarla) y agrega una fila libre al final.
3. Las filas ya grabadas se corrigen con clic y se **regraban solo si cambio algun dato** (comparar con el registro leido del archivo antes del `WRITE`).
4. Fila nueva o grabada: si la secuencia de la fila no esta en la lista de secuencias grabadas (en ARE210, `REAL$`), es nueva.
5. **Enter vacio**: en fila nueva repite el valor de la linea anterior (las variables "REP" del original); en fila grabada restaura el valor del archivo (no borra).
6. Bloquear columnas calculadas con `setColumnEditable(col,0)` **despues** de `setGridEditable(1)`: `setGridEditable(1)` vuelve editable una celda bloqueada con `setCellEditable(fila,col,0)` (26.03 local; patron CON101/BAN210).

## 3. Enter, teclas y eventos de la grilla en edicion (26.03 local, traza de ARE210)
- Enter dentro de una celda en edicion: llega `ON_GRID_EDIT_STOP` y ~26 ms despues `ON_GRID_ENTER_KEY`. **No** llega por `ON_GRID_SPECIAL_KEY` aunque la doc "EDITKEY Grid Notify Event" lista 1=Enter (y dice que ENTER_KEY es "while the control was not in edit mode"): manda la traza.
- `ON_GRID_SPECIAL_KEY` (`getKeyCode()`) si recibe F2=12, F3=13, F4=14 (ADQ160 en produccion; doc: 2=Tab, 3=Shift+Tab, 4/5=flechas, 8=Esc, 11=F1).
- `Supr` (127) llega por `ON_GRID_KEYPRESS` solo cuando la grilla **no** esta editando (clic en una celda no editable, por ejemplo la secuencia).
- Clic en otro control: solo `ON_GRID_EDIT_STOP`, sin `ON_GRID_ENTER_KEY`.
- Con una validacion larga (READ + chequeos) el `ON_GRID_ENTER_KEY` puede llegar **segundos despues**, cuando el programa ya hizo `startEdit` en la columna siguiente.
- `BBjGridEditStopEvent.getValue()` contra `getOriginalText()` dice si la celda cambio.

### Receta del Enter (ARE210 7013, 7330)
1. En `EDIT_STOP`: si `getValue()=getOriginalText()`, no validar; marcar `PEND=1`, `PF=fila`, `PC=col` y salir. Si se proceso un valor que cambio, `PEND=2`.
2. En `ON_GRID_ENTER_KEY`, en este orden:
   - si `PEND=2`: limpiarlo y salir (es el ENTER_KEY retrasado del **mismo** Enter que cerro la edicion; sin esto la celda corregida se reabre sola);
   - si `isEditing()=1`: ignorar;
   - si `PEND=1` y `getSelectedRow()=PF`: atender el Enter vacio (punto 2.5);
   - si no: abrir la celda seleccionada con `startEdit`.
3. Limpiar `PEND` en el clic de celda y del row header.

## 4. Ayudas desde una celda
- F3 (`SPECIAL_KEY` 13): llamar la rutina de ayuda de la columna con `CTW=3` (patron ADQ160).
- Despues de una ayuda puede llegar un `EDIT_STOP` de la misma celda con el texto viejo: guardar fila, columna y valor puestos por la ayuda y descartar ese `EDIT_STOP` si viene vacio o igual *(orden real de eventos sin verificar)*.
- Al volver de la ayuda: `Grid!.focus()` **antes** de `setSelectedCell`/`startEdit`; si no, la celda queda seleccionada sin editar.
- `GZOOMWD1`: `CAMPOS$` son tripletas campo(2)+inicio(2)+ancho(2); `INCL$` `"NN^texto"` es una expresion regular (MASK) sobre el campo NN; el `X0$` de entrada es la llave desde donde empieza a leer (pasar el prefijo del filtro acelera) y el devuelto es la linea mostrada (el campo 1 desde su inicio).

## 5. Borrar una linea
Seleccion con el row header: `ON_GRID_MOUSE_DOWN` en `getRowHeader()` + `setSelectedRow(fila)` (patron de ADQ130); `Supr` se atiende en la grilla principal (el row header no acepta `ON_GRID_KEYPRESS`: ERROR=17).

## 6. Datos y rutinas del original
- **Campo nuevo al final de un registro keyed:** leer un registro viejo con un arreglo de un elemento mas funciona y deja el ultimo vacio (26.03 local). Medir antes el largo usado contra el largo de registro del MKEYED: pasarse da **ERROR=1** en el `WRITE` (26.03 local). Revisar que los otros programas que regraban el registro no pierdan el campo.
- **Revisar las rutinas del original que se reutilizan:** en ARE210 la rutina que armaba la lista de lineas comparaba 7 caracteres contra una clave de 10 y nunca encontraba nada (el bloqueo por linea facturada no funcionaba). Hacer una rutina nueva para la grilla y **avisar el cambio de comportamiento** al usuario (ver [lecciones de mantenimiento](./maintenance-lessons.md), "Comparar strings de distinto largo").
- Archivos nuevos que el programa crea si no existen: `MKEYED` con la clave como segmento `[1:1:largo]`, no como numero (ver [trampas](./bbj-pitfalls.md), "Archivos keyed").

## 7. Dos grillas y secciones en una ventana (EXI210)
- Cada `GRID` del `.arc` trae ids de su encabezado de filas y de columnas (`ROWHEAD alto, id` y `COLUMNHEAD alto, id`). Al copiar una grilla, cambiar **los dos** (400 usa 409/7020; 410 usa 419/7021). Repetidos: `createTopLevelWindow` falla con ERROR=29 sin decir el control (26.03 local).
- Secciones en la misma ventana sin `BBjTabCtrl`: botones en el `.arc` y `setVisible(0/1)` sobre los controles de cada seccion, definidos `INVISIBLE` (patron MAE330, probado en servidor).

## Evidencia
ARE210 grafico: 7000 DATOS_GRID, 7300 ESPECIAL, 7500 TTECLA, 4000 AVANZA, 3600 GRABA_LINEA, 6700 lineas, 2500 CARGA_GRILLA. ADQ160 6310 (F3=13, F4=14 en produccion). MAE320 6000-6198 (servidor). EXI210 `.arc` GRID 410, 2110 MUESTRA_SECCION.
