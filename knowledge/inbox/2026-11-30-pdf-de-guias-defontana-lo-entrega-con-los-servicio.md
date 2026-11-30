---
titulo: PDF de guias: Defontana lo entrega con los servicios de factura; la copia al PC la hace el programa de pantalla
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Se habilito el PDF de guias de despacho (tipo LH 80) y se agrego la opcion [P] al menu de PRO250.bbj.

## Aprendizaje
- Probado en el servidor del usuario: el PDF de una guia emitida (folio 16370, tipo GDVELECT) se descarga con los mismos servicios de factura que usa el Node (GetNewPDFDocumentBase64 con documentType y folio) sin cambiar el Node; solo habia que quitar el filtro "solo tipo 11" de integracion_pdf.bbj linea 35 (ahora acepta 11 y 80). Se guarda como /usr/daire/pdf/80_16370.pdf. El primer intento tras emitir responde "El PDF aun no esta listo en Defontana" (estado 995, reintentar): repetir tras unos segundos.
- La copia del PDF al PC del usuario (linux_windows.bbj y java.awt.Desktop@) NO la hace integracion_pdf.bbj sino la rutina 9800 del programa de pantalla (PRO240.bbj y ahora PRO250.bbj). Llamar a integracion_pdf.bbj por consola deja el PDF solo en el servidor; para que aparezca en el PC hay que lanzarlo con la opcion [P] del programa.
- Menu de documento emitido: en PRO240.bbj la linea 2098 enlaza "P"=9700; PRO250.bbj no tenia ni la opcion ni la rutina. Se agrego "P"=9700 en 2097 y la rutina 9700-9760 con TIPO_EMI$ fijo en "80" (en PRO240.bbj es "11" por defecto), terminando en GOTO 2090, que existe en PRO250.bbj.
- Correccion del usuario: probar por consola no equivale a probar la funcion completa; ofrecer la opcion en el menu para que el usuario no tenga que ejecutar CALLs a mano.

## Evidencia
Log [DBG-PDF 4118] PDF OK /usr/daire/pdf/80_16370.pdf bytes=219406; integracion_pdf.bbj 0035-0036; PRO250.bbj 2097 y 9700-9760; PRO240.bbj 2098 y 9700-9745.

## Estado
PDF en el servidor: probado en servidor. Copia y apertura en el PC desde PRO250.bbj [P]: sin verificar (aun no ejecutado).

## Donde deberia ir
references/sales-integration-defontana.md (guias) y knowledge/verified-capabilities.md
