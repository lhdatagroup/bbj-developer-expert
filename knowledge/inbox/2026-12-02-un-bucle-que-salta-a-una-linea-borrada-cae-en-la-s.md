---
titulo: Un bucle que salta a una linea borrada cae en la siguiente rutina: restaurar el bloque y comparar saltos rotos entre programas
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
En PRO260.bbj (copia antigua de PRO240.bbj) se corrigio la rutina de eliminar un documento: faltaban las lineas 2390-2440 y habia una variable mal escrita en 2825.

## Aprendizaje
- Cuando se borran lineas de un bloque, los GOTO que apuntaban a ellas no fallan: BBj continua en la siguiente linea que EXISTA. En PRO260.bbj el bucle de borrado (2360 y 2365) terminaba con GOTO 2390 inexistente y caia en 2600 (ELIMINA FACTURA), ejecutando una rutina ajena. Cuatro saltos (2360, 2365, 1126 y 9025) dependian de 2390 y 2420. Para detectarlo: listar la siguiente linea existente despues del ultimo numero del bloque (awk) y comprobar quien salta al hueco.
- Una variable con nombre mal escrito (FLAFAC$ en vez de CLAFAC$) no da error si se usa como clave de REMOVE: queda vacia. Buscar con grep cuantas veces aparece un nombre sospechoso en todo el programa: si aparece una sola vez y nunca se asigna, es un error de escritura.
- Metodo para auditar una copia: comparar el conjunto de saltos rotos del verificador de la copia contra el original (script que ejecuta check_bbj_numbering.py en ambos y calcula la diferencia de conjuntos); lo propio de la copia debe quedar vacio. En PRO260.bbj quedaron 28 contra 30 de PRO240.bbj, ninguno propio.
- El comentario de un bloque restaurado copiado de otro programa puede hablar de otra persona o contexto ("el cambio del otro equipo borro..."): reescribir el comentario con el motivo propio al copiar.

## Evidencia
PRO260.bbj 2360, 2365, 2390-2440 (agregadas), 2825 (CLAFAC$), 2600; diff de 8 lineas agregadas y 1 corregida; verificador: sin saltos rotos propios.

## Estado
sin verificar (PRO260.bbj modificado no se ha ejecutado en el servidor del usuario).

## Donde deberia ir
references/bbj-pitfalls.md
