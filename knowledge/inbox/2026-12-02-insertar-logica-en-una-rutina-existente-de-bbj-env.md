---
titulo: Insertar logica en una rutina existente de BBj: envoltorio, linea en blanco entre numeros y orden de validaciones
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Se agrego a integracion.bbj, DAIRE_ERP.bbj y PRO260.bbj la nota de credito que anula (tipo 12) sin alterar el camino de la factura (tipo 11).

## Aprendizaje
- Cuando no hay hueco de numeracion entre dos lineas consecutivas (2409 y 2410), no se puede insertar una linea nueva en medio: se cambia la propia linea existente para que llame a un ENVOLTORIO nuevo (2409 GOSUB 2795; IF ESTADO_API<>0 THEN RETURN) y la logica nueva vive en una rutina aparte (2760-2798) en un rango libre. El verificador detecta el error de orden (NO ASCENDENTE 2410 despues de 2412); revisar el archivo con cat -A antes de armar el texto a reemplazar.
- Un archivo puede tener lineas en BLANCO entre lineas numeradas (original de integracion.bbj entre 2409 y 2410): un reemplazo de "dos lineas seguidas" no calza; reemplazar solo la linea unica.
- Un archivo puede incumplir la regla de ASCII desde antes (integracion.bbj 2055 tiene una letra con tilde): leer y escribir en utf-8, no tocar esa linea y declararlo; el script de edicion que asumia ascii fallo sin modificar nada (fallar antes de escribir es lo correcto).
- Seguridad: poner la validacion que puede rechazar (la nota sin referencia) ANTES de la accion que reserva un recurso (el voucher de ACTFOL en 3632); asi un rechazo no deja un voucher tomado. En PRO260.bbj la rutina 9400 se llama desde 3628, antes de 3632.
- IF ... THEN a; b en BBj hace que b tambien sea condicional: en una rutina nueva se separa cada sentencia en su linea (o con un GOTO explicito) para que ningun IF arrastre a la siguiente; un bucle FOR dentro de un IF queda roto. El bucle de validacion de digitos se escribio con GOTO y contador.
- Variable de salida de una rutina que puede fallar (ANU_TIPO_JSON$ usada en 2617): si la rutina retorna con error antes de asignarla, la variable queda sin asignar; el llamador debe cortar en la misma linea (IF ESTADO_API<>0 THEN RETURN) antes de usarla.
- Bifurcar por tipo con una unica variable (TIPO_DOC$="12") y condiciones aditivas deja la factura intacta: diff con solo 3 lineas del original modificadas y 40 agregadas.

## Evidencia
integracion.bbj 0024, 0091-0092, 2409, 2617, 2619, 2760-2798; DAIRE_ERP.bbj NF=5; PRO260.bbj 3627-3628, 9400-9440, 9520, 9535; verificador sin saltos rotos nuevos.

## Estado
sin verificar (nada se ha ejecutado en el servidor del usuario; faltan datos tipo_dte 12 y tipo_documento_defontana 12, y confirmar que el maestro "41" tenga el tipo 12).

## Donde deberia ir
references/bbj-pitfalls.md y references/sales-integration-defontana.md
