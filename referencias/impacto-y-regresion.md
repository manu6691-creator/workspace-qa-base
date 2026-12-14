# Referencia: impacto y regresión

Todo cambio puede romper **lo que ya funcionaba**. Antes de probar algo nuevo, piensa qué
existía antes, qué comparte piezas con el cambio y cómo demostrar que no se rompió.
La usan `entender`, `auditar`, `estimacion`, `generar-casos`, `preparar-ejecucion`,
`ejecutar-casos`, `bug` y `resumen-ejecucion`.

## Cuándo aplica

Siempre que un requerimiento **crea algo nuevo** o **modifica algo que ya está en producción**.
Si no aplica (ej. algo totalmente aislado y nuevo sin puntos de contacto), **déjalo escrito
con el motivo**: nunca lo omitas en silencio.

## Los dos frentes

### 1. Lo que ya existía en la misma funcionalidad

Piensa en lo que **antes del cambio** ya hacía la misma pantalla/flujo:

| Aspecto | Pregunta |
|---|---|
| Registros no editados | ¿Los que no se tocaron siguen mostrando sus datos correctos? |
| Registros editados | ¿Al editar, se conservan los campos que no cambiaron? |
| Campos derivados | ¿Totales, saldos, estados calculados siguen cuadrando? |
| Datos históricos | ¿Los datos viejos se leen/exportan igual? |
| Roles y permisos | ¿Los roles que ya podían hacerlo siguen pudiendo? |

### 2. Otras funcionalidades que comparten piezas

Piezas compartidas: catálogos, usuarios, permisos, integraciones, reportes, exportaciones,
validaciones comunes, formatos. Si el cambio toca una pieza compartida, otra pantalla puede
verse afectada aunque "no sea parte del requerimiento".

## Línea base (antes / después)

Cuando puedas, **captura el estado actual antes del cambio** para comparar:

- Un reporte, un listado o una exportación "antes".
- El valor de un cálculo clave "antes".
- Una captura de la pantalla que no debería cambiar.

Después del cambio, comparas contra esa base. Esto convierte "creo que no se rompió" en
"lo demuestro".

## Cómo reflejarlo en los casos

1. En `entender`/`auditar`: lista **qué ya existía** y qué **piezas compartidas** toca el cambio.
2. En `generar-casos`: suma casos de **no regresión** para esos puntos (no solo el camino nuevo).
3. En `preparar-ejecucion`: pon la regresión según **riesgo** (lo crítico primero).
4. En `resumen-ejecucion` y `bug`: aclara si un fallo es **de lo nuevo** o **regresión de lo existente**.

## Salida esperada

Una lista: `Punto existente / pieza compartida | Riesgo (alto/medio/bajo) | Cómo se verifica | Línea base`.
