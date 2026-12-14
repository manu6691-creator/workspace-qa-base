# Skill: Manual funcional

## Propósito
Documentar **cómo funciona** una funcionalidad en lenguaje claro, para que sirva de fuente de verdad y de consulta para el equipo.

## Cuándo usarla
- Al entender una funcionalidad nueva o al cerrar un ciclo.
- Para **actualizar la documentación funcional** (`fuentes-verdad/documentacion-funcional/`).

## Entradas
- Requerimiento y comportamiento observado.
- Documentación existente (para no repetir ni contradecir).
- `fuentes-verdad/` (producto, reglas, glosario).

## Pasos
1. Escribe el **propósito**: qué resuelve y para quién.
2. Describe **roles/permisos** que intervienen.
3. Detalla los **flujos** paso a paso (camino feliz y alternativos).
4. Documenta **reglas, estados y validaciones**.
5. Anota **errores conocidos, límites y datos relevantes**.
6. Valida contra la realidad y guárdalo en `fuentes-verdad/documentacion-funcional/<modulo>-<tema>.md`.

## Preguntas guía
- ¿Lo entendería alguien nuevo sin preguntar?
- ¿Qué reglas no son obvias y hay que explicar?
- ¿Qué casos raros o límites conviene dejar escritos?

## Salida
Un manual funcional en markdown: Propósito · Roles · Flujos · Reglas/estados · Errores y límites · Notas.

## Reglas
- Escribe para personas, no para máquinas: claro y sin jerga innecesaria.
- Marca lo que **no** pudiste verificar; no lo presentes como cierto.
- Si contradice otra fuente, señálalo en lugar de "corregir" por tu cuenta.
- Lo que aprendas del funcionamiento es **verdad del producto**: va a `fuentes-verdad/`, no a `referencias/` (`referencias/aprendizajes.md`).
