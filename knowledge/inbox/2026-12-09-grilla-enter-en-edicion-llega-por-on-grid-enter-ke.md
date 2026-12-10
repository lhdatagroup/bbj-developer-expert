---
titulo: Grilla: Enter en edicion llega por ON_GRID_ENTER_KEY
fecha: 2026-12-09
estado: pendiente de revision
---

# Grilla editable: el Enter en edicion llega como ON_GRID_ENTER_KEY, no como ON_GRID_SPECIAL_KEY

Evidencia: traza de eventos en ARE210 (Bellavista), BBj 26.03 local en Mac, 2026-12-09.

## Lo observado
- Enter dentro de una celda en edicion: llega `ON_GRID_EDIT_STOP` y ~26 ms despues `ON_GRID_ENTER_KEY` (aunque la doc dice "Enter ... while the control was not in edit mode").
- `ON_GRID_SPECIAL_KEY` NO recibe el Enter (codigo 1 de la doc EDITKEY nunca llego). Si recibe F2 (12) y F3 (13).
- Clic fuera de la grilla (en otro control): llega solo `ON_GRID_EDIT_STOP`, sin `ON_GRID_ENTER_KEY`.
- Con validacion larga (READ + chequeos) el `ON_GRID_ENTER_KEY` puede llegar segundos despues, cuando el programa ya hizo startEdit en la columna siguiente.
- `BBjGridEditStopEvent.getValue()` / `getOriginalText()` permiten saber si la celda cambio.

## Receta (ARE210 7013, 7330)
1. En EDIT_STOP: si `getValue()=getOriginalText()` no validar; marcar PEND=1,PF=fila,PC=col y salir. Si se proceso un valor, PEND=0.
2. Callback `ON_GRID_ENTER_KEY`: si `isEditing()=1` ignorar; si PEND=1 y `getSelectedRow()=PF`, atender el "Enter vacio" (repetir dato de la fila de arriba, etc.); si no, abrir la celda seleccionada con startEdit.
3. Limpiar PEND en clic de celda y de row header.

## Otros hallazgos de la misma sesion
- Row header (`getRowHeader()`, BBjGridHeaderFacade) acepta `ON_GRID_MOUSE_DOWN` y `setToolTipText`, pero NO `ON_GRID_KEYPRESS` (ERROR=17). Supr se atiende en la grilla principal.
- Seleccion de fila para borrar: header ON_GRID_MOUSE_DOWN + `setSelectedRow(fila)` (patron SIMON de ADQ130).
- Ocultar una columna sin correr indices: `setColumnWidth(0,0)`; mostrar la secuencia en el row header.
- Tooltip por columna: `BBjGrid.setToolTipText(col,texto)` (BBj 9.00+).
- `FOCO_CELDA` tras cerrar una ayuda: llamar `Grid!.focus()` antes de `setSelectedCell`/`startEdit`, si no la celda queda seleccionada sin editar.
- .arc: `JUSTIFICATION` validos 8192/16384/32768 (1 o 2 dan ERROR=17 Invalid alignment al crear la ventana).
- En el Mac, `FONT "Microsoft Sans Serif" 11, Bold` del .arc no se ve en negrita; forzar con `SysGui!.makeFont("Sans Serif",11,SysGui!.BOLD)`.
- Metodo de diagnostico: subrutina temporal que acumula eventos con `java.lang.System.currentTimeMillis()` y reescribe un archivo (ERASE/STRING/WRITE RECORD), solo en la copia local.
