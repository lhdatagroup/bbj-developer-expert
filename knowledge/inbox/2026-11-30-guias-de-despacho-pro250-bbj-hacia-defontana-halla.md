---
titulo: Guias de despacho PRO250.bbj hacia Defontana: hallazgos de analisis
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Analisis (sin editar) para enviar a Defontana las guias que emite PRO250.bbj, que hoy no llama a la integracion.

## Aprendizaje
- PRO250.bbj emite con ACTF30.GSO / ACTF30.GCO (3610), igual que PRO240.bbj, y guarda la guia en VTAEFAC con la misma estructura. Los campos de despacho, traslado y flete viven en VTAEFAC (despacho = campo 6, traslado = campo 19, flete = campo 14); integracion.bbj 1010 los lee con nombres de factura (PAGREF$, DESTINO$, TRAMO$), asi que el significado cambia segun el programa.
- Despacho y traslado se validan contra MAEFELE con clave "44"+codigo y "42"+codigo; el flete contra MAETABL con clave "84"+codigo (PRO250 25020, 25120, 26120). Como los tipos de referencia, la clave completa trae prefijo y hay que recortar a los 2 ultimos digitos al enviar.
- El swagger de Defontana tiene POST /api/Dispatch/Save (guias, metodo recomendado) con dispatchInfo, originStorage, destinationStorage y transportistInfo; devuelve firstFolio, lastFolio, success, message y exceptionMessage. Los valores de assetsType, dispatchType y transactionType NO estan documentados (texto libre): no inventarlos, consultarlos a Defontana.
- PRO250.bbj no captura patente, chofer ni transportista; el Node de la factura ya manda transportistInfo vacio para documentos de traspaso.

## Evidencia
PRO250.bbj 1015, 1320, 3610, 25020, 25120, 26120; integracion.bbj 0024 y 1010; defontana.mapper.js (rechaza todo codigo SII distinto de factura); memoria/swagger.har (Dispatch/Save).

## Estado
sin verificar (solo lectura de codigo y swagger; no se emitio ninguna guia)

## Donde deberia ir
references/sales-integration-defontana.md (seccion nueva de guias de despacho)
