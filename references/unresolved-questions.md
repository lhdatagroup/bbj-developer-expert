# Unresolved Questions

Preguntas tecnicas abiertas y contradicciones pendientes.

## Registro
| Tema | Pregunta | Impacto | Evidencia faltante | Estado |
|---|---|---|---|---|
| Inventario de programas BBj completos | Que modulos seran referencia primaria? | Alto | Listado oficial del usuario | pendiente |
| Matriz exacta de versiones BBj en cada sistema | Cambian capacidades entre ambientes? | Alto | Confirmacion del usuario | pendiente |
| Formatos maestros en documentos Word | Que layouts son fuente oficial para cada modulo? | Alto | Version legible de .doc/.docx (tabla de campos, key, largos, offsets) | pendiente |
| Variable sin asignar | Una variable numerica nunca asignada da error 11 (nota de PRO240) o vale 0 sin error (documentacion; error 63 solo con `SETOPTS` byte 1 `$80$`)? | Medio: cambia como se diagnostica un log cortado | Log real con el numero de error. Indicio: los programas graficos ejecutan `SETOPTS $08$` al arrancar (bit `$80$` apagado), asi que alli no deberia haber error por variable sin asignar | pendiente |
