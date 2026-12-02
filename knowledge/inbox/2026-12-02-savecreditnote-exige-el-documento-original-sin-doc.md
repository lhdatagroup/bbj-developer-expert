---
titulo: SaveCreditNote exige el documento original: sin documentType y folio Defontana rechaza
fecha: 2026-12-02
estado: pendiente de revision
---

Prueba real contra Defontana: una nota de credito enviada con SaveCreditNote sin documentType ni folio del documento original es rechazada con el mensaje "Documento con folio 0 no existe" (el folio ausente se toma como 0). Por lo tanto con ese servicio no se puede emitir una nota de credito sin referencia; el bloqueo previo en BBj y en el Node es correcto. Si se necesita una nota sin documento original, habria que consultar a soporte de Defontana por otro servicio (sin verificar que exista). Ademas, rechazar tarda unos 25 segundos en responder.
Trampa de git al revertir: git revert no acepta la opcion corta de silencio; y no hacer amend sobre un commit que ya se subio, porque diverge del remoto y el push se rechaza. Hacer reset al remoto y repetir el revert como commit nuevo.
