---
titulo: SaveDebitNote: details no puede ir vacio, a diferencia de SaveCreditNote
fecha: 2026-12-02
estado: pendiente de revision
---

Prueba real contra Defontana al emitir una nota de debito que anula una nota de credito: SaveDebitNote respondio "El documento debe contener al menos una linea de detalle" cuando details iba vacio, mientras que SaveCreditNote si acepto details vacio para anular. Por lo tanto los dos servicios no se pueden tratar igual: la nota de debito necesita enviar las lineas del documento (contrato DebitNoteDetailInput). La secuencia de errores fue util para ir descubriendo los campos obligatorios: primero un error interno por bloques ausentes (clientAnalysis y storage), luego el mensaje de la linea de detalle. Sin verificar todavia: el valor de debitNoteType para anular y si basta con cuentas contables vacias.
