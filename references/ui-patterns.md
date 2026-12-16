# UI Patterns (.arc y programas graficos)

Patrones de UI para programas BBj con formularios/controles .arc.

## Analizar
- Controles, IDs y disposicion.
- Relacion entre .bbj y .arc.
- Eventos, validaciones y navegacion.
- Convenciones de etiquetas y ayudas.

## Patron: campo con ayuda de maestro
Checklist minimo:
- Edit + ToolButton asociados (IDs y orden visual).
- Callback de ambos controles en .bbj.
- Rutina de ayuda (GZOOM/GZOOMWD/GZOOMLH o equivalente).
- Transformacion del valor retornado por ayuda.
- Validacion final (READ/FIND al maestro y setText de descripcion).
- Comportamiento de foco y habilitacion/deshabilitacion.

## Evidencia recomendada
- ID en .arc.
- Bloque callback en .bbj.
- Bloque CASE del evento y rutina de maestro asociada.

## Registro
| Pantalla | Programa BBj relacionado | Patron UI | Evidencia | Observaciones |
|---|---|---|---|---|
| PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE |

## Patrones de programas graficos que se llaman entre si (verificados)

### Ventana invisible hasta estar lista
- En el `.arc`, `INVISIBLE` como **primera propiedad** de `WINDOW`; en el codigo, `Window!.setVisible(1)` al terminar de armar la pantalla. Evita ver como se dibujan los controles.
- Loader de la aplicacion: `barraprogreso!=BBjAPI().getGroupNamespace()`; `setValue("barraprogreso",0)` lo enciende y `1` lo apaga. Apagarlo siempre despues del `CALL`, tambien en las rutas de error.

### Contextos al llamar una pantalla desde otra
- Cada ventana tiene su contexto, pero `SysGui!` es el mismo objeto. Si se abre una pantalla hija con `CALL`, **no cambiar el contexto antes**; guardar el propio (`CTX_PROPIO`) y restaurarlo al volver con `sysgui!.setContext(...)` y `PRINT(GUI)'CONTEXT'(...)`.
- Errores vistos: `ERROR=17 No control with id 203 in context 0` (contexto cambiado antes del CALL) y `No window with context 1` (contexto no restaurado al volver).
- El contexto se lee del texto de la ventana (`STR(Window!)` contiene `context=N`).

### Pantalla hija con valores fijados por el padre
Pasar datos por el parametro de `ENTER` (`LLAMADA$`): clave + anio. La hija rellena y **bloquea** el combo del anio (`'LISTCLR'`, `'LISTADD'`, `'LISTSEL'`, `'DISABLE'`), sin pedirlo. Desde el menu (sin parametro) funciona como antes.

### Dos grillas en lugar de una
Si una misma grilla sirve para un listado ordenable y para un detalle, el orden del listado desarma el detalle. Solucion: una **segunda grilla oculta** (otro id) para el detalle, y una variable que apunte a la grilla activa. Asi las rutinas que dibujan el detalle no cambian.
- En el `.arc`, los ids de `COLUMNHEAD` **y de `ROWHEAD`** deben ser **unicos por grilla**. Duplicarlos da `ERROR=29 (Duplicate ID)` al crear la ventana, sin decir que control (`ROWHEAD`: 26.03 local, EXI210). Al copiar una grilla cambiar los dos.

### Grilla editable, teclas y secciones (ingresador tipo 2)
El flujo de captura en grilla (EDIT_STOP + startEdit, Enter vacio, `ENTER_KEY` atrasado, ayudas F3, row header, columnas bloqueadas) esta en [ingresador con grilla](./metacaracter-to-graphic-grid.md). Resumen de reglas sueltas (26.03 local):
- El Enter en edicion llega por `ON_GRID_ENTER_KEY`, no por `ON_GRID_SPECIAL_KEY` (la doc dice lo contrario; manda la traza).
- Row header: `ON_GRID_MOUSE_DOWN` y tooltip si, `ON_GRID_KEYPRESS` no (ERROR=17). Tooltip por columna: `Grid!.setToolTipText(col,texto)` (BBj 9.00+).
- `Grid!.focus()` antes de `setSelectedCell`/`startEdit` al volver de una ayuda.
- `.arc`: `JUSTIFICATION` validos 8192/16384/32768; 1 o 2 dan ERROR=17 `Invalid alignment`.
- En el Mac, `FONT "Microsoft Sans Serif" 11, Bold` del `.arc` no se ve en negrita; forzar con `SysGui!.makeFont("Sans Serif",11,SysGui!.BOLD)` (solo afecta la prueba local).
- Secciones sin `BBjTabCtrl`: botones y `setVisible(0/1)` sobre controles `INVISIBLE` (MAE330 en servidor, EXI210 local).

