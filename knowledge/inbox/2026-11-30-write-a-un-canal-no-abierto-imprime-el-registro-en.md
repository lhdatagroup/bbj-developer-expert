---
titulo: WRITE a un canal no abierto imprime el registro en consola; instruccion ESCAPE suelta vs etiqueta
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Tras saltar el doble POP en PRO250.bbj el usuario vio varias cosas impresas en pantalla al emitir una guia. Despues pidio quitar un ESCAPE de la "linea 1742" (que no existia) y subir los commit.

## Aprendizaje
- Sintoma: al ejecutarse el bloque heredado 3700-3820 de PRO250.bbj se imprimio en la consola el detalle de la guia (clave antigua 0180+folio+item, producto, precio, fecha y los campos 5 a 9). La causa mas probable es WRITE (CANAL) en 3760 con CANAL sin abrir (PRO250.bbj nunca lo abre; PRO240.bbj lo abre en 5115): no hubo ERROR de BBj visible y el registro aparecio en la pantalla. Mecanismo exacto sin verificar. Regla: si un WRITE o READ sobre un canal no abierto imprime en pantalla en vez de fallar, revisar los LET canal=UNT / OPEN del programa.
- Decision previa del usuario ("dejar que corra 3700-3820") se tomo con informacion incompleta mia; al ver el efecto real el usuario pidio quitarlo. Al presentar una opcion con consecuencias (stock, clave antigua), verificar antes lo que ejecuta el codigo y no afirmar que "no se ejecuta".
- Numero de linea citado por el usuario que no existe (1742): buscar la mas cercana por transposicion u omision de digito (10742 ESCAPE) y confirmarlo antes de editar. Distinguir ESCAPE instruccion suelta (depuracion, detiene el programa: 10742) de la etiqueta con dos puntos ESCAPE: (manejo de error: 10200) y de un SETESC; no quitar las etiquetas.
- Para quitar una instruccion sin renumerar ni romper saltos, reemplazarla por un REM en la misma linea y comprobar con grep que nadie salta a ella.

## Evidencia
PRO250.bbj 3634 (GOTO 3890 salta 3700-3820), 3760, 10742 (ESCAPE quitado), 10200 y 14200 (etiquetas conservadas); commits 6374820, d43d7c9 y 4a7bb4f.

## Estado
sin verificar en servidor (el salto de 3700-3820 y la pantalla limpia aun no se han probado).

## Donde deberia ir
references/bbj-pitfalls.md
