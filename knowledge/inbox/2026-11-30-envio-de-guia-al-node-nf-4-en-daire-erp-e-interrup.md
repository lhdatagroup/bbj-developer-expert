---
titulo: Envio de guia al Node: NF=4 en DAIRE_ERP e interruptor ENVIAR_AL_NODE
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
integracion_guia.bbj paso 3: ademas de armar el payload ahora puede enviarlo al Node (POST /defontana/guia) y leer la respuesta, para probar a ciegas valores de dispatchInfo contra Defontana.

## Aprendizaje
- Patron para agregar un endpoint al programa compartido DAIRE_ERP.bbj sin riesgo para la factura: un CASE nuevo en el SWITCH (NF=4), una rutina nueva copiada de postFacturaVentaDefontana con otra URL y una linea de comentario; git diff muestra solo lineas agregadas (21 insertions, 0 modificadas). DAIRE_ERP.bbj usa etiquetas y no numeracion de lineas.
- Patron de seguridad para pruebas contra un servicio externo que consume folios: un parametro ENVIAR_AL_NODE al final del ENTER (con ERR=*next, valor por defecto 0) hace que por defecto solo se arme y muestre el payload; enviar es siempre explicito.
- Reutilizar una rutina probada (integracion.bbj 4000-4990, respuesta del Node) copiandola con otro rango de numeracion (+2000) exige desplazar tambien los destinos de GOTO, GOSUB y SETERR del rango copiado y las rutinas auxiliares que llama (5900 pasa a 7900); el verificador de numeracion y una busqueda de saltos a lineas inexistentes lo comprueban. Los textos de log copiados conservan su numero original: renumerarlos para que digan la linea real.
- Trampa propia: al insertar un bloque con numeros intermedios (0106-0112) puse una linea con numero menor despues de una mayor (0112 antes de 0110); check_bbj_numbering.py lo detecto (NO ASCENDENTE). Ejecutar el verificador despues de cada edicion.

## Evidencia
DAIRE_ERP.bbj (CASE 4, postGuiaDefontana); integracion_guia.bbj 0106, 5950-5990, 6000-6990, 7900-7940; verificador ok y sin saltos rotos.

## Estado
sin verificar (no se ha ejecutado el envio real; solo verificador de numeracion y revision de saltos)

## Donde deberia ir
references/bbj-pitfalls.md y references/sales-integration-defontana.md (seccion guias de despacho)
