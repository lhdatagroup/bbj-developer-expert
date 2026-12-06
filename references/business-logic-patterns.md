# Business Logic Patterns

Patrones funcionales recurrentes detectados en programas de negocio.

## Registro por patron
- Nombre:
- Problema que resuelve:
- Programas fuente:
- Fragmento de evidencia:
- Cuando reutilizar:
- Riesgos y limites:
- Confianza:

## Patron: regenerar saldos con la misma clave que los programas en linea (probado en servidor, 2026-12-05)
- Problema: un programa que "recalcula" o "regenera" saldos (PRO430 regenera PROEANA) armaba el lote con la clave del documento (`A$[1](1,16)+A$[1](25,11)+A$[2]`), mientras que los programas en linea (PRO220 9086, ACTRVT, GENSALPROEANA.LH) usan el campo 5 de PROGREC como lote. Despues de regenerar, el siguiente traspaso recalculaba el lote de origen y la carga anterior se contaba dos veces (PRO440 mostraba 47 en vez de 27).
- Arreglo: PRO430 5842-5844 usa el campo 5 si mide 46 y es de la misma bodega; si no, la clave del documento.
- Regla: un regenerador debe armar **exactamente la misma clave** que los programas que mueven el saldo en linea. Ante una diferencia, comparar las claves que arma cada programa antes de culpar al programa en linea.
- Confianza: probado en servidor (empresa de pruebas y produccion, BBj 22.14).

## Nota
No generalizar un patron por una sola aparicion.
