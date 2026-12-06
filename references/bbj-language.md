# BBj Language Notes

Resumen operativo del lenguaje BBj. Dos fuentes, siempre separadas:
- **[doc]**: documentacion oficial BASIS (pagina en [indice de documentacion oficial](./bbj-official-docs.md)). Describe el comportamiento esperado; no prueba que funcione igual en el servidor del usuario (BBj 22.14).
- **[prod]**: visto funcionar en el servidor del usuario (programa y linea citados).

Si [doc] y [prod] no coinciden, manda [prod] y se registra la diferencia en [preguntas pendientes](./unresolved-questions.md).

## Limites
- No inventar sintaxis ni funciones. Si un verbo, funcion u opcion no esta aqui ni en los programas del usuario, abrir su pagina oficial (patron de URL en [bbj-official-docs.md](./bbj-official-docs.md)) antes de proponerlo, y marcarlo *(sin verificar)*.
- Ver tambien: [codigos de error](./bbj-error-codes.md), [trampas frecuentes](./bbj-pitfalls.md), [compatibilidad por version](./version-compatibility.md).

---

## 1. IF / THEN / ELSE / FI [doc]
- Todo lo que sigue a `THEN` (o a `ELSE`) en la misma linea es condicional, incluidos los `;` siguientes. Por eso `IF c THEN a; b` ejecuta `b` solo si `c` (confirmado tambien en [prod]).
- **`FI` (o `ENDIF`) cierra el IF dentro de la misma linea**: `IF c THEN a FI; b` ejecuta `b` siempre. Sin `;` antes del `FI`. Ejemplo oficial: `1020 IF FID(1)="LP" THEN PRINT (1)'FF' FI; PRINT (1)HEADER$`.
- Cada `ELSE` pertenece al `THEN` mas reciente sin `ELSE`; cada `FI` al `IF` mas reciente sin `FI`.
- BBj admite IF de varias lineas terminado en `FI`/`ENDIF`. Un IF de una sola linea sin `FI` termina implicitamente al final de la linea: un `FOR` abierto dentro de un `ELSE` de una linea **no** sigue en las lineas siguientes (en BBx si). Reescribir como IF de varias lineas.
- Regla de la casa (se mantiene): en codigo nuevo, una sentencia condicional por linea o `GOTO` explicito; usar `FI` solo si el programa ya lo usa.

## 2. Bucles y la pila FOR/GOSUB/WHILE [doc]
- `FOR ... NEXT` **ejecuta el cuerpo al menos una vez**: el limite se revisa en el `NEXT`. Con `N=0`, `FOR I=1 TO N` corre una vez (confirmado en [prod]). Proteger con `IF N=0 THEN GOTO ...` o usar `WHILE`.
- `WHILE cond ... WEND`: si la condicion es falsa al inicio, no entra. `REPEAT ... UNTIL cond`: entra siempre una vez.
- `STEP 0` da error 44.
- `FOR`, `WHILE`, `REPEAT` y `GOSUB` comparten **una sola pila**. Salir de un bucle o de una subrutina con `GOTO` deja la entrada en la pila. Formas correctas:
  - `BREAK`: sale del bucle (o termina un `CASE`) y sigue despues del `NEXT`/`WEND`/`UNTIL`/`SWEND`.
  - `CONTINUE`: salta al siguiente `NEXT`/`WEND`/`UNTIL`. Sin bucle activo da error 27.
  - `EXITTO linea`: salta como `GOTO` y **saca una entrada** de la pila. Es la forma documentada de salir de un `WHILE` y de abandonar una subrutina hacia otro destino que no es el `RETURN`.
- `RETURN`, `EXITTO`, `EXIT`, `RETRY`, `RELEASE` en una linea compuesta solo pueden ir seguidos de `ELSE`, `FI` o `REM`.

