---
titulo: Al mover una caja de una ventana, traer tambien los rotulos que el programa de referencia pone entre cajas
fecha: 2026-12-03
estado: pendiente de revision
---

Al ajustar la altura de una ventana de datos (mover la caja inferior de la fila 8 a la 12 para igualarla al programa de referencia) se dejaron fuera tres lineas de rotulos fijos que el programa de referencia dibuja entre las dos cajas. Las rutinas de emision escriben sobre esas filas (tipo de documento en una, folio en otra), asi que en la variante el texto aparecia suelto, sin etiqueta y sin caja. Regla practica: al igualar una ventana a otra, comparar el bloque completo con diff entre las dos (mismo rango de lineas) y no solo la linea que se esta cambiando; el resultado correcto es que el bloque quede identico byte a byte.
Metodo: cuando las rutinas ya son identicas entre ambos programas (se comprobo comparando linea por linea con el prefijo del programa normalizado), la diferencia esta en lo que dibuja el contenedor, no en la logica; buscar quien escribe en cada fila (@(columna,fila)) y comprobar que existe el rotulo que corresponde.
Sin verificar en pantalla.
