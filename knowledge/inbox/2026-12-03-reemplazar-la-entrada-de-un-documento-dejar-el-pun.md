---
titulo: Reemplazar la entrada de un documento: dejar el punto de retorno y revisar quien mas usa la clave
fecha: 2026-12-03
estado: pendiente de revision
---

Al cambiar la clave de un documento (de empresa+tipo+folio digitado a periodo+correlativo automatico) en un programa BBj con varios retornos a la misma etiqueta de entrada, conviene dejar esa etiqueta como punto de entrada y cambiar solo lo que hay adentro, en vez de mover los saltos que vuelven a ella. Antes de reemplazar, listar quien salta a la entrada y quien usa las variables de la clave vieja: si nadie mas las usa, comentar el codigo original con REM dejando el texto visible es seguro.
Trampas encontradas al escribir el cambio: un IF seguido de punto y coma arrastra a la sentencia siguiente, asi que el PRINT que debe correr en las dos ramas va en otra linea; y en scripts Python que escriben lineas BBj con comillas simples hay que usar comillas dobles externas y escapar las dobles internas.
Perdida funcional a avisar: con el periodo fijo en el mes actual no se pueden reabrir guias de meses anteriores, ni las grabadas con la clave antigua. Sin verificar en servidor.
Deuda que queda al quitar la tabla de folios timbrados de la entrada: las lineas que marcan el folio como usado al grabar y lo liberan al eliminar siguen activas y escriben con una clave que ya nadie asigna.
