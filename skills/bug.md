# Skill: Bug

## Propósito
Redactar un reporte de bug claro, reproducible y reutilizable.

## Cuándo usarla
- Un caso falló y hay que documentarlo.
- Detectaste un comportamiento incorrecto fuera de los casos.

## Entradas
- El caso/escenario, datos usados y evidencia (captura, log, mensaje).
- `fuentes-verdad/` para el comportamiento esperado.
- `plantillas/bug.md`.

## Pasos
1. **Título** concreto: qué, dónde, cuándo.
2. **Pasos** numerados y mínimos para reproducir.
3. **Esperado vs. real** (con evidencia).
4. **Severidad** y **prioridad** justificadas por impacto.
5. **Entorno** (ambiente, rol, datos) y **frecuencia** (siempre/intermitente).
6. Aclara si es **de lo nuevo** o **regresión de lo existente** (`referencias/impacto-y-regresion.md`), y agrega la línea `Dónde: <ambiente> · versión <build/commit>` (`referencias/contexto-ambiente.md`).

## Preguntas guía
- ¿Se reproduce desde cero con estos pasos?
- ¿El esperado sale de una fuente de verdad? ¿Cuál?
- ¿Afecta a un rol/módulo clave?

## Salida
Reporte usando `plantillas/bug.md`.

## Reglas
- Reproducible: si no lo es, dilo y describe qué falta.
- No mezcles varios problemas en un solo bug.
- Adjunta solo evidencia relevante; nada de datos sensibles.
