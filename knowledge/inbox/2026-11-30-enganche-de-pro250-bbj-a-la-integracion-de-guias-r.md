---
titulo: Enganche de PRO250.bbj a la integracion de guias: reemplazo de ACTF30 y diff exacto
fecha: 2026-11-30
estado: pendiente de revision
---

## Contexto
Se integro la emision de guias de PRO250.bbj con integracion_guia.bbj (reemplazo de la llamada a ACTF30.GSO/GCO) para probar desde el programa real. Cambio solo en daire_github, sin commit ni ejecucion en el servidor.

## Aprendizaje
- Antes de copiar el patron de otro programa mirar todo lo que hace: la integracion de PRO240.bbj incluye reenvio, mensajes, desglose de data!, folio en pantalla, PDF y clave antigua (grabar_clave_vieja.bbj, ACTFOL, VTATSII, ACTRVT); para la primera prueba de la guia se copio solo emitir, mostrar folio o error y reenviar, y marcar ESTADO$=3.
- Insertar en un programa existente: usar rangos de numeracion libres verificados con awk (0056-0058, 9500-9645, 10000-10075) y comprobar el diff contra el original. Un diff mostro como "quitada" la ultima linea solo porque el original no termina en salto de linea: quitar el \n final agregado deja el archivo identico salvo lo editado. Comparar con diff y contar lineas '<' (quitadas) y '>' (agregadas).
- check_bbj_numbering.py marca saltos a lineas inexistentes que ya estaban en el original (22 en PRO250.bbj): hay que compararlo contra una copia del original y revisar que las lineas NUEVAS no tengan saltos rotos; el original salta a 2093 y 2100 que no existen y BBj continua en la siguiente linea existente.
- Habilitar la integracion solo para el usuario de pruebas (CODUSU$="0000", SW_INTEGRACION_API) como PRO240.bbj evita romper al resto mientras se prueba, pero al reemplazar ACTF30 los demas usuarios no pueden emitir guias: advertirlo.
- Reenviar tras "sin respuesta" puede duplicar una guia si el Node no busca guia previa por externalDocumentID: dejar advertencia en el codigo.

## Evidencia
PRO250.bbj 0056-0058, 3606-3632, 9500-9645, 10000-10075; diff: 2 lineas quitadas (3610, 3620) y 48 agregadas; verificador ok en orden y con los mismos 22 saltos rotos del original.

## Estado
sin verificar (PRO250.bbj modificado no se ha ejecutado en el servidor; sintaxis INPUT sin lista y PRINT con 'YELLOW' copiada de PRO240.bbj)

## Donde deberia ir
references/sales-integration-defontana.md (guias) y references/bbj-pitfalls.md
