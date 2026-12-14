# Skill: Generar casos

## Propósito
Derivar casos de prueba claros y verificables desde los criterios de aceptación.

## Cuándo usarla
- Ya entendiste y auditaste el requerimiento.
- Necesitas el conjunto de casos para ejecutar.

## Entradas
- Criterios de aceptación y reglas de negocio.
- `plantillas/caso-de-prueba.md`.

## Pasos
1. Toma cada criterio de aceptación y genera al menos: un caso **feliz**, un **negativo** y un **límite** cuando aplique. Para elegir los valores, aplica `referencias/diseno-de-casos.md` (el defecto vive en el borde).
2. Escribe pasos numerados, concretos y reproducibles.
3. Define **resultado esperado** verificable (valor o estado observable).
4. Asigna **prioridad** (alta/media/baja) y **precondiciones/datos**.
5. Marca **trazabilidad** al criterio/regla de origen.
6. Genera o exporta la matriz de casos en formato Excel estructurado (utilizando el script modelo `plantillas/generar_excel.py` para dejar listos los pasos y estados antes de la ejecución).

## Preguntas guía
- ¿Qué pasa con datos vacíos, inválidos o extremos?
- ¿Qué roles pueden/no pueden hacerlo?
- ¿Hay estados previos requeridos?

## Salida
Uno o más casos usando `plantillas/caso-de-prueba.md`.

## Reglas
- Nada de pasos genéricos ("probar que funcione"): pasos accionables.
- Si un requisito es ambiguo, vuelve a `auditar` en lugar de adivinar.
- Suma casos de **no regresión** para lo existente que el cambio pueda afectar (`referencias/impacto-y-regresion.md`).
