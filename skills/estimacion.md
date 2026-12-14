# Skill: Estimación

## Propósito
Estimar el esfuerzo de QA para un requerimiento o conjunto de casos, de forma transparente y con rangos. Agnóstico de herramienta y de cualquier sistema de puntos.

## Cuándo usarla
- Antes de comprometer tiempos de prueba.
- Para comparar el esfuerzo entre alternativas o alcances.

## Entradas
- Requerimiento y alcance (idealmente ya auditado).
- Casos o criterios de aceptación.
- `fuentes-verdad/` (complejidad, integraciones, ambientes).
- Historial o referencia del equipo, si existe.

## Pasos
1. Si el alcance no está claro, primero usa `auditar`.
2. Descompone el trabajo en actividades: entendimiento, diseño de casos, preparación de datos/ambiente, ejecución, regresión, documentación/reporte.
3. Para cada actividad, estima un rango: **optimista / probable / pesimista**. Para el esfuerzo de **regresión**, apóyate en `referencias/impacto-y-regresion.md`.
4. Suma el total probable y agrega un **margen** según riesgo (integraciones, datos, ambiente).
5. Separa **esfuerzo** (horas-persona de QA) de **duración** (días calendario).
6. Anota supuestos y qué podría cambiar la estimación.

## Preguntas guía
- ¿Cuántos casos hay y de qué complejidad?
- ¿Hay integraciones o datos difíciles de preparar?
- ¿Requiere regresión amplia de lo existente?
- ¿Qué incertidumbre queda sin resolver?

## Salida
Tabla: `Actividad | Optimista | Probable | Pesimista | Supuestos`, más:
- Total probable (como rango).
- Esfuerzo vs. duración.
- Nivel de confianza (alto / medio / bajo) y principales riesgos.

## Reglas
- Da **rangos**, nunca un número único.
- Declara los supuestos: sin ellos la estimación no es válida.
- No estimes lo que no entiendes: primero `entender` / `auditar`.
- Aclara que es una **estimación**, no un compromiso.
