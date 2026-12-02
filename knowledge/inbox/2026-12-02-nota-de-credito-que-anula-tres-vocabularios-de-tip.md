---
titulo: Nota de credito que anula: tres vocabularios de tipo de documento y diseno antes de codificar
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Se diseno (sin codigo) la nota de credito que anula un documento (tipo LH 12) emitida desde PRO260.bbj, con el documento a anular elegido por tipo y folio, y la referencia guardada en VTAEREF.

## Aprendizaje
- Hay TRES vocabularios de tipo de documento que no se deben mezclar: (1) el tipo de referencia de DAIRE (VTAEREF, MAEFELE "46", codigos 01 a 23: 03 factura electronica, 14 nota de debito, 16 nota de credito), (2) el tipo de venta LH del maestro "41" (11 factura, 12 nota de credito, 13 nota de debito) que PRO260.bbj toma en 3640 como TIPO_EMI$=TIPO$(3,2), y (3) el documentType de Defontana (FVAELECT, NCVELECT, NDVELECT). La tabla tipo_documento_referencia_defontana traduce (1) al documentTypeId de attachedDocuments (801, 802, 52...) y NO sirve para notas: Defontana rechazo 33 y 61 en ese campo. Para una nota se necesita el cruce (1)->(2)->(3), que es inferencia y debe confirmarse.
- Una nota de credito o debito no lleva attachedDocuments: identifica el original con documentType y folio. Si la referencia se guarda en VTAEREF (como pidio el usuario), integracion.bbj no debe mandarla como "referencias" en una nota (el Node las convertiria en attachedDocuments que el contrato no admite): para el tipo 12 se manda como documento_anulado.
- Patron de seguridad al anular: antes de enviar SaveCreditNote consultar el original con GetSale (documentType y numero) y rechazar sin crear nada si no existe; asi un folio mal digitado da un error claro. Una nota exitosa anula una factura REAL en Defontana y no se deshace.
- Flujo elegido para no escribir pantalla nueva: cargar el documento a anular con la opcion 4 (ACT155.bbj, que ya selecciona tipo y folio) antes de emitir, y en 3640 exigir la referencia cuando el tipo es 12.
- Metodo: escribir un documento de diseno con decisiones del usuario, cruce de codigos, flujo, capas, riesgos y "sin verificar", y pedir confirmacion del cruce antes de codificar cuando hay varias decisiones encadenadas.

## Evidencia
PRO260.bbj 3620-3640 y 9520; integracion.bbj 0024, 2700-2752; mapper del Node (getTiposDocumento); documentacion de Defontana de SaveCreditNote.

## Estado
sin verificar (solo diseno; no se ha escrito codigo ni emitido ninguna nota; falta confirmar el cruce 03/11, 16/12, 14/13 y el uso de la opcion 4).

## Donde deberia ir
references/sales-integration-defontana.md (notas de credito y debito)
