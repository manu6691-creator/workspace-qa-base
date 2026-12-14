# Skill: Entender

## Propósito
Comprender qué hay que probar a partir de un requerimiento y del contexto del producto, sin inventar nada.

## Cuándo usarla
- Llega un requerimiento, historia o cambio nuevo.
- Necesitás resumir "qué es esto y qué implica para QA".

## Entradas
- El requerimiento o descripción del cambio.
- `fuentes-verdad/` (producto, reglas, glosario, documentación funcional).

## Pasos
1. Lee el requerimiento y las fuentes de verdad relevantes.
2. Resume en 5 líneas **qué hace** y **para quién**.
3. Lista el **alcance** y lo que queda **fuera de alcance**, incluyendo **qué ya existía** y qué **piezas compartidas** toca el cambio (`referencias/impacto-y-regresion.md`).
4. Identifica **reglas de negocio** involucradas (con su ID si existe).
5. Marca **supuestos** y **dudas** que bloqueen la prueba; pasalas a `consultar-dudas` en vez de resolverlas por tu cuenta.

## Preguntas guía
- ¿Qué comportamiento cambia para el usuario?
- ¿Qué roles/módulos toca?
- ¿Qué datos entran y qué debería salir?
- ¿Qué no está claro o no está documentado?

## Salida
Un resumen con secciones: Qué hace · Alcance · Fuera de alcance · Reglas involucradas · Supuestos · Dudas.

## Reglas
- Si falta un dato, márcalo como supuesto; no lo rellenes por tu cuenta.
- Cita la fuente (archivo/sección) de cada afirmación relevante.
