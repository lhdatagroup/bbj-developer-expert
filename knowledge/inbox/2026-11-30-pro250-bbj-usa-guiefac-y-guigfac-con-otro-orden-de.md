---
titulo: PRO250.bbj usa GUIEFAC y GUIGFAC con otro orden de campos que VTAEFAC
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Al preparar el envio de guias de despacho a Defontana se creo integracion_guia.bbj (solo lectura y logs) y se corrigio una suposicion previa de la skill.

## Aprendizaje
- Correccion del usuario: en PRO250.bbj los canales llamados VTAEFAC y VTAGFAC abren en realidad los archivos GUIEFAC+periodo (5110) y GUIGFAC+periodo (5120); los nombres de variable son los de PRO240.bbj, copiados. El VTAEFAC real solo se abre aparte como CANALFA (5175) para el zoom. VTAOFAC+periodo si es el mismo archivo de observaciones.
- No reutilizar las lecturas de integracion.bbj 1010 y 2130 para guias: comparando posicion por posicion con PRO250.bbj 1320 (encabezado, 27 campos) y 1340 (detalle, 9 campos), desde el campo 16 el significado cambia (integracion leeria la bodega donde la guia guarda ANOCON$) y el detalle de la factura se lee con 12 campos y el de la guia se escribe con 9.
- Regla: antes de reutilizar un READ de otro programa, comparar contra el WRITE real del programa que graba el archivo; los nombres de canal y variable copiados entre programas no prueban el archivo.

## Evidencia
PRO250.bbj 1015, 1320, 1340, 5110-5120, 5175; integracion.bbj 1010 y 2130; api/integracion_guia.bbj (verificador de numeracion: ok).

## Estado
sin verificar (el programa nuevo no se ha ejecutado en el servidor; la comparacion de campos es por lectura de codigo)

## Donde deberia ir
references/sales-integration-defontana.md (seccion de guias) y references/bbj-pitfalls.md (canal con nombre heredado)
