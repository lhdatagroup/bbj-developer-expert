---
titulo: Payload de guia probado en BBj y bodega/sucursal que el Node exige en tablas
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
integracion_guia.bbj (paso 2) armo el payload de una guia real y se paso ese JSON por el validador y el traductor del Node (prueba aislada, sin red ni base de datos).

## Aprendizaje
- Sintaxis probada en el servidor del usuario (BBj 22.14): FOR PI=1 TO LEN(payload_json$) STEP 300 con el cuerpo en lineas numeradas aparte y NEXT PI, y el corte payload_json$(PI,PF-PI+1) del ultimo trozo, funcionan; sirven para volcar un JSON largo al log por partes sin perder el final.
- Trampa de integracion: la factura manda bodega y sucursal como null y el Node cae en la sucursal por defecto 'Local' (POR_DEFECTO) y no valida la bodega vacia; la guia manda bodega "100" y sucursal "00" y el Node EXIGE que existan en bodega_defontana y sucursal_defontana (si no, rechaza nombrando la tabla). Antes de la primera emision real hay que cargarlas o mandarlas null.
- Un log pegado puede ser de una version vieja del programa: comparar con el archivo de daire (tamano y texto "PASO n" del resumen) antes de diagnosticar; daire_github y daire pueden diferir.

## Evidencia
Log [DBG-GUIA 5092] con 4 trozos (924 caracteres); prueba_guia_real.js: con tablas cargadas traduce bodega y sucursal, sin ellas rechaza con 2 errores; defontana.catalogos.js POR_DEFECTO.

## Estado
FOR/STEP/NEXT y corte de trozos: probado en servidor. Bodega y sucursal exigidas por el Node: probado solo con simulacion, sin verificar contra Defontana.

## Donde deberia ir
references/bbj-pitfalls.md (FOR STEP para volcar JSON) y references/sales-integration-defontana.md (bodega y sucursal en guias)
