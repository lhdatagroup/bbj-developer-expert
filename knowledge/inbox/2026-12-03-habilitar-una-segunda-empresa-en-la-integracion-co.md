---
titulo: Habilitar una segunda empresa en la integracion con el ERP externo: donde van las credenciales y que tablas validar
fecha: 2026-12-03
estado: pendiente de revision
---

En la integracion de ventas con el ERP externo las credenciales (cliente, compania, usuario y clave) NO van en el archivo de entorno: se guardan en la tabla de empresas del servicio intermedio, en cuatro columnas de la fila de cada empresa, y la empresa se identifica por el directorio del sistema legado (la misma llave que manda BBj en cada documento). El servicio las lee por esa llave y usa solo las de esa empresa, nunca las de otra. Un error de tipeo en el directorio (daite en vez de daire) hace que el servicio responda que no encuentra la empresa.
Tablas por empresa: los siete maestros del ERP (moneda, condicion de pago, unidad de medida, vendedor, sucursal, bodega, tipo de documento) mas despacho, traslado y tipo de documento de referencia; todas con id_empresa y un codigo propio que se ingresa a mano y que el servicio de sincronizacion deja en NULL. Globales, sin empresa: tipo de DTE y estados. Las tablas de movimiento se llenan solas al emitir.
Metodo para validar una empresa nueva contra una ya probada: consulta de solo lectura que compare conteos por empresa y liste los codigos propios de la empresa de referencia que faltan en la nueva; mostrar la clave solo como cargada o falta, nunca su valor. No se tiene acceso a la base desde el asistente: entregar el script para que lo corra el usuario. Sin verificar que los nombres de tabla coincidan con la base real.
