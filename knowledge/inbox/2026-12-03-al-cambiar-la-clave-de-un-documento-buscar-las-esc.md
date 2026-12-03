---
titulo: Al cambiar la clave de un documento, buscar las escrituras que usan la clave vieja como valor en otras tablas
fecha: 2026-12-03
estado: pendiente de revision
---

Al dejar de usar los folios timbrados del organismo (tabla de folios) en un programa BBj con clave nueva, quedaron escrituras activas que ya no tenian sentido: una escribia con una variable que nadie asignaba (grababa una fila con clave vacia en cada documento nuevo) y otra escribia al eliminar un fragmento de la clave del documento como si fuera un folio (con la clave nueva grababa una fila basura). Revisar solo la lectura de la tabla no basta: hay que buscar tambien todos los WRITE a esa tabla y comprobar de donde sale cada valor que escriben.
Metodo que funciono: buscar las asignaciones de la variable (no solo sus usos), buscar quien llama a la rutina que la asignaba, y comentar con REM dejando el texto original visible en la misma linea. Una rutina sin ningun llamador es codigo muerto y no hace falta tocarla.
Hallazgo adicional: el mismo defecto ya existia en el programa de referencia (la escritura al eliminar usaba un fragmento de la clave nueva), asi que conviene avisar al usuario antes de corregir un programa que ya esta en uso.
Los registros que ya se escribieron mal en la tabla siguen ahi: avisar a quien administra los folios. Sin verificar en servidor.
