---
titulo: Ancho de mensajes en pantalla de metacaracter: no llegar a la columna 80
fecha: 2026-12-02
estado: pendiente de revision
---

En pantallas de metacaracter de 80 columnas, un PRINT que termina justo en la columna 80 hace que el ultimo caracter salte al inicio de la linea y descuadre la pantalla. En PRO240, PRO250 y PRO260 la rutina que muestra mensajes de la integracion imprimia 14 columnas de rotulo, 56 de texto y 10 de aviso de ENTER, es decir 80 justas; se bajo el trozo de texto a 50 para dejar margen. El ancho de los mensajes fijos de la misma pantalla se midio sumando la columna inicial y los literales: el maximo fue 77. Que el borde util sea la columna 79 se asumio por el sintoma visto y no se probo en pantalla: sin verificar. Regla practica: calcular rotulo mas texto mas aviso y dejar al menos unas 6 columnas libres.
