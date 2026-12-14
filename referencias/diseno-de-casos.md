# Referencia: diseño de casos

Reglas para **elegir qué valores y variantes probar**, de modo que los casos atrapen los
defectos reales y no se queden en "un valor cualquiera". La usa `generar-casos` (y la
revisa `consistencia`). No reemplaza el criterio por módulo: lo completa.

## Regla de oro: el defecto vive en el borde

Un campo, un tope o un umbral casi nunca falla en el medio. Falla **justo en el límite**,
**justo antes** o **justo después**, y en los **redondeos**. Elige los valores pensando
en la frontera, no en el centro.

## Técnicas (elige la que aplique a cada criterio)

| Técnica | Cuándo | Cómo |
|---|---|---|
| **Particiones de equivalencia** | Un dato con rangos o clases válidas/inválidas | Un valor por cada clase; no repitas clases |
| **Valores límite** | Topes, mínimos, máximos, longitudes, fechas | Prueba **3 valores por límite**: el borde y los dos adyacentes |
| **Tabla de decisión** | Combinaciones de condiciones que cambian el resultado | Una fila por combinación relevante de condiciones |
| **Transición de estados** | Algo que pasa por estados (pedido, usuario, documento) | Prueba transiciones válidas **e inválidas**, y estados previos requeridos |
| **Pares / combinaciones** | Muchos parámetros independientes | Combina pares en vez de todas las combinaciones posibles |

## Cómo llevarlo a casos concretos

1. Por cada criterio, identifica qué **clase** de valores implica.
2. Aplica la técnica correspondiente y **deriva valores concretos** con nombre y dato exacto.
3. Para cada límite, deja explícitos los tres valores (antes / en el borde / después).
4. Si un criterio no tiene bordes claros, déjalo como caso **feliz + negativo** y anótalo.
5. Marca en cada caso **qué técnica** lo originó (trazabilidad).

## Precauciones

- **Redondeos y decimales:** prueba el valor que cae justo en el corte (ej. 0,5 que redondea)
  y confirma la regla de redondeo con una fuente de verdad, no por intuición.
- **Unidades y zonas horarias:** un borde de fecha/hora cambia según UTC vs. local.
- **No confundas "muchos casos" con "buenos casos":** cubre las clases, no el volumen.
- Si la regla del borde no está documentada, **eso es un hueco**: vuelve a `auditar`.

## Salida esperada

Por cada caso, deja indicado: `Criterio de origen | Técnica | Valor(es) elegido(s)`.
