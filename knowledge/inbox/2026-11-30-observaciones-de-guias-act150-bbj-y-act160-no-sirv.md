---
titulo: Observaciones de guias: ACT150.bbj y ACT160 no sirven, se usa un programa de prueba sobre VTAOFAC
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Preparando la prueba de la guia de despacho por observacion (OPCION_EMI=2) se busco como cargar observaciones para una guia.

## Aprendizaje
- ACT150.bbj lee el comprobante de VTAEFAC+periodo (linea 1030), pero las guias viven en GUIEFAC+periodo: no puede cargar observaciones de una guia ("no existe"). Los archivos de observaciones VTAOFAC+periodo si son compartidos y se leen solo por la clave de 14 caracteres.
- ACT160 (opcion 3 "Detalle Glosa" de PRO250.bbj, linea 3080) NO es de glosas: es "<ARR120> MAESTRO PRECIO DE LISTA" (MAELIST, MAECOST, PROGREC) y no guarda en VTAOFAC. Existen ACT160 y ACT160.bbj, identicos (422 lineas); el enlace de PRO250.bbj parece heredado de otro programa. Regla: leer el programa llamado antes de suponer lo que hace por el rotulo del menu.
- Para probar sin tocar codigo de produccion se escribio un programa de prueba (PRUEBAOBS.bbj) que lee el neto de la guia en GUIEFAC y graba una observacion en VTAOFAC con el layout de ACT150.bbj 2020 (clave+glosa(2), cantidad, OB1$ a OB4$, neto, OB5$), sin sobreescribir si ya existe. El Node exige que el neto de las observaciones sume el del comprobante.
- check_bbj_numbering.py volvio a detectar un orden roto (99 despues de 8800) al agregar lineas al final de un bloque: usar numeros dentro del bloque (8801).

## Evidencia
ACT150.bbj 1030, 2020, 5150; PRO250.bbj 3080; ACT160 0010 "MAESTRO PRECIO DE LISTA"; api/PRUEBAOBS.bbj (verificador ok).

## Estado
sin verificar (PRUEBAOBS.bbj y la guia por observacion aun no se han ejecutado en el servidor)

## Donde deberia ir
references/sales-integration-defontana.md (seccion guias) y references/bbj-pitfalls.md
