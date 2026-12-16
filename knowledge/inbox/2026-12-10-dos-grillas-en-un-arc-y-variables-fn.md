---
titulo: Dos grillas en un arc y variables FN
fecha: 2026-12-10
estado: pendiente de revision
---

## Contexto
Conversion de EXI210 (OTE, Bellavista) a grafico con dos grillas en la misma ventana (.arc): cuarteles (400) y productos (410).

## Aprendizaje
1. Cada GRID de un .arc trae ids internos para su encabezado de filas y de columnas (`ROWHEAD alto, id` y `COLUMNHEAD alto, id`). Al copiar una grilla para hacer la segunda, hay que cambiar esos ids (400 usa 409/7020; 410 usa 419/7021). Si se repiten, `SysGui!.createTopLevelWindow(resource,101)` falla con ERROR=29, sin indicar el control. Se encontro quitando bloques del .arc hasta que abrio.
2. Una variable cuyo nombre empieza con FN (por ejemplo `fNorm!`) no compila: BBj la toma como funcion de usuario (DEF FN). `bbjcpl -N` marca la linea como error. Se uso `fPlano!`.
3. Para mostrar secciones en la misma ventana sin BBjTabCtrl: botones en el .arc y `setVisible(0/1)` sobre los controles de cada seccion (controles definidos con INVISIBLE en el .arc). Patron ya usado en MAE330.
4. Archivos nuevos en la misma carpeta que un archivo existente: `RUTA$=FID(canal)(9)` da la ruta completa del archivo abierto (probado en 26.03 local); se corta el nombre y se usa en MKEYED.

## Evidencia
EXI210 (bellavista_github) arc GRID 410; EXI210 19199 (fPlano!), 2110 MUESTRA_SECCION, 5682-5687.

## Estado
Puntos 1, 2 y 4 probados en BBj 26.03 local (bbj_probar); sin verificar en el servidor 22.14.

## Donde deberia ir
references/ui-patterns.md (puntos 1 y 3); references/bbj-pitfalls.md (punto 2); references/file-io-patterns.md (punto 4).
