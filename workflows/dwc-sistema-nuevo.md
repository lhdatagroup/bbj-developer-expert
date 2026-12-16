# Workflow: pasar un sistema BBj completo a DWC (web)

Usar cuando el usuario entrega un sistema y pide pasarlo a la web ("pasalo a dwc", "igual que Bellavista"), o pide
pasar su portada, su ingreso (login) o su menu. Para un programa interno suelto: [programa interno](./dwc-programa-interno.md).

**Referencia unica de codigo: repositorio `lhdatagroup/bellavista_github`, carpeta `dwc/`.** Pedir la ruta local o clonarlo
(previa autorizacion). Los numeros de linea de este documento son de esa copia; en otro sistema se buscan por contenido.

**Alcance de la evidencia:** todo esto se probo en BBj 26.03 local (Mac, diciembre 2026). En el servidor 22.14 no se ha
probado. Decirlo en la primera propuesta de cada sistema y recomendar validar alla portada, ingreso, menu y un programa
interno antes de convertir muchos.

Aplica REVIEW FIRST en cada fase: propuesta concreta y "si" antes de editar. Commit y push solo cuando el usuario lo pide.

## Fase 0: levantar informacion (solo lectura)
- Ubicar portada, ingreso y los dos menus del sistema (en Bellavista: `PARTIDAG`, `INGRESOG`, `MENU_BASE1`, `MENU_BASE`) y
  quien llama a quien (`CALL`, `RUN`, `setProgramName`, `setConfigFile`).
