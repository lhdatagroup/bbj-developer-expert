# Integracion DAIRE -> Defontana (factura de venta)

Fuentes: `daire\metacaracter\pgms\PRO240.bbj`, `daire\api\integracion.bbj`, `daire\api\DAIRE_ERP.bbj`, `daire\api\DAIRE_ERP_LOGIN.bbj`.
BBj **no habla con Defontana directo**: llama a un intermediario Node (`https://<host-del-servicio>/integracion/api/...`) que presumiblemente reenvia a Defontana. El contrato real del Node no esta en estos archivos.

## Flujo
```
PRO240 (opcion F -> E, 3600)
  3607  ESCAPE; IF SW_INTEGRACION_API=1 THEN 3640     (SW=1 solo si CODUSU$="0000", linea 0058)
  3640  GOSUB 9500
  9500  CALL "integracion.bbj",1,CLAVE$,APER$,NODOEMP$,TOKEN_API$,ESTADO_API,MENSAJE_API$
          solo procesa tipo 01 y 11 (9520)
integracion.bbj
  1000  lee VTAEFAC (encabezado) y MAEANAL (cliente)
  2000  arma payload JSON (detalle desde VTAGFAC, nombre producto desde MAELIST)
  0100  CALL "DAIRE_ERP.bbj",1,NF=1,payload_json$,data_api!,TOKEN_API$,statusCode,...
DAIRE_ERP.bbj
  si no hay token -> CALL "DAIRE_ERP_LOGIN.bbj"
  POST {base}/integracion/api/defontana/factura   headers: Dbname, Authorization: Bearer
DAIRE_ERP_LOGIN.bbj
  POST {base}/integracion/api/auth/login   body {username,password,numero_unico}
  token en data.token o token (org.json.JSONObject)
Vuelta: statusCode -> ESTADO_API ; body -> MENSAJE_API$ ; PRO240 3643-3645 marca ESTADO$="3" y VTATSII
```

## Codigos internos de integracion.bbj
| ESTADO_API | Significado |
|---|---|
| 996 | fallo la llamada a DAIRE_ERP (8900) |
| 997 | factura sin detalle en VTAGFAC |
| 998 | factura no existe en VTAEFAC |
| 999 | cliente sin RUT o RUT invalido |
| otro | HTTP statusCode devuelto por el Node |

## Mapeo de campos
- Clave de factura: `CLAVE$` = empresa(2)+tipo(2)+folio(10) = 14 chars. `TIPO_DOC$=CLAVE$(3,2)`; tipo `11` se envia como `codigo_lh_tipo "08"` (1050).
- `numero_lh` = `CLAVE$` completa sin espacios (14 chars), no el folio de 10 digitos. *Confirmar con el contrato del Node.*
- VTAEFAC (orden de lectura 1010 = orden de escritura PRO240 1410): clave, rut, fecha emision, fecha venc., descuento, pago-ref, neto, exento, iva, total, condicion pago, iva$, marca, tramo, ruta, bodega, saldo, estado, destino, moneda, sucursal, dolar, operador, caja, lista, clave NC, voucher, obs.
- VTAGFAC (2130 = PRO240 1520): clave+item, cantidad, producto, precio, fecha, centro, % dto, medida, retiro, fruta, cuenta, item.
- MAEANAL (1030): rut, nombre, direccion, ciudad, fono, rut valido, comuna, correo, atencion, giro.
- Constantes enviadas: `vendedor/referencia/bodega/sucursal = null`, `flete/ila/impuesto_adicional/descuento = 0`, `es_servicio=false`, unidad vacia -> `"0303"`.
- RUT: se quitan puntos y guion y se reinserta guion antes del ultimo digito (3300).

## Hallazgos conocidos (revision inicial)
Severidad segun lectura estatica; ninguno se ejecuto contra el servidor.