## 3. SWITCH / CASE / SWEND [doc]
- `SWITCH`, `CASE` y `SWEND` deben ir **al inicio de la linea** (puede haber etiqueta antes). Una linea con `SWITCH` solo admite despues un `REM`. Un `SWEND` por cada `SWITCH`.
- El valor se compara como entero de 32 bits.
- **Caida al siguiente CASE (fallthrough)**: si el codigo de un `CASE` no termina en `BREAK` o `EXITTO`, sigue ejecutando los `CASE` siguientes (los `CASE` se ignoran como si fueran etiquetas). Revisar cada `CASE` al agregar uno nuevo.
- Patron del usuario en EVENTOS: `SWITCH OBJ` + `CASE n` + `EXITTO PRINCIPAL` ([prod], programas graficos tipo MAE420).

## 4. GOSUB, callbacks y EXITTO [doc]
- `GOSUB` guarda el retorno en la pila; `RETURN` vuelve a la sentencia siguiente al `GOSUB`.
- Un callback registrado con `setCallback(evento,"ETIQUETA")` o `CALLBACK(...)` se ejecuta como un **GOSUB implicito**: la rutina termina con `RETURN`, o con `EXITTO` si debe volver a otro punto (por eso los programas del usuario usan `EXITTO PRINCIPAL`). Con la forma `"programa::entrada"` es un **CALL implicito**: `ENTER` opcional y `EXIT` obligatorio.
- `setCallback` se registra antes de `PROCESS_EVENTS` o dentro de una rutina de evento. Si se registra dos veces para el mismo evento y control, gana el ultimo. Si la etiqueta no existe, `PROCESS_EVENTS` da error 21.
- `CALLBACK(ON_BUTTON_PUSH,"prog::entrada",0,101)`: el segundo parametro debe ser un string (`prog::entrada` sin comillas es error de sintaxis).

## 5. CALL y ENTER [doc]
Sintaxis: `CALL "programa"{::etiqueta}{,ERR=linea}{,arg...}` y `ENTER {var,...}{,ERR=linea}`.
- **`ERR=` va justo despues del nombre del programa**, antes de los argumentos. Escrito al final (`CALL "X",A,B,ERR=100`) no es la opcion de error (regla del usuario: no ponerlo al final; ver [convenciones](../knowledge/user-conventions.md)).
- **Por referencia** (el llamado puede devolver valor): variable numerica simple, variable string simple, variable objeto simple, arreglo completo `X[ALL]`.
- **Por valor** (el llamado no puede devolver nada): literal (`0`, `"XX"`), expresion (`X+3`), subcadena (`D$(1,4)`), elemento de arreglo (`F[30]`), variable entre parentesis (`(A)`). Explica por que un literal en el `CALL` no recibe la respuesta ([prod]).
- La misma variable por referencia no puede ir dos veces en el `CALL`, ni dos veces en el `ENTER` (error 36 desde BBj 16).
- `ENTER` debe coincidir en **cantidad y tipo** con el `CALL`; si no, error 36. Numerico normal y entero (`%`) son tipos distintos. Un `S$` no acepta un numero; un objeto `X!` acepta cualquier expresion. Un objeto sin valor numerico ni string (lista Java) solo va a una variable objeto.
- Si el `ENTER` falla a mitad, **los parametros enlazados hasta el error quedan bien y los demas quedan sin definir**. Por eso `ENTER ...,ERR=*next` permite parametros opcionales al final ([prod] ACT150/ACT155): el programa debe comprobar o inicializar los que pueden faltar.
- `ENTER` se ejecuta una sola vez por llamada; una segunda vez da error 36 (programas llamados varias veces: `ERR=*next`, [prod]).
- `ENTER` sin lista comparte **todas** las variables con el llamador.
- `CALL "prog::etiqueta"` entra por una etiqueta; cada entrada puede tener su propio `ENTER`. Etiqueta inexistente: error 21 en el llamado.
- **Los canales son globales**: el llamado ve los canales del llamador, y los que abre el llamado **no se cierran solos** al volver.
- El `CALL` guarda y restaura: variables (salvo las de referencia), `SETERR`, `SETESC`, informacion de `RETRY`, precision, pila de GOSUB/bucles. El llamado empieza con `SETERR` y `SETESC` en 0.
- `EXIT` vuelve al llamador; `EXIT n` (0-255) provoca el error `n` en el `CALL` (lo toma su `ERR=` si tiene).
- `IF TCB(13) THEN EXIT ELSE RELEASE`: `TCB(13)` es la profundidad de llamada (0 = programa principal).

