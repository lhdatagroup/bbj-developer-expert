---
titulo: Variable de clave que sobrevive entre documentos y SaveDebitNote exige bloques completos
fecha: 2026-12-02
estado: pendiente de revision
---

1) En un programa de metacaracter que mantiene documentos en un bucle, una variable que solo se asigna al reabrir un documento grabado (por ejemplo la clave de solicitud) conserva el valor del documento anterior. Si luego se usa como clave para armar un listado con lectura por prefijo, el listado sale vacio en el documento nuevo aunque el primero haya funcionado. Se confirmo con un log que imprime la variable justo antes de armar el listado. Arreglo: asignarla vacia justo antes de armar el listado.
2) Defontana SaveDebitNote respondio "Object reference not set to an instance of an object" cuando se enviaron sin objeto los bloques clientAnalysis y storage que su contrato marca como obligatorios. Se completaron con la estructura vacia que ya usan la factura y la guia (sin verificar que con eso baste).
3) Al probar un documento que anula a otro, el documento original no queda anulado si Defontana rechaza la operacion: no repetir la prueba suponiendo que ya se anulo.
