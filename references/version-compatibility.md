# Version Compatibility (BBj 20+)

Matriz de compatibilidad observada y verificada. Entorno de los clientes: **BBj 22.14, Linux, JVM 17**.

## Regla
- No asumir disponibilidad de una funcion BBj en todas las subversiones 20+.
- Al usar algo sacado de la documentacion, revisar su "Version History" o el texto "In BBj NN and higher" y compararlo con 22.14.
- Lo marcado "doc" esta documentado pero no probado en el servidor del usuario.

## Registro
| Caracteristica | Version minima | Disponible en 22.14 | Fuente | Estado |
|---|---|---|---|---|
| Integracion Java en BBj (`new`, metodos, `USE`) | antigua | si | doc + programas del usuario | probado en servidor |
| `DECLARE` (tipo fijo de variable) | 6.00 | si | doc DECLARE Verb | doc |
| Sufijo `@` = objeto en el cliente (ClientObject) | 8.00 | si | doc DECLARE Verb | probado (`java.awt.Desktop@`, MAE330) |
| `PROCESS_EVENTS ,ERR=` | 5.00 | si | doc PROCESS_EVENTS | doc |
| `PROCESS_EVENTS ,TIM=` | 17.00 | si | doc PROCESS_EVENTS | doc |
| `DATE`/`JUL` con `MODE="CLIENT"` o `"SERVER"` | 12.00 | si | doc DATE/JUL - BBj | doc |
| Formato `%t` (milisegundos) en `DATE` | 18.00 | si | doc DATE - BBj | doc |
| `TCB(n,nivel)` con nivel de llamada | 17.00 | si | doc TCB - BBj | doc |
| `ENTER`/`CALL` rechazan la misma variable dos veces (error 36) | 16.00 | si (regla activa) | doc ENTER/CALL - BBj | doc |
| `!COMPAT` `ALLOW_DUPLICATE_ENTER_VARS` / `ALLOW_DUPLICATE_CALL_VARS` | 17.00 | si | doc ENTER/CALL - BBj | doc |
| `CVS(s$,n,chars)` con caracter a quitar | 19.00 (varios caracteres: 19.10) | si | doc CVS - BBj | doc |
| `!COMPAT` `ALLOW_DECIMAL_COMMA` (coma decimal en `NUM`/`INPUT`) | 19.00 | si | doc NUM - BBj | doc |
| Evento `ON_CELL_SELECTION_CHANGE` | 19.20 | si | doc CALLBACK Verb | doc |
| Evento `ON_CHECK_CHANGE` | 23.00 | **no** (usar `ON_CHECK_ON`/`ON_CHECK_OFF`) | doc CALLBACK Verb | doc |
| `%a` (am/pm local) en `DATE` | 24.00 | **no** | doc DATE - BBj | doc |
| Prefijo `!!` para cargar programas desde un JAR | 25.00 | **no** | doc CALL/USE | doc |
| `setCallback(evento, objetoJava, metodo)` con cualquier objeto Java | 25.03 | **no** (solo etiqueta o CustomObject) | doc BBjControl::setCallback | doc |
| `setAllColumnsUserSortable(1)` en grilla | - | si | servidor del usuario | probado en servidor |
| `Grid!.setToolTipText(fila,col,texto)` (tooltip por celda, acepta HTML) | 9.00 | si | doc BBjGrid + AUTCARGA | probado en servidor |
| `getColumnHeader()` + `ON_GRID_MOUSE_UP` en el encabezado | - | si | AUTCARGA | probado en servidor |
| `ON_GRID_MOUSE_UP` en filas con `getRow()` | - | si | AUTCARGA | probado en servidor |
