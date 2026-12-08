# Unresolved Questions

Preguntas tecnicas abiertas y contradicciones pendientes.

## Registro
| Tema | Pregunta | Impacto | Evidencia faltante | Estado |
|---|---|---|---|---|
| Inventario de programas BBj completos | Que modulos seran referencia primaria? | Alto | Listado oficial del usuario | pendiente |
| Matriz exacta de versiones BBj en cada sistema | Cambian capacidades entre ambientes? | Alto | Confirmacion del usuario | pendiente |
| Formatos maestros en documentos Word | Que layouts son fuente oficial para cada modulo? | Alto | Version legible de .doc/.docx (tabla de campos, key, largos, offsets) | pendiente |
| Variable sin asignar | Una variable numerica nunca asignada da error 11 (nota de PRO240) o vale 0 sin error (documentacion; error 63 solo con `SETOPTS` byte 1 `$80$`)? | Medio: cambia como se diagnostica un log cortado | Log real con el numero de error en el servidor. 26.03 local: vale 0 sin error, con y sin `SETOPTS $08$` | pendiente en 22.14 (26.03 local: vale 0) |
| Grilla ordenada | `BBjGridMouseUpEvent.getRow()` devuelve la fila de **vista** o de **modelo**? La doc dice que los metodos de la grilla usan modelo, pero no lo aclara para el evento; [prod] AUTCARGA vio que la fila no coincide con el arreglo despues de ordenar | Medio: decide si basta `getRowModelIndexFromViewIndex` | Prueba en servidor: ordenar, clic, comparar `getCellText(getRow(),c)` con lo que se ve | pendiente |
| Subcadena de expresion | La doc dice que en BBj se puede cortar cualquier expresion string (`FID(1)(1,1)`), pero `(A$+FILL(6))(1,6)` dio error 20 en [prod] | Bajo: se usa variable intermedia | - | resuelta: en 26.03 local `FID(0)(1,1)` funciona y `(A$)(1,1)` y `(A$+FILL(6))(1,6)` dan error 20 al compilar; coincide con [prod]. Regla en bbj-language.md seccion 8 |
| Lista de salto en `INPUT` | La lista `(""=linea,LEN=0,6)` de PRO240 no funciono en ACT150/ACT155: la causa fue el `LEN=`, mayusculas, o el salto a una linea que no era el `INPUT`? | Bajo | Repetir la prueba con la lista minima | pendiente |
| Trim con `POS` | La nota "con `A$` todo espacios da error 47" en `A$(1,POS(" "<>A$,-1))` choca con la doc: largo 0 es valido (`A$(1,0)` = "") | Bajo | - | resuelta en 26.03 local: da "" sin error 47; nota corregida en bbj-language.md seccion 8 |
| Juego de caracteres del servidor | La JVM 17 del cliente usa UTF-8 o ISO-8859-1/Windows-1252? Cambia el largo en bytes de la enie y tildes | Medio: campos de largo fijo, claves y cortes con acentos | `PRINT INFO(1,2),INFO(1,3)` en el servidor (en el Mac 26.03 da UTF-8/UTF-8, no sirve para el servidor) | pendiente |
| `bbjcpl` en el servidor | Esta disponible el compilador `bbjcpl` para revisar sintaxis (`-N`) antes de probar? | Bajo: ahorraria pruebas | Confirmar si tambien esta en el servidor | resuelta para el Mac: `bbjcpl` 26.03 en `/Applications/bbx/bin`, en uso en verify-numbering-and-copies.md |
