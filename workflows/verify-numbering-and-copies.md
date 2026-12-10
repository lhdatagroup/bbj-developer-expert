# Workflow: Verificar numeracion y mantener copias

## Cuando usarlo
Despues de **cada** edicion de un programa BBj con numeracion interna, y antes de entregarlo.

## Pasos
1. Ejecutar `tools/check_bbj_numbering.py <archivo>` sobre cada `.bbj` tocado.
2. Si existe el BBj local (`/Applications/bbx/bin/bbjcpl`), ejecutar tambien `bbjcpl -N <archivo>` sobre cada `.bbj` tocado: revisa la sintaxis sin ejecutar ni crear archivos, y marca lineas fuera de orden o repetidas. No marca saltos a lineas que no existen (para eso esta el paso 1). Compila con la version local (26.03): si marca una linea que ya estaba igual en la copia en uso y funciona en el servidor (22.14), informarlo, no corregirlo por cuenta propia.
3. Si informa saltos a lineas inexistentes, comprobar si **ya faltaban en el original** (comparar con la copia en uso). Solo los nuevos son defecto del cambio.
4. Al borrar lineas (por ejemplo trazas de depuracion), buscar antes si algun `DOM=`/`ERR=`/`GOTO` apunta a ellas. Si es destino, dejarla como `REM`.
5. Al insertar una linea, usar un **hueco numerico libre** entre sus vecinas; no repetir un numero ni dejarla fuera de orden.
6. Resumen final: "correlacion de numeracion verificada" (y "sintaxis revisada con bbjcpl 26.03" si se uso) y que se probo / que no.

## Limites de check_bbj_numbering.py (revisar a mano)
Revisa `GOTO`, `GOSUB`, `EXITTO`, `SETERR`, `SETESC`, `DOM=`, `ERR=`, `END=`, todos los destinos de `ON X GOTO/GOSUB a,b,c` y las listas de salto de `INPUT` (`"E"=4400`), e ignora lo escrito despues de un `REM` y dentro de textos entre comillas. No revisa:
- Etiquetas (`ERR=*NEXT`, `GOTO ETIQUETA`) ni entradas `CALL "prog::etiqueta"`.
- Si un salto roto ya venia en el original: correrla tambien sobre la copia original y comparar (paso 3).
- El orden de lineas con numeros de menos de 4 o mas de 5 digitos.

## BBj local en el Mac del usuario
Para configurarlo en otro equipo ver [configurar BBj local](./setup-local-bbj.md).
BBj 26.03 en `/Applications/bbx`, con licencia pedida al servidor de licencias de la empresa por un tunel SSH (puerto local 27100 -> 27000 del servidor; `cfg/blsclient.conf` apunta a `localhost:27100` y `cfg/certificate.bls` es el de produccion).
- `tools/bbj_local.py estado` muestra tunel, BBjServices y licencia; `iniciar` los levanta y espera la licencia; `detener` los baja. `bbj_probar.py` llama a `iniciar` solo. En el Mac del usuario el tunel lo mantiene abierto el agente `local.bbj-licencia` (`bbj_local.py autotunel`).
- El tunel usa el alias `bbj-licencia` de `~/.ssh/config` y la llave `~/.ssh/bbj_licencia`, restringida en el servidor a reenviar `localhost:27000`. No hay clave guardada ni pedida (`BatchMode`): si la llave falta, falla y se informa al usuario. Nunca pedir ni guardar la clave de root.
- Si aparece el aviso de licencia, no escribir el texto que pide: correr `bbj_local.py estado` y avisar al usuario.
- Reiniciar BBjServices con `bbj_local.py detener` + `iniciar`; no usar `bin/stopbbjservices` (abre una ventana que pide servidor y clave). Sirve para `bbjcpl -N` y para probar fragmentos con `tools/bbj_probar.py`. No correr alli programas de negocio: dependen de archivos y configuracion del servidor. Lo probado alli se marca "probado en 26.03 local" y no reemplaza la prueba en el servidor.

## Regla de dos copias
Cuando existe una **copia de trabajo** (en git) y una **copia en uso** (servidor):
- Editar solo la copia de trabajo.
- Leer la copia en uso solo para comparar.
- Para decir que esta "al dia", comparar **byte a byte** (`cmp`) y no por fecha: la hora de modificacion puede confundir.
- **Antes de diagnosticar un resultado de prueba, confirmar que el ambiente de prueba tiene la version nueva** de cada archivo modificado (tamano o lineas clave). Caso real: un resultado de 47 en vez de 27 se debio a que seguia la version antigua de PRO430, no a un error de logica.
- Si la copia en uso tiene una version **mas nueva** de un archivo (por ejemplo de otro frente de trabajo), no sobrescribirla: revisar la diferencia antes de cualquier commit.

## Commits
Un commit con los programas y otro con la documentacion. No hacer `commit` ni `push` hasta que el usuario lo pida.
