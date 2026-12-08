# User Conventions

Registrar solo convenciones confirmadas por el usuario o con evidencia suficiente.

## Convenciones confirmadas
| Convencion | Estado | Evidencia | Fuente |
|---|---|---|---|
| REVIEW FIRST antes de implementar | confirmada | Requisito explicito del usuario | Conversacion |
| En BBj con lineas numeradas, usar numeracion interna como referencia principal y conservar orden/correlacion | confirmada | Requisito explicito del usuario | Conversacion |
| Para cambios de campos con ayuda de maestro, analizar .arc + .bbj + formato/layout del archivo antes de proponer implementacion | confirmada | Requisito explicito del usuario | Conversacion |

| Editar solo la copia de trabajo; la copia en uso solo se lee y compara | confirmada | Regla permanente del usuario | Conversacion |
| `git commit` y `git push` solo cuando el usuario lo pide; un commit para programas y otro para documentacion | confirmada | Practica constante del usuario | Conversacion |
| No poner `ERR=` al final de un `CALL` a un programa ajeno | confirmada | El usuario lo quito de `CALL "GDIGVE"` | Conversacion |
| Textos propios en ASCII; archivos `.bbj` ASCII con fin de linea LF | confirmada | Regla del usuario | Conversacion |
| Los repositorios con datos del cliente son privados y deben seguir siendolo | confirmada | Regla del usuario | Conversacion |
| Documentar cada cambio en una bitacora del proyecto, marcando lo "sin verificar" | confirmada | Practica constante | Conversacion |
| No usar `BBTranslator`/`getTranslation`: deprecado y no funciona en ningun sistema BBj de la empresa; mensajes con texto directo | confirmada | Dicho por el usuario (2026-11-26) | Conversacion |
| Conversion metacaracter a grafico: editar solo `pgms/` (copia de `metacaracter/pgms/`), crear `brc/esp/x.arc`, conservar la logica y seguir el patron visual de un programa grafico de referencia | confirmada | Requerimiento del usuario (MAE330) | Conversacion |
| En el `.arc` las etiquetas llevan solo el nombre del campo, sin numeros ("1.", "2.") | confirmada | Pedido del usuario | Conversacion |
| En un mantenedor, el ultimo campo (y cualquier campo si el registro ya existe) llama a la rutina de grabar al dar Enter | confirmada | Pedido del usuario | Conversacion |
| Usar la misma ayuda (GZOOM/GZOOMLH/GZOOM2) que usa el programa original | confirmada | Pedido del usuario | Conversacion |
| Botones de acciones extra (copiar, actualizar) con icono `.bmp` propio (`COPIAR.bmp`, `ACTUALIZA.bmp`) | confirmada | Pedido del usuario | Conversacion |
| Rutas de prueba en PC local dentro de un programa (p. ej. una ruta de maestros con unidad y carpeta fijas) se dejan como estan | confirmada | Respuesta del usuario | Conversacion |
| El Excel de un programa convertido se genera con el patron GEXCEL del programa de referencia (temporal MKEYED + `GEXCEL.bbj`), no con texto y tabulaciones; se cierra el PRN antes de generar y se abre el Excel al terminar | confirmada | Pedido del usuario, probado en servidor | Conversacion |
| En pantallas graficas un codigo inexistente se crea directo (llamando al programa de alta del maestro); no se agrega boton "Crear" ni se usa una tecla F2 | confirmada | Respuesta del usuario (MAE340) | Conversacion |
| Al convertir, se corrigen los defectos del original (saltos rotos, rotulos y ortografia), avisando en la propuesta; los datos y formatos de archivo no se tocan | confirmada | Respuesta del usuario (MAE340) | Conversacion |
| Si el programa convertido no tenia Excel, se agrega con el patron GEXCEL para llevar consistencia | confirmada | Respuesta del usuario (MAE340) | Conversacion |
| Un mantenedor sin periodo no lleva combo de periodo en la pantalla | confirmada | Respuesta del usuario (MAE340) | Conversacion |
| Ante un fallo de pantalla BBj, probar primero el salto minimo (p. ej. `GOTO` directo a la linea del INPUT) antes de reescribir o poner logs a ciegas | confirmada | Arreglo manual del usuario en ACT150.bbj/ACT155.bbj (2026-11) | Conversacion |
| Una pregunta del usuario no es una orden de editar: explicar la causa y esperar | confirmada | Correccion del usuario (2026-11-29) | Conversacion |
| Al recibir archivos nuevos del usuario, hacer un commit con el original ANTES de editar | confirmada | Regla del usuario (2026-11-28) | Conversacion |
| Citar el nombre completo del programa, con o sin extension: `ACT150` y `ACT150.bbj` son programas distintos | confirmada | Regla del usuario (2026-11-28) | Conversacion |
| Commits sin linea Co-Authored-By de Claude; en el repo Node compartido, mensaje en una linea con emoji, sin dos puntos, parentesis ni asteriscos | confirmada | Regla del usuario (2026-11) | Conversacion |
| Nunca abrir ni tocar el `.env` de un proyecto Node | confirmada | Regla del usuario (2026-11) | Conversacion |
| Pantallas para usuarios mayores: maximo 3 botones grandes con icono, marcar con un clic, letra grande y detalle en tooltip HTML (ver references/ui-patterns.md) | confirmada | Decision del usuario en AUTCARGA (2026-12-05) | Conversacion |
| Siempre proponer y esperar el "si" antes de editar, aunque el pedido sea directo ("corrige X"); aplica tambien a la propia skill | confirmada | Decision del usuario (2026-12-08, auditoria A3) | Conversacion |

## Convenciones pendientes de confirmar
| Tema | Hipotesis | Que falta confirmar |
|---|---|---|
| Nomenclatura de variables BBj | pendiente | Mas programas de referencia |
