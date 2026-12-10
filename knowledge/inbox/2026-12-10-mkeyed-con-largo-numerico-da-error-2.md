---
titulo: MKEYED con largo numerico da ERROR 2
fecha: 2026-12-10
estado: pendiente de revision
---

## Contexto
EXI210 (Bellavista) crea archivos nuevos EXIPOTE/EXIAOTE con MKEYED si no existen.

## Aprendizaje
`MKEYED nombre,13,0,300` (largo de clave como numero) crea un archivo cuyo FID trae 0D en el byte 2; todo WRITE posterior da ERROR=2. `MKEYED nombre,[1:1:13],0,300` (clave como segmento campo:inicio:largo, patron ARE210 40020) crea un archivo normal y graba bien.

## Evidencia
EXI210 5685/5687; prueba con bbj_probar: T0 (forma numerica) ERR=2, T1 (segmento) ok.

## Estado
Probado en 26.03 local; sin verificar en el servidor 22.14.

## Donde deberia ir
references/bbj-language.md seccion 7 (MKEYED) y references/bbj-pitfalls.md.
