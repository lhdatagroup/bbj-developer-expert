---
titulo: Una variante de un programa puede tener captura propia: inventariar lo que tiene antes de elegir la base
fecha: 2026-12-02
estado: pendiente de revision
---

Al decidir si una variante de un programa de guias (guia directa) se construia copiando el programa ya integrado y quitando la bodega, el inventario de lineas que solo existian en la variante mostro mucho mas que la bodega: captura de cuenta contable y centro de costo por linea, listado de productos tomado del stock de la bodega, dos tipos de documento y correlativo por puntero. Partir del programa integrado habria perdido todo eso. Regla practica: antes de elegir cual programa es la base, listar las lineas que solo tiene cada uno y decidir con el usuario que conservar; despues injertar lo probado (clave nueva, registro completo, emision por la integracion) en el que tiene mas captura propia.
Otra trampa de nombres: dos programas parecidos pueden llamar distinto a la misma bodega (BODEGA$ y BODVTA$) y el programa de integracion lee solo una; unificar antes de integrar o llega vacia.
Tambien: la rutina que calcula el folio de un documento (folios timbrados del organismo) deja de aplicar cuando el folio lo asigna el ERP externo al emitir, y se reemplaza por el correlativo automatico de la clave nueva.
