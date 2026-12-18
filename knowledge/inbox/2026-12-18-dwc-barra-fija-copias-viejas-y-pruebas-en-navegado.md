---
titulo: DWC barra fija, copias viejas y pruebas en navegador
fecha: 2026-12-18
estado: pendiente de revision
---

## Contexto
Version web DWC (BBj 26.03 local): barra de botones fija al hacer scroll, asistente con IA y pruebas automaticas en el navegador.

## Aprendizaje
1. Barra fija en DWC: entre los botones y el contenedor que hace scroll (dwc-window-container) esta dwc-window-center con overflow:hidden, que anula position:sticky. Se arregla con overflow:clip en ese panel. El top del sticky debe ser igual a la posicion natural (padding del contenedor) o los botones dan un salto antes de pegarse. El fondo que tapa lo que pasa por detras debe cubrir todo el ancho, incluido el padding lateral.
2. Editar siempre a partir del archivo del repositorio, no de una copia de trabajo antigua: asi se perdio un metodo de una clase. Antes del commit, revisar las lineas quitadas respecto de la ultima version.
3. Llamar un metodo que la clase no tiene, con err=, no mostro ningun error: solo falto la funcion (el saludo personalizado). Al quitar o renombrar un metodo, buscar quien lo llama.
4. Java en BBj: java.util.Arrays.asList(...) no sirve para un parametro declarado java.util.ArrayList y da ERROR=252; envolver en new java.util.ArrayList(java.util.Arrays.asList(x!)).
5. Pruebas en el navegador que cambian temporalmente la portada: si la corrida se interrumpe, el trap puede no alcanzar a restaurarla; comparar a mano despues. No probar mientras otra sesion esta editando.

## Evidencia
1. dwc/publicos/DWC_VISTA.bbj lineas 0295 y 0695; medido en MAE101 a MAE105.
2 y 3. dwc/publicos/DWC_IA.bbj, metodo NombreUsuario; llamada en MENU_BASE_DWC.bbj con err=sin_tata.
4. dwc/publicos/DWC_IA_HERRAMIENTAS.bbj, metodo AyudaSistema.
5. Portada local quedo sin login ni cierre por inactividad tras interrumpir una prueba.

## Estado
Probado en BBj 26.03 local. Sin verificar en el servidor 22.14.

## Donde deberia ir
1 y 5: references/dwc-trampas.md. 2 y 3: references/maintenance-lessons.md. 4: references/bbj-pitfalls.md.
