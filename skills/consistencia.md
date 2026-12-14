# Skill: Consistencia

## Propósito
Verificar que requerimiento, casos, datos y resultados **digan lo mismo** y no se contradigan.

## Cuándo usarla
- Después de generar casos o de ejecutar.
- Antes de entregar un resumen o cerrar un ciclo.

## Entradas
- Requerimiento, casos, datos de prueba y (si existe) resultados.
- `fuentes-verdad/` completa.

## Pasos
1. Cruza cada caso contra su criterio de aceptación de origen.
2. Compara resultados observados contra resultados esperados.
3. Revisa que los **datos** usados cumplan las precondiciones.
4. Detecta contradicciones entre documentos (requerimiento vs. doc funcional vs. casos).
5. Lista inconsistencias con su impacto.
6. Verificá que los valores límite estén cubiertos (`referencias/diseno-de-casos.md`).

## Preguntas guía
- ¿Cada caso tiene un criterio que lo respalde?
- ¿El resultado esperado es el mismo en todos los documentos?
- ¿Hay casos duplicados o que se contradicen?

## Salida
Tabla: `Inconsistencia | Elementos afectados | Impacto | Acción sugerida`.
Línea `Dónde: <ambiente> · versión <build/commit> · <fecha>` (`referencias/contexto-ambiente.md`).

## Reglas
- Si dos fuentes se contradicen, no elijas: repórtalo como inconsistencia.
