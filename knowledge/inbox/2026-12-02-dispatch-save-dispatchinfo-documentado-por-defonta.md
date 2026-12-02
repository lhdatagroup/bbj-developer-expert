---
titulo: Dispatch/Save: dispatchInfo documentado por Defontana contradice los valores supuestos
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Las guias de despacho se emitieron a ciegas con valores supuestos para dispatchInfo (folios 16367 a 16376, todas aceptadas). Defontana respondio las preguntas con la descripcion oficial de campos de Dispatch/Save y se rediseÃ±o el mapeo en el Node (sin commit).

## Aprendizaje
- Que Defontana acepte un valor NO prueba que sea correcto: aceptÃ³ guias con assetsType vacio, dispatchType 0 y transactionType igual al traslado. Probar a ciegas sirve para descubrir rechazos, no para validar semantica; hay que contrastar con la documentacion oficial cuando llegue.
- Definiciones oficiales de dispatchInfo en Dispatch/Save: assetsType = tipo de traslado "1" a "9" (constituye venta, ventas por efectuar, consignaciones, entrega gratuita, traslados internos, otros no venta, devolucion, exportacion no venta, venta exportacion) e igual al indicador del SII; dispatchType "1" por cuenta del cliente, "2" del emisor, "3" interno (no existe 0); transactionType "1" venta del giro, "2" activo fijo, "3" bien raiz; isTransferDispatch true solo entre bodegas distintas.
- destinationStorage es obligatorio: si no es traslado entre bodegas, la MISMA bodega de origen. Enviarlo vacio da "Debe especificar una bodega de destino"; la explicacion que dimos primero (es_traslado=1) era parcial: con es_traslado=0 y destino vacio tambien paso porque Defontana tolera el vacio cuando no hay traslado; lo correcto es enviar la bodega.
- transportistInfo (Resolucion Exenta 144 del SII) es obligatorio en guias: destinationAddress max 70, destinationDistrict y destinationCity max 20, departureTime HH:mm, RUT con guion; campos opcionales vacios o "SIN DATO". Recortar con slice para no ser rechazado por largo.
- Al integrar con una API, pedir al proveedor la descripcion de campos temprano: ahorra rediseÃ±ar tablas de equivalencia (despacho_defontana y traslado_defontana quedaron sin uso porque los valores se derivan del traslado y del despacho).
- Al editar un archivo con una funcion de factura y otra de guia con bloques casi iguales, verificar que el texto a reemplazar aparece una sola vez o acotar el reemplazo a la funcion destino (aserto de una sola coincidencia evito tocar la factura).

## Evidencia
Respuesta de Defontana con la descripcion de campos de Dispatch/Save; maestros.traduccion.js traducirGuia; defontana.mapper.js aGuiaDefontana (destinationStorage y largos); pruebas aisladas OK; guias 16367 a 16376.

## Estado
Rediseno sin verificar contra Defontana (no se ha emitido una guia con el dispatchInfo nuevo); el despacho 00 mapeado a dispatchType "1" es interpretacion.

## Donde deberia ir
references/sales-integration-defontana.md (guias de despacho)
