# Skill: Auditar

## Propósito
Revisar un requerimiento o un caso existente y detectar huecos, ambigüedades e inconsistencias **antes** de ejecutar.

## Cuándo usarla
- Antes de estimar o de generar casos.
- Cuando un caso "no cierra" o un requerimiento parece incompleto.

## Entradas
- Requerimiento y/o casos a auditar.
- `fuentes-verdad/` (reglas, glosario, documentación funcional).

## Pasos
1. Compara el requerimiento/caso contra las fuentes de verdad.
2. Busca: criterios faltantes, resultados esperados vagos, datos no definidos, roles no cubiertos, **bordes/límites sin definir** (`referencias/diseno-de-casos.md`) e **impacto en lo existente o en piezas compartidas** (`referencias/impacto-y-regresion.md`).
3. Clasifica cada hallazgo por **severidad**: bloqueante / mayor / menor.
4. Propón la **pregunta o corrección** concreta para cada hallazgo.

## Preguntas guía
- ¿El criterio de aceptación es verificable (sí/no, valor exacto)?
- ¿Contradice alguna regla de negocio?
- ¿Faltan casos negativos o límites?
- ¿Se entiende igual para todo el equipo?

## Salida
Tabla: `Hallazgo | Tipo | Severidad | Pregunta/Corrección | Fuente`.

## Reglas
- Un "bloqueante" impide ejecutar; dilo explícitamente.
- No propongas soluciones técnicas: propón **qué falta aclarar**.
