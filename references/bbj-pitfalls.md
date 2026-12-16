# Trampas frecuentes en BBj / Business BASIC

Origen: revision de `integracion.bbj`, `DAIRE_ERP.bbj`, `DAIRE_ERP_LOGIN.bbj` y `PRO240.bbj`. Las entradas marcadas *(verificar)* dependen de la version de BBj y no se han probado contra el servidor del usuario.

Las lecciones de trabajo (editar lineas numeradas, copias y variantes, pruebas, efectos contables) estan en [lecciones de mantenimiento](./maintenance-lessons.md).

## Literales de string
- BBj **no interpreta `\` dentro de literales**. `"\\n"` son 3 caracteres (`\`,`\`,`n`), no un salto de linea. Para JSON usa `CHR(92)`, `CHR(34)`, `CHR(10)`.
- Una comilla dentro de un literal se escribe duplicada: `"a""b"` = `a"b`.
- Patron peligroso: `WHILE POS(X$=S$) ... S$=reemplazo_que_contiene_X$ ... WEND`. Si el reemplazo contiene el caracter buscado, el bucle **no termina**. Recorre el string una vez, copiando a un buffer de salida (como hace `escapeForDoubleQuotes` en `DAIRE_ERP.bbj`).
- JSON valido exige escapar tambien tab (`CHR(9)`) y demas caracteres < 0x20.

## Depuracion olvidada
- `ESCAPE` detiene el programa en produccion. Buscar con Grep `-i "escape"` antes de entregar (ojo con `escape;` en minuscula, ej. `integracion.bbj 2220`).
- `PRINT "DEBUG..."` en programas llamados desde pantallas con `@(x,y)` / `'WINDOW'` ensucia la pantalla; usar `java.lang.System.out.println` o un log.
- No loguear tokens `Bearer` ni payloads completos.

## Variables y tipos
- Usar una variable numerica nunca asignada provoca error 11 (*verificar codigo exacto*). Ej.: `GOSUB 3200` sin asignar `NUM_IN` antes. **Ojo, la documentacion dice otra cosa:** sin `SETOPTS` byte 1 `$80$` una variable sin asignar vale 0 o "" sin error, y con ese bit da error 63 (no 11). Contradiccion abierta en [preguntas pendientes](./unresolved-questions.md): confirmar con el numero real del log.
- Variable de retorno que solo se asigna en algunas rutas (ej. `ESTADO_API` en `PRO240 9500`) y se consulta despues en todas.
- `ENTER` con `$` vs `!`: pasar `TOKEN_API$` a un parametro `token!` mezcla string y objeto. Segun la documentacion (`ENTER Verb - BBj`), un `X!` en el `ENTER` acepta cualquier expresion, pero un `S$` que recibe un numero da error 36; en [prod] un string pasado donde el `ENTER` esperaba objeto desenlazo ese parametro y los siguientes. Mantener el mismo sufijo en llamador y llamado.
- `CALL` pasa variables por referencia: lo que el llamado modifica se ve en el llamador.
- `ENTER` sin `ERR=*next` en un programa que se llama varias veces: lanza **error 36 ("ENTER already executed in this program")** y deja el programa detenido en consola. Confirmado en `publicos/linux_windows.bbj` (linea 3): se resolvio con `enter origen$,destino$,salida_ok,err=*next`. Usar siempre `ERR=*next` en el `ENTER` de programas reutilizables (como ya hacen `integracion.bbj`, `DAIRE_ERP.bbj`).
- Un literal en un parametro de `CALL` (p. ej. `...,destino$,0`) no recibe de vuelta lo que el llamado asigna; para leer un resultado hay que pasar una variable.
- **Nombres que empiezan con `FN`:** una variable como `fNorm!` no compila (error 20) porque BBj la toma como funcion de usuario `DEF FN` (26.03 local; `bbjcpl -N` la marca). Elegir otro prefijo.

## INPUT
- La lista de un `INPUT` no acepta expresiones: `INPUT (0)...,""+X$(A,B),*` da **ERROR=20 (Syntax error)** (confirmado en `PRO240 9635`, 2026-11-13). Para mostrar texto variable, usar `PRINT` y luego `INPUT (0,...)@(col,fila),*`. Un substring suelto (`X$(A,B)`) si compila en `INPUT`, pero se interpreta como destino de lo tecleado, no como texto a mostrar *(sospecha, no confirmada)*.

