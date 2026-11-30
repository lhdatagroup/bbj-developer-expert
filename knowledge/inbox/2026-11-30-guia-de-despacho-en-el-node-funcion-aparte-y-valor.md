---
titulo: Guia de despacho en el Node: funcion aparte y valores de dispatchInfo desde tablas
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Se escribio el lado Node (repo integracion, sin commit) para enviar las guias de PRO250.bbj a Defontana con POST /api/Dispatch/Save, y se probo de forma aislada (26 pruebas, sin red ni base de datos).

## Aprendizaje
- Patron: una guia NO se agrega a getTiposDocumento() ni a registrarFactura; se hizo registrarGuia, validarGuia, aGuiaDefontana y traducirGuia aparte. Duplica algo de codigo pero no puede romper la factura que usa el otro equipo.
- Los valores de dispatchInfo (assetsType, dispatchType, transactionType, isTransferDispatch) no estan documentados en el swagger: se guardan en tablas por empresa llenadas a mano (despacho_defontana, traslado_defontana con columnas assets_type y es_traslado), mismo patron que tipo_documento_referencia_defontana. El flete no tiene campo en Dispatch/Save, por eso no lleva tabla.
- Trampa: no se sabe si GetSaleByExternalDocumentID encuentra guias; por eso registrarGuia no busca una guia previa y un corte tras grabar en Defontana podria duplicarla. Preguntarlo a Defontana antes de produccion.
- homologar() exige que el documentType exista en GetDocumentInfo con electronicCode igual al codigo SII (52): si la guia no esta, el error lista los valores validos y sirve para descubrir el code real.
- Prueba aislada: una tabla simulada vacia (bodega) hizo fallar la traduccion y confirmo la regla "sin equivalencia se rechaza"; hay que cargar todas las tablas que traduce traducirFactura.

## Evidencia
defontana.mapper.js (validarGuia, aGuiaDefontana), defontana.transaction.js (registrarGuia), maestros.traduccion.js (traducirGuia), docs/maestros-defontana.md seccion 2.10; prueba_guia.js 26 de 26 ok.

## Estado
sin verificar contra Defontana (nunca se envio una guia; solo prueba aislada con valores simulados)

## Donde deberia ir
references/sales-integration-defontana.md (seccion guias de despacho)
