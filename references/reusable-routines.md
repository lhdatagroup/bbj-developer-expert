# Reusable Routines Catalog

Catalogo de rutinas potencialmente reutilizables.

## Tabla
| Rutina/Programa | Responsabilidad | Entradas | Salidas | Dependencias | Reutilizable | Riesgos |
|---|---|---|---|---|---|---|
| Copia de un programa de pantalla para otro archivo | Reutilizar la logica de captura sobre un archivo con el mismo layout sin tocar el original | Periodo y clave (o los pide) | Registro grabado en el mismo archivo de destino | Apertura del archivo, titulo y rotulo cambiados | si, cuando el layout coincide | Calcula el periodo por su cuenta; hereda los saltos rotos del original (sin verificar) |
| Programa de apoyo que duplica un documento de guias con clave antigua | Grabar el registro con la clave antigua tras emitir, para la contabilidad | Clave nueva, empresa de 2 digitos | Encabezado y detalle duplicados con clave antigua | Copia del de facturas con otros archivos y DIM | si, para guias | Orden de campos propio de guias; no pisar si existe; READ con DIM de 27 sobre registros de 25: sin verificar |
| PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | PENDIENTE | por evaluar | PENDIENTE |
