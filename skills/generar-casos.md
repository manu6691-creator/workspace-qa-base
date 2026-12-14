# Skill: Generar casos

## Propósito
Derivar casos de prueba claros y verificables desde los criterios de aceptación.

## Cuándo usarla
- Ya entendiste y auditiste el requerimiento.
- Necesitás el conjunto de casos para ejecutar.

## Entradas
- Criterios de aceptación y reglas de negocio.
- `plantillas/caso-de-prueba.md`.

## Pasos
1. Toma cada criterio de aceptación y genera al menos: un caso **feliz**, un **negativo** y un **límite** cuando aplique.
2. Escribe pasos numerados, concretos y reproducibles.
3. Define **resultado esperado** verificable (valor o estado observable).
4. Asigna **prioridad** (alta/media/baja) y **precondiciones/datos**.
5. Marca **trazabilidad** al criterio/regla de origen.

## Preguntas guía
- ¿Qué pasa con datos vacíos, inválidos o extremos?
- ¿Qué roles pueden/no pueden hacerlo?
- ¿Hay estados previos requeridos?

## Salida
Uno o más casos usando `plantillas/caso-de-prueba.md`.

## Reglas
- Nada de pasos genéricos ("probar que funcione"): pasos accionables.
- Si un requisito es ambiguo, vuelve a `auditar` en lugar de adivinar.
