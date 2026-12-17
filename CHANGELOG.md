# Changelog

Que cambio en la skill, por version (archivos, estructura, herramientas). El conocimiento BBj que cambia y su evidencia se registra ademas en `knowledge/knowledge-change-log.md`.

## [0.10.2] - 2026-12-16
### Changed
- Reportes DWC con grupos para contraer y expandir: opcion `arbol` de `DWC_REPORTE` en `references/dwc-patron.md` y regla en `workflows/dwc-programa-interno.md`.

## [0.10.1] - 2026-12-16
### Changed
- Graficos DWC con vistas, detalle por mes y resumen: formato nuevo de `DWC_TARJETAS` en `references/dwc-patron.md` y paso correspondiente en `workflows/dwc-programa-interno.md`.

## [0.10.0] - 2026-12-16
### Added
- Version web (DWC): `workflows/dwc-sistema-nuevo.md` (portada, login, menu y estructura), `workflows/dwc-programa-interno.md`, `references/dwc-patron.md` y `references/dwc-trampas.md`. Desde Bellavista (`bellavista_github`, carpeta `dwc/`), probado en BBj 26.03 local; sin probar en 22.14.
### Changed
- `SKILL.md`: se activa con pedidos de DWC / version web y enruta a esos archivos.

## [0.9.0] - 2026-12-16
### Added
- `references/metacaracter-to-graphic-grid.md`: receta del tipo 2 (ingresador con encabezado y grilla), desde ARE210 y EXI210. Sin verificar en servidor.
### Changed
- Integradas las 6 notas del buzon (2026-12-09/10) en `ui-patterns.md`, `bbj-pitfalls.md`, `bbj-language.md`, `bbj-error-codes.md`, `maintenance-lessons.md` y `verified-capabilities.md`; borradas de `knowledge/inbox/`. Detalle en `knowledge/knowledge-change-log.md`.
- `workflows/convert-metacaracter-to-graphic.md`, `SKILL.md`, `README.md`: el tipo 2 pasa de pendiente a documentado.
### Fixed
- `knowledge/verified-capabilities.md`: 4 filas del 2026-12-08 que habian quedado fuera de la tabla (debajo de "Politica") vuelven al registro.

## [0.8.2] - 2026-12-09
### Added
- `tools/bbj_local.py autotunel activar|desactivar` (solo Mac): agente de launchd `local.bbj-licencia` que mantiene el tunel de licencia y lo reabre si se corta. Probado: tras cortar el tunel volvio en unos 20 s y BBjServices recupero la licencia solo.
### Changed
- `workflows/setup-local-bbj.md`: paso opcional del tunel automatico y el aviso `E1001` en la tabla de fallas. `iniciar` espera al agente si esta activo y `estado` lo muestra.

## [0.8.1] - 2026-12-08
### Added
- `workflows/setup-local-bbj.md`: configurar BBj local con la licencia del servidor en otro equipo (pasos de cada persona y del administrador, tabla de fallas, como quitar el acceso).
- `tools/bbj_local.py configurar --servidor IP --puerto-ssh N`: respalda y ajusta `blsclient.conf`, crea la llave propia, agrega el alias a `~/.ssh/config` y muestra la linea para el servidor y el `scp` del certificado; repetirlo no cambia lo hecho. La IP no se guarda en la skill.
### Changed
- `tools/bbj_local.py` y `tools/bbj_probar.py` funcionan en Mac, Linux y Windows (carpeta de BBj, nombres de programas, tunel en segundo plano y arranque de BBjServices por sistema). Windows sin probar.
- `SKILL.md`, `README.md`, `workflows/verify-numbering-and-copies.md`: referencias al workflow nuevo.