### Totales fuera de la grilla
Poner la fila de totales dentro de la grilla la mezcla con el orden por columna. Mostrar los totales en un `STATICTEXT` aparte, actualizado con `PRINT(GUI)'TITLE'(id,texto)`.

### Iconos de botones de menu
`img=SysGui!.getImageManager().loadImageFromFile("NOMBRE.bmp")` y `boton!.setImage(img!)`. Si el nombre no coincide exactamente con el archivo del servidor, el boton queda sin icono, sin error.

## Pantallas de metacaracter: igualar y copiar pantallas (agregado 2026-12-03)
- **Copiar logica no copia pantalla:** comparar la geometria de la ventana (`GMSOMB`, `BOX`, filas de `INPUT`) de origen y destino antes de copiar rutinas de pantalla; los `PRINT @(col,fila)` copiados caen fuera de la caja si la ventana es otra (ejemplo: cuadro en la fila 10 contra la 12). Al igualar la ventana mover TODAS las entradas que usan la fila vieja (seis lineas de edicion), no solo las nuevas.
- **Igualar un bloque:** comparar con `diff` el bloque completo (mismo rango) y no solo la linea que se cambia; debe quedar identico byte a byte. Traer tambien los rotulos fijos que el original dibuja entre cajas: las rutinas de emision escriben sobre esas filas y sin ellos el texto sale suelto. Si las rutinas ya son identicas, la diferencia esta en lo que dibuja el contenedor: buscar quien escribe en cada fila.
- **Datos que se pisan:** buscar todos los `PRINT @(col,fila)` que apuntan a la misma posicion (una caja fija pisaba el nombre de la bodega). Mostrar la clave en la cabecera implica mover tambien el campo de entrada que dibuja los guiones bajos ahi. Metodo: tabla de diferencias (titulo, cada fila, quien pinta cada posicion) y un solo script con comprobaciones.
- **Cursor del `INPUT`:** al copiar una linea compararla con el original; un cursor en `@(21,19)` donde el original tenia `@(21,9)` quedo desalineado al subir el texto. No asumir que la version actual es correcta (git show del commit base).
- **Ancho de mensajes:** un `PRINT` que termina en la columna 80 hace saltar el ultimo caracter al inicio de la linea (rotulo 14 + texto 56 + aviso 10 = 80). Calcular rotulo + texto + aviso y dejar al menos unas 6 columnas libres; el maximo de los mensajes fijos medido fue 77. El borde util en la 79 se asumio por el sintoma: *(sin verificar en pantalla)*.

## Pantalla simple para usuarios mayores (AUTCARGA, 2026-12-05; decision confirmada por el usuario, probado en servidor)
- **Maximo 3 botones grandes** con icono y texto: `addMenuButton(id,x,4,280,56,texto)`, fuente 14 BOLD, `setImage` con `ACEPTAR.bmp` / `BORRAR.bmp` / `SALIR.bmp`.
- **Un boton que cambia de funcion** segun la vista: `menuButton1!.setText("QUITAR"); menuButton1!.setImage(img!)` en ejecucion.
- **Sin botones Marcar/Desmarcar todo**: si el usuario presiona el boton principal sin nada marcado, se ofrece "acepta TODO?". Marcar todas se hace con un clic en el encabezado (`getColumnHeader` + `ON_GRID_MOUSE_UP`, texto `"[X] Todas"` recalculado tras cada clic de fila).
- **Marcar con un clic** (`ON_GRID_MOUSE_UP` + `getRow()`), casilla no editable. Reemplaza el doble clic y `ON_GRID_CHECK_ON/OFF`, dificiles para usuarios mayores.
- **Aviso grande de estado**: `STATICTEXT` fuente 15 Bold con `static!.setBackColor(...)` amarillo (pendiente) o verde (listo).
- **Grillas legibles**: fuente 14 y `GRIDROWDEFAULTHEIGHT 34` en el `.arc`; solo las columnas clave y el detalle en un tooltip HTML por celda.
- Mensajes `MSGBOX` cortos ("Listo. Ya puede vender").

