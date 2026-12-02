---
titulo: Probar una transaccion completa con dobles: el rechazo previo debe impedir el POST
fecha: 2026-12-02
estado: pendiente de revision
---

## Contexto
Se escribio en el Node la nota de credito que anula un documento (registrarNotaCredito, SaveCreditNote) y se probo de forma aislada, incluida la transaccion completa con dobles de base de datos y de Defontana.

## Aprendizaje
- La prueba aislada de funciones puras (mapper) no alcanza para una operacion irreversible: hay que simular la transaccion completa con dobles (Module._load intercepta require de la base, el cliente de Defontana, query y catalogos) y comprobar el camino critico: si el documento a anular no existe, NO se llama a SaveCreditNote. Se probaron ambas formas de "no existe": arreglo vacio y error de negocio (DefontanaError).
- Trampa del doble: el catch del servicio distingue por instanceof DefontanaError; si el doble de prueba define su propia clase de error distinta de la que usa el modulo, el error no se reconoce y sube como excepcion comun. El doble debe crear la clase una sola vez y compartirla entre el cliente falso y el lanzamiento del error.
- GetSale devuelve un ARREGLO de SaleOutputData (documentType, firstFolio, status, total...), no un objeto: validar con find por firstFolio y aceptar tambien el caso vacio y el caso de error de negocio. status no tiene valores documentados: solo registrarlo, no decidir con el.
- Contrato de la nota que anula: solo 11 claves de CreditNoteInputData; una prueba que compare el conjunto exacto de claves (sorted join) evita agregar por costumbre campos que el contrato no admite (cliente, attachedDocuments).
- Una regex escrita dentro de un script Python con literal normal ("\d") queda como \d en el JS: verificar con grep del archivo generado.

## Evidencia
defontana.mapper.js (validarNotaCredito, aNotaCreditoDefontana), defontana.transaction.js (registrarNotaCredito); pruebas prueba_nota_credito.js (23 ok) y prueba_nota_transaccion.js (9 ok); swagger SaleOutputData.

## Estado
sin verificar contra Defontana (storageID y details vacios, GetSale por tipo y folio, cruce 11/12/13 a FVAELECT/NCVELECT/NDVELECT, reposicion de stock); el codigo no esta subido.

## Donde deberia ir
references/sales-integration-defontana.md y references/bbj-pitfalls.md