## [0.8.0] - 2026-12-08
### Added
- `tools/bbj_probar.py`: corre un trozo de codigo BBj en el BBj local (`bbjcpl -N` y `bbj -q` en una carpeta temporal) y muestra el resultado o el `ERROR=n en linea m`; si hace falta levanta BBj y la licencia.
- `tools/bbj_local.py estado|iniciar|detener`: tunel SSH a la licencia del servidor (alias `bbj-licencia`, llave restringida, sin clave guardada) y BBjServices.
### Changed
- `workflows/verify-numbering-and-copies.md`: paso con `bbjcpl -N` cuando existe el BBj local, y seccion "BBj local en el Mac del usuario".
- `SKILL.md`: herramienta nueva en la lista.
- Resultados de las pruebas en 26.03 local registrados en `bbj-language.md`, `unresolved-questions.md` y `verified-capabilities.md` (detalle en `knowledge/knowledge-change-log.md`).

## [0.7.2] - 2026-12-08
### Changed
- `SKILL.md`: reglas duras agrupadas en bloques (Evidencia, Alcance del cambio, Numeracion de lineas, Git, Idioma) con una linea de motivo cada uno, sin cambiar ninguna regla; las dos reglas de git quedan en una. Herramientas separadas de la configuracion (`learning_hook.py` es un hook, no lo ejecuta Claude).
- `tools/check_bbj_numbering.py`: revisa tambien `EXITTO`, `SETERR`, `SETESC`, todos los destinos de `ON ... GOTO/GOSUB` y las listas de salto de `INPUT`; ignora comentarios `REM` y textos entre comillas, y ya no confunde `T_ERR=1` con `ERR=1`. Se corrige su ayuda, que decia informar aparte los saltos que ya traia el original (no lo hacia). Probada sobre 103 programas: 16 avisos falsos menos y saltos rotos reales nuevos en 21 (por ejemplo destinos de `INPUT` y de `ON GOTO`).
- `workflows/verify-numbering-and-copies.md`: limites de la herramienta.
- `references/bbj-language.md`: indice con enlaces.

## [0.7.1] - 2026-12-08
### Changed
- `SKILL.md`, REVIEW FIRST: define que cuenta como aprobacion (solo un "si" despues de ver la propuesta; un pedido directo o una pregunta no autorizan a editar) y que la regla aplica tambien a los archivos de la skill, salvo la nota de `tools/save_learning.py`.
- `knowledge/user-conventions.md`: convencion confirmada correspondiente.

## [0.7.0] - 2026-12-07
### Changed
- Un solo registro de lo probado en el servidor: la tabla "Reglas verificadas en produccion" pasa de `references/bbj-language.md` a `knowledge/verified-capabilities.md`; las filas que ya existian ahi reciben los detalles que les faltaban (evidencia, `ERR=*NEXT`, `'LISTADD'`/`'LISTSEL'`, validar la fila del clic, limites del tooltip).
- `references/bbj-pitfalls.md` queda solo con trampas del lenguaje; las lecciones de trabajo pasan a `references/maintenance-lessons.md`, agrupadas por tema (editar lineas, copias y variantes, pantallas de metacaracter, pruebas, contabilidad). Texto sin cambios.
- README solo para personas: sin la tabla de pasos ni las reglas (fuente unica: `SKILL.md`), estructura por carpetas y regla de las dos bitacoras.
### Removed
- `references/error-handling.md`: unido a `references/bbj-error-codes.md` (el resumen del orden de captura ya estaba en `bbj-language.md` seccion 6).
- `references/bbj-database.md`: unido a `references/file-io-patterns.md`.
- `references/reusable-routines.md`: unido a `references/business-logic-patterns.md`.
- Filas "PENDIENTE" de plantillas y la carpeta `examples/` (5 README sin ejemplos).

