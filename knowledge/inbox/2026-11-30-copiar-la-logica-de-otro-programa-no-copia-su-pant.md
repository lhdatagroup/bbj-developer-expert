---
titulo: Copiar la logica de otro programa no copia su pantalla: ventana, filas y defecto de PRO240.bbj 3180
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
La primera integracion de PRO250.bbj funciono (folio 16369) pero el usuario noto que faltaban el mensaje de espera, el folio en amarillo y otros detalles de UI/UX que PRO240.bbj ya tenia resueltos. Se igualo la interfaz.

## Aprendizaje
- Correccion del usuario: al integrar copie solo la logica (llamada, error, reenvio) y no la pantalla. La causa fue geometrica: PRO250.bbj abria la ventana con GMSOMB 0,10,80,14 (cuadro en la fila 10, inputs en la 11) y PRO240.bbj con GMSOMB 0,08,80,16 (cuadro en la 12, inputs en la 13); los PRINT @(0,13) y @(18,11) copiados caian fuera de la ventana. Antes de copiar rutinas de pantalla comparar la geometria de la ventana (GMSOMB, BOX, filas de INPUT) de origen y destino.
- Al igualar la ventana hay que mover TODAS las entradas que usan la fila vieja (en PRO250.bbj las seis de edicion 3050, 3180, 3210, 3310, 3410, 3510 y 3560), no solo las nuevas.
- Defecto encontrado en PRO240.bbj 3180: el cursor del digito esta en @(21,19) cuando el original de produccion tenia @(21,9) en la misma fila que el texto; al subir el texto a la fila 13 el cursor quedo desalineado. Se comprobo con git show del commit base. Al copiar una linea, compararla con el original y no asumir que la version actual es correcta.
- Las rutinas copiadas dependen de variables que las alimentan: el desglose 9900 de PRO240.bbj necesita data! y deja D_FOLIO$ para el folio en amarillo; sin llamarlo (9546) y sin inicializar D_FOLIO$ el folio quedaria sin asignar. integracion_guia.bbj debio devolver data! como parametro opcional del ENTER, al final, para no romper llamadas con menos parametros.
- Copiar rutinas con un script que cambia solo los textos de log, valida que ningun numero choque con lo existente y que no haya saltos rotos en lo copiado.

## Evidencia
PRO250.bbj 3010, 3050, 3162-3168, 3180, 9546, 10050-10093 y rutinas 9800-9985 copiadas de PRO240.bbj; diff 109 insertados y 20 modificados respecto del commit 1ef7249; verificador ok en orden y con los mismos 22 saltos rotos del original.

## Estado
sin verificar (la pantalla no se ha visto ni ejecutado en el servidor; filas y columnas derivadas del codigo de PRO240.bbj). El PDF de guias sigue bloqueado por integracion_pdf.bbj linea 35 (solo tipo 11).

## Donde deberia ir
references/bbj-pitfalls.md y references/ui-patterns.md