## 6. Errores: orden de captura, SETERR, RETRY [doc]
Orden en que BBj busca a donde saltar ante un error (excepto 127, escape):
1. Error 2 (fin de archivo) con `END=` en la sentencia.
2. Error 11 (clave inexistente o duplicada) con `DOM=` en la sentencia.
3. `ERR=` de la funcion (`NUM(X$,ERR=...)`, `STR(...,ERR=...)`).
4. `ERR=` de la sentencia de E/S o del `CALL`.
5. `SETERR` activo.
6. Si nada lo atrapa en un programa llamado, el error **sube al llamador** como si hubiera ocurrido en el `CALL` (puede subir varios niveles). Un `ERR=` en el `CALL` atrapa los errores no atrapados del llamado: por eso tapa errores reales.

Detalles:
- **Al saltar por `SETERR`, BBj guarda el valor y pone `SETERR` en 0.** Un segundo error ya no lo atrapa `SETERR` salvo que se vuelva a ejecutar `SETERR linea` o se haga `RETRY` (que restaura el valor guardado).
- `SETERR` salta como `GOTO` y no saca nada de la pila ([prod]: un `RETURN` en la rutina de error dio error 27). Salir con `GOTO`/`EXITTO` a un punto conocido o con `RETRY`.
- `RETRY` vuelve a ejecutar la sentencia que fallo. Los saltos de error no se anidan: un error nuevo pisa la informacion de `RETRY` (salvo que el salto sea a la misma linea).
- `SETERR 0` desactiva. `SETESC linea` atrapa el escape (127) con un **GOSUB**: esa rutina termina en `RETURN`, no en `RETRY`.
- Funciones utiles en la rutina de error: `ERR` (numero), `TCB(5)` (linea a reintentar, la del error), `TCB(11)` (ultimo canal con error), `ERRMES(-1)` (ultimo mensaje de error en BBj, incluido el texto de excepciones Java), `TCB(10)` tras un error 0 (registro bloqueado).
- `ESCAPE` dentro de un programa llamado da error 38 salvo que `SETOPTS` byte 1 bit `$08$` este activo (asi lo hace la rutina DEPURAR del usuario).

## 7. Archivos keyed: READ, FIND, EXTRACT, WRITE, REMOVE [doc]
Opciones de E/S (cualquier orden): `ERR=`, `END=`, `DOM=`, `KEY=`, `KNUM=`, `IND=`, `DIR=`, `TIM=`, `SIZ=`, `LEN=`.
- `READ (ch,KEY=k$,DOM=lin)`: si la clave no existe da error 11 (lo toma `DOM=`) y **deja el puntero en la primera clave mayor**; de ahi el patron "posicionar y recorrer con `READ (ch,END=...)`" ([prod]).
- `FIND` con clave inexistente **no mueve el puntero** (a diferencia de `READ`).
- `EXTRACT` lee y **bloquea** el registro hasta la siguiente operacion de E/S en ese canal o su cierre; no avanza el puntero. Otro usuario que lo lea espera `TIM=` segundos (por defecto 10 en disco) y luego recibe error 0.
- `WRITE` a una clave que ya existe la **sobrescribe sin error**; con `DOM=` salta en vez de sobrescribir (alta solo si no existe). En MKEYED la clave sale del propio registro; `KEY=` en el `WRITE` se ignora.
- `REMOVE (ch,KEY=k$,DOM=lin)` borra solo esa clave; sin `KEY=` da error 20; si no existe, error 11 y el puntero no se mueve.
- Registro de largo fijo: escribir mas datos de los que caben da error 1; si caben menos, se rellena con `$00$`. Leer mas campos de los que trae el registro puede dar error 1 *(caso de registros antiguos con menos campos: sin verificar en [prod])*.
- Terminadores de campo: `$0A$` (el que agrega `WRITE`), `$00$`, `$0D$`, `$1C$`-`$1F$`. `READ RECORD` trae el registro entero en un string ([prod]: campos separados por `$0A$`).
- `CLOSE (ch)` de un canal ya cerrado **no da error** sin `ERR=`; con `ERR=linea` salta a esa linea. El canal 0 no se cierra.
- `OPEN (ch,ERR=lin)"ARCHIVO"`; `MODE="O_RDONLY"` abre solo lectura. `ERASE archivo` falla si esta abierto (en la mayoria de sistemas).
- `MKEYED nombre,largo_clave,registros,largo_registro`: clave de 1 a 120, registro de 0 a 32767 bytes; `registros=0` = crecimiento dinamico. Varias claves: `[campo:offset:largo]` por clave (hasta 16).
- Ante un error de E/S no suponer nada del estado del archivo ni de las variables leidas.