## [0.6.1] - 2026-12-07
### Changed
- `SKILL.md`: descripcion nueva que nombra los casos reales (Business BASIC, `.arc`, `ERROR=N`, numeracion, MKEYED, GZOOM, metacaracter a grafico, integracion ERP); se quitan `user-invocable` y `disable-model-invocation` (eran los valores por defecto); nueva seccion "Sincronizar la skill al iniciar" que aclara que se sincroniza el repositorio de la skill y no el del proyecto; tabla "Que abrir segun la situacion".
- Contenido en ASCII: se quitan tildes de `bbj-pitfalls.md`, `sales-integration-defontana.md`, `purchases-integration-defontana.md`, `bbj-language.md` y `unresolved-questions.md`.
- Coherencia: `verified-capabilities.md` ya no dice que `setAllColumnsUserSortable` no tiene firma documentada; README agrega `tools/bbj_doc.py`, la ubicacion real de la skill y la regla de sincronizacion; `SKILL.md` nombra `BBTranslator` igual que el README.
- `workflows/implement-approved-change.md`: la prohibicion de "servidores externos" se refiere a servidores del cliente; la documentacion publica de BASIS se puede consultar.
- Se quita el remoto `old-origin` del repositorio local.

## [0.6.0] - 2026-12-06
### Added
- `tools/bbj_doc.py`: busca en el indice de la documentacion oficial BASIS (lee los archivos de datos del WebHelp) y baja una pagina como texto con su URL.
- Conocimiento de la documentacion oficial completa (WebHelp), incluida la seccion "Notes for Agents" de BASIS:
  - `references/bbj-language.md`: IF sin `ELSE IF` y comentarios fuera de `THEN`/`ELSE`; `SWITCH` con strings desde BBj 17; etiquetas `ERR=*NEXT`/`*PROCEED`/`*SAME`/`*RETURN`/`*ENDIF`; `ERR=` en funciones anidadas; `TCB(19)`; puntero, `KEY()`, `REMOVE`, `WRITE RECORD`, `EXTRACT` y `LOCK`; subcadenas y bytes vs caracteres (UTF-8); nueva seccion 8b de precision y redondeo; clases BBj sin `USE` y `DECLARE`; un estilo de eventos por programa; `&&` en textos; `MSGBOX` completo; grilla modelo/vista, estilos y casillas; seccion 13 (verificacion de `INPUT`, `ON GOTO`, estructura de sentencias, `CALL` con objetos, programas fijados en memoria) y 14 (`bbjcpl`).
  - `references/bbj-pitfalls.md`: trampas que avisa la documentacion oficial.
### Changed
- `references/bbj-official-docs.md`: como leer el indice, tabla de Notes for Agents y nuevos patrones de URL.
- `references/version-compatibility.md`, `bbj-error-codes.md`, `unresolved-questions.md`: versiones minimas, errores 80-253 y preguntas abiertas nuevas.
- Se corrige: `setAllColumnsUserSortable` si esta documentado (BBj 6.00); `SWITCH` ya no se limita a enteros desde BBj 17.

## [0.5.1] - 2026-12-05
### Changed
- Integra la nota de aprendizaje de AUTCARGA (probada en BBj 22.14): marcar con un clic (`ON_GRID_MOUSE_UP` + `getRow`), clic en el encabezado con `getColumnHeader`, tooltip HTML por celda, pantalla simple para usuarios mayores, regeneradores con la misma clave que los programas en linea, comparacion de claves de distinto largo y verificar la version probada.
- Se corrige la regla "la grilla no tiene evento de clic en el encabezado": los eventos de la grilla no disparan ahi, pero el objeto encabezado si.

## [0.5.0] - 2026-12-05
### Changed
- `references/coding-conventions.md`: convenciones de estilo con evidencia de 45 programas (forma de lineas, `FI`, nombres de controles y canales, comentarios, logs, rutina de error 11000, idiomas frecuentes). Se documenta lo que hace el `SETOPTS` de arranque: sin error 43 por desborde de mascara numerica, bloqueo consultivo y variables sin asignar sin error.
- `references/program-structure.md`: cuatro tipos de programa (grafico, metacaracter, publico, servicio) con su esqueleto y registro de programas de referencia.
- `workflows/analyze-existing-program.md`: clasificar el programa contra su esqueleto y revisar `SETERR`/`SETOPTS`.
- `references/bbj-language.md`, `bbj-error-codes.md`, `unresolved-questions.md`: efecto del `SETOPTS` de los programas del usuario en los errores 43 y 63.

