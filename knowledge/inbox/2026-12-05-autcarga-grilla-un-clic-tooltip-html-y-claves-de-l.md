---
titulo: AUTCARGA grilla un clic tooltip HTML y claves de lote
fecha: 2026-12-05
estado: pendiente de revision
---

## Contexto
Sesion 2026-12-05: inventario de paso por vendedor. Programas: AUTCARGA.bbj (nueva pantalla grafica de aceptacion de carga), PRO430 (regenera saldos por lote), ACTDPD (lista de venta en metacaracter), ACT110, PRO220, PRO440, GENSALPROEANA.LH. Todo lo marcado "probado en servidor" se probo en BBj 22.14 en la empresa de pruebas del cliente y luego en produccion.

## Aprendizaje

### 1. Grilla: marcar con UN clic (probado en servidor)
- `Grid!.setCallback(Grid!.ON_GRID_MOUSE_UP,"CLIC_FILA")`; en la rutina `ev!=BBjAPI().getLastEvent()` y `FILA=ev!.getRow()` (BBjGridMouseUpEvent hereda getRow/getColumn de BBjGridCellEvent).
- La casilla debe quedar NO editable (`setCellEditable(fila,0,0)`, `setGridEditable(0)`); si es editable, el clic la cambia dos veces (la grilla y la rutina).
- Validar `FILA<0 OR FILA>=N` (clic fuera de las filas con datos).
- Reemplaza el doble clic (ON_GRID_DOUBLE_CLICK) y ON_GRID_CHECK_ON/OFF, que para usuarios mayores eran dificiles.

### 2. Encabezado de grilla con "marcar todas" (probado en servidor)
- `Header!=Grid!.getColumnHeader()` (requiere que la grilla tenga id de encabezado: en el .arc `COLUMNHEAD 34, 7004`).
- `Header!.setCallback(Header!.ON_GRID_MOUSE_UP,"CLIC_TODAS")` y en la rutina `ev!.getColumn()` indica la columna clicada.
- La doc no muestra casilla de check en el encabezado (BBjGridHeader solo tiene GRID_STYLE_BUTTON_UP/DOWN): se usa texto `Header!.setCellText(0,"[X] Todas")` / `"[  ] Todas"` y se recalcula tras cada clic de fila.
- `Header!.setToolTipText(col,texto)` funciona.

### 3. Tooltip por celda y en HTML (probado en servidor)
- `Grid!.setToolTipText(fila,col,texto)` (doc: BBj 9.00+).
- El texto acepta HTML aunque la doc no lo diga: `"<html><font size='5'><b>Movimiento:</b> ...<br><b>Documento:</b> ...</font></html>"` se ve con letra grande, negrita y varias lineas. Usar comillas simples dentro del string BBj.
- No hay metodo documentado para fuente, color o demora del tooltip; HTML es la via.

### 4. Pantalla simple para usuarios mayores (decision confirmada por el usuario)
- Maximo 3 botones grandes con icono y texto (`addMenuButton(id,x,4,280,56,texto)`, fuente 14 BOLD, `setImage` con ACEPTAR.bmp / BORRAR.bmp / SALIR.bmp).
- Un boton que cambia de funcion segun la vista: `menuButton1!.setText("QUITAR"); menuButton1!.setImage(img!)` en tiempo de ejecucion (probado).
- Boton principal sin nada marcado ofrece "acepta TODO?" en vez de botones Marcar/Desmarcar todo.
- Aviso grande de estado: STATICTEXT fuente 15 Bold con `static!.setBackColor(amarillo/verde)` (probado).
- Grillas con fuente 14 y `GRIDROWDEFAULTHEIGHT 34` en el .arc; dejar solo las columnas clave y mover el detalle al tooltip HTML.
- Mensajes MSGBOX cortos ("Listo. Ya puede vender").

### 5. Regeneradores deben armar la misma clave que los programas en linea (probado en servidor)
- PRO430 (regenera PROEANA) armaba el lote con la clave del documento `A$[1](1,16)+A$[1](25,11)+A$[2]`; PRO220 (9086), ACTRVT y GENSALPROEANA.LH usan el campo 5 de PROGREC como lote. Resultado: despues de regenerar, el siguiente traspaso recalculaba el lote de origen y la carga anterior se contaba dos veces (PRO440 mostraba 47 en vez de 27).
- Arreglo: PRO430 5842-5844 usa el campo 5 si mide 46 y es de la misma bodega; si no, la clave del documento.
- Regla general: un programa que "recalcula" o "regenera" saldos debe usar exactamente la misma clave que los programas que mueven el saldo en linea. Comparar claves antes de culpar al programa en linea.

### 6. Comparacion de claves de distinto largo nunca calza
- ACT110 19900 (RESTAUNI) compara 43 caracteres contra una clave de orden de 34: nunca coincide y la rutina nunca resta. Al revisar comparaciones de strings, contar los largos de ambos lados.

### 7. Antes de diagnosticar un resultado de prueba, verificar que la copia probada sea la nueva
- Un resultado erroneo (47 en vez de 27) se debio a que en el ambiente de prueba seguia la version antigua de PRO430. Comparar tamano/lineas clave de cada archivo modificado en el ambiente de prueba antes de buscar errores en la logica.

### 8. Insertar una linea con script: verificar posicion
- Un script que inserto una linea REM en la posicion de la linea siguiente dejo `1087` despues de `1088`; `check_bbj_numbering.py` lo detecto. Siempre correr el verificador despues de editar con scripts.

## Evidencia
- AUTCARGA.bbj: 0027-0028, 1012-1013, 1089-1090, 1110-1116, 1185, 2000-2050, 2350-2395, 9455-9487, 19195; autcarga.arc (GRID 300/400, COLUMNHEAD, GRIDROWDEFAULTHEIGHT 34).
- PRO430 5840-5844; PRO220 9086; ACT110 19900-19930; ACTDPD 7470-7475, 17182-17190, 17300-17350.

## Estado
Puntos 1, 2, 3, 4, 5 y 7: probado en servidor (BBj 22.14). Punto 6: analisis de codigo, sin prueba aislada. Punto 8: observado en la sesion.

## Donde deberia ir
- 1, 2, 3: knowledge/verified-capabilities.md y references/version-compatibility.md (ON_GRID_MOUSE_UP, getColumnHeader + ON_GRID_MOUSE_UP, setToolTipText por celda con HTML).
- 4: references/ui-patterns.md (nueva seccion "Pantalla simple para usuarios mayores").
- 5: references/business-logic-patterns.md (regeneradores y claves de lote).
- 6, 8: references/bbj-pitfalls.md.
- 7: knowledge/user-conventions.md o workflows/verify-numbering-and-copies.md.
