---
titulo: Primera guia de despacho emitida en Defontana con valores supuestos
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Prueba "a ciegas" de la guia de despacho (PRO250.bbj hacia Defontana con Dispatch/Save), cargando valores supuestos en las tablas y dejando que las respuestas del Node y de Defontana corrijan cada dato. Resultado: guia aceptada, folio 16367.

## Aprendizaje
- Metodo que funciono: cargar valores supuestos en tablas de equivalencia por empresa y reintentar; cada rechazo por datos nombra el valor que falta o el valor valido y NO consume folio. Orden en que se descubrieron: (1) bodega y sucursal sin codigo_lh en bodega_defontana y sucursal_defontana, (2) el code del tipo de documento ("Valores validos: GDVELECT", el valor supuesto GDESPELECT era incorrecto), (3) aceptada. El mensaje de homologar() que lista los valores validos entrega el code real sin consultar nada.
- Defontana acepto dispatchInfo supuesto (dispatchType 0, transactionType 1, assetsType vacio, isTransferDispatch false) y una fecha de emision de semanas atras; aceptar un valor NO prueba que lo use: verificar en la guia emitida (tipo de traslado, stock, bodega).
- Las filas de bodega_defontana y sucursal_defontana que llena el servicio de carga vienen con codigo_lh NULL; hay que completar codigo_lh a mano (UPDATE por clave primaria, por el modo seguro de Workbench) para que la traduccion funcione.
- Tras una emision exitosa el Node deja la guia ENVIADO (id_venta_dte) y una repeticion del mismo comprobante devuelve "ya registrada" sin crear otra: para probar otro caso se necesita otro comprobante.

## Evidencia
Log [DBG-GUIA 6066] folio 16367 y [DBG-GUIA 6082] EMITIDA=1; respuestas 202 previas (bodega/sucursal y tipo de documento); respuesta HTTP 201 del Node con estado_envio ENVIADO.

## Estado
probado en servidor para el caso traslado 01, despacho 00, 1 linea; sin verificar: uso real de dispatchInfo, bodega BODEGACENTRAL, PDF de la guia, traslados 02 a 09, observaciones y reintento.

## Donde deberia ir
references/sales-integration-defontana.md (seccion guias de despacho) y knowledge/verified-capabilities.md
