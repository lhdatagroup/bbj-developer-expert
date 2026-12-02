---
titulo: Releer el tipo guardado en el registro antes de pedir el PDF de un documento emitido
fecha: 2026-12-02
estado: pendiente de revision
---

En PRO260.bbj la variable del tipo de documento emitido puede traer el tipo de otra emision de la misma sesion, asi que un valor por defecto aplicado solo si esta vacia no basta. Para la opcion de PDF del menu de un documento ya emitido conviene releer el campo del tipo directamente del registro del documento actual, saltando los campos previos con asterisco, con DOM y ERR hacia la linea siguiente, y dejar el tipo de factura solo si el registro no lo trae. Lectura de mas variables que campos en registros antiguos: sin verificar en servidor.
