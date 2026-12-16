---
titulo: Receta ingresador con grilla (tipo 2)
fecha: 2026-12-09
estado: pendiente de revision
---

# Receta: ingresador tipo 2 (encabezado + grilla) de metacaracter a grafico

## Contexto
Conversion de un ingresador mediano-grande (encabezado de planilla + lineas de detalle con 8 columnas y 5 ayudas) de metacaracter a grafico, con grilla editable. Programa de referencia de la conversion: ARE210 (ingreso movimiento contratistas). Patrones tomados de un mantenedor con grilla ya probado en servidor (MAE320) y de un ingresador de compras en produccion (ADQ160).

## Aprendizaje
1. Teclas en una grilla en edicion (`ON_GRID_SPECIAL_KEY`, objeto BBjGridSpecialKeyEvent, `getKeyCode()`): segun "EDITKEY Grid Notify Event" de la documentacion BASIS (https://documentation.basis.cloud/BASISHelp/WebHelp/events/editkey_notify_event.htm): 1=Enter, 2=Tab, 3=Shift+Tab, 4/5=flechas arriba/abajo, 8=Esc, 11=F1, 12=F2, 13=F3, 14=F4. Supr (127) llega por `ON_GRID_KEYPRESS` solo cuando la grilla NO esta editando (clic en una celda no editable, p. ej. la secuencia).
2. Flujo dinamico: `ON_GRID_EDIT_STOP` valida la celda y hace `startEdit` en la siguiente columna; la ultima columna graba la linea al instante (como el metacaracter, que grababa cada linea al terminarla) y agrega una fila libre al final. Las filas grabadas se corrigen con clic y se regraban solo si cambio algun dato (comparar con el registro del archivo antes de escribir).
3. Enter vacio en fila nueva = repetir el valor de la linea anterior (variables REP del original); en fila ya grabada = restaurar el valor del archivo (no borrar).
4. Diferenciar fila nueva de grabada por la secuencia: si la secuencia de la fila no esta en la lista de secuencias grabadas (REAL$) es nueva.
5. Ayuda (F3) desde una celda: llamar la rutina de la columna con CTW=3 (patron ADQ160). Como puede llegar despues un EDIT_STOP de la misma celda con el texto viejo, guardar fila/columna/valor puestos por la ayuda y descartar ese EDIT_STOP si viene vacio o igual (sin verificar el orden real de eventos).
6. Descripciones en un panel bajo la grilla (2 lineas) y totales en un STATICTEXT aparte; la grilla solo con codigos para que sea angosta.
7. `GZOOMWD1`: CAMPOS$ son tripletas campo(2)+inicio(2)+ancho(2); INCL$ "NN^texto" es una expresion regular (MASK) sobre el campo NN; el X0$ devuelto es la linea mostrada (el campo 1 desde su inicio), y el X0$ de entrada es la llave desde donde empieza a leer (pasar el prefijo del filtro acelera).
8. `STR(x:mascara)` con un numero que no cabe en la mascara da error (probado en BBj local): en pantalla usar mascaras mas anchas que las del listado, sin cambiar lo grabado.
9. Agregar un campo al final de un registro keyed: leer un registro viejo con un arreglo de un elemento mas funciona y deja el ultimo vacio (probado local). Medir antes el largo usado contra el tamano de registro del MKEYED: pasarse da ERROR=1 en el WRITE (probado local). Revisar que otros programas que regraban el registro no pierdan el campo.
10. Revisar rutinas del original que se reutilizan: en ARE210, la rutina que arma la lista de lineas comparaba 7 caracteres contra una clave de 10 y nunca encontraba nada (el bloqueo por facturada no funcionaba). Hacer una rutina nueva para la grilla y avisar el cambio de comportamiento.

## Evidencia
ARE210 grafico: 7000 DATOS_GRID, 7300 ESPECIAL, 7500 TTECLA, 4000 AVANZA, 3600 GRABA_LINEA, 6700 lineas, 2500 CARGA_GRILLA. ADQ160 6310 (F3=13, F4=14 en produccion). MAE320 6000-6198 (EDIT_STOP + startEdit, probado en servidor).

## Estado
Teclas: documentacion oficial + produccion (ADQ160). Puntos 8 y 9: probado en BBj local 26.03. El ingresador completo: sin verificar (pendiente prueba local y en servidor).

## Donde deberia ir
references/metacaracter-to-graphic-grid.md (receta nueva tipo 2) y la fila "tipo 2" de workflows/convert-metacaracter-to-graphic.md; puntos 1 y 8 tambien en knowledge/verified-capabilities.md.
