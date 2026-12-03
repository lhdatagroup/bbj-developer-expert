---
titulo: Igualar la pantalla de dos programas BBj: un REM despues de ELSE en la misma linea y datos que se pisan en una fila
fecha: 2026-12-03
estado: pendiente de revision
---

Al igualar la pantalla de una variante con la del programa de referencia en BBj se encontraron tres trampas. 1) Comentar con REM solo una parte de una linea IF ... ELSE ... dejo el REM dentro del ELSE y se perdio una asignacion que iba despues del punto y coma: al quitar una pintura de pantalla en una linea con varias sentencias, reescribir la linea completa conservando las asignaciones y poner el REM al final, no en medio. 2) Una pintura de un dato (la caja fija) estaba escrita en la misma fila y columna que otra (el nombre de la bodega), por lo que la pisaba y en la captura se veia el dato equivocado; al comparar capturas de dos programas, buscar todos los PRINT @(columna,fila) que apuntan a la misma posicion. 3) Una validacion de empresa leida de una tabla de maestros y el nombre de la empresa en la cabecera existian solo en la variante; el programa de referencia mostraba la clave nueva en esa fila. Mostrar la clave en la posicion de la cabecera implica mover tambien el campo de entrada que dibuja los guiones bajos en esa posicion.
Metodo: tabla de diferencias entre las dos pantallas (titulo, cada fila, quien pinta cada posicion) y luego un unico script con comprobaciones de coincidencia unica; verificar despues con una busqueda de todas las posiciones tocadas. Un script que falla en una comprobacion a mitad puede dejar el archivo a medias: revisar el diff antes de seguir.
Sin verificar en servidor: el aspecto final de la pantalla.
