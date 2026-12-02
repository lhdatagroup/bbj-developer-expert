---
titulo: ACTACT contabiliza por clave antigua de 14 caracteres con el tipo en las posiciones 3-4; un log cortado por un INPUT no prueba que no corrio
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Para que la contabilidad se genere al emitir facturas y notas de credito desde PRO260.bbj se leyo ACTACT (ya subido al repo) y se corrigio la clave que PRO260.bbj le pasaba.

## Aprendizaje
- ACTACT recibe una clave de 14 caracteres con la forma empresa (2) + tipo (2) + folio (10): decide el tratamiento por las posiciones 3 y 4 (lineas 0050, 0060, 1208 y 1770) y lee el detalle de VTAGFAC con esa misma clave (linea 1720). En el programa base la contabilidad se hacia al GRABAR (linea 1710 con la clave antigua) y se revertia al eliminar (2410, bandera 1); el otro equipo comento 1710 al integrar Defontana.
- PRO260.bbj 3710 armaba esa clave con prefijo FIJO "0111" (empresa 01 y tipo 11) en vez de la clave real que graba grabar_clave_vieja.bbj (empresa 90 + tipo emitido + folio, por ejemplo 90120000007117): ACTACT no encontraba lineas y no armaba el comprobante, tanto en facturas como en notas. Correccion: usar la clave antigua real de la variable que ya arma la rutina 9986 y no reescribir los registros que grabar_clave_vieja.bbj ya graba (comentar con REM el WRITE de 3720 y el bucle 3730-3770).
- Proteger la llamada: si la clave antigua esta vacia o su grabacion fallo, NO llamar a ACTACT (una clave vacia contabilizaria mal) y dejar un log que lo diga; usar una linea aparte para la llamada real (3821) y que el IF solo salte.
- Un log cortado por un INPUT no prueba que lo siguiente no corrio: el log de la nota 7117 termino en la pantalla del folio porque el programa esperaba el ENTER del usuario (INPUT de 10062). Antes de afirmar "no se ejecuto" revisar si el programa estaba detenido esperando una tecla; fue una conclusion apresurada que hubo que corregir ante el usuario.
- ACTACT trata el tipo "12" como nota de credito del sistema antiguo (invierte el signo) y no tiene listado el tipo "11" del sistema nuevo: coincidencia a confirmar con quien lleva la contabilidad; sin verificar.
- Los documentos ya emitidos sin comprobante no se arreglan con el codigo: se contabilizan a mano o con un programa autorizado; avisar de no repetir emisiones de produccion para probar.

## Evidencia
ACTACT lineas 0014, 0050, 0060, 1206 a 1208, 1720, 1770, 4500; PRO260.bbj 3710, 3720, 3730 a 3770, 3820 y 3821, 10062 y 10075; grabar_clave_vieja.bbj 3000 a 4030; commit base 54cb116 de PRO240.bbj.

## Estado
sin verificar (PRO260.bbj modificado no se ha ejecutado; falta confirmar que ACTACT genera el comprobante y como trata los tipos 11 y 12).

## Donde deberia ir
references/bbj-pitfalls.md y references/sales-integration-defontana.md
