# Skill: Resumen ejecución

## Propósito
Consolidar los resultados de una ronda y comunicar el estado con claridad.

## Cuándo usarla
- Al terminar de ejecutar un conjunto de casos.
- Para reportar avance a un equipo o responsable.

## Entradas
- Resultados por caso (pasó / falló / bloqueado / no ejecutado).
- Bugs encontrados y notas de ejecución.
- `plantillas/resumen-ejecucion.md`.

## Pasos
1. Totaliza por estado.
2. Calcula métricas básicas: % ejecutado, % pasado, fallos y bloqueos.
3. Agrupa fallos por severidad y por módulo, separando **lo nuevo** de **regresión** (`referencias/impacto-y-regresion.md`).
4. Vincula cada fallo a su **bug** (si existe) y a su **caso**.
5. Adjunta evidencias visuales (capturas de pantalla) de la ejecución de los casos, exportándolas e integrándolas en un documento de Word utilizando el script modelo `plantillas/generar_word.py` junto al detalle de cada caso probado.
6. Redacta conclusiones y recomendaciones (¿apto para avanzar?).
7. Agrega la línea `Dónde: <ambiente> · versión <build/commit> · <fecha>` (`referencias/contexto-ambiente.md`).

## Preguntas guía
- ¿Qué quedó sin ejecutar y por qué?
- ¿Los fallos son bloqueantes para el objetivo?
- ¿Hay riesgo residual?

## Salida
Resumen usando `plantillas/resumen-ejecucion.md`.

## Reglas
- No infles resultados: "no ejecutado" es distinto de "pasó".
- Cada número debe poder rastrearse a casos concretos.
