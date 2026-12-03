---
titulo: Pasar una empresa a produccion del ERP externo: la URL base y la clave del cache de token deben ser por empresa
fecha: 2026-12-03
estado: pendiente de revision
---

Al pasar una empresa a produccion del ERP externo mientras otra sigue en pruebas, la URL base de la API no puede ser una variable de entorno unica: el ambiente de pruebas usa otro host (el de pruebas se distingue por el prefijo repl en el nombre del host, no por un prefijo en cada ruta; las rutas son las mismas). Solucion: columna de URL base en la tabla de empresas, con respaldo a la variable global cuando esta vacia, para no cambiar nada hasta cargar la columna.
Trampa de seguridad: la clave del cache de tokens se armaba con cliente, compania y usuario, sin la URL. Si dos ambientes comparten esos tres datos (el proveedor confirmo que el ID de cliente es el mismo y el de empresa varia), compartirian token. La URL debe formar parte de la clave. Se comprobo que la clave solo se usa como llave del cache y no se separa en ningun lugar, asi que cambiar su formato es seguro.
Diagnostico de un rechazo de login: con el mismo ID de cliente y de compania en dos empresas, mientras el proveedor dice que el de compania varia por empresa, la sospecha principal es un valor copiado de la otra empresa; la segunda es que el usuario de produccion se prueba contra el host de pruebas. Comprobar largos con y sin espacios (sin mostrar las claves) antes de culpar al proveedor.
Orden obligatorio: ALTER TABLE antes de subir el servicio (un modelo con una columna inexistente rompe toda consulta a la tabla). Sin verificar contra el proveedor.
