# Skill: Preparar ejecución

## Propósito
Armar el **runbook** de ejecución: qué probar, en qué orden, con qué datos y qué priorizar.

## Cuándo usarla
- Con los casos ya listos y el ambiente preparado.
- Antes de empezar a ejecutar.

## Entradas
- Casos priorizados.
- Resultado de `ambientar` (checklist).
- `fuentes-verdad/` para dependencias entre módulos.

## Pasos
1. Ordena los casos por **dependencia** (primero lo que habilita al resto) y **riesgo**. Para la regresión, priorizá según `referencias/impacto-y-regresion.md`.
2. Asigna a cada caso: ambiente, datos, rol y tiempo estimado.
3. Define criterios de **entrada y salida** de la ronda.
4. Marca los casos que pueden ejecutarse en paralelo.
5. Deja explícito el **orden recomendado**.
6. Registrá el **contexto de ambiente** de la ronda en `trabajo/contexto-ambiente.<REQ>.md` (`referencias/contexto-ambiente.md`).

## Preguntas guía
- ¿Qué caso bloquea a otros si falla?
- ¿Qué es crítico y debería ir primero?
- ¿Qué depende de datos que hay que crear?

## Salida
Runbook: `Orden | Caso | Ambiente | Datos | Rol | Tiempo | Depende de`.

## Reglas
- Si falta un dato o acceso, no armes la ronda como si estuviera listo: márcalo.
