---
titulo: No asumir que un programa hace algo: comprobar que se ejecuta antes de tomarlo como modelo
fecha: 2026-12-03
estado: pendiente de revision
---

Se propuso crear un programa de apoyo (clave antigua para guias) diciendo que el programa de referencia ya lo hacia, pero ese programa solo tenia un bloque heredado que se saltaba con un GOTO y nunca grababa la clave antigua. El usuario lo detecto al preguntar como lo hacia el de referencia. Regla practica: antes de usar un programa como modelo de un comportamiento, buscar la llamada real (CALL, GOSUB) y confirmar que esa ruta se ejecuta; un bloque comentado o saltado no cuenta.
Patron que funciono para duplicar un registro con otra clave en archivos de guias: copiar el programa de facturas y cambiar solo los archivos y el DIM de campos, leer el detalle con un DIM generico de N campos en vez de nombrar cada campo, y no pisar si la clave nueva ya existe.
Trampas del cambio: guardar la empresa de 2 digitos en una variable propia al arrancar porque NODO$ se reasigna mas adelante; poner la llamada en su propia linea (un IF con punto y coma arrastra a la sentencia siguiente); asignar el estado de error antes del CALL para que un ERR deje un valor distinto de cero.
Sin verificar en servidor: READ con DIM de 27 sobre un registro de 25 campos (guias antiguas) y que la clave antigua no choque con folios existentes.
