---
titulo: Copiar el flujo de entrada de otro programa: respetar quien pide cada dato y cuando, no fusionarlo en una sola pantalla
fecha: 2026-12-03
estado: pendiente de revision
---

Al igualar la entrada de un programa BBj a la de otro, la primera version fusiono en una sola pantalla dos cosas que el programa de referencia separa: la clave automatica (primer folio libre, pintada al entrar y despues de cada documento sin pedir nada) y la reapertura de un documento (periodo y numero en dos campos, a los que se llega solo con F1 desde el cliente). El usuario lo detecto mirando la primera linea de la pantalla. Regla practica: antes de reescribir una entrada, trazar en el programa de referencia quien salta a cada linea (retornos del final, F1 de cada pantalla) y reproducir esa misma red de saltos; no inventar un flujo equivalente.
Metodo que funciono: reutilizar los mismos numeros de linea del programa de referencia donde estan libres (aqui 0400-0535), usar otro tramo libre para lo que choca con lineas existentes (el numero en 0550-0590 porque 0600 ya era la bodega), y cambiar los tres retornos del final al punto de entrada nuevo. Las lineas del flujo anterior se dejan como REM con un texto que explica donde se movio la funcion, para que ningun GOTO que apunte alli caiga en una linea inexistente.
Trampa: la primera pantalla de captura de una funcion auxiliar (Ctas.Ctes. con F3) se perdio al copiar el flujo de otro programa donde F3 significa ayuda; avisar al usuario de cada tecla cuyo significado cambia. Sin verificar en servidor.
