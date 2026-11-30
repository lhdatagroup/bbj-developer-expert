---
titulo: ACT150G.bbj: copia de ACT150.bbj para guias con 3 lineas distintas, mismo VTAOFAC
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
La opcion 3 "Detalle Glosa" de PRO250.bbj llamaba a ACT160 (maestro de precio de lista) y no servia. El usuario pidio cargar observaciones de guias sin modificar lo que se graba en el archivo de observaciones de las facturas, preguntando si ACT155.bbj servia.

## Aprendizaje
- Aclaracion de programas: ACT155.bbj graba VTAEREF (referencias); el que graba VTAOFAC+periodo (observaciones de la factura) es ACT150.bbj (WRITE en 2020). No confundirlos al responder.
- ACT150.bbj solo depende del archivo de la factura en una apertura (5150, VTAEFAC+periodo) y en cinco usos del canal; lee 5 posiciones del documento (MATFAC$[1] clave, [2] RUT, [3] fecha, [7] neto, [18] estado), que coinciden con GUIEFAC (WRITE de PRO250.bbj 1320). Ya lee facturas de 28 campos en un DIM [1:26], por lo que leer una guia de 27 campos es el mismo patron.
- Patron para reutilizar un programa de pantalla con otro archivo sin tocar el original: copiar y cambiar solo la apertura (5150 abre GUIEFAC pero el canal conserva el nombre VTAEFAC para que las lecturas no cambien), el titulo de la ventana (5010) y el rotulo (0001); diff de 3 lineas contra el original y mismos saltos rotos antiguos. La copia graba en el mismo VTAOFAC con el mismo layout.
- Para no duplicar numeracion, poner el rotulo de la copia en la misma linea 0001 (reemplazar, no agregar una linea 0002).
- Enganche en PRO250.bbj 3079-3080 igual que PRO240.bbj: CLA_ACT$ se llena con CLAVE$ solo si SWLH=1 (clave escrita a mano); si no, ACT150G.bbj pide periodo y numero.
- Pendiente de verificar: ACT150G.bbj calcula APER$ por su cuenta con GPERIODO (5060) y no lo recibe del programa que lo llama.

## Evidencia
ACT150.bbj 0891, 0906, 1030, 2020, 5150; ACT155.bbj 2020 (VTAEREF); ACT150G.bbj diferencia 0001, 5010 y 5150; PRO250.bbj 3079-3080; verificador: 7 saltos rotos identicos a ACT150.bbj.

## Estado
sin verificar (ACT150G.bbj y el enganche de PRO250.bbj aun no se han ejecutado en el servidor).

## Donde deberia ir
references/sales-integration-defontana.md (guias) y references/reusable-routines.md
