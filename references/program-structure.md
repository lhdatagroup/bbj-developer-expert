# Program Structure Patterns

Estructura tipica de los programas BBj de la empresa. Fuente: guia de estilo consolidada del equipo (2026-12-04) y revision de 45 programas (2026-12-05). Al analizar un programa, ubicar primero en que tipo cae y comparar contra el esqueleto: lo que se aparte es lo que hay que entender.

## Regla de trazabilidad
- Si el programa usa numeros de linea escritos, toda propuesta cita esos numeros como referencia primaria; la linea del editor es secundaria.
- Los bloques nuevos respetan los rangos del esqueleto y la correlacion de la secuencia existente (`tools/check_bbj_numbering.py` despues de cada edicion).

## Tipos de programa
| Tipo | Como reconocerlo | Ejemplos |
|---|---|---|
| Grafico con `.arc` | `resOpen(...".arc")`, `setCallback`, `PROCESS_EVENTS` | MAE420 (patron), ACT240, MAE330, CON214 |
| Metacaracter (pantalla de texto) | `PRINT @(col,fila)`, `INPUT`, `'WINDOW'`/`GMSOMB`, sin `.arc` | ACT150, ACT155, PRO240 (ver [metacaracter a grafico](./metacaracter-to-graphic-simple.md)) |
| Publico (rutina llamada) | Empieza con `ENTER`, termina con `EXIT`, sin pantalla propia | RUTFECH, GPERIODO, ADQVAL, ADQCON, GZOOM2, GEXCEL |
| Servicio / integracion | Sin numeracion, `use ::REST/...`, etiquetas por operacion | DAIRE_ERP, DAIRE_ERP_LOGIN, integracion |

## 1. Programa grafico (esqueleto de MAE420, ACT240, MAE330)
| Bloque | Lineas tipicas | Contenido |
|---|---|---|
| Cabecera | 0001-0011 | `REM NOMBRE DESCRIPCION`; `use java.io.File`, `FileInputStream`, `Properties`; `declare`; `LET LLAMADA=0,LLAMADA$=""; ENTER LLAMADA,LLAMADA$,ERR=0011`; `IF LLAMADA=0 THEN BEGIN FI; GOSUB 12000` |
| Errores (opcional) | 0012 | `SETESC ESCAPE; SETERR 11000` (comentado en la mitad de los programas) |
| Arranque | 0013-0015 | `GOSUB 5000` (PANTALLA), `5200` (PERIODO), `5500`/`5600` (ABRE ARCHIVOS) |
| PRINCIPAL | 0016-0050 | `setCallback` de botones y controles, `ON_CLOSE` a `SALIDA`, `PROCESS_EVENTS` |
| EVENTOS | 0100-0225 | 1er `SWITCH OBJ`: largo maximo y tecla (13 Enter, 333 F3 ayuda con `CTW=3`, otra: `EXITTO PRINCIPAL`); la lupa (TOOLBUTTON) fija `CTW=3` y `OBJ=<edit>`. 2do `SWITCH`: `GOSUB` a la rutina del campo |
| Rutinas de campo | 0400-3300 | Si `CTW=3` llama a la ayuda; lee el maestro (`DOM=ERROR_OBJ`); `setText`; `?(GUI)'ENABLE'(n),'FOCUS'(n)` del siguiente campo |
| PANTALLA | 5000 | `GUI=UNT; OPEN(GUI)"X0"; SysGui!.resOpen(NODO$+BRC$+"x.arc"); createTopLevelWindow(resource,101); resClose`; colores; `'TITLE'`; barra de estado (`GRUTINABRC.bbj::DEFINE_BARRA_ESTADO`); `MENU_SUPERIOR`; `INSTANCIAR_OBJ`; namespace `barra`/`barraprogreso`; al final `Window!.setVisible(1)` |
| PERIODO | 5200 | `CALL "GPERIODO.bbj",PERIODO$,APER$,CTWVAL,Window!,SysGui!,GUI,<id combo>,130,134,OBJ$` |
| Apertura | 5500 | Una por linea: `LET X=UNT; LET ARCH$="X"+APER$; OPEN (X,ERR=10400)ARCH$` |
| MENU_SUPERIOR | 9450-9917 | `addMenuButton(id,x,2,100,40,texto)`, iconos `.bmp` (AYUDA, CANCELAR, SALIR, GUARDAR, BORRAR, IMPRIMIR, ACEPTAR, COPIAR, ACTUALIZA). Ids 131-138 |
| Salida y errores | 10000-11000 | 10400 RUTAPER, 10500 RUTLEC1, 10600 RUTLEC2, 10700 SALIDA (cierra archivos, `CLOSE(GUI)`, `IF TCB(13) THEN Window!.destroy(); EXIT ELSE RELEASE`), 11000 `CALL "RUTEINC.bbj",ERR,TCB(5)` |
| lee_parametros | 12000-12203 | Igual en todos: `ARGV`, `datos.properties`, `STBL` de sesion, `BRC$="brc/"+IDIOMA$+"/"`, `SETOPTS` (ver [convenciones, seccion 5](./coding-conventions.md)) |
| CIERRA | 15000 | `CLOSE (canal,ERR=siguiente)` uno por linea |
| Utilidades UI | 18540-18750 | `DESABILITA`, `HABILITA`, `DISWIN` (`Window!.setEnabled(0)`), `ENWIN` (`'CONTEXT'(0)` + habilitar + foco), `LIMPIA_PANTALLA` (`'CLRTITLE'`) |
| INSTANCIAR_OBJ | 19180 | `Editc_nnn!=Window!.getControl(nnn)` y demas controles |
| Colores | 19320-19700 | `evento_barra`, `PONER_COLOR`, `BUSCA/GRABA_COLORES` (archivo `SISTEMA`, clave = programa) |
| ERROR_OBJ | 19740 | `'CLRTITLE'(OBJ),'FOCUS'(OBJ); EXITTO PRINCIPAL` |
| DEPURAR | 20040 | `GQUIEBRE` + `SETOPTS $08$` + `ESCAPE` |

