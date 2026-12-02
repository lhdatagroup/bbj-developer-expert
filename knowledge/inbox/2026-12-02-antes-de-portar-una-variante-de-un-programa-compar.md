---
titulo: Antes de portar una variante de un programa, comparar contra el ORIGINAL y contar los campos del WRITE
fecha: 2026-12-02
estado: pendiente de revision
---

Al evaluar si un programa nuevo (variante de guias directas) se podia igualar a otro ya integrado quitando solo la rebaja de bodega, la comparacion hecha contra el programa ACTUAL mezclaba lo que el proyecto habia agregado. Compararlo contra el ORIGINAL (commit previo a la integracion) mostro la diferencia real: la rebaja era una sola linea, pero ademas el registro del encabezado se grababa con 25 campos y el original del otro programa con 27 (faltaban dos campos al final que el programa de integracion lee con ese orden), la clave se armaba con el esquema antiguo y la emision iba directo al organismo sin pasar por la integracion. Regla practica: antes de decir que dos programas difieren solo en un detalle, comparar contra el original y contar los campos de cada WRITE y de cada READ que los consume.
Otra trampa: un programa de apoyo que duplica un documento con otra clave (clave antigua) esta atado al orden de campos de los archivos de facturas; no sirve tal cual para otro tipo de documento con archivos propios y distinto orden.
