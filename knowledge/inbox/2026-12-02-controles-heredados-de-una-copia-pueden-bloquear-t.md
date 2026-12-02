---
titulo: Controles heredados de una copia pueden bloquear todo el programa: aviso de documento sin solicitud en PRO260.bbj
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Al llamar una factura en PRO260.bbj (facturacion directa, copia de PRO240.bbj) el programa mostraba "Documento digitado sin Solicitud, [ENTER] para seguir" y no dejaba llegar al menu de emitir.

## Aprendizaje
- Causa: PRO260.bbj 2090 tiene IF RUTA$=FILL(10,"9") THEN INPUT ...; GOTO 1910, un control pensado para PRO240.bbj donde un documento sin solicitud es una excepcion. En PRO260.bbj RUTA$ queda SIEMPRE en nueves (linea 160 y WRITE), asi que el control se cumple en todas las facturas y devuelve al inicio: ninguna factura llega al menu de la linea 2110. Un control que depende de un valor que la copia fija siempre es una "bomba" heredada.
- Metodo: ante un aviso inesperado, grep del texto del mensaje en el programa y en el original, localizar la linea (2090), listar todos los usos de la variable que dispara el control (RUTA$ y FILL(10,"9")) y revisar los controles siguientes en cadena (2092 a 2099) para no destapar el siguiente bloqueo en la pantalla del usuario.
- Cadena de controles revisada: 2092 ANOCON$="999" no salta porque PRO260.bbj nunca carga ANOCON$ (solo se lee en 2092 y se reinicia en 26320); 2095 pide MARCA$="1", asignado en 5040; 2097 salta si TOT=0 (lo calcula 4200 desde el detalle); 2099 deja pasar solo a los usuarios de una lista (POS con paso 4 sobre "000002000600075001600225": 0000, 0200, 0600, 0750, 0160, 0225): comprobar con un script que el usuario de prueba esta incluido.
- Desactivar un control sin borrarlo: dejar la linea como REM con la explicacion y el texto original al final, para poder revertir con un cambio de una linea.

## Evidencia
PRO260.bbj 0160, 2090, 2092-2099, 2110, 3720, 5040; diff de una linea; pantalla del usuario con "Nro. Pedido: 9999999999".

## Estado
sin verificar (el menu de emitir tras el cambio no se ha visto aun en el servidor del usuario; la emision de una factura sin solicitud tampoco).

## Donde deberia ir
references/bbj-pitfalls.md
