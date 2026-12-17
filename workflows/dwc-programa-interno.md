# Workflow: pasar un programa interno a DWC (web)

Usar cuando el usuario dice "pasa el X a dwc" o pide la vista web de un programa del sistema. Requiere que el sistema ya
tenga su `dwc/` (si no, [sistema nuevo](./dwc-sistema-nuevo.md)). Modelos: `dwc/pgms/MAE101.bbj` y `dwc/pgms/MAE102.bbj`
de `bellavista_github`. Piezas y parametros: [patron DWC](../references/dwc-patron.md). Leer antes
[trampas DWC](../references/dwc-trampas.md).

## Regla principal
Se cambia como se ve. No se cambia que hace.

| No se toca | Si se cambia |
|---|---|
| Validaciones y condiciones | Como se crea la ventana (sin `resOpen`) |
| Lecturas, grabaciones, borrados, llaves | Acomodo, iconos, CSS |
| Orden de foco, `ENABLE`/`DISABLE` | Tarjetas y grafico (leen lo que el programa ya calculo) |
| IDs de controles | Opcion "Reporte nuevo" en Imprimir |
| Mensajes, preguntas y sus respuestas | Descarga del Excel |
| `CALL` a otros programas | Cancelar vuelve a pedir el periodo |
| La impresion clasica, completa | |

Un error que ya venia en el original se informa aparte; no se corrige de paso.

## Pasos
1. **Leer** `pgms/X.bbj` y `brc/esp/x.arc` completos: ventanas, controles, IDs, cuales nacen inhabilitados o invisibles,
   columnas de grillas, botones de la barra, dobles clics, segundas ventanas, impresiones, Excel.
2. **Proponer** con un dibujo en texto de como va a quedar cada ventana, la lista de cambios y lo que no se toca. Esperar el si.
3. **Fotografiar el programa actual** en el navegador antes de tocarlo (pantalla vacia, con un registro, segunda ventana).
   Sirve para comparar y descubre lo que ya estaba roto en la web.
4. **Copiar** a `dwc/pgms/X.bbj`, mismo nombre.
5. **Ventana sin `.arc`** (nunca `.arc` nuevos para la web): `GOSUB DWC_PANTALLA` en lugar de `resOpen`;
   `addWindow(...,$00110083$)` y un `add...` por control, con el mismo ID y el mismo estado inicial. Incluir el `GROUPBOX`
   de la barra. Titulos de columnas por codigo. Modelo: `MAE102` 51000.
6. **Iconos viejos:** `REM` en los `setImage` de los botones.
7. **Acomodo:** `CALL "DWC_VISTA.bbj"` cuando ya existen todos los controles, incluidos los `addMenuButton`.
8. **Totales y grafico:** tarjetas y pestanas Tabla / Grafico con `DWC_TARJETAS`, refrescadas al cargar, recalcular y limpiar.
   El grafico va con vistas (`G|S`, `G|B`, `G|A`), escala, detalle por mes al pasar el mouse y resumen: nunca barras sin
   cifras. Las vistas se eligen segun el dato y se muestran en la propuesta del paso 2. Si habia boton Graficar, va como
   `oculto`: la pestana lo reemplaza.
9. **Imprimir:** dos opciones con `DWC_ELIGE`; la clasica queda intacta. El reporte nuevo lee en canales y variables
   propias y llama a `DWC_REPORTE`. Hacerlo tambien en las ventanas secundarias que impriman. Si el codigo es
   jerarquico, el reporte va con grupos para contraer y expandir (`arbol`, ver `dwc-patron.md`).
10. **Excel:** fuera `java.awt.Desktop ... open`; descarga el `GEXCEL` web.
11. **Cancelar vuelve a pedir el periodo:** limpiar, cerrar todos los archivos abiertos, `PERIODO$=""` y llamar a la rutina
    que ya pide el periodo y abre archivos (`MAE102` `DWC_CANCELAR`, 51890). No meterlo en `LIMPIA_PANTALLA` si esa rutina
    corre despues de Guardar, Borrar, Imprimir o Excel.
12. **Compilar** con `bbjcpl` en una carpeta temporal y comparar avisos con los del original: ninguno nuevo. Las rutinas
    `DWC_*` van en un rango de numeros libre, verificado.
13. **Probar en el navegador** con el checklist. Compilar no prueba nada de esto: doble clic, lupas y CSS solo fallan en pantalla.
14. **Copiar** para que `dwc/` quede identico en la copia local y en el repositorio (`diff -r`, excluyendo `config.bbj`).
15. **Informar** que se probo y que no. Commit solo cuando lo pida: programas en un commit, documentacion en otro, mensaje
    `🖥️ <ordinal> version DWC: ...`, agregando archivos por nombre (el usuario suele tener otros cambios sin confirmar).

## Checklist
- [ ] Entra pidiendo el periodo y despues queda la etiqueta arriba a la derecha
- [ ] Carga un registro que existe: mismos valores que el archivo
- [ ] Campos se habilitan e inhabilitan igual que antes (incluido el caso "tiene movimientos")
- [ ] Cada lupa, con el campo vacio y con dato cargado
- [ ] Cada doble clic en grillas
- [ ] Segundas ventanas: abren, funcionan y Salir vuelve
- [ ] Tabla / Grafico: cada vista, el detalle al pasar el mouse, y que cierre con lo que dicen las tarjetas
- [ ] Imprimir > Preview clasico llega al mismo PDF
- [ ] Imprimir > Reporte nuevo, con cifras cruzadas contra el archivo o el preview clasico
- [ ] Cancelar pide el periodo; con otro periodo carga los datos de ese periodo
- [ ] Despues de Imprimir no vuelve a pedir el periodo
- [ ] Guardar, Borrar y Excel: solo sobre datos de prueba y con respaldo, o pedirle al usuario que los pruebe
- [ ] Salir vuelve al menu
- [ ] Si se toco una pieza comun: volver a probar un programa ya convertido
