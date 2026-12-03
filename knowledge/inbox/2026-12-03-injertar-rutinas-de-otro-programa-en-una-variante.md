---
titulo: Injertar rutinas de otro programa en una variante: comprobar choques de numeros, destinos de salto y el tamano de la ventana
fecha: 2026-12-03
estado: pendiente de revision
---

Al injertar un bloque de rutinas (136 lineas de integracion, PDF y pantalla del folio) de un programa BBj ya integrado en una variante, funciono este orden: 1) comprobar que ningun numero de linea del bloque exista en el destino y que todas las lineas del destino anteriores al punto de insercion sean menores que el primer numero del bloque; 2) listar los destinos de salto del bloque que quedan fuera de el y confirmar que existen en el destino; 3) inicializar las variables que el bloque usa y la variante no define; 4) aplicar en dos pasos, primero solo copiar las rutinas sin llamarlas y verificar la numeracion, despues conectar la emision.
Trampa de pantalla: si el bloque dibuja mensajes sobre una ventana de otro tamano, hay que igualar tambien la ventana de la variante y mover a la misma fila todas las lineas de edicion que escriben sobre ella; si no, los mensajes caen fuera de la caja.
Trampa de codigo heredado: un GOTO a una linea inexistente cae en la siguiente existente, y puede llevar anos funcionando por accidente; al reemplazar la rutina, apuntar a un destino explicito. Un bloque sin ningun llamador es codigo muerto y no hay que integrarlo.
Sin verificar en servidor: la emision completa de la variante con la clave nueva.
