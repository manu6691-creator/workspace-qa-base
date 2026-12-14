# Skill: Post producción

## Propósito
Verificar que un cambio ya desplegado en **producción** funciona y no rompió lo crítico, con el menor riesgo posible.

## Cuándo usarla
- Después de un release, hotfix o cambio de configuración.
- Para dar el visto bueno (o alertar) tras el despliegue.

## Entradas
- Alcance del cambio y qué se desplegó.
- Casos/flujos **críticos** a verificar.
- `fuentes-verdad/ambientes.md` (datos de producción) e `integraciones.md`.
- Plan de observación (métricas, errores, alertas).

## Pasos
1. Confirma que el despliegue terminó y qué cambió.
2. Ejecuta un **smoke test** de lo crítico: lo mínimo que demuestra que sigue vivo, incluyendo lo que **ya existía** alrededor del cambio (`referencias/impacto-y-regresion.md`).
3. Valida las **integraciones dependientes** del cambio.
4. Observa métricas/errores durante una ventana breve.
5. Registra evidencia y emite **veredicto**: OK / con observaciones / rollback.

## Preguntas guía
- ¿Cuál es el flujo más importante que NO puede fallar?
- ¿Qué se rompería si esto sale mal y cómo lo detecto?
- ¿Hay datos o acciones irreversibles que deba evitar?

## Salida
Registro post-producción: `Check | Resultado | Evidencia | Veredicto`, más recomendación final.

## Reglas
- **No** hacer pruebas destructivas ni masivas en producción.
- Cuidar datos reales: no modificarlos sin autorización.
- Si falla algo crítico, alertar de inmediato y evaluar rollback; no seguir "probando".
