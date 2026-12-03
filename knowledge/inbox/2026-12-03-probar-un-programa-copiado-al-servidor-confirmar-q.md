---
titulo: Probar un programa copiado al servidor: confirmar que es la version modificada y revisar validaciones propias de la variante
fecha: 2026-12-03
estado: pendiente de revision
---

El usuario copio un programa al servidor y vio la pantalla antigua y un error de validacion de empresa. Dos causas distintas: 1) las modificaciones estaban solo en la copia de trabajo, sin commit ni push, asi que el servidor corria el original; antes de pedir una prueba hay que confirmar que la version modificada esta realmente en el servidor. 2) La variante tenia una validacion propia que ningun otro programa de la familia hace (lectura de la tabla de maestros con clave de empresa que aborta si el registro no existe); esa validacion venia del original y no de los cambios, pero habria seguido fallando en la version modificada.
Metodo para decidir: buscar si el programa de referencia hace la misma lectura (con el nombre de la clave y del mensaje) y, si no la hace, listar para que se usan las variables que alimenta la lectura (aqui solo pintar el nombre y abrir un nodo contable) antes de proponer quitar la dependencia.
Trampa de herramienta: una busqueda con grep que lleva signo de dolar escapado dos veces devuelve vacio sin error y se confunde con ausencia; usar la herramienta de busqueda por patron para variables terminadas en dolar.
Sin verificar: que la empresa de 2 digitos tomada del nodo coincida con la que espera el chequeo de periodo contable.
