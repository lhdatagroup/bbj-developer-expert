---
titulo: PRO260.bbj: comparar con PRO240.bbj revela defectos heredados de una copia antigua
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
PRO260.bbj (facturacion directa: sin solicitud, sin rebaja de bodega, con notas de credito y debito) llego como copia casi identica de PRO240.bbj (1255 de 1322 lineas iguales). Se respaldo el original (commit 557dd30) y se comparo linea por linea antes de integrar con Defontana.

## Aprendizaje
- Una copia de un programa puede ser una VERSION ANTIGUA del original: al comparar por numero de linea con un script (solo en A, solo en B, mismo numero con texto distinto) aparecen defectos que el original ya corrigio. En PRO260.bbj: 3643 saltaba a 3647 (inexistente) y una emision fallida caia en el bloque posterior contabilizando una factura no emitida (PRO240.bbj ya decia GOTO 3890); 9540 no pasaba OPCION a integracion.bbj (sin eso la emision por observacion siempre falla); 3080 y 3085 llamaban a ACT150 y ACT155 sin .bbj y sin clave (programas distintos a los .bbj).
- Defectos ajenos a nuestro cambio que se dejan para decision del usuario por tocar contabilidad y borrado: la zona 2390-2430 (eliminar contabilidad con ACTACT) no existe y deja saltos rotos a 2390 y 2420; 2825 usa REMOVE (VTAEFAC,KEY=FLAFAC$) con un nombre mal escrito (debe ser CLAFAC$).
- Quitar la rebaja de bodega exige quitar tambien su espejo: ACTRVT con bandera 0 (3810, al emitir) y bandera 1 (2770, al eliminar y devolver stock). Quitar solo el primero infla el inventario al eliminar. Revisar todas las llamadas con grep y el contexto de cada una; 25010 y 25110 eran codigo muerto (nadie las llama). Se comentan con REM (no se borran) para poder revertir.
- ACTRVT se llama con la bandera como tercer parametro: 0 rebaja y 1 devuelve; no suponer que una llamada es "la de emitir" sin leer su bandera.

## Evidencia
PRO260.bbj 3643, 3810, 2770, 3079-3085, 9540, 2390-2430, 2825; PRO240.bbj 3643 y 9540; diff de 5 lineas modificadas y 1 agregada; verificador sin saltos rotos nuevos.

## Estado
sin verificar (PRO260.bbj modificado no se ha ejecutado en el servidor). Notas de credito y debito (fase 2) no iniciadas: faltan servicios SaveCreditNote y SaveDebitNote en el Node y apertura de los tipos 12 y 13.

## Donde deberia ir
references/bbj-pitfalls.md y references/sales-integration-defontana.md
