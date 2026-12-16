<div align="center">

# bbj-developer-expert

**Skill para analizar, mantener y desarrollar programas BASIS BBj (Business BASIC)**
con un flujo estricto **REVIEW FIRST**: primero se entiende y se propone, y solo se edita con autorizacion explicita.

![BBj](https://img.shields.io/badge/BASIS-BBj-1f6feb?style=for-the-badge)
![Modo](https://img.shields.io/badge/modo-REVIEW%20FIRST-d29922?style=for-the-badge)
![Claude Code](https://img.shields.io/badge/Claude%20Code-skill-8957e5?style=for-the-badge)
![Idioma](https://img.shields.io/badge/idioma-espa%C3%B1ol%20(ASCII)-2da44e?style=for-the-badge)

[Que hace](#que-hace) | [REVIEW FIRST](#modo-review-first) | [Estructura](#estructura) | [Herramientas](#herramientas) | [Aprendizaje](#ciclo-de-aprendizaje) | [Uso](#uso)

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
| **Convertir** | Pasa programas de metacaracter a grafico conservando la logica de negocio. Documentados el "mantenedor simple" (probado en servidor) y el "ingresador con grilla" (probado en BBj local, falta servidor); faltan los informes. |
| **Integrar** | Documenta la integracion con un ERP externo (compras y ventas, incluidas guias de despacho y notas de credito/debito) y las trampas frecuentes de BBj. |
| **Aprender** | Cada tarea puede dejar una nota nueva. Llega por rama de revision y nada entra a `master` sin revision humana. |

## Modo REVIEW FIRST

```
  1 Entender  ->  2 Inspeccionar  ->  3 Comparar  ->  4 Proponer
                                                          |
                                                          v
  7 Revisar   <-  6 Implementar   <-  5 ESPERAR AUTORIZACION
```

Primero se entiende y se propone; sin aprobacion explicita no se edita nada. Los pasos, las reglas duras (git, copias, numeracion, "sin verificar") y el formato de salida estan en [`SKILL.md`](SKILL.md), que es la fuente unica de las reglas.

## Estructura

| Ruta | Contenido |
|---|---|
| [`SKILL.md`](SKILL.md) | Reglas, flujo, que abrir segun la situacion y lista completa de referencias |
| [`workflows/`](workflows) | Pasos operativos por etapa (analizar, proponer, implementar, revisar, convertir, verificar numeracion, configurar BBj local, pasar un sistema o un programa a DWC, capturar aprendizaje) |
| [`references/`](references) | Lenguaje BBj, errores, documentacion oficial, convenciones, estructura de programas, interfaz, version web DWC, archivos, trampas, lecciones de mantenimiento e integraciones con el ERP |
| [`knowledge/`](knowledge) | Catalogo de programas, patrones descubiertos, convenciones confirmadas, capacidades verificadas en el servidor y bitacora de conocimiento |
| [`knowledge/inbox/`](knowledge/inbox) | Notas de aprendizaje pendientes de revision |
| [`tools/`](tools) | Herramientas de apoyo (abajo) |
| [`CHANGELOG.md`](CHANGELOG.md) | Versiones de la skill |

## Herramientas

| Herramienta | Para que sirve |
|---|---|
| `tools/check_bbj_numbering.py <archivo.bbj> [...]` | Verifica numeracion ascendente, ASCII y destinos de salto. |
| `tools/save_learning.py --title T --body-file F` | Crea la rama `aprendizaje/AAAA-MM-DD-slug` desde `origin/master`, hace commit solo de `knowledge/inbox/...md` y la sube. Rechaza patrones comunes de credenciales. `--no-push` deja solo el commit local. |
| `tools/bbj_doc.py buscar <texto>` / `tools/bbj_doc.py pagina <ruta>` | Busca en el indice de la documentacion oficial BASIS y muestra una pagina como texto, con su URL. |
| `tools/bbj_probar.py <fragmento.txt>` | Corre un trozo de codigo BBj en el BBj local (carpeta estandar de cada sistema o `BBJ_HOME`): `bbjcpl -N` y `bbj -q` en una carpeta temporal; muestra lo escrito con `SALIDA!.write` o el `ERROR=n en linea m`. Si hace falta, levanta BBj y la licencia con `bbj_local.py`. |
| `tools/bbj_local.py configurar\|estado\|iniciar\|detener\|autotunel` | Prepara un equipo una vez (Mac, Linux o Windows; Windows sin probar; ver `workflows/setup-local-bbj.md`) y revisa, levanta o baja el BBj local con la licencia del servidor: tunel SSH (alias `bbj-licencia` de `~/.ssh/config`, llave restringida, sin clave) y BBjServices. En Mac, `autotunel activar` deja un agente de launchd que reabre el tunel si se corta. |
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

- Versionar cambios en Git.
- Dos registros con fines distintos: `CHANGELOG.md` dice **que cambio en la skill** por version (archivos, estructura, herramientas); `knowledge/knowledge-change-log.md` dice **que conocimiento cambio y con que evidencia** (fecha, fuente, aprobacion). Un cambio de conocimiento va en ambos; uno solo de estructura, solo en el CHANGELOG.
- Los repositorios con datos del cliente son privados; no subir credenciales, tokens ni URLs con secretos.
- Probar una solicitud de analisis antes de publicar cambios a la skill.
