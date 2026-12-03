# Knowledge Change Log

Bitacora de actualizaciones de la skill y su base de conocimiento.

## Entradas
| Fecha | Archivo | Cambio | Motivo | Fuente/Programa | Aprobado por usuario |
|---|---|---|---|---|---|
| 2026-11-02 | Estructura inicial de skill | Creacion de base bbj-developer-expert | Inicializacion | Requerimiento del usuario | si |
| 2026-11-02 | SKILL.md, references/program-structure.md, knowledge/user-conventions.md | Regla de numeracion interna BBj como referencia principal y preservacion de correlacion | Solicitud explicita del usuario | Conversacion | si |
| 2026-11-02 | workflows/implement-approved-change.md, workflows/review-changes.md | Mini-checklist obligatoria para validar orden/correlacion de lineas BBj y referencias GOTO/GOSUB | Solicitud explicita del usuario | Conversacion | si |
| 2026-11-02 | SKILL.md, workflows/analyze-existing-program.md, workflows/propose-change.md, references/ui-patterns.md, references/bbj-database.md, knowledge/user-conventions.md, references/unresolved-questions.md | Regla especial para campos con ayuda de maestro (GZOOM) y requisito de layout de archivo legible | Solicitud explicita del usuario | Conversacion | si |
| 2026-11-26 | references/bbj-language.md, ui-patterns.md, file-io-patterns.md, error-handling.md | Reglas BBj, patrones de pantallas graficas, archivo local con upsert y tabla de errores vistos | Proyecto de compras con un ERP externo, probado en produccion | CON214, defcomp, ADQ160 | si |
| 2026-11-26 | references/purchases-integration-defontana.md, sales-integration-defontana.md, bbj-pitfalls.md | Documentos de integracion de compras y ventas (sin credenciales ni URL) y trampas de BBj | Conocimiento acumulado en la copia local de la skill | Proyecto del usuario | si |
| 2026-11-26 | tools/check_bbj_numbering.py, workflows/verify-numbering-and-copies.md | Verificador de numeracion y regla de dos copias | Evito errores repetidos de numeracion y de saltos | Proyecto de compras | si |
| 2026-11-26 | knowledge/user-conventions.md, source-program-catalog.md, discovered-patterns.md, verified-capabilities.md, SKILL.md, README.md | Convenciones confirmadas, catalogo, patrones y capacidades verificadas | Cierre del proyecto de compras | Proyecto de compras | si |
| 2026-11-26 | workflows/convert-metacaracter-to-graphic.md, references/metacaracter-to-graphic-simple.md, SKILL.md, README.md, CHANGELOG.md | Flujo y receta para convertir metacaracter a grafico (mantenedor simple) | Primera conversion hecha: MAE330 (primer cliente) (sin probar en servidor) | Conversacion, MAE330 y MAE420 | si |
| 2026-11-26 | knowledge/user-conventions.md, source-program-catalog.md, discovered-patterns.md, verified-capabilities.md | Convenciones (sin Translator, etiquetas sin numeros, grabar al Enter...), catalogo, patrones y capacidades sin verificar | Decisiones del usuario durante la conversion de MAE330 | Conversacion | si |
| 2026-11-26 | references/metacaracter-to-graphic-simple.md, knowledge/discovered-patterns.md, verified-capabilities.md, source-program-catalog.md | Lo que estaba "sin verificar" pasa a probado en servidor | El usuario probo MAE330 en el servidor y todo funciona OK | Conversacion | si |
| 2026-11-26 | references/metacaracter-to-graphic-simple.md, CHANGELOG.md, knowledge/discovered-patterns.md, verified-capabilities.md, user-conventions.md | Patron de Excel con GEXCEL.bbj (temporal, GEXCEL, apertura) y trampas asociadas | El usuario pidio rehacer el Excel de MAE330 con la logica de un programa de referencia y lo probo en el servidor | Conversacion, MAE330 | si |
| 2026-11-26 | references/metacaracter-to-graphic-simple.md, knowledge/discovered-patterns.md, source-program-catalog.md, user-conventions.md, CHANGELOG.md | Decisiones de la 2da conversion (MAE340): sin periodo, codigo inexistente = alta directa, corregir defectos del original, Excel nuevo, CAPTURA sin perder decimales | Respuestas del usuario a la propuesta de MAE340 | Conversacion, MAE340 | si |
| 2026-11-30 | references/bbj-pitfalls.md, references/sales-integration-defontana.md, knowledge/user-conventions.md, verified-capabilities.md, discovered-patterns.md | Lecciones de INPUT/F1 y saltos, claves y archivos de observaciones y referencias, codigos validos de Defontana y reglas de trabajo | Proyecto de facturacion por observacion y referencias (PRO240.bbj, ACT150.bbj, ACT155.bbj, integracion.bbj, Node) | Conversacion y pruebas del usuario | si |
| 2026-11-30 | knowledge/verified-capabilities.md, workflows/capture-learning.md, knowledge/inbox/ | Se incorpora la nota "Hook Stop en Windows" (hook probado, rama ya unida por PR) y se borra del inbox | Revision de la nota pendiente | Nota del inbox 2026-11-27 | si |
| 2026-12-02 | references/sales-integration-defontana.md, bbj-pitfalls.md, reusable-routines.md, knowledge/verified-capabilities.md | Se integran 14 notas del buzon sobre guias de despacho, notas de credito y debito y pruebas aisladas, redactadas por funcion y sin nombres de programas | Revision del buzon, grupo 1 (integracion con el ERP) | Notas de aprendizaje 2026-11-30 y 2026-12-02 | en revision |

## Regla
No reemplazar conocimiento previo sin registrar motivo y evidencia.