**Bloqueantes**
1. `PRO240 3643`: `IF ESTADO_API<>0` trata cualquier HTTP 200/201 como error; `integracion 0110` hace `ESTADO_API=statusCode`. En exito nunca se marca `ESTADO$="3"` ni `VTATSII`.
2. `ESCAPE` activos: `PRO240 3607`, `integracion 0100, 1010, 2220`, `DAIRE_ERP` en `postFacturaVentaDefontana` (dos veces).
3. `integracion 3500`: escape JSON con `"\\\\"`/`"\\\""` (BBj no interpreta `\`) y `WHILE POS(CHR(92)/CHR(34)=ESC$)`: bucle infinito si un campo contiene `"` o `\`.
4. `integracion 2070`: `GOSUB 3200` sin asignar `NUM_IN` (y `TOTAL_NETO$` no se usa) -> variable sin inicializar.

**Altos**
5. `PRO240 9510/9520` retornan sin asignar `ESTADO_API`; 3643 lo evalua -> error por variable no asignada para tipos distintos de 01/11.
6. Las ediciones de direccion/ciudad/mail/giro/comuna de PRO240 (3200-3570) y el modo "por observacion" (OPCION=2) se pierden en la ruta API *(el modo por observacion QUEDO RESUELTO el 2026-11-30; ver la seccion nueva al final)*: `integracion` relee MAEANAL y no recibe `MATANA$` ni `OPCION`.
7. Credenciales y URL en el codigo (`DAIRE_ERP cargarConfigNode`, defaults de `DAIRE_ERP_LOGIN`): un usuario y una clave fijos (no se reproducen aqui). Ademas `logCurlRequest` imprime el Bearer y el payload completo.
8. Sin control de reenvio: no se revisa `ESTADO$="3"` antes de enviar; el usuario puede disparar dos veces.
9. Canales `VTAEFAC/VTAGFAC/MAEANAL/MAELIST` no se cierran en rutas de error (`GOTO 9000` salta el 0130).

**Medios / bajos**
10. Token se pide por cada factura (no se cachea) y no hay reintento ante 401. Mismatch `TOKEN_API$` ($) vs `token!` (!).
11. Respuesta del Node no se parsea: no se guarda folio/ID Defontana ni se valida `estado:false` con HTTP 200. PRO240 no muestra `MENSAJE_API$` al usuario.
12. Sin timeout explicito; la pantalla queda bloqueada si el Node no responde. *(verificar API de BBWebClient)*
13. Descuentos (`DESCUE`, `PORCDES$`) no viajan; `descuento:0` fijo. Tipos 04/12/18 redondean con `-0.5` en PRO240 pero la integracion solo cubre 11.
14. Codificacion: acentos/enie en `setContent(String)` pueden depender del charset por defecto de la JVM. *(verificar)*
15. `PRINT "DEBUG_RUT_*"` (2050, 2052, 3340, 3430, 3450) y `DEBUG_NODE_*` en pantalla de caracteres.
16. Compuerta de pruebas hardcodeada (`CODUSU$="0000"`); definir bandera de ambiente antes de produccion.

## Pendiente de confirmar con el usuario
- Contrato JSON exacto que espera el Node (`numero_lh` es 14 chars o el folio?, que devuelve en exito?).
- Version de BBj del servidor y si PRO240 corre en caracteres o GUI.
- Defontana calcula el IVA (no se envia `TIVA`)?

## Emision por observacion y referencias (probado 2026-11-30)
Flujo completo desde `PRO240.bbj` funcionando con todas las variantes pedidas por el negocio (BBj, Node y Defontana).

**Menu "TIPO DE D.T.E." de PRO240.bbj**: 1 = emision por producto (como siempre); 2 = por observacion (lineas escritas con cantidad y neto; los productos igual se guardan); 3 = `ACT150.bbj` (ingresa la observacion); 4 = `ACT155.bbj` (mantencion de referencias, aplica a ambas emisiones). `PRO240.bbj` 9540 pasa `OPCION` a `integracion.bbj`, que lo recibe como `OPCION_EMI`.

**Claves y archivos**
- Clave nueva = periodo `AAAAMM` + comprobante de 8 digitos (14 caracteres); la antigua `"01"+tipo+folio(10)` solo existe DESPUES de emitir, por eso `ACT150.bbj` y `ACT155.bbj` usan la nueva.
- `VTAOFAC` (observaciones) LLEVA periodo: `"VTAOFAC"+APER$`, p. ej. `VTAOFAC.26`; clave = clave(14)+glosa(2); campos `UNIDAD, OB1$..OB4$, NETO, OB5$`. `ACT150.bbj` abria `VTAOFAC` sin periodo mientras `integracion.bbj` leia `VTAOFAC.26`: "observaciones leidas=0" y error 997. Corregido.
- `VTAEREF` (referencias) NO lleva periodo; clave = clave(14)+secuencia(2); campos `TIPO$, REFERE$, FECREF$ (aaaa-mm-dd), OBSE$, DSII$`.
- `TIPO$` de la referencia viene de `MAEFELE` con clave `"46"+codigo` (p. ej. `4618`); `integracion.bbj` 2714 manda solo los 2 ultimos digitos (`RAW_IN$(3)`).

**Observaciones (opcion 2)**
- `integracion.bbj` 2650-2692 las lee; error 997 si no hay observaciones o si su neto no suma el del comprobante (tolerancia $1).
- Cada observacion sale a Defontana como linea del producto generico `OBSERVACION` (el Node lo crea como servicio). En el PDF aparece "OBSERVACION Observacion" y debajo "Comentario: texto": el rotulo "Comentario:" lo imprime el PDF de Defontana a partir de `comment`, NO es codigo nuestro. Mandar el texto solo como nombre de la linea hizo que se perdiera el texto: revertido.
- El detalle de productos que guarda el Node (`VentaDteDetalle`, stock) no cambia: la observacion solo cambia lo que se EMITE.

**Referencias (opciones 1 y 2)**: `SaveSale.attachedDocuments` = `{date, documentTypeId, folio, reason}` (`integracion.bbj` 2700-2752, payload en 2619-2621).
- `documentTypeId` NO es el `code` de `GetDocumentInfo` (`FVAELECT`, suposicion erronea): es el codigo de documento asociado de Defontana.
- Lista confirmada por el soporte de Defontana: 50 Guia de despacho, 52 Guia de despacho electronica, 801 Orden de compra, 802 Nota de pedido, 803 Contrato, 804 Resolucion, 807 DUS, 808 B/L, 809 AWB, 810 MIC/DTA, 811 Carta de porte, 812 Resolucion SNA, 813 Pasaporte, 820 Cod. inscrip. reg. acuerdos pzo. pago exc.; y con letras CEC, CIF, EM, EP, GRN, HAS, HES, HEP, ICS, LT, NRB, OST, OV, PF, SEN, SUC, UDP, CON, HEM (FIN figura para O. de compra).
- Probados con emision real: 801 y 802 aceptados y visibles en el PDF. **Rechazados por Defontana ("no existe")**: 33 (factura) y 61 (nota de credito); por la lista tampoco sirven 56 (nota de debito) ni 39 (boleta).
- Tabla del Node (base `integracion`): `tipo_documento_referencia_defontana`, una fila por empresa, equivalencia `codigo_lh` -> `codigo_defontana`; solo cuentan las filas con `activo=1` (`maestros.traduccion.js buscarReferencia`). Se llena a mano; sin equivalencia o con mas de una activa el Node rechaza (202). Equivalencias cargadas: 18->801, 19->802, 20->803, 12->52. En MySQL Workbench el modo seguro (error 1175) exige una columna clave en el `WHERE` de un `UPDATE`.
- Una emision rechazada por tipo inexistente NO crea factura (queda ERROR, `emitida=false`) y se puede reintentar el mismo comprobante; una emision exitosa consume la factura y luego el Node responde "ya registrada" (usar comprobante nuevo).

## Guias de despacho hacia el ERP (agregado 2026-12-02)
Estado: la primera guia fue aceptada por el ERP con valores supuestos (caso traslado, 1 linea). Todo lo demas esta **sin verificar** salvo lo marcado "probado".

**Datos de origen**
- El programa de guias copia nombres de canal y de variable del programa de facturas, pero abre archivos propios de guias (encabezado de 27 campos y detalle de 9, contra 12 del detalle de factura). Desde el campo 16 el significado cambia: lo que en la factura es bodega, en la guia es otro dato. **No reutilizar las lecturas de la integracion de facturas para guias**: hacer una lectura propia, comparada posicion por posicion con la escritura real del programa que graba el archivo.
- Despacho, traslado y flete viven en campos del encabezado y se validan contra maestros con clave de prefijo mas codigo (tres prefijos distintos). Igual que los tipos de referencia, al enviar se recortan a los 2 ultimos digitos.
- El archivo de observaciones lleva periodo y es compartido por facturas y guias; se lee solo por la clave de 14 caracteres. El programa que carga observaciones de facturas lee el archivo de facturas, no el de guias, y por eso no sirve para una guia ("no existe"). Para no tocar el original se hizo una copia que cambia solo tres cosas (apertura del archivo de guias bajo el nombre de canal antiguo, titulo de ventana y rotulo; diff de 3 lineas) y graba en el mismo archivo de observaciones con el mismo layout. *(sin verificar; la copia calcula el periodo por su cuenta en vez de recibirlo)*
- Una opcion de menu llamada "detalle glosa" apuntaba a un programa de maestro de precios (enlace heredado de otro programa). Leer el programa llamado antes de suponer lo que hace por el rotulo del menu.

**Servicio intermedio**
- La guia tiene funciones propias (registrar, validar, mapear y traducir guia) y **no** se agrega a la lista de tipos de documento de la factura: duplica algo de codigo, pero no puede romper la factura que usan otros.
- Para agregar un endpoint al programa cliente compartido sin riesgo: un CASE nuevo en el SWITCH, una rutina copiada de la de factura con otra URL y un comentario; el diff debe mostrar solo lineas agregadas.
- Seguridad al probar contra un servicio que consume folios: un parametro final de "enviar" (con `ERR=*next` y valor por defecto 0) hace que por defecto solo se arme y muestre el payload; enviar es siempre explicito.
- Habilitar la integracion solo para un usuario de pruebas evita romper al resto, pero si reemplaza la emision anterior los demas usuarios no pueden emitir guias: advertirlo.
- Reenviar tras "sin respuesta" puede duplicar una guia si el servicio no busca una guia previa por id de documento externo, y no se sabe si la consulta por documento externo encuentra guias. Dejar advertencia y preguntarlo al proveedor antes de produccion.
- Bodega y sucursal: la factura las manda null y el servicio cae en la sucursal por defecto sin validar la bodega; la guia manda bodega y sucursal con codigo y el servicio **exige** que existan en sus tablas de equivalencia (si no, rechaza nombrando la tabla). Cargarlas, o mandarlas null, antes de la primera emision. *(probado solo con simulacion)*
- Las filas que llena el servicio de carga de bodegas y sucursales vienen con el codigo propio en NULL: completarlo a mano (UPDATE por clave primaria, por el modo seguro del cliente SQL).
- La homologacion del tipo de documento exige que exista en la lista de tipos del ERP con el codigo SII de la guia (52). Si no esta, el error lista los valores validos y entrega el codigo real sin consultar nada.

**POST Dispatch/Save: valores de dispatchInfo**
- El swagger no describe `assetsType`, `dispatchType`, `transactionType` ni `isTransferDispatch`. Se probo "a ciegas": cargar valores supuestos en tablas por empresa y reintentar; cada rechazo por datos nombra el valor que falta o el valido y **no consume folio**. Orden en que aparecieron los rechazos: bodega y sucursal sin codigo propio, luego el codigo del tipo de documento, luego aceptada.
- **Que el ERP acepte un valor no prueba que sea correcto.** Acepto `assetsType` vacio, `dispatchType` 0 y `transactionType` igual al traslado. El probar a ciegas sirve para descubrir rechazos, no para validar semantica; contrastar con la documentacion oficial, que conviene pedir al proveedor temprano.
- Definiciones oficiales (documentacion del proveedor): `assetsType` = tipo de traslado "1" a "9" (1 constituye venta, 2 ventas por efectuar, 3 consignaciones, 4 entrega gratuita, 5 traslados internos, 6 otros no venta, 7 devolucion, 8 exportacion no venta, 9 venta exportacion), igual al indicador del SII; `dispatchType` "1" por cuenta del cliente, "2" del emisor, "3" interno (el 0 no existe); `transactionType` "1" venta del giro, "2" activo fijo, "3" bien raiz; `isTransferDispatch` true solo entre bodegas distintas.
- `destinationStorage` es obligatorio: si no hay traslado entre bodegas, enviar la misma bodega de origen (vacio fue tolerado sin traslado, pero lo correcto es enviarla).
- `transportistInfo` (Resolucion Exenta 144 del SII) es obligatorio: `destinationAddress` max 70, `destinationDistrict` y `destinationCity` max 20, `departureTime` HH:mm, RUT con guion; opcionales vacios o "SIN DATO". Recortar con slice para no ser rechazado por largo.
- Con ese rediseno las tablas de equivalencia de despacho y traslado quedaron sin uso: los valores se derivan del traslado y del despacho. *(el rediseno no se ha emitido; asociar despacho 00 a `dispatchType` "1" es interpretacion)*
- Tras una emision exitosa el servicio deja la guia en ENVIADO y repetir el mismo comprobante devuelve "ya registrada": para otro caso se necesita otro comprobante. Verificar en la guia emitida el uso real de los valores (tipo de traslado, stock, bodega).

**PDF de la guia** *(descarga en servidor: probado; copia al PC: sin verificar)*
- Se descarga con los mismos servicios de factura (documento + folio) sin tocar el servicio intermedio; solo hubo que quitar el filtro "solo factura" del programa de PDF para aceptar tambien el tipo de guia. Se guarda en el servidor como `<tipo>_<folio>.pdf`. El primer intento tras emitir responde "PDF aun no listo" (estado 995): reintentar tras unos segundos.
- La copia al PC del usuario no la hace el programa de PDF sino la rutina del programa de pantalla; llamar al programa de PDF por consola deja el archivo solo en el servidor. Ofrecer una opcion en el menu del documento emitido en vez de pedir al usuario ejecutar CALLs a mano (probar por consola no equivale a probar la funcion completa).

## Notas de credito y debito (agregado 2026-12-02; todo sin verificar, solo diseno y pruebas aisladas)
- La relacion va de la nota al documento original, no al reves: ningun contrato de nota lleva `attachedDocuments`; se indica `documentType` y folio del documento a corregir. Las referencias guardadas para facturas no aplican a notas, y la integracion no debe mandarlas como "referencias" en una nota (el servicio las convertiria en `attachedDocuments`, que el contrato no admite): para anulacion se manda como documento anulado.
- **Tres vocabularios de tipo de documento que no se deben mezclar:** (1) tipo de referencia propio (maestro de referencias, codigos 01 a 23: 03 factura electronica, 14 nota de debito, 16 nota de credito); (2) tipo de venta propio (11 factura, 12 nota de credito, 13 nota de debito); (3) `documentType` del ERP (FVAELECT, NCVELECT, NCVEXELECT, NDVELECT). La tabla de equivalencias de referencias traduce (1) al id de documento asociado (801, 802, 52...) y no sirve para notas: el ERP rechazo 33 y 61 en ese campo. Una nota necesita el cruce (1)->(2)->(3), que es inferencia y debe confirmarse.
- Cuatro servicios segun el objetivo: `SaveCreditNote` anula un documento (tipo y folio, fecha, glosa, `details` opcional); `SaveTypeCreditNote` corrige montos (`creditNoteType` siempre 3, lineas completas con producto, cantidad, precio, `saleTaxes` y `analysis`); `SaveGlossCreditNote` corrige texto (`ModifiedClientFileId`, `ModifiedContactIndex`, `ModifiedGiro`, `ModifiedDistrict`, `ModifiedGloss`); `SaveDebitNote` es unico para anular o corregir (`debitNoteType` 1 o 3, `clientAnalysis`, `details`, `saleTaxes`, `storage` opcional). El swagger no trae descripciones de campos: pedirlas al proveedor.
- Sin verificar: significado de `debitNoteType` 1 y 3 (se supone 1 anula y 3 corrige montos), si las lineas de `SaveTypeCreditNote` son lo corregido o la diferencia, y el campo `storageID` de `SaveCreditNote`, que no esta descrito.
- Seguridad al anular: antes de `SaveCreditNote` consultar el original con `GetSale` (documentType y numero) y rechazar sin crear nada si no existe, para que un folio mal digitado de un error claro. Una nota exitosa anula o modifica un documento REAL y no se deshace: probar con documentos de prueba y primero con rechazos por datos, que no consumen folio.
- `GetSale` devuelve un ARREGLO de `SaleOutputData` (documentType, firstFolio, status, total...), no un objeto: validar con find por firstFolio y aceptar tambien el arreglo vacio y el error de negocio. `status` no tiene valores documentados: solo registrarlo, no decidir con el.
- Contrato de la nota que anula: solo 11 claves de `CreditNoteInputData`; una prueba que compare el conjunto exacto de claves evita agregar por costumbre campos que el contrato no admite (cliente, `attachedDocuments`).
- Flujo elegido para no escribir pantalla nueva: cargar el documento a anular con la opcion de referencias que ya selecciona tipo y folio, y exigir la referencia al emitir una nota de tipo 12. Metodo: escribir un documento de diseno con decisiones del usuario, cruce de codigos, flujo, capas y riesgos, y pedir confirmacion del cruce antes de codificar cuando hay decisiones encadenadas.

## Notas de credito y debito: pruebas reales y fase 2 (agregado 2026-12-03)
- **`SaveCreditNote` exige el documento original:** sin `documentType` y folio, el ERP rechaza con "Documento con folio 0 no existe" (el folio ausente se toma como 0) y tarda unos 25 segundos en responder. No se puede emitir una nota de credito sin referencia con ese servicio; el bloqueo previo en BBj y en el servicio intermedio es correcto. Una nota sin original requeriria otro servicio (consultar al proveedor; sin verificar que exista).
- **`SaveDebitNote` no admite `details` vacio**, a diferencia de `SaveCreditNote` (que lo acepto para anular): responde "El documento debe contener al menos una linea de detalle". Hay que enviar las lineas del documento (contrato de detalle de nota de debito). Los bloques `clientAnalysis` y `storage`, que su contrato marca obligatorios, no pueden ir sin objeto: sin ellos hubo "Object reference not set to an instance of an object"; se completaron con la estructura vacia que ya usan la factura y la guia *(sin verificar que baste)*. Secuencia de errores util para descubrir campos obligatorios. Sin verificar: valor de `debitNoteType` para anular y si bastan cuentas contables vacias.
- Si el ERP rechaza una nota que anula, el documento original NO queda anulado: no repetir la prueba suponiendo que ya se anulo.
- Trampa de git al revertir: `git revert` no acepta la opcion corta de silencio, y no hay que hacer amend sobre un commit ya subido (diverge del remoto y el push se rechaza); hacer reset al remoto y repetir el revert como commit nuevo.
- **Fase 2 de notas en el programa de facturacion directa:** quedaron pendientes los servicios `SaveCreditNote` y `SaveDebitNote` en el servicio intermedio y la apertura de los tipos 12 y 13 (estado al momento de la nota; ver las entradas anteriores).

## Segunda empresa, produccion y modo prueba (agregado 2026-12-03)
- **Credenciales por empresa:** no van en el archivo de entorno sino en cuatro columnas de la fila de cada empresa en la tabla de empresas del servicio intermedio (cliente, compania, usuario y clave); la empresa se identifica por el directorio del sistema legado, la misma llave que manda BBj en cada documento. El servicio usa solo las de esa empresa. Un error de tipeo en el directorio hace que responda que no encuentra la empresa.
- **Tablas por empresa:** los siete maestros del ERP (moneda, condicion de pago, unidad de medida, vendedor, sucursal, bodega, tipo de documento) mas despacho, traslado y tipo de documento de referencia; todas con `id_empresa` y un codigo propio que se ingresa a mano (el servicio de sincronizacion lo deja en NULL). Globales: tipo de DTE y estados. Las de movimiento se llenan solas al emitir. *(sin verificar contra la base real)*
- **Validar una empresa nueva:** consulta de solo lectura que compare conteos por empresa y liste los codigos propios de la empresa de referencia que faltan; mostrar la clave solo como "cargada" o "falta", nunca su valor. El asistente no tiene acceso a la base: se entrega el script para que lo corra el usuario.
- **Modo prueba:** `isTransferDocument` en true REGISTRA Y CONTABILIZA SIN enviar al organismo tributario ni usar folios autorizados. Es una sola variable de entorno para todo el servicio: no permite una empresa en prueba y otra en real. Solucion: columna booleana por empresa (NULL = usar la variable global; 0 = real; 1 = prueba), leida de la fila que el servicio ya carga, y pasar el valor de forma explicita a cada funcion que arma el documento (varias lo arman antes de fijar las credenciales en el contexto asincrono). Probar la funcion decisoria con una tabla de casos (empresa 1/0/NULL, variable true/false/vacia, numerico, texto y booleano) sobre el fragmento extraido, sin tocar el entorno real.
- **Produccion:** la URL base no puede ser una variable unica (el ambiente de pruebas se distingue por un prefijo `repl` en el host; las rutas son las mismas): columna de URL base por empresa con respaldo a la variable global si esta vacia. La clave del cache de tokens (cliente, compania, usuario) debe incluir la URL: si dos ambientes comparten esos datos compartirian token. La clave solo se usa como llave del cache, por lo que cambiar su formato es seguro.
- **Orden obligatorio:** `ALTER TABLE` ANTES de subir el servicio. Con NULL el comportamiento no cambia, pero un modelo que declara una columna inexistente hace fallar toda consulta a la tabla.
- **Diagnostico de un rechazo de login:** si el ID de cliente y de compania son iguales en dos empresas aunque el proveedor diga que el de compania varia, la primera sospecha es un valor copiado de la otra empresa; la segunda, probar el usuario de produccion contra el host de pruebas. Comprobar largos con y sin espacios sin mostrar las claves. Dos peticiones separan la causa: login directo contra el ERP y login por el servicio; si el directo funciona y el del servicio no, es del servicio (version cargada o datos de la fila); si ambos fallan, son los datos. No pegar en el chat respuestas con el token. *(sin verificar contra el proveedor)*
- **Coleccion de Postman para probar una empresa:** reutilizar la coleccion que ya vive en el repositorio del servicio (login directo y consulta por el servicio, con variables de coleccion). Cambiar solo los valores por defecto (directorio de la empresa, URL, cliente, compania, usuario, fechas) y anotar como volver a la empresa de pruebas. La clave de la API se deja VACIA en el archivo y la escribe el usuario en Postman; despues de reescribir el JSON comprobar que sigue siendo valido, que el diff solo toca las variables previstas, que una busqueda de la clave real da cero resultados y que el fin de linea se conserva.
