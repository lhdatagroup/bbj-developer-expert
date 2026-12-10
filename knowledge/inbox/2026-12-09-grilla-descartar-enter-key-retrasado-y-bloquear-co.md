---
titulo: Grilla: descartar ENTER_KEY retrasado y bloquear columnas calculadas
fecha: 2026-12-09
estado: pendiente de revision
---

# Grilla: descartar el ON_GRID_ENTER_KEY que viene detras de un EDIT_STOP procesado

Complemento de la nota "Grilla: Enter en edicion llega por ON_GRID_ENTER_KEY" (ARE210 Bellavista, 2026-12-09, probado por el usuario).

Si el callback de `ON_GRID_ENTER_KEY` abre la celda seleccionada (startEdit) como "segundo Enter", al corregir una linea ya grabada la celda se reabre sola segundos despues: el ENTER_KEY retrasado es del MISMO Enter que termino la edicion.

Receta: en EDIT_STOP, cuando se procesa un valor que cambio, dejar PEND=2; en el callback de ENTER_KEY, si PEND=2 limpiarlo y salir (antes de cualquier otra accion). PEND=1 sigue marcando "celda sin cambios" para el Enter vacio. Limpiar PEND en clic de celda/row header.

Tambien: si la grilla hace `setGridEditable(1)` despues de `setCellEditable(fila,col,0)`, la celda vuelve a quedar editable (observado en ARE210); bloquear columnas con `setColumnEditable(col,0)` despues de `setGridEditable(1)` (patron CON101/BAN210).
