---
titulo: Notas de credito y debito en Defontana: relacion hacia el documento original y cuatro servicios
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Para la fase 2 de PRO260.bbj (emitir notas de credito y debito) se leyo el swagger de Defontana y el equipo de soporte entrego la descripcion de campos de cada servicio.

## Aprendizaje
- La relacion va de la nota al documento original, no a la inversa: ningun contrato de nota lleva attachedDocuments; se indica documentType y folio del documento a corregir y Defontana arma la referencia. Por eso las referencias de ACT155.bbj (VTAEREF) no aplican a las notas.
- Cuatro servicios segun el objetivo: SaveCreditNote anula un documento (tipo y folio, fecha, glosa y details opcional con line y comment); SaveTypeCreditNote corrige montos (creditNoteType siempre 3, lineas completas con producto, cantidad, precio, saleTaxes y analysis); SaveGlossCreditNote corrige texto (ModifiedClientFileId, ModifiedContactIndex, ModifiedGiro, ModifiedDistrict, ModifiedGloss); SaveDebitNote es unico para anular o corregir (debitNoteType 1 o 3, clientAnalysis, details, saleTaxes, storage opcional). El swagger no trae descripciones de campos: hay que pedir la descripcion de campos al proveedor, igual que con Dispatch/Save.
- Documentos de venta de Defontana para notas: NCVELECT (61 nota de credito electronica), NCVEXELECT (61 exenta) y NDVELECT (56 nota de debito electronica), segun la lista de tipos entregada por soporte; el codigo de referencia 33 y 61 no sirven en attachedDocuments pero si son tipos de documento de venta.
- Sin verificar: significado de debitNoteType 1 y 3 (se supone 1 anula y 3 corrige montos, analogo a los codigos SII), si las lineas de SaveTypeCreditNote son lo corregido o la diferencia, y el campo storageID de SaveCreditNote que no esta descrito.
- Una nota exitosa anula o modifica una factura REAL en Defontana y no se puede deshacer: probar con facturas de prueba y primero con rechazos por datos, que no consumen folio.

## Evidencia
Swagger de Defontana (CreditNoteInputData, DebitNoteInput) y documentacion entregada por soporte; PRO260.bbj 3627 y integracion.bbj 0024 hoy solo aceptan el tipo 11.

## Estado
sin verificar (no se ha escrito codigo ni emitido ninguna nota; falta decidir el flujo en PRO260.bbj).

## Donde deberia ir
references/sales-integration-defontana.md (notas de credito y debito)
