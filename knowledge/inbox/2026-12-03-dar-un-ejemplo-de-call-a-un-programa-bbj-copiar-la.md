---
titulo: Dar un ejemplo de CALL a un programa BBj: copiar la llamada real de un programa que ya funciona, no armarla de la firma documentada
fecha: 2026-12-03
estado: pendiente de revision
---

Se dio al usuario un bloque de prueba para llamar a un programa de consulta que exige que el llamador cree una lista Java (ArrayList) y se la pase como ultimo parametro. El bloque (con use y new ArrayList sin nombre completo) devolvio el error de lista ausente aunque el usuario la creo: no se pudo confirmar la causa exacta. El programa que ya funciona en produccion la crea con el nombre completo de la clase (new java.util.ArrayList()), sin use, y la pasa por una variable propia. Regla practica: antes de dar un ejemplo de llamada, buscar con grep como lo llama un programa que ya funciona y copiar sus lineas casi literales (aqui las lineas que crean la lista, inicializan los parametros de salida y llaman), cambiando solo el dato que interesa.
Observacion: el ENTER del programa llamado lleva ERR=*next, asi que si la llamada no coincide con los parametros las variables quedan sin valor y el error que se ve es el de la validacion posterior, no el de la firma. Un mensaje de validacion de un parametro puede ser un problema de la forma de llamar, no del dato.
Sin verificar: si el use dentro de un programa suelto o la forma de ejecutarlo desde consola fue la causa.