## 8. Strings, numeros y mascaras [doc]
- Subcadena: `A$(inicio,largo)`; fuera de rango da error 47. Cortar una expresion entre parentesis con subcadena dentro de `STR`/`PRINT` dio error 20 en [prod]: usar variable intermedia.
- `STR(n:mascara)` numerica: `0` siempre digito, `#` digito sin ceros a la izquierda, `,` `.` `-` `+` `$` `(` `)` `CR` `DR`, `*` inicial = relleno con asteriscos. El resultado mide **exactamente lo que la mascara**. Redondea a los decimales de la mascara.
- **Error 43** (Format Mask Error): mascara vacia, numero que no cabe en la mascara (salvo con `SETOPTS` byte 2 `$08$`, activo en los programas graficos del usuario: ahi el numero sale sin formato), o en mascara de string (`X`, `0`, `a`, `A`, `z`, `Z`) texto **mas largo** que la mascara o caracter que no corresponde (letra en posicion `0`). Explica el error 43 visto con mascara de `X` fijas ([prod]): completar y cortar el texto al largo de la mascara antes del `STR`.
- `NUM(s$)` solo acepta `.` como separador decimal; `"100A"` da error 26. Usar `NUM(s$,ERR=lin)` al convertir texto digitado.
- `CVS(s$,n)` suma de opciones, aplicadas en orden ascendente: 1 quita espacios a la izquierda, 2 a la derecha, 4 mayusculas, 8 minusculas, 16 no imprimibles a espacio, 32 espacios multiples a uno, 128 todos los espacios. `CVS(X$,3)` = trim. Desde BBj 19 acepta un tercer parametro con el caracter a quitar: `CVS(X$,2,$00$)` quita nulos al final.
- `POS("x"=A$)` posicion o 0; `POS("x"=A$,1,0)` cuenta ocurrencias; `POS(" "<>A$,-1)` ultimo caracter no espacio (trim derecho clasico: `A$=A$(1,POS(" "<>A$,-1))`, ojo: con `A$` todo espacios da 0 y error 47).
- `FILL(n,"ab")` repite el string completo; `DIM A$(n,"x")` usa solo el primer caracter.
- `\` no se interpreta dentro de literales; `CHR(10)`, `CHR(34)`, `$0A$` ([prod]).
- Plantillas: `DIM R$:"NOMBRE:C(30),EDAD:N(3)"` y acceso `R.NOMBRE$`, `R.EDAD`. Tipos `C` texto, `N` numero en texto, `I`/`U` binarios, `B`/`D`/`F` flotantes de 8 bytes; `C(10*)` campo variable terminado en `$0A$`. Plantilla mal formada: error 20.
- Arreglos en BBj solo con corchetes: `DIM A[10]`. `DIM A(3)` es error 20 en BBj.
- Variables: `$` string, sin sufijo numero, `%` entero, `!` objeto. Los nombres no distinguen mayusculas.

## 9. Fechas [doc]
- `DATE(0:"%Dz/%Mz/%Yz")`: `0` = hoy (del servidor). Formatos `%Y` `%M` `%D` `%H` `%m` `%s`; modificadores `z` (con ceros), `s` (texto corto), `l` (texto largo). Desde BBj 12, `MODE="CLIENT"` usa la fecha del PC.
- `JUL(aaaa,mm,dd)` devuelve el dia juliano; `JUL(0,0,0)` = hoy. Restar julianos da dias entre fechas.
- Patron del usuario: `DATE(0:"%Dz%Mz%Y")` y `CALL "RUTFECH.bbj"` ([prod]); preferir la rutina del usuario.

## 10. Java y objetos [doc]
- `new java.util.ArrayList()`; metodos con `.`; nombres de variables sin distinguir mayusculas, pero clases y metodos Java si.
- `USE java.util.HashMap` debe ir **solo en su linea** (puede terminar en `; REM`). Con `USE` se puede escribir `new HashMap()`; sin `USE`, nombre completo ([prod]: en un `CALL` funciono el nombre completo).
- Un `boolean` Java llega como 1/0. Un metodo `void` devuelve null. Asignar un objeto a una variable `$` o numerica da error en ejecucion.
- **Sufijo `@`** en una clase (`java.io.File@`, `java.awt.Desktop@`): objeto que **corre en el PC del cliente** (ClientObject), no en el servidor. Por eso `java.awt.Desktop@.getDesktop().open(new java.io.File@(ruta))` abre el Excel en la maquina del usuario ([prod] MAE330). Sin `@` el mismo codigo actuaria en el servidor Linux.
- `DECLARE tipo var!` fija el tipo de la variable (error en ejecucion si se asigna otro tipo). Una variable declarada y pasada por referencia debe estar declarada tambien en el programa llamado.
- `java.lang.System.out.println(...)` escribe en el log del servidor ([prod]).

## 11. STBL, TCB, SETOPTS [doc]
- `STBL("NOMBRE",valor$)` asigna y `STBL("NOMBRE")` lee una cadena global de la sesion (no se comparte entre tareas). Leer uno que no existe da error, probablemente el 49 (STBL Error) *(sin verificar)*: usar `ERR=`. Los nombres con `!` son del sistema (`!DATE`, `!LOCALE`, `!TERMS`); los del usuario (`!USUARIO_COD`, `!PREF`, `!NODO`) siguen ese estilo: no inventar nuevos con `!` sin acordarlo.
- `TCB(4)` linea actual, `TCB(5)` linea del error, `TCB(7)` `SETERR` actual, `TCB(11)` ultimo canal con error, `TCB(12)` ultimo canal usado, `TCB(13)` nivel de llamada.
- `SETOPTS` byte 1: `$80$` hace que usar una variable nunca asignada de **error 63** (sin el, vale 0 o ""), `$40$` apaga todas las trampas de error (solo depuracion), `$08$` permite consola y `ESCAPE` en programas llamados. Byte 2 `$08$`: un numero que no cabe en la mascara se imprime sin formato en vez de dar error 43. Byte 3 `$40$`: bloqueo consultivo (un `READ` lee registros extraidos por otro).
- **Los programas graficos del usuario arrancan con byte 2 `$08$`, byte 3 `$40$` y `SETOPTS $08$`** (que deja el byte 1 solo con `$08$`): ver [convenciones, seccion 5](./coding-conventions.md). Tenerlo en cuenta al diagnosticar errores 43, 63 y de bloqueo.

## 12. Interfaz grafica [doc]
- `MSGBOX(texto,botones+icono+default+modal,titulo)`. Botones: 0 OK, 1 OK/Cancelar, 2 Anular/Reintentar/Ignorar, 3 Si/No/Cancelar, 4 Si/No, 5 Reintentar/Cancelar. Icono: 16 alto, 32 pregunta, 48 exclamacion, 64 informacion. Default: 0 primero, 256 segundo, 512 tercero. 262144 = modal de sistema. Devuelve 1 OK, 2 Cancelar, 3 Anular, 4 Reintentar, 5 Ignorar, 6 Si, 7 No. Salto de linea en el texto: `$0A$`.
- `CTRL(gui,id,1)` texto del control; `CTRL(gui,id,2)` valor (listas, checks). En listas, `CTRL(...,1)` trae los seleccionados separados por `$0A$`.
- `PROCESS_EVENTS` atiende eventos en bucle; desde BBj 17 acepta `TIM=` y desde BBj 5 `ERR=`. Un evento de un control destruido se descarta.
- Mnemonicos (`'LISTCLR'`, `'LISTADD'`, `'ENABLE'`, `'CONTEXT'`, `'POP'`...): ver indice de mnemonicos en [bbj-official-docs.md](./bbj-official-docs.md). Un mnemonico que el dispositivo no soporta da error 29.

---

## Reglas verificadas en produccion (proyecto de compras, 2026-11)
Cada una se comprobo con el programa corriendo en el servidor del usuario. Las marcadas *(sin verificar)* no.

| Tema | Regla | Evidencia |
|---|---|---|
| Condicional | `IF cond THEN a; b` hace **condicional tambien a `b`**. Para un `ELSE` claro, partir en lineas numeradas distintas. | CON214 7120-7170, ADQ160 5407-5409 |
| Bucle FOR | El cuerpo se ejecuta **una vez aunque el limite este superado**. Proteger con `IF N=0 THEN ...` antes. | defcomp op 7, op 8 |
| SETERR | Salta como un GOTO: **no vuelve** a la rutina que fallo. No usar `RETURN` tras un error atrapado con SETERR. | consulta_detalle_compra, error ERR=27 |
| ENTER | `ENTER ...,ERR=*next` absorbe parametros de mas: permite llamar con firmas ampliadas sin romper llamadores antiguos. | ADQ160 0007 (`LLAMADA`, `LLAMADA$`) |
| CALL a programas ajenos | **No poner `ERR=` al final** de un `CALL` a un programa que no es tuyo: oculta errores reales. | CALL "GDIGVE" (regla del usuario) |
| STBL | `STBL("!VAR")` comparte variables entre programas; se usa para interruptores de prueba. | consulta_compras 3016 |
| Directivas de lista | Vaciar un `LISTBUTTON` es `'LISTCLR'(id)`, **no** `LISTCLEAR`. Agregar: `'LISTADD'(id,-1,texto)`. Seleccionar: `'LISTSEL'(id,n)`. | GPERIODO 0040-0055 |
| Mascaras | Usar una mascara de `STR(x:M$)` sin haberla definido da **ERROR=43 (Mask is empty)**. Definirla al iniciar. | CON214 0009 |
| Listas Java | `new java.util.ArrayList()`; `get()`, `add()`, `size()`. | CON214 6014 |
| Grilla ordenable | `Grid!.setAllColumnsUserSortable(1,ERR=*NEXT)` activa el orden por clic en el encabezado. Apagarlo con `(0)` **no deshace** un orden ya aplicado. *(la firma no esta documentada; se probo en produccion)* | CON214 0020, 6037 |
| Eventos de grilla | Los eventos de la grilla (`ON_GRID_MOUSE_DOWN`, `ON_GRID_MOUSE_UP`) disparan solo en filas. **El clic en el encabezado se atrapa en el objeto encabezado**: `Header!=Grid!.getColumnHeader()` y `Header!.setCallback(Header!.ON_GRID_MOUSE_UP,"RUTINA")`; `getColumn()` del evento da la columna (requiere `COLUMNHEAD` con id en el `.arc`). | Log de produccion CON214; AUTCARGA 0028, 19195 (2026-12-05) |
| Clic en fila | `Grid!.setCallback(Grid!.ON_GRID_MOUSE_UP,"CLIC_FILA")` y `FILA=BBjAPI().getLastEvent().getRow()`. Validar `FILA<0 OR FILA>=N` (clic fuera de los datos). | AUTCARGA 0027, 2005-2050 |
| Tooltip por celda | `Grid!.setToolTipText(fila,col,texto)` (doc: BBj 9.00+). El texto **acepta HTML** aunque la doc no lo diga: `"<html><font size='5'><b>Dato:</b> ...<br>...</font></html>"` (comillas simples dentro del string). No hay metodo para fuente, color o demora del tooltip. | AUTCARGA 1090, 1185 |

## Cuando se ordena una grilla
Al ordenar por columna, la **posicion de la fila deja de coincidir** con la del arreglo en memoria. No usar `getRow()` como indice: buscar el registro por una clave (por ejemplo RUT + tipo + numero) leida de la propia fila.
