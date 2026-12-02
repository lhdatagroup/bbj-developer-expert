---
titulo: Contabilidad que no se genera tras emitir: prefijo fijo en la clave y programa externo ACTACT ilegible
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Tras emitir la primera nota de credito (tipo 12, folio 7116) desde PRO260.bbj el usuario reporto que no hay comprobante contable (voucher 7) y que la contabilidad debe generarse para cada documento, tambien las facturas.

## Aprendizaje
- Antes de concluir que algo no corrio, comprobar si el log podia mostrarlo: PRO260.bbj tenia 1 println en las lineas 3640 a 3900 contra 12 de PRO240.bbj, asi que la ausencia de mensajes de 3705, 3805 y 3820 no prueba que el bloque no se ejecuto. Comparar la cantidad de logs entre el programa y su original antes de interpretar un log.
- El bloque de contabilidad (3700 a 3820) solo corre DESPUES de pulsar ENTER en la pantalla del folio (INPUT de 10062 con salida a 10075); si el usuario sale de otra forma el bloque no corre. Seguir el flujo real desde el GOSUB de la pantalla de exito.
- La clave de la linea 3710 se arma con un prefijo FIJO "0111" (empresa 01 y tipo 11) para todos los documentos: para una nota de credito (tipo 12) y para la empresa 90 no corresponde, porque la clave antigua real grabada fue 90120000007116 por grabar_clave_vieja.bbj, que si usa el codigo de empresa y el tipo emitido. ACTACT recibe esa clave: es la hipotesis de por que no se genera el comprobante. SIN VERIFICAR porque ACTACT no esta en ningun repositorio y no se puede leer.
- Historia util: en el programa base la contabilidad se hacia al GRABAR (linea 1710 con la clave periodo mas comprobante) y se revertia al eliminar (linea 2410, bandera 1); el otro equipo comento 1710 al integrar Defontana y dejo el ACTACT de emision (3820) con la clave de prefijo fijo. Para entender un flujo, revisar el commit base con git show y buscar las llamadas CALL "ACTACT".
- No cambiar logica contable a ciegas: cuando un programa externo no esta disponible, agregar logs que solo lean variables y pedir el programa al usuario antes de proponer un arreglo. Verificar que las variables de los logs esten asignadas (la empresa y el nodo se asignan en la linea 0025) para que el log no corte el flujo con error 11.
- Advertir al usuario que repetir emisiones de produccion para probar contabilidad genera asientos incorrectos que luego hay que revertir.

## Evidencia
PRO260.bbj lineas 1710 (comentada), 2410, 2810, 3632, 3705, 3710, 3720, 3805, 3820, 3830 y 10062 a 10075; commit base 54cb116 de PRO240.bbj; log de la nota 7116.

## Estado
sin verificar (no se ha ejecutado nada con los logs nuevos; ACTACT no leido; causa de la falta del comprobante sin confirmar).

## Donde deberia ir
references/bbj-pitfalls.md y references/sales-integration-defontana.md
