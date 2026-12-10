---
titulo: FOR con rango vacio da una vuelta
fecha: 2026-12-10
estado: pendiente de revision
---

## Contexto
Impresion de EXI210 (Bellavista) con tablas de largo variable (productos de la OTE, que pueden ser cero).

## Aprendizaje
En BBj un `FOR K=1 TO 0` ejecuta el cuerpo una vez (no cero veces). Todo FOR cuyo limite puede quedar menor que el inicio (por ejemplo, `FOR I=1 TO NP` con NP=0) debe ir precedido de `IF NP=0 THEN GOTO <linea despues del NEXT>`.

## Evidencia
bbj_probar: `N=0; FOR K=1 TO 0; N=N+1; NEXT K` deja N=1. EXI210 20079, 20115, 20211, 20221, 20307, 20323, 20337.

## Estado
Probado en 26.03 local; sin verificar en el servidor 22.14.

## Donde deberia ir
references/bbj-pitfalls.md y references/bbj-language.md (seccion de bucles).
