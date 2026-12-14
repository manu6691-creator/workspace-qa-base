# Dominios (opcional)

Capa **opcional** de contexto por área: un archivo por módulo, cliente o producto que
necesite su propia nota de trabajo. Sirve cuando el sistema tiene **varias áreas distintas**
y no quieres cargar todo en cada consulta.

## Cuándo usarla

- El producto tiene módulos, clientes o áreas con reglas y particularidades propias.
- Quieres que la IA cargue el contexto correcto sin repetir todo en el requerimiento.

Si el producto es pequeño, **no la uses**: suma ruido.

## Frontera con las otras carpetas

| Carpeta | Qué guarda |
|---|---|
| `fuentes-verdad/` | Verdad **transversal** del producto (reglas globales, glosario, convenciones) |
| `dominios/` | Lo **particular de un área**: atajo de contexto + particularidades + datos/dónde probar |
| `referencias/` | **Cómo trabajar** (diseño, impacto, validación, ambiente, aprendizajes) |

Regla: si es verdad del producto, va a `fuentes-verdad/`; `dominios/` **enlaza** y agrega lo
específico del área, sin contradecir.

## Cómo se usa

- Un archivo por área: `dominios/<area>.md` (usa `dominios/_plantilla.md` como base).
- Cuando el requerimiento menciona un área con nota aquí, la IA la lee antes de responder.
- Si no sabes el área, la IA pregunta cuál aplica.

## Convenciones

- Nombres de archivo en minúsculas y con guiones: `facturacion.md`, `usuarios.md`.
- Sin datos sensibles ni credenciales.
- Si algo de la nota pasa a ser verdad global del producto, muévelo a `fuentes-verdad/`.
