# Referencia: aprendizajes

La base **aprende con el uso**. Cada vez que una skill se topa con algo que no sabía
(una regla del producto, una particularidad del ambiente, una trampa recurrente), ese
conocimiento se anota y se reutiliza. Lo leen todas las skills al empezar.

## Dos tipos de aprendizaje

| Tipo | Ejemplo | Dónde vive |
|---|---|---|
| **De dominio** | "El cierre de mes no permite editar cargas", "el rol X no ve el módulo Y" | `fuentes-verdad/` (reglas, glosario, doc funcional) |
| **De proceso** | "Esta pantalla siempre tarda en cargar: esperar el texto, no el clic" — genérico | `referencias/` |

Regla: si es **verdad del producto**, va a `fuentes-verdad/`. Si es **cómo trabajar mejor**,
va a `referencias/`. No metas conocimiento de negocio en las skills.

## Cómo se registra (con confirmación)

1. Al terminar una skill, si apareció algo nuevo y **reutilizable**, proponelo en **una línea**:
   > "Aprendizaje propuesto: <regla>. ¿Lo agrego a `<archivo>`?"
2. Solo se escribe si el humano lo confirma. Nada de autoeditar reglas a escondidas.
3. Escribilo **genérico** (sin IDs, empresas ni datos concretos).

## Cómo se usa

- Al iniciar cualquier skill, **leé** las referencias y las reglas de negocio relevantes.
- No repitas un aprendizaje ya escrito: aplicalo.
- Si un aprendizaje deja de ser cierto, **corregilo o marcalo obsoleto**; no lo borres sin dejar rastro.

## Criterio de calidad

- Una frase, accionable, en imperativo.
- Que sirva para la **próxima** vez, no solo para esta.
- Sin datos sensibles.

## Salida esperada

- Una lista corta de **aprendizajes propuestos** al cierre de cada skill que corresponda.
- Confirmación explícita antes de escribir en `fuentes-verdad/` o `referencias/`.
