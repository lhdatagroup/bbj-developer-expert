---
titulo: Pantalla negra al salir de una ventana: POP duplicado entre la rutina y el GOTO de salida
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Tras integrar la emision de guias en PRO250.bbj, el usuario reporto que al salir de las pantallas la consola quedaba en negro con el mensaje "Documento emitido por S.I.I.". Los logs mostraron la emision correcta (folio 16370) y el [P] fallando por tipo 80.

## Aprendizaje
- Causa: PRINT 'POP' cierra una ventana por cada ejecucion. La rutina nueva 10075 ya hacia POP al terminar la emision y el 3890 original de PRO250.bbj hacia otro PRINT 'POP'; GOTO 2093. El segundo POP cerraba la pantalla principal y dejaba todo en negro. PRO240.bbj evita el problema porque su 3890 solo hace GOTO 2090 y los POP viven solo en las rutinas de mensaje (una vez por salida). Regla: contar los POP de cada camino de salida contra los GMSOMB abiertos (uno abre, uno cierra) y no cerrar la misma ventana en la rutina y en quien la llama.
- Trampa heredada: PRO250.bbj 3760 hace WRITE (CANAL) y PRO250.bbj nunca abre CANAL (PRO240.bbj lo abre en 5115, "VTAGFAC"+APER$); tampoco el original d4d3b83 lo abre. Al saltar a un bloque heredado verificar que abre todos los canales que usa.
- Al reemplazar una llamada por otra, el codigo que estaba despues (3700-3820: clave antigua 0180+folio, copia de lineas y ACTRVT que rebaja bodega) sigue ejecutandose si el flujo cae en el: mi afirmacion anterior de que "no se ejecutaba" era incorrecta. Verificar con el flujo real (RETURN de GOSUB cae en la linea siguiente) y no suponer.
- Un cambio de numeracion que deja de usar un destino inexistente (GOTO 2093) lo saca de la lista de saltos rotos del verificador.

## Evidencia
PRO250.bbj 3632, 3635, 3890, 10030, 10075; PRO240.bbj 3890 y 5115; log [DBG-PRO250 10055] folio 16370 y [DBG-PDF] estado 994.

## Estado
sin verificar (el cambio en 3890 no se ha ejecutado en el servidor del usuario); el bloque 3700-3820 sigue activo y puede rebajar stock.

## Donde deberia ir
references/bbj-pitfalls.md y references/ui-patterns.md
