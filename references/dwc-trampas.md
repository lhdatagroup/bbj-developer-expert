# Trampas de BBj en DWC (web)

Todas vistas al pasar Bellavista a la web, BBj 26.03 local, diciembre 2026. Sin verificar en 22.14.

## Configuracion y arranque
| Sintoma | Causa | Arreglo |
|---|---|---|
| Se abre el programa de escritorio y no el de `dwc/` | El PREFIX tambien se arma por codigo en la portada | `dwc/` primero en `dwc/config.bbj` **y** en `STBL("!RUTA")` |
| Los programas lanzados desde el menu no ven `dwc/` | El menu les pasa el config de la raiz | `setConfigFile(nodo$+"dwc/config.bbj")` en todos los lanzamientos |
| Se edito `app-deployment.json` y no cambia nada | BBjServices lo tiene en memoria | Guardar desde el Enterprise Manager |
| `ERROR=252 Cannot find program bbtranslator.bbj` o `terminated BBj session: BBTranslator getInstance` al volver a entrar | Reingreso en la misma sesion BBj | Salir recarga la pagina (`location.reload()` + `release`) |

## Pantalla
| Sintoma | Causa | Arreglo |
|---|---|---|
| Acentos rotos | `CHR(243)` da un byte invalido en UTF-8 | `java.lang.Character.toString(243)`; en HTML `&aacute;`; en JSON `ó` |
| Grilla creada por codigo sin encabezados | El `thead` viene oculto | CSS `display:table-header-group` (lo pone `DWC_VISTA`) |
| Titulos de grilla desaparecen al limpiar | `clearGrid` los borra | Rutina de cabeceras llamada despues de cada `clearGrid` |
| Cabecera de fila "Septiembre" en blanco | No se pinta sin un espacio delante | `" "+CVS(texto$,3)` |
| CSS de grilla inhabilitada no aplica | Se inhabilita con clase, no con atributo | Selector `.dwc-disabled` |
| Clase CSS que no toma en HTML de `setText` | Atributo sin comillas con dos clases | Comillas simples: `class='a b'` |
| Imagen de fondo del MDI no aparece | DWC no implementa `setBackgroundImageFile` en el MDI | CSS con la imagen en base64 |
| Panel oculto deja el espacio reservado | El panel esta acoplado al MDI | Poner su ancho en 0 desde JS (`MENU_BASE_DWC` `oculta_barra`) |
| Parpadeos mientras carga | La pantalla se dibuja por partes | `DWC_CARGA` "inicio" / "listo" |

## Comportamiento
| Sintoma | Causa | Arreglo |
|---|---|---|
| Doble clic en una grilla no dispara el evento | Grilla editable: el doble clic abre la celda | `setGridEditable(0)`; si el programa usaba `isEditable()` como condicion, guardarla en una variable (`MAE102` 4170, 33160-33180) |
| Lupa con dato cargado da "Error de dato" | La validacion del campo corre antes que la ayuda | Con `CTW=3` saltar la validacion (`MAE101` 0066) |
| Excel: `FileNotFoundException` o se abre en el servidor | `GEXCEL` de escritorio copia al cliente; `Desktop.open` corre en el servidor | `GEXCEL` web (descarga del navegador) y quitar `Desktop.open` |
| `GEXCEL` entra en reintento sin fin | Con `SALIDA=1` los programas reintentan con otro nombre | Ante falla, avisar y dejar `SALIDA=0` |
| `ERROR=12` con ruta `/home/<sistema>/...` probando en el Mac | Replicacion a otras empresas con ruta fija del servidor | Guardia `IF INFO(0,0)="Mac OS X" THEN RETURN` al entrar a la rutina; revisar en cada programa que grabe |
| Cancelar pide el periodo despues de Guardar o Imprimir | Se puso la pregunta en `LIMPIA_PANTALLA` | Rutina propia para el boton Cancelar |

## Probando
- **"Registro Ocupado" sin motivo:** el programa hace `EXTRACT` y una sesion de prueba anterior sigue viva. Salir entre
  corridas o usar otro codigo, y avisarle al usuario que registros quedaron tomados.
- **"out of licenses":** cada pestana es una sesion BBj. Cerrar sesion al final de cada corrida y esperar unos minutos.
- **"Esta es una sesion no comercial":** aviso de la licencia, no es un error del programa.
- La impresion clasica en DWC abre el PDF en otra pestana (`/printServlet/job*.pdf`): para verificarla, listar las pestanas.
- Para automatizar la prueba sirve Chrome headless con `--remote-debugging-port`; el DOM de DWC usa shadow roots, hay que
  recorrerlos para encontrar controles. Si la prueba cambia temporalmente un archivo (por ejemplo la portada para
  auto-ingresar), restaurarlo con `trap` y verificar con `cmp` al terminar.
- Con un BBj compilado sin errores no esta probado nada visual. Mirar la pantalla.
