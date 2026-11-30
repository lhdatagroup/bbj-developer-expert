# Verified BBj Capabilities

Caracteristicas BBj verificadas por documentacion oficial BASIS o por evidencia reproducible.

## Registro
| Capacidad | Version BBj | Estado verificacion | Fuente | Notas |
|---|---|---|---|---|
| Integracion con clases Java via use/declare | 20+ (pendiente confirmar detalle) | observada en codigo | Programas de referencia del usuario | Verificar documentacion oficial por version |

| `setAllColumnsUserSortable(1)` en una grilla | 22.14 | probada en produccion | Servidor del usuario | La documentacion solo lo muestra en un ejemplo, sin firma. Apagar con (0) no deshace el orden aplicado |
| `ON_GRID_MOUSE_DOWN` / `ON_GRID_SELECT_COLUMN` | 22.14 | probada en produccion | Logs del usuario | Disparan en filas, **no** en el encabezado |
| `'LISTCLR'` para vaciar un `LISTBUTTON` | 22.14 | codigo del usuario | GPERIODO.bbj 0040 | `LISTCLEAR` no se uso |
| `java.util.ArrayList`/`TreeMap` desde BBj | 22.14 | probada en produccion | CON214, defcomp | `new java.util.ArrayList()`, `get`, `add`, `size` |
| Ventana `INVISIBLE` en `.arc` + `setVisible(1)` | 22.14 | probada en produccion | con214.arc, adq160.arc | Evita ver como se dibuja la pantalla |
| `Window!.getControl(n).setVisible(0/1)` para mostrar u ocultar un panel de controles | 22.14 | probada en servidor | MAE330 8000-9240 | Panel de copia en la misma ventana, funciona |
| `GZOOMLH.bbj` con MAEPROD en pantalla grafica | 22.14 | probada en servidor | ADQ160 2821, MAE330 0915 | Funciona en MAE330 |
| `BBTranslator` / `getTranslation` | - | **no funciona** (deprecado) | Dicho por el usuario | No usar en ningun programa |
| `GEXCEL.bbj` (Apache POI HSSF) para generar `.xls` desde un MKEYED con plantilla `DIM CAMPOS$:PLA$` | 22.14 | probada en servidor | MAE330 31030 | `LLAVE__` no se exporta; reintentar si `SALXLS=1` |
| `java.awt.Desktop@.getDesktop().open(new java.io.File@(ruta))` para abrir el Excel generado | 22.14 | probada en servidor | MAE330 31065-31070 | Abre en la maquina del usuario |

| `REMOVE (canal,KEY=clave$,DOM=linea)` para borrar un solo registro de un archivo keyed | 22.14 | codigo del usuario; flujo completo OK, sin prueba dedicada | ACT155.bbj 4520 | Clave completa del registro leido (`CLAVE$`) |
| `ENTER ...,ERR=*next` para parametros opcionales (clave de 14 caracteres en `LLAMADA$`) | 22.14 | probada en servidor | ACT150.bbj / ACT155.bbj | Sin parametro el programa pide la clave |

| Hook `Stop` en Windows: `python -c` con `os.path.expanduser('~/.claude/skills/...')`, barras normales y `os.path.isfile(p) and runpy.run_path(...)` | Windows 11, Python 3.14 | probada en la maquina del usuario | `~/.claude/settings.json` | Con rutas de Windows escritas con barras invertidas el JSON generado por un script se dana (`\b` y `\t` pasan a ser caracteres de control). El `isfile` evita un error en cada respuesta si la skill aun no esta instalada |

## Politica
- No promover una hipotesis a capacidad verificada sin fuente confiable.
- Distinguir claramente evidencia de codigo vs documentacion oficial.