- Buscar rutas fijas (`/home/`, `C:\`), `resOpen`, `java.awt.Desktop`, `FILESAVE`, modo `CLIENT`, `BBTranslator`.
- Leer el `config.bbj` (PREFIX) y donde la portada arma `STBL("!RUTA")`.
- Ver si hay copia local de pruebas separada del repositorio. Nunca probar contra datos en uso.
- Preguntar solo lo que no se puede leer: logo, textos de la portada, nombre de la app, carpeta local.

## Fase 1: estructura
```
dwc/
  config.bbj        solo local, fuera de git (rutas por maquina); el servidor lleva el suyo
  pgms/             programas internos convertidos, con el MISMO nombre del original
  publicos/         portada, ingreso y menus _DWC + piezas DWC_* + GPERIODO y GEXCEL web
  bmp/              logo_dwc.png
```
- El escritorio no se toca: ni sus programas, ni sus `.arc`, ni el `config.bbj` de la raiz.
- En `dwc/config.bbj` (copia del de la raiz) el PREFIX lleva primero `dwc/pgms/`, `dwc/publicos/`, `dwc/brc/`, `dwc/bmp/`
  y despues todo lo de siempre. Asi un programa en `dwc/pgms/X.bbj` gana al de `pgms/X.bbj` sin cambiar el menu ni `SISTEMA`.
- **El PREFIX tambien se arma por codigo en la portada** (`STBL("!RUTA")`, Bellavista 1040). Si solo se cambia el config,
  siguen abriendose los programas de escritorio.
- Registrar la app en el Enterprise Manager: `configFile` = `dwc/config.bbj`, `programName` = la portada `_DWC`, DWC
  habilitado. Se prueba en `http://localhost:8888/webapp/<app>`. BBjServices mantiene `app-deployment.json` en memoria:
  editar el archivo no surte efecto, hay que guardar desde el Enterprise Manager (lo hace el usuario).

## Fase 2: copiar tal cual desde la referencia
`DWC_VISTA`, `DWC_ESTILO`, `DWC_TARJETAS`, `DWC_ELIGE`, `DWC_REPORTE`, `DWC_CARGA`, `iconos_menu.txt`.
`GPERIODO.bbj` y `GEXCEL.bbj` son copias de los publicos del sistema con cambios DWC: **comparar primero el original del
sistema nuevo con el original de Bellavista**. Si son iguales, copiar la version web; si no, aplicarle los mismos cambios.
Detalle de cada pieza: [patron DWC](../references/dwc-patron.md).

## Fase 3: portada (`<PORTADA>_DWC.bbj`, modelo `PARTIDAG_MAC_DWC.bbj`)
- Reemplazar `resOpen` + `createTopLevelWindow` + `resClose` por `GOSUB CREA_PANTALLA_DWC` (3000), con los mismos ID.
- Resultado: pagina completa, sin ventana flotante. Izquierda 45% con degradado `#17324f` a `#2d6a8f` e informacion de la
  empresa desarrolladora; derecha blanca con logo, "Bienvenido", Ingresar y Salir. Idioma oculto (deprecado).
- Reacomodo en `ON_RESIZE` (`ACOMODA_DWC`, 4000). `CENTRAR.bbj` solo fuera de DWC.
- `DWC_CARGA` "inicio" antes de armar y "listo" al terminar, para que no se vean parpadeos.
- Llamar al ingreso `_DWC`. PREFIX de `!RUTA` con `dwc/` primero.
- Volver del Salir del menu directo al ingreso: `VIENE_DE_SALIR` (4500, bandera `lh_salir` en `sessionStorage`).

## Fase 4: ingreso (`INGRESOG_DWC.bbj`)
- `GOSUB CREA_PANTALLA_DWC` (30000) con los mismos ID de campos. Pagina completa con el mismo esquema de la portada.
- Izquierda: logo sin fondo blanco (`logo_dwc.png`) y tarjeta con los datos de la empresa seleccionada (32000-33590), que
  se refresca donde el original llena su lista de datos de empresa (1355). Los campos de la tarjeta salen del registro de
  empresa de ESE sistema: leer su formato, no copiar los indices.
- Derecha: Empresa y Usuario con lupa (`dwc-icon search`), Clave, Entrar (primario) y Salir.
- Los `TOOLBUTTON` pasan a `addButton`: cambia el evento a `ON_BUTTON_PUSH` (0190-0210). Entrar necesita su `CASE` (0279).
- `SENDMSG` a un texto pasa a `setText` (0160). Llamar al menu `_DWC` (0680). `DWC_CARGA` en entrada y antes del menu.
- La validacion de empresa, usuario y clave no se toca.

## Fase 5: menus (`MENU_BASE1_DWC.bbj` y `MENU_BASE_DWC.bbj`)
Todo cambio va detras de `info(3,6)="6"` (variable `dwc`), asi el mismo programa sigue sirviendo en escritorio.

MDI (`MENU_BASE1_DWC`):
- `setTitleBarVisible(0)` y sin barra de menu clasica.
- `setBackgroundImageFile` no funciona en el MDI de DWC: el fondo se pone por CSS con la imagen en base64 (`fondo_dwc`).
- **Salir recarga la pagina** (`location.reload()` + `release`, con la bandera `lh_salir`). Hacer `RUN` del ingreso en la
  misma sesion falla con `ERROR=252` de `bbtranslator`.

Arbol (`MENU_BASE_DWC`):
- `setConfigFile(nodo$+"dwc/config.bbj")` en **todos** los lugares que lanzan programas (206 y 569). Si no, los hijos
  abren con el config de escritorio.
- Barra superior con degradado, iconos de linea, modo claro/oscuro, usuario y boton Salir rojo a la derecha (`barra_dwc`).
- Panel izquierdo: logo, tarjeta usuario + empresa, selector de modulo, arbol con buscador "Buscar programa...", sin
  conectores, opcion seleccionada en blanco (`estilo_dwc`).
- Iconos de modulos y secciones por palabra clave desde `iconos_menu.txt` (se edita sin compilar). Cada programa lleva
  una viñeta sutil (`vin$`). Revisar los modulos del sistema nuevo y agregar las palabras que falten.
- Ocultar el menu con el mismo boton que lo muestra, liberando el ancho para trabajar (`oculta_barra`: ancho del panel
  acoplado a 0 desde JS; `setVisible(0)` deja el espacio reservado).
- La barra de progreso de los programas se reemplaza por un spinner que bloquea la pantalla (`estilo_barra`).

## Fase 6: programas internos
Uno por uno con [programa interno](./dwc-programa-interno.md). Empezar por uno de maestros con lupa, grilla e impresion,
que ejercita casi todas las piezas.

## Prueba de aceptacion del sistema
- [ ] Portada a pagina completa; Ingresar lleva al login
- [ ] Lupas de empresa y usuario; la tarjeta cambia con la empresa
- [ ] Clave correcta entra; clave incorrecta da el mensaje de siempre
- [ ] Cambiar de modulo, buscar un programa, ocultar y mostrar el menu (tambien con un programa abierto)
- [ ] Un programa no convertido sigue abriendo
- [ ] Un programa convertido abre su version de `dwc/pgms/`
- [ ] Salir del menu vuelve al login y se puede volver a entrar
- [ ] El sistema de escritorio funciona igual que antes
