# Convenciones

> Definiciones para que casos, bugs y resúmenes se lean igual en todo el equipo. Personalizá a gusto.

## Estados de un caso

| Estado | Significado |
|---|---|
| No ejecutado | Todavía no se corrió |
| Pasó | El resultado real coincide con el esperado |
| Falló | El resultado real difiere del esperado |
| Bloqueado | No se pudo ejecutar por un impedimento (ambiente, datos, acceso) |

## Severidad (impacto)

| Severidad | Criterio |
|---|---|
| Bloqueante | Impide usar la función o no hay forma de continuar |
| Mayor | Afecta una función clave, pero hay forma de sortearlo |
| Menor | Cosmético o de bajo impacto |

## Prioridad (urgencia)

| Prioridad | Criterio |
|---|---|
| Alta | Resolver ya |
| Media | Próximo ciclo |
| Baja | Cuando se pueda |

## Identificadores

- Requerimiento: `REQ-XXX`
- Regla de negocio: `RN-XXX`
- Caso de prueba: `TC-XXX`
- Bug: `BUG-XXX`

## Definición de listo

- **Listo para probar (DoR):** criterios claros, datos disponibles, ambiente accesible.
- **Terminado (DoD):** casos ejecutados, fallos documentados como bug, resumen escrito.
