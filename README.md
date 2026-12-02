# bbj-developer-expert

Skill para analizar, mantener y desarrollar programas BASIS BBj (Business BASIC) con un flujo estricto **REVIEW FIRST**: primero se entiende y se propone, y solo se edita con autorizacion explicita. Funciona como skill de Claude Code (`~/.claude/skills/bbj-developer-expert`) y tambien se puede usar desde otros asistentes que lean `SKILL.md`.

Todo el contenido esta en espanol y en ASCII.

## Que hace
- Analiza programas `.bbj` y pantallas `.arc`, extrayendo patrones del codigo real del usuario sin inventar APIs, tablas ni arquitectura.
- Propone cambios (plan, riesgos, pruebas) antes de implementar y los implementa de forma minima y localizada tras la aprobacion.
- Respeta la numeracion interna de lineas BBj: la usa como referencia principal y mantiene su orden y los destinos de `GOTO`/`GOSUB`.
- Trata los campos con ayuda de maestro como cambios que dependen del `.arc`, del `.bbj` y del formato del archivo maestro.
- Convierte programas de metacaracter a grafico conservando la logica de negocio. Esta documentado el tipo "mantenedor simple"; faltan mantenedores complejos (grillas) e informes.
- Documenta la integracion con un ERP externo (compras y ventas, incluidas guias de despacho y notas de credito/debito) y las trampas frecuentes de BBj.
- Aprende de cada tarea: las notas nuevas llegan por rama de revision y nada entra a `master` sin revision humana.

## Modo REVIEW FIRST
1. Entender el requerimiento.
2. Inspeccionar archivos y dependencias.
3. Comparar contra patrones documentados.
4. Proponer cambios, riesgos y pruebas.
5. Esperar autorizacion.
6. Implementar.
7. Revisar impacto y pruebas hechas o no hechas.

## Reglas principales
- No modificar archivos sin aprobacion; editar solo la copia de trabajo (la copia en uso se lee y compara).
- Marcar "sin verificar" toda sintaxis BBj que no se haya visto funcionar en el entorno del usuario.
- Citar por numero interno de linea y verificar la numeracion con `tools/check_bbj_numbering.py` despues de cada edicion.
- No ejecutar `git commit` ni `git push` sin autorizacion (un commit para programas y otro para documentacion). Unica excepcion: `tools/save_learning.py`, que solo crea una rama `aprendizaje/*`.
- No usar `BBTranslator`/`getTranslation` (deprecado; mensajes con texto directo).
- Responder siempre en espanol. El detalle completo esta en `SKILL.md`.

## Estructura
| Ruta | Contenido |
|---|---|
| `SKILL.md` | Reglas duras, flujo principal, formato de salida e indice de la base de conocimiento |
| `workflows/` | Pasos operativos por etapa (ver abajo) |
| `references/` | Referencias tecnicas y patrones (ver abajo) |
| `knowledge/` | Catalogo de programas, patrones descubiertos, convenciones, capacidades verificadas y bitacora |
| `knowledge/inbox/` | Notas de aprendizaje pendientes de revision |
| `examples/` | Guias de captura de ejemplos por tema (logica de negocio, programas completos, base de datos, archivos, interfaces) |
| `tools/` | Herramientas de apoyo |
| `CHANGELOG.md` | Historial de versiones |

### Workflows
- `analyze-requirement.md`: checklist de analisis del requerimiento.
- `analyze-existing-program.md`: lectura de un programa existente.
- `propose-change.md`: propuesta de cambio con riesgos y pruebas.
- `implement-approved-change.md`: implementacion tras autorizacion.
- `review-changes.md`: cierre y revision de impacto.
- `verify-numbering-and-copies.md`: verificacion de numeracion y regla de dos copias.
- `convert-metacaracter-to-graphic.md`: conversion de metacaracter a grafico.
- `capture-learning.md`: captura automatica de aprendizajes a una rama de revision.

### References
- Lenguaje y estructura: `bbj-language.md`, `program-structure.md`, `coding-conventions.md`, `version-compatibility.md`, `error-handling.md`.
- Datos y archivos: `bbj-database.md`, `file-io-patterns.md`, `business-logic-patterns.md`.
- Interfaz y rutinas: `ui-patterns.md`, `reusable-routines.md`, `metacaracter-to-graphic-simple.md`.
- Integracion con ERP externo: `sales-integration-defontana.md`, `purchases-integration-defontana.md`.
- Trampas y dudas: `bbj-pitfalls.md`, `unresolved-questions.md`.

### Knowledge
- `source-program-catalog.md`: inventario de programas entregados por el usuario.
- `discovered-patterns.md`: indice de patrones y su estado.
- `user-conventions.md`: convenciones confirmadas por el usuario.
- `verified-capabilities.md`: sintaxis y capacidades vistas funcionando.
- `program-analysis-template.md`: plantilla para analizar un programa.
- `knowledge-change-log.md`: bitacora de cambios de conocimiento.

## Herramientas
- `tools/check_bbj_numbering.py <archivo.bbj> [...]`: verifica numeracion ascendente, ASCII y destinos de salto.
- `tools/save_learning.py --title T --body-file F`: crea la rama `aprendizaje/AAAA-MM-DD-slug` desde `origin/master`, hace commit solo de `knowledge/inbox/...md` y la sube. Rechaza patrones comunes de credenciales. `--no-push` deja solo el commit local.
- `tools/learning_hook.py`: hook `Stop` de Claude Code. Si la sesion uso la skill y hubo varias llamadas a herramientas, pide cerrar con la captura de aprendizaje.

## Ciclo de aprendizaje
1. Al terminar una tarea con algo nuevo (patron, trampa, convencion confirmada, correccion o sintaxis probada/rechazada) se redacta una nota con `Contexto`, `Aprendizaje`, `Evidencia`, `Estado` y `Donde deberia ir`.
2. `save_learning.py` la sube a una rama `aprendizaje/*` (no toca `master` ni la rama actual).
3. El responsable revisa la rama: incorpora la nota a `references/` o `knowledge/`, la anota en `knowledge/knowledge-change-log.md`, borra el archivo de `inbox/` y mergea; si no sirve, la descarta.

## Uso
- Claude Code: `/bbj-developer-expert` seguido del requerimiento. Indicar los archivos disponibles y si se autoriza solo analisis o tambien implementacion.
- Para activar la captura automatica, registrar `tools/learning_hook.py` como hook `Stop` en `~/.claude/settings.json`.
- Al iniciar una sesion nueva, la skill verifica una sola vez la sincronizacion del repo (`git fetch origin` y `git pull --ff-only origin master`, sin tocar un repo con cambios sin confirmar).

## Mantenimiento
- Versionar cambios en Git; versiones en `CHANGELOG.md`.
- Registrar en `knowledge/knowledge-change-log.md` cada cambio de reglas o conocimiento.
- Los repositorios con datos del cliente son privados; no subir credenciales, tokens ni URLs con secretos.
- Probar una solicitud de analisis antes de publicar cambios a la skill.
