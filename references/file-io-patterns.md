# File I/O and Data Patterns

Patrones de manejo de archivos y de acceso a datos en BBj observados en codigo real (antes repartidos con `bbj-database.md`).

## Puntos de analisis
- OPEN/CLOSE y control de canales.
- READ/WRITE/EXTRACT/FIND y manejo de errores.
- Bloqueos, concurrencia y tiempos (si aplica).

## Ficha
| Patron | Programa | Riesgo | Buen uso | Confianza |
|---|---|---|---|---|

## Patron: listado externo guardado en MKEYED (verificado)
- Un servicio lento se consulta una vez y su resultado se guarda; la pantalla lee del archivo.
- Registro de ancho fijo (600 bytes) con claves 0, 1 y 2. Si cambia la estructura, **el archivo debe borrarse y recrearse**.
- **Upsert que respeta lo local:** actualizar campos del servicio externo, conservar los campos grabados localmente (marca, folio, usuario, fecha de integracion).
- **Reconciliar** contra el archivo "verdad" (adquisiciones): si el documento ya no existe, bajar la marca.
- Un modulo concentra todo el acceso al archivo (operaciones numeradas) y las pantallas no lo abren.
- Todo `READ` de un registro del archivo debe usar la **misma lista de campos** que el `WRITE`. Al agregar un campo, actualizar todos los `READ`/`WRITE` (en el caso real, 22 campos).
- Orden de salida: el orden del archivo es el de la clave. Ordenar para el usuario se hace en la grilla, no en el acceso a datos.

## Patron: archivos con sufijo de anio
`OPEN (ch,ERR=lbl)"MAECOST."+AP$` con `AP$="26"`. Si no abre, el canal queda en 0 y la salida muestra solo el codigo. Los nombres (cuenta, centro, item) se leen aparte y se agregan como campos extra a la linea.

## Acceso a datos y maestros
Patrones de acceso a datos observados en el entorno del usuario.

### Que registrar
- Apertura de archivos/tablas y selecciones de datos.
- Uso de SQL, cursores, claves e indices cuando aplique.
- Operaciones de insercion/actualizacion/eliminacion.
- Manejo de errores de base de datos.
- Estructura del maestro usado por ayudas UI: key/knum, largo de codigo, posicion de descripcion y layout de registro.

### Ficha de patron
- Nombre:
- Programa fuente:
- Seccion/rutina:
- Fragmento minimo:
- Riesgos:
- Confianza:

### Regla
No asumir motores externos (MySQL/PostgreSQL/etc.) sin evidencia.
No asumir layout de archivo maestro sin formato verificable.

### Nota sobre formatos externos (.doc/.docx)
Si el layout llega en Word y no es legible como texto en el entorno de analisis:
- Marcar la estructura como pendiente de confirmar.
- Solicitar version legible (txt/markdown/pdf) o tabla de campos exportada.
