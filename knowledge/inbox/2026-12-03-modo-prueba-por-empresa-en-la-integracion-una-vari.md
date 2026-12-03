---
titulo: Modo prueba por empresa en la integracion: una variable de entorno es global y el significado de la bandera es el inverso del esperado
fecha: 2026-12-03
estado: pendiente de revision
---

En la integracion con el ERP externo la bandera de documento de traspaso (isTransferDocument) vale true para REGISTRAR Y CONTABILIZAR SIN enviar al organismo tributario y sin usar folios autorizados: es modo prueba. El usuario penso agregarla para la empresa que sale a produccion, que habria dejado a las dos empresas en prueba. La variable de entorno es una sola para todo el servicio, asi que no sirve para tener una empresa en prueba y otra en real.
Solucion elegida: columna booleana por empresa (NULL = usar la variable global, como antes; 0 = real; 1 = prueba), leida de la fila de la empresa que el servicio ya carga. Se paso el valor de forma explicita a cada funcion que arma el documento, porque varias lo arman ANTES de entrar al bloque que fija las credenciales de la empresa en el contexto asincrono; depender del contexto habria dejado el valor equivocado. Con NULL el comportamiento no cambia, asi que el codigo es seguro de subir antes de cargar la columna... salvo que el modelo declare una columna que no existe en la tabla: entonces toda consulta a la tabla falla. Orden obligatorio: primero el ALTER TABLE, despues subir el servicio.
Metodo: la prueba de la funcion decisoria con una tabla de casos (empresa 1/0/NULL, variable true/false/vacia, valor numerico, texto y booleano) corriendo el fragmento extraido del archivo, sin tocar el archivo de entorno real. Sin verificar contra la base real.
