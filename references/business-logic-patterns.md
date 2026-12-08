# Business Logic Patterns and Reusable Routines

Patrones funcionales recurrentes detectados en programas de negocio y catalogo de rutinas reutilizables (antes en `reusable-routines.md`).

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

## Rutinas reutilizables
### Tabla
| Rutina/Programa | Responsabilidad | Entradas | Salidas | Dependencias | Reutilizable | Riesgos |
|---|---|---|---|---|---|---|
| Copia de un programa de pantalla para otro archivo | Reutilizar la logica de captura sobre un archivo con el mismo layout sin tocar el original | Periodo y clave (o los pide) | Registro grabado en el mismo archivo de destino | Apertura del archivo, titulo y rotulo cambiados | si, cuando el layout coincide | Calcula el periodo por su cuenta; hereda los saltos rotos del original (sin verificar) |
| Programa de apoyo que duplica un documento de guias con clave antigua | Grabar el registro con la clave antigua tras emitir, para la contabilidad | Clave nueva, empresa de 2 digitos | Encabezado y detalle duplicados con clave antigua | Copia del de facturas con otros archivos y DIM | si, para guias | Orden de campos propio de guias; no pisar si existe; READ con DIM de 27 sobre registros de 25: sin verificar |

## Nota
No generalizar un patron por una sola aparicion.