Flujo: los callbacks son GOSUB implicitos (ver [lenguaje, seccion 4](./bbj-language.md)); las rutinas de evento vuelven con `RETURN` o abandonan con `EXITTO PRINCIPAL`. Las ayudas se llaman entre `GOSUB DISWIN` y `GOSUB ENWIN`.

Puntos de cuidado:
- Llamar otra pantalla con `CALL` exige guardar y restaurar el contexto (ver [patrones de interfaz](./ui-patterns.md)).
- Un programa que se llama a si mismo desde otro debe tolerar `LLAMADA=0` (menu) y `LLAMADA<>0` (llamado con datos en `LLAMADA$`).

## 2. Programa publico (rutina llamada)
```
0010 REM [NOMBRE] DESCRIPCION
0020 ENTER PARAM1$,PARAM2$,SALIDA{,ERR=0025}
...    validaciones: IF <falla> THEN LET SALIDA=0; EXIT
...    LET SALIDA=1; EXIT
```
- Devuelve el resultado por un parametro variable (`SALIDA`, `SW`), con `0` = fallo y `1` = ok; el llamador pasa una variable, no un literal.
- `ENTER ...,ERR=` solo si acepta llamadas con menos parametros (ADQCON, ADQVAL); el que falta queda sin definir: inicializarlo o comprobarlo.
- Los canales son globales: lo que abre el publico sigue abierto al volver; cerrarlo antes del `EXIT` o documentar que queda abierto.
- Puede tener varias entradas con etiqueta (`CALL "GRUTINABRC.bbj::DEFINE_BARRA_ESTADO"`).

## 3. Programa de servicio / integracion (sin numeracion)
- Cabecera con `use ::REST/BBWebClient.bbj::...`, luego `LET LLAMADA=0,LLAMADA$=""; ENTER ...,ERR=*next`.
- Una etiqueta por operacion (`postFacturaVenta...:`, `getConsulta...:`), rutinas comunes (`prepararRequest:`, `sinRespuesta:`) y una `salida:` unica.
- Se citan por etiqueta, no por numero. Detalle en [integracion de ventas](./sales-integration-defontana.md) y [compras](./purchases-integration-defontana.md).

## Registro
| Programa | Tipo | Entrada | Rutinas clave | Dependencias | Observaciones |
|---|---|---|---|---|---|
| MAE420 | grafico | menu | EVENTOS 0100, PANTALLA 5000 | GZOOM2, GZOOMWD1, GPERIODO, GIMPRIME, RUTEINC, maestros MAE105/MAE109/MAE410 | Patron visual de referencia para conversiones |
| ACT240 | grafico | menu o `LLAMADA$` | facturacion por cantidad | RUTFECH, GNODO, GPERIODO, GZOOMWD1, GIMPRIME, RUTEINC | Aun usa `Translator` (no tocar sin autorizacion) |
| RUTFECH | publico | `F$,DFEC$,SW` | validacion de fecha y periodo | - | `SW=1` valido |
| GPERIODO | publico | periodo, ventana y combo | carga de periodos | - | Usa `'LISTCLR'`/`'LISTADD'`/`'LISTSEL'` |
