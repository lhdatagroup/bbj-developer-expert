# Patron grafico DWC: decisiones fijas y piezas comunes

Lo que el usuario ya decidio para la version web de sus sistemas (Bellavista, diciembre 2026) y quiere igual en cada
sistema. Codigo de referencia: `lhdatagroup/bellavista_github`, carpeta `dwc/`. Probado en BBj 26.03 local; sin probar en 22.14.

## Decisiones fijas (no volver a preguntarlas)
- La version web vive en `dwc/`, mismo nombre de programa, gana por PREFIX. El escritorio no se toca.
- Programas internos sin `.arc`, con componentes DWC ("el arc nos deja atras").
- Portada y login a pagina completa; los programas se ven como paginas, sin barra de titulo ni ventanas flotantes.
- Menu lateral oscuro que se oculta con su mismo boton, con buscador e iconos por palabra clave.
- Periodo: tarjeta centrada al entrar, etiqueta azul arriba a la derecha despues. **Cancelar lo vuelve a pedir.**
- Imprimir: siempre dos opciones, Preview clasico y Reporte nuevo.
- Totales en tarjetas; grafico en pestana junto a la tabla; sin boton Graficar aparte.
- Iconos de linea de `dwc-icon` (Tabler, https://tabler.io/icons). Sin emojis en pantalla.
- Controles inhabilitados visibles (gris legible), no desvanecidos.
- Spinner mientras carga o procesa.
- Sin selector de idioma (deprecado). Sin `BBTranslator` en codigo nuevo.

## Paleta
| Uso | Color |
|---|---|
| Azul oscuro / azul del degradado | `#17324f` / `#2d6a8f` |
| Acento, iconos, serie principal | `#2f6f9f` |
| Texto | `#24435f` |
| Texto secundario | `#64788c` |
| Bordes / fondo suave | `#e3eaf2` / `#f1f5f9` |
| Seleccion suave | `#e8f1f9` con borde `#cfe0ef` |
| Serie secundaria / tercera tarjeta / negativos en reportes | `#93b4d1` / `#d08a2e` / `#b42318` |

## Piezas (`dwc/publicos/`)
Cada una documenta sus parametros en los `REM` iniciales. Todo lo visual va detras de `INFO(3,6)="6"`.

| Pieza | Llamada | Hace |
|---|---|---|
| `DWC_VISTA` | `CALL "DWC_VISTA.bbj",Window!,"MAE102",MAPA$` | Acomoda la pantalla segun el mapa. Llama a `DWC_ESTILO` |
| `DWC_ESTILO` | la llama `DWC_VISTA` | Iconos por texto del boton, campos, listas, grillas, pagina completa |
| `DWC_TARJETAS` | `CALL "DWC_TARJETAS.bbj",tarjetas!,grafico!,DATOS$` | Tarjetas de totales y grafico de barras |
| `DWC_ELIGE` | `CALL "DWC_ELIGE.bbj",DWC_OP` | 1 = preview clasico, 2 = reporte nuevo, otro = cancelar |
| `DWC_REPORTE` | `CALL "DWC_REPORTE.bbj",JSON$` | Reporte en pantalla con Imprimir / PDF. No lee ni graba archivos |
| `DWC_CARGA` | `CALL "DWC_CARGA.bbj",ERR=*NEXT,"inicio"` o `"listo"` | Spinner mientras se arma una pantalla |
| `GPERIODO` | la llamada de siempre del programa | Pide el periodo destacado y lo deja como etiqueta |
| `GEXCEL` | la llamada de siempre del programa | El navegador descarga el `.xls` |

## MAPA$ de DWC_VISTA
Elementos separados por `|`, en el orden en que se ven: `id;rol;valor;extra`.

| Rol | Ejemplo | Para |
|---|---|---|
| `boton` / `boton_der` | `135;boton`, `131;boton_der` | Barra; `boton_der` es el primero que se va a la derecha |
| `linea` | `170;linea` | Separador (un staticText vacio) |
| `campo` | `151;campo;170;Cuenta` | Edit o lista con etiqueta; ancho 0 ocupa lo que sobra |
| `lupa` | `152;lupa` | Boton de ayuda, despues de su campo |
| `texto` | `108;texto` | Descripcion a continuacion de una lupa |
| `dato` | `203;dato;230;Periodo` | Texto de solo lectura con etiqueta arriba |
| `salto` | `176;salto` | Corta la fila (un staticText vacio) |
| `bloque` | `172;bloque` | Ancho completo: tarjetas, grafico |
| `pestana` | `173;pestana` | Boton tipo pestana; la primera queda activa. Los callbacks quedan en el programa |
| `grilla` | `300;grilla;356;0` | Alto en px y ancho de cabecera de fila (0 = sin cabecera de fila) |
| `grilla_ancha` | `500;grilla_ancha;470` | Muchas columnas: conserva anchos, scroll horizontal |
| `oculto` | `220;oculto` | Existe para la logica y no se ve. El `GROUPBOX` de la barra va asi: `DWC_ESTILO` lo necesita |

## DATOS$ de DWC_TARJETAS
Lineas separadas por `$0A$`:
```
T|Debito|5,233,070,224          una tarjeta: titulo y valor ya formateado
V|Seleccione una cuenta         grafico vacio con ese texto
E|Enero,Febrero,Marzo           puntos del eje
S|Saldo mes|#2f6f9f|1,-2,3      una serie: nombre, color, valores
```

## JSON$ de DWC_REPORTE
- Listado cualquiera:
  `{"empresa","titulo","periodo","fecha","columnas":[["Producto","t"],["Debe","r"],["Total","n",1]],"filas":[[...]]}`
  `t` texto, `r` texto alineado a la derecha, `n` numero, `n,1` numero con fila de Total.
- Cuentas por mes, anterior contra actual: `secciones` + `filas` con 12 montos (ver `MAE101` 46030 en adelante).
- Escapar textos: fuera de 32-126, comillas, `\` y `<` van como `\u00XX` (rutina `DWC_JSON` de `MAE102`).

## Ventana sin .arc
- `SysGui!.addWindow(x,y,w,h,"",$00110083$)`; `$00100000$` es el layout fluido (ignora coordenadas, ordena el CSS).
- Controles con `addEditBox`, `addToolButton`, `addListButton`, `addStaticText`, `addButton`, `addGrid` y los ID del `.arc`.
  `$0010$` los crea invisibles; `setEnabled(0)` los que nacian `DISABLED`.
- `PRINT (GUI)'ENABLE'(n)`, `'FOCUS'`, `'CLRTITLE'` y `CTRL(GUI,n,1)` siguen funcionando con esos ID: por eso la logica no cambia.
- Segunda ventana: `SysGui!.setContext(1)` antes de su `addWindow` (`MAE102` 33018).