## [0.4.0] - 2026-12-05
### Added
- `references/bbj-error-codes.md`: codigos de error oficiales con causas y los vistos en produccion.
- `references/bbj-official-docs.md`: patrones de URL comprobados de la documentacion BASIS (verbos, funciones, variantes BBj, errores, mnemonicos) y cuando consultarla.
### Changed
- `references/bbj-language.md`: semantica oficial del lenguaje (IF/FI, pila FOR/GOSUB/WHILE y EXITTO, SWITCH con caida, callbacks como GOSUB implicito, CALL/ENTER por referencia y por valor, orden de captura de errores y SETERR que vuelve a 0, E/S keyed, mascaras y error 43, CVS/POS/FILL, plantillas, fechas, Java y sufijo `@`, STBL/TCB/SETOPTS, MSGBOX). Se conservan las reglas probadas en produccion.
- `references/version-compatibility.md`: matriz de version minima contra BBj 22.14.
- `references/error-handling.md`, `bbj-pitfalls.md`, `unresolved-questions.md`, `knowledge/verified-capabilities.md`: puntos "por verificar" resueltos o contrastados con la documentacion; contradiccion abierta sobre variables sin asignar (error 11 contra 0/error 63).
- `SKILL.md`, `README.md`: enlaces y regla de consultar la pagina oficial antes de proponer sintaxis no vista.

## [0.3.3] - 2026-11-26
### Changed
- Segunda conversion (MAE340) probada en el servidor: patrones de mantenedor sin periodo, alta por codigo inexistente y Excel nuevo pasan a verificados.

## [0.3.2] - 2026-11-26
### Added
- Receta de mantenedor simple: decisiones de la segunda conversion (sin periodo, alta directa de codigo inexistente, correccion de defectos del original, Excel nuevo, `CAPTURA` sin perder decimales).

## [0.3.1] - 2026-11-26
### Added
- Receta de mantenedor simple: patron de Excel con `GEXCEL.bbj` (archivo temporal, `GEXCEL`, apertura despues de cerrar `PRN`), probado en el servidor.

## [0.3.0] - 2026-11-26
### Added
- `workflows/convert-metacaracter-to-graphic.md`: flujo para convertir programas de metacaracter a grafico, con los 3 tipos de pantalla (simple, complejo, informes) y las reglas acordadas.
- `references/metacaracter-to-graphic-simple.md`: receta del mantenedor simple (equivalencias, esqueleto de MAE420, ayudas, sub-flujos, verificaciones, trampas), basada en MAE330 (primer cliente).
### Changed
- `SKILL.md`, `README.md`: enlaces y regla de no usar `Translator`.
- `knowledge/*`: convenciones, catalogo, patrones, capacidades y bitacora.
- La receta de mantenedor simple queda marcada como probada en el servidor (MAE330).

## [0.2.0] - 2026-11-26
### Added
- Documentos de integracion: compras y ventas con un ERP externo (sin credenciales ni URL).
- Trampas frecuentes de BBj.
- Reglas BBj verificadas en produccion, patrones de pantallas graficas y de archivo local con upsert.
- `tools/check_bbj_numbering.py` y flujo `verify-numbering-and-copies`.
- Convenciones confirmadas: copia de trabajo vs copia en uso, commits solo a pedido, ASCII.
### Changed
- `SKILL.md`: referencias nuevas, herramientas y reglas de commit y copias.
- `SKILL.md`: responder siempre en espanol y citar por numero interno de linea.
- `SKILL.md`: al invocar la skill en una sesion nueva, sincronizar el repositorio con `git fetch` y `git pull --ff-only`.

## [0.1.0] - 2026-11-02
### Added
- Estructura inicial de skill `bbj-developer-expert`.
- Modo REVIEW FIRST.
- Reglas para no inventar arquitectura ni APIs.
- Reglas para numeracion interna BBj (orden y correlacion).
- Checklist de implementacion/revision para lineas numeradas.
- Regla especial para campos con ayuda (GZOOM) y dependencia de maestro/layout.
