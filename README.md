<div align="center">

# bbj-developer-expert

**Skill para analizar, mantener y desarrollar programas BASIS BBj (Business BASIC)**
con un flujo estricto **REVIEW FIRST**: primero se entiende y se propone, y solo se edita con autorizacion explicita.

![BBj](https://img.shields.io/badge/BASIS-BBj-1f6feb?style=for-the-badge)
![Modo](https://img.shields.io/badge/modo-REVIEW%20FIRST-d29922?style=for-the-badge)
![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-8957e5?style=for-the-badge)
![Idioma](https://img.shields.io/badge/idioma-espa%C3%B1ol%20(ASCII)-2da44e?style=for-the-badge)

[Que hace](#que-hace) | [REVIEW FIRST](#modo-review-first) | [Reglas](#reglas-principales) | [Estructura](#estructura) | [Herramientas](#herramientas) | [Aprendizaje](#ciclo-de-aprendizaje) | [Uso](#uso)

</div>

---

Funciona como skill de Claude Code. La carpeta real es `.bob/skills/bbj-developer-expert` dentro del espacio de trabajo y `~/.claude/skills/bbj-developer-expert` es un enlace a ella; tambien se puede usar desde otros asistentes que lean `SKILL.md`. Todo el contenido esta en espanol y en ASCII.

## Que hace

| | Capacidad |
|---|---|
| **Analizar** | Programas `.bbj` y pantallas `.arc`, extrayendo patrones del codigo real del usuario sin inventar APIs, tablas ni arquitectura. |
| **Proponer** | Plan, riesgos y pruebas antes de implementar. Implementa de forma minima y localizada solo tras la aprobacion. |
| **Numeracion** | Usa la numeracion interna de lineas BBj como referencia principal y mantiene su orden y los destinos de `GOTO`/`GOSUB`. |
| **Ayudas de maestro** | Trata los campos con ayuda como cambios que dependen del `.arc`, del `.bbj` y del formato del archivo maestro. |
| **Convertir** | Pasa programas de metacaracter a grafico conservando la logica de negocio. Documentado el tipo "mantenedor simple"; faltan mantenedores complejos (grillas) e informes. |
| **Integrar** | Documenta la integracion con un ERP externo (compras y ventas, incluidas guias de despacho y notas de credito/debito) y las trampas frecuentes de BBj. |
| **Aprender** | Cada tarea puede dejar una nota nueva. Llega por rama de revision y nada entra a `master` sin revision humana. |

## Modo REVIEW FIRST

```
  1 Entender  ->  2 Inspeccionar  ->  3 Comparar  ->  4 Proponer
                                                          |
                                                          v
  7 Revisar   <-  6 Implementar   <-  5 ESPERAR AUTORIZACION
```

| Paso | Que se hace |
|---|---|
| 1. Entender | Resumir el requerimiento y los criterios funcionales. |
| 2. Inspeccionar | Revisar archivos disponibles, dependencias y huecos de informacion. |
| 3. Comparar | Mapear el comportamiento actual contra los patrones documentados. |
| 4. Proponer | Cambios concretos, riesgos y pruebas. |
| 5. Esperar | Sin aprobacion explicita no se edita nada. |
| 6. Implementar | Cambios minimos y localizados. |
| 7. Revisar | Impacto y pruebas hechas o no hechas. |

## Reglas principales

> **No modificar archivos sin aprobacion.** Editar solo la copia de trabajo; la copia en uso se lee y compara.

- **Sin verificar:** toda sintaxis BBj que no se haya visto funcionar en el entorno del usuario se marca asi.
- **Numeracion:** citar por numero interno de linea y verificar con `tools/check_bbj_numbering.py` despues de cada edicion.
- **Git:** no ejecutar `git commit` ni `git push` sin autorizacion (un commit para programas y otro para documentacion). Unica excepcion: `tools/save_learning.py`, que solo crea una rama `aprendizaje/*`.
- **Traducciones:** no usar `BBTranslator`/`getTranslation` (deprecado; mensajes con texto directo).
- **Idioma:** responder siempre en espanol.

El detalle completo esta en [`SKILL.md`](SKILL.md).

## Estructura

| Ruta | Contenido |
|---|---|
| [`SKILL.md`](SKILL.md) | Reglas duras, flujo principal, formato de salida e indice de la base de conocimiento |
| [`workflows/`](workflows) | Pasos operativos por etapa |
| [`references/`](references) | Referencias tecnicas y patrones |
| [`knowledge/`](knowledge) | Catalogo de programas, patrones descubiertos, convenciones, capacidades verificadas y bitacora |
| [`knowledge/inbox/`](knowledge/inbox) | Notas de aprendizaje pendientes de revision |
| [`examples/`](examples) | Guias de captura de ejemplos por tema (logica de negocio, programas completos, base de datos, archivos, interfaces) |
| [`tools/`](tools) | Herramientas de apoyo |
| [`CHANGELOG.md`](CHANGELOG.md) | Historial de versiones |

<details>
<summary><b>Workflows</b></summary>

- `analyze-requirement.md`: checklist de analisis del requerimiento.
- `analyze-existing-program.md`: lectura de un programa existente.
- `propose-change.md`: propuesta de cambio con riesgos y pruebas.
- `implement-approved-change.md`: implementacion tras autorizacion.
- `review-changes.md`: cierre y revision de impacto.
- `verify-numbering-and-copies.md`: verificacion de numeracion y regla de dos copias.
- `convert-metacaracter-to-graphic.md`: conversion de metacaracter a grafico.
- `capture-learning.md`: captura automatica de aprendizajes a una rama de revision.

</details>

<details>
<summary><b>References</b></summary>

- **Lenguaje y estructura:** `bbj-language.md`, `bbj-error-codes.md`, `bbj-official-docs.md`, `program-structure.md`, `coding-conventions.md`, `version-compatibility.md`, `error-handling.md`.
- **Datos y archivos:** `bbj-database.md`, `file-io-patterns.md`, `business-logic-patterns.md`.
- **Interfaz y rutinas:** `ui-patterns.md`, `reusable-routines.md`, `metacaracter-to-graphic-simple.md`.
- **Integracion con ERP externo:** `sales-integration-defontana.md`, `purchases-integration-defontana.md`.
- **Trampas y dudas:** `bbj-pitfalls.md`, `unresolved-questions.md`.

</details>

<details>
<summary><b>Knowledge</b></summary>

- `source-program-catalog.md`: inventario de programas entregados por el usuario.
- `discovered-patterns.md`: indice de patrones y su estado.
- `user-conventions.md`: convenciones confirmadas por el usuario.
- `verified-capabilities.md`: sintaxis y capacidades vistas funcionando.
- `program-analysis-template.md`: plantilla para analizar un programa.
- `knowledge-change-log.md`: bitacora de cambios de conocimiento.

</details>

## Herramientas

| Herramienta | Para que sirve |
|---|---|
| `tools/check_bbj_numbering.py <archivo.bbj> [...]` | Verifica numeracion ascendente, ASCII y destinos de salto. |
| `tools/save_learning.py --title T --body-file F` | Crea la rama `aprendizaje/AAAA-MM-DD-slug` desde `origin/master`, hace commit solo de `knowledge/inbox/...md` y la sube. Rechaza patrones comunes de credenciales. `--no-push` deja solo el commit local. |
| `tools/bbj_doc.py buscar <texto>` / `tools/bbj_doc.py pagina <ruta>` | Busca en el indice de la documentacion oficial BASIS y muestra una pagina como texto, con su URL. |
| `tools/learning_hook.py` | Hook `Stop` de Claude Code. Si la sesion uso la skill y hubo varias llamadas a herramientas, pide cerrar con la captura de aprendizaje. |

## Ciclo de aprendizaje

```
  tarea con algo nuevo --> nota (inbox) --> rama aprendizaje/* --> revision humana --> master
```

1. Al terminar una tarea con algo nuevo (patron, trampa, convencion confirmada, correccion o sintaxis probada/rechazada) se redacta una nota con `Contexto`, `Aprendizaje`, `Evidencia`, `Estado` y `Donde deberia ir`.
2. `save_learning.py` la sube a una rama `aprendizaje/*` (no toca `master` ni la rama actual).
3. El responsable revisa la rama: incorpora la nota a `references/` o `knowledge/`, la anota en `knowledge/knowledge-change-log.md`, borra el archivo de `inbox/` y mergea; si no sirve, la descarta.

## Uso

- **Claude Code:** `/bbj-developer-expert` seguido del requerimiento. Indicar los archivos disponibles y si se autoriza solo analisis o tambien implementacion.
- **Captura automatica:** registrar `tools/learning_hook.py` como hook `Stop` en `~/.claude/settings.json`.
- **Sesion nueva:** la skill sincroniza una sola vez **su propio repositorio** (`git fetch origin` y `git pull --ff-only origin master`, sin tocar un repo con cambios sin confirmar). El repositorio del proyecto BBj no se sincroniza solo. Detalle en `SKILL.md`, seccion "Sincronizar la skill al iniciar".

## Mantenimiento

- Versionar cambios en Git; versiones en `CHANGELOG.md`.
- Registrar en `knowledge/knowledge-change-log.md` cada cambio de reglas o conocimiento.
- Los repositorios con datos del cliente son privados; no subir credenciales, tokens ni URLs con secretos.
- Probar una solicitud de analisis antes de publicar cambios a la skill.
