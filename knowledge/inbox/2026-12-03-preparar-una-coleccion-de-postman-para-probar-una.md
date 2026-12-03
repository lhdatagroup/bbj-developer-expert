---
titulo: Preparar una coleccion de Postman para probar una empresa: cargar solo valores, dejar la clave vacia y verificar el diff
fecha: 2026-12-03
estado: pendiente de revision
---

Al pedir una prueba directa contra el ERP externo, en vez de generar un comando curl suelto conviene reutilizar la coleccion de Postman que ya vive en el repositorio del servicio: ya trae la peticion de login directo (sin pasar por el servicio intermedio) y la de consulta por el servicio, con variables de coleccion. Solo se cambian los valores por defecto de las variables (directorio de la empresa, URL de la API, cliente, compania, usuario y fechas) y se anota en la descripcion como volver a la empresa de pruebas.
Reglas que funcionaron: la clave de la API se deja VACIA en el archivo y la escribe el usuario en Postman (valor actual, que no se exporta); despues de reescribir el JSON, comprobar que sigue siendo valido, que el diff solo toca las variables previstas y que una busqueda de la clave real da cero resultados. El archivo se reescribe con el mismo fin de linea que tenia.
Dos peticiones separan la causa de un rechazo de login: si el login directo contra el ERP funciona y el del servicio no, el problema es del servicio (version cargada o datos de la fila de la empresa); si el directo tambien falla, son los datos (por ejemplo un identificador de compania repetido de otra empresa). No pegar la respuesta con el token en el chat.
Sin verificar contra el proveedor.