## Archivos keyed
- `READ (ch,KNUM=0,KEY=k$,DOM=lbl)` sin lista de variables **consume** el registro si la clave existe exacta; si no existe, `DOM` posiciona en la siguiente clave mayor. Es el patron usado para recorrer detalle (`CLAVE$+STR(I:"000")`).
- Toda ruta de error que salga con `GOTO` debe cerrar los canales abiertos con `UNT`. En `integracion.bbj` los `CLOSE` (0130) solo corren en el camino feliz.
- Registros numericos se leen en variable string y viceversa; el orden de campos manda. Verificar siempre contra el `WRITE` correspondiente (en PRO240: `WRITE (VTAEFAC)` 1410, `WRITE (VTAGFAC)` 1520).
- **`MKEYED` con el largo de clave como numero** (`MKEYED f$,13,0,300`) crea un archivo en el que todo `WRITE` da **ERROR=2**; con la clave como segmento (`MKEYED f$,[1:1:13],0,300`) graba bien (26.03 local, EXI210 y ARE210 40020; sin verificar en 22.14). Crear siempre con segmento.
- **`FOR` con rango vacio corre una vez** (ver [lenguaje BBj](./bbj-language.md) seccion 2): todo `FOR I=1 TO N` en que `N` puede ser 0 va precedido de `IF N=0 THEN GOTO <linea despues del NEXT>` (EXI210 20079-20337, tablas de largo variable).

## Estructura de rutinas
- Una misma rutina de trim copiada 6 veces (1071, 3031, 3221, 3321, 3511) y otra sin usar (3800). Unificar con `GOSUB 3800` (entrada `TXT_TMP$`, salida `TXT_TRIM$`).
- `IF TCB(13) THEN EXIT ELSE RELEASE` al final: distingue si fue `CALL`ado. Mantenerlo.
- `ERR=` en `CALL` captura errores no atrapados del llamado, pero solo recibe el numero; usar `ERRMES(-1)` para el texto de excepciones Java (documentado: en BBj devuelve el ultimo mensaje de error).

## HTTP (BBWebClient)
- Codigos HTTP (200/201) no son "0 = OK". No compararlos con `<>0` para decidir exito.
- Un 200 puede traer `{"estado":false}` en el cuerpo: parsear y validar.
- Revisar timeout y reintento ante 401 (token vencido). *(verificar si `BBWebClient` expone timeout en la version del entorno)*
- Construir JSON concatenando strings exige escapar tambien en credenciales (`DAIRE_ERP_LOGIN.bbj` 28). Preferir `org.json.JSONObject` (ya usado en el login) para construir y parsear.
- El header `Acces-Control-Allow-Origin` es de respuesta (y esta mal escrito); no aporta en un request.

## Trampas que avisa la documentacion oficial (agregado 2026-12-06)
Fuente: documentacion BASIS, en especial las "Notes for Agents" (ver [documentacion oficial](./bbj-official-docs.md)). Todo *(sin verificar en servidor)* salvo que se diga otra cosa.
- **Programa nuevo que "no cambia":** si BBjServices fija ("pin") los programas cargados, un `CALL` sigue usando la version en memoria aunque se haya copiado la nueva al servidor. Antes de concluir que un cambio no funciona, preguntar si el pin esta activo (Enterprise Manager, Environment, "Unpin All Programs").
- **Tildes y enie en campos de largo fijo:** `LEN()`, subcadenas y `FILL` cuentan **bytes**. Con UTF-8 una enie mide 2 bytes: un nombre de 30 caracteres puede no caber en `C(30)`, una clave se corre y un corte `A$(1,30)` puede partir un caracter. Revisar `INFO(1,2)` (juego de caracteres del servidor) cuando aparezcan textos cortados o claves que no calzan con acentos.
- **`GOTO` para salir de un `FOR`/`WHILE`/`GOSUB`** deja una entrada en la pila: un `NEXT`, `WEND` o `RETURN` posterior encuentra la entrada equivocada (error 27 o 28). Salir con `BREAK`, `EXITTO` o el verbo de cierre.
- **Mezclar estilos de eventos** (`PROCESS_EVENTS` y `READ RECORD` sobre SYSGUI) hace que callbacks "no se disparen". Al llamar desde un programa grafico a otro de estilo distinto se vacian las colas de eventos.
- **`INPUT X$:("A"=100,"B"=200)` sin `LEN=`** rechaza (error 48) todo lo que no sea exactamente `A` o `B`, y distingue mayusculas. Posible explicacion de la "lista de salto por valor" que no funciono en ACT150/ACT155 (hipotesis, ver [preguntas pendientes](./unresolved-questions.md)).
- **`ERR=*NEXT` salta el resto de la linea**, no solo la sentencia: en `READ (1,KEY=K$,ERR=*NEXT); X=1` el `X=1` no corre si hay error. Para seguir en la misma linea existe `ERR=*PROCEED`.
- **`MSGBOX(...)` sola en una linea no compila**: es funcion, va `X=MSGBOX(...)`.
- **`&` en el texto de un boton o etiqueta** se convierte en tecla rapida y desaparece: escribir `&&` para mostrarlo.
- **`SWITCH` sin `BREAK`** sigue ejecutando los `CASE` siguientes; y un `BREAK` dentro de un `SWITCH` que esta en un bucle **no** sale del bucle.
- **Comentario en la linea `THEN`/`ELSE` de un IF de varias lineas** rompe el bloque (no compila, o `THEN REM` lo convierte en IF de una linea). Comentario en su propia linea.
- **Ordenar una grilla cambia la fila que ve el usuario pero no la del programa**: los metodos de la grilla usan coordenadas de modelo; convertir con `getRowModelIndexFromViewIndex` o buscar por clave.
