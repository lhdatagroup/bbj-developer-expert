---
titulo: Sintaxis rechazada: cortar expresion entre parentesis, y contar campos al saltar con asterisco
fecha: 2026-12-02
estado: pendiente de revision
---

1) Sintaxis rechazada en el servidor del usuario (error 20, Syntax error): cortar con subcadena una expresion entre parentesis, por ejemplo (A$+FILL(6))(1,6), dentro de un STR con mascara o de un PRINT. Alternativa que funciono: asignar a una variable intermedia (M$=A$+FILL(6); M$=M$(1,6)) y usar la variable en la mascara.
2) Un error 43 (Mask error in STR) con mascara de letras X fijas sobre un campo de texto se resolvio completando y cortando el texto al largo de la mascara antes de aplicarla; la causa exacta del error original no se confirmo.
3) Al saltar campos con asterisco en un READ para llegar a campos agregados al final de un registro, contar los campos de la lista del WRITE y no los de otro READ: un asterisco de mas hace leer el campo siguiente (se leyo el folio como si fuera el tipo). Verificar con el log del valor leido en la primera prueba.
