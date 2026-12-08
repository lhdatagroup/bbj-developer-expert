# Unresolved Questions

Preguntas tecnicas abiertas y contradicciones pendientes.

## Registro
| Tema | Pregunta | Impacto | Evidencia faltante | Estado |
|---|---|---|---|---|
| Inventario de programas BBj completos | Que modulos seran referencia primaria? | Alto | Listado oficial del usuario | pendiente |
| Matriz exacta de versiones BBj en cada sistema | Cambian capacidades entre ambientes? | Alto | Confirmacion del usuario | pendiente |
| Formatos maestros en documentos Word | Que layouts son fuente oficial para cada modulo? | Alto | Version legible de .doc/.docx (tabla de campos, key, largos, offsets) | pendiente |
| Variable sin asignar | Una variable numerica nunca asignada da error 11 (nota de PRO240) o vale 0 sin error (documentacion; error 63 solo con `SETOPTS` byte 1 `$80$`)? | Medio: cambia como se diagnostica un log cortado | Log real con el numero de error. Indicio: los programas graficos ejecutan `SETOPTS $08$` al arrancar (bit `$80$` apagado), asi que alli no deberia haber error por variable sin asignar | pendiente |
| Grilla ordenada | `BBjGridMouseUpEvent.getRow()` devuelve la fila de **vista** o de **modelo**? La doc dice que los metodos de la grilla usan modelo, pero no lo aclara para el evento; [prod] AUTCARGA vio que la fila no coincide con el arreglo despues de ordenar | Medio: decide si basta `getRowModelIndexFromViewIndex` | Prueba en servidor: ordenar, clic, comparar `getCellText(getRow(),c)` con lo que se ve | pendiente |
| Subcadena de expresion | La doc dice que en BBj se puede cortar cualquier expresion string (`FID(1)(1,1)`), pero `(A$+FILL(6))(1,6)` dio error 20 en [prod] | Bajo: se usa variable intermedia | Probar `FID(0)(1,1)` y `(A$)(1,1)` en el servidor | pendiente |
| Lista de salto en `INPUT` | La lista `(""=linea,LEN=0,6)` de PRO240 no funciono en ACT150/ACT155: la causa fue el `LEN=`, mayusculas, o el salto a una linea que no era el `INPUT`? | Bajo | Repetir la prueba con la lista minima | pendiente |
| Trim con `POS` | La nota "con `A$` todo espacios da error 47" en `A$(1,POS(" "<>A$,-1))` choca con la doc: largo 0 es valido (`A$(1,0)` = "") | Bajo | Probar `A$="   "; A$=A$(1,POS(" "<>A$,-1))` | pendiente |
| Juego de caracteres del servidor | La JVM 17 del cliente usa UTF-8 o ISO-8859-1/Windows-1252? Cambia el largo en bytes de la enie y tildes | Medio: campos de largo fijo, claves y cortes con acentos | `PRINT INFO(1,2),INFO(1,3)` en el servidor | pendiente |
| `bbjcpl` en el servidor | Esta disponible el compilador `bbjcpl` para revisar sintaxis (`-N`) antes de probar? | Bajo: ahorraria pruebas | Confirmacion del usuario | pendiente |
