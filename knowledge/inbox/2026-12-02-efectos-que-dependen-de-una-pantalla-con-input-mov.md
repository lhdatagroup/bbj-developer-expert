---
titulo: Efectos que dependen de una pantalla con INPUT: mover la contabilidad antes y atrapar el error con ERR
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
En PRO260.bbj la contabilidad (ACTACT) corria despues de la pantalla del folio, que espera ENTER; el usuario vio que el comprobante solo aparecia al pulsar ENTER. Se reordeno el flujo y se aseguro el resultado.

## Aprendizaje
- Todo efecto de negocio que deba ocurrir aunque el usuario cierre la pantalla (contabilidad, registro) debe ejecutarse ANTES del INPUT que espera una tecla, no despues: si la ventana se cierra o la sesion se corta, lo que esta detras del INPUT no corre y el documento queda emitido en Defontana sin contabilidad. Ruta de correccion: convertir el bloque en subrutina (agregar RETURN al final) y llamarlo con GOSUB justo antes de la pantalla de exito; comprobar con grep que nadie mas cae en ese bloque por GOTO y que no hay saltos rotos nuevos.
- Un literal en la posicion de un parametro de salida no recibe lo que el programa llamado asigna: en CALL "ACTACT" el parametro SALIDA (16.o) se pasaba como literal 0 y no habia forma de saber si la contabilidad termino bien. Pasar una variable (inicializada para distinguir "no llamada" de "llamada") y registrarla en el log.
- Atrapar un error de ejecucion de un CALL con ERR=linea evita que el programa se detenga antes de mostrar al usuario el resultado de una operacion ya irreversible (la factura ya esta en Defontana): registrar el error con ERR en el log y continuar a la pantalla del folio; el usuario contabiliza a mano.
- Al mover un bloque antes de una pantalla, verificar que todas las variables que usa estan asignadas antes (clave antigua, estado de su grabacion, montos, voucher) y que la pantalla no depende de lo que el bloque produce.
- Antes de corregir un orden de ejecucion, confirmar con un log si el bloque corre o solo esta detras de una espera: aqui [DBG-PRO260 3705] a [3830] demostraron que corria con la clave fija 0111 (version anterior) y que ACTACT volvia en unos 40 ms sin error.

## Evidencia
PRO260.bbj 3644 a 3648, 3700 a 3831 (3820, 3821, 3822, 3823), 10050 y 10062; logs de la nota 7117 y de la factura 45435; ACTACT 0014 y 0440.

## Estado
sin verificar (PRO260.bbj corregido no se ha ejecutado; falta confirmar que aparece el comprobante contable sin pulsar ENTER y como ACTACT trata los tipos 11 y 12).

## Donde deberia ir
references/bbj-pitfalls.md
