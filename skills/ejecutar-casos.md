# Skill: Ejecutar casos

## Propósito
Ejecutar los casos de prueba **leyendo cada caso y accionando el navegador con las herramientas del Playwright MCP**. La IA local navega, hace clic, escribe, verifica y captura evidencia, guiándose por los pasos del caso. Para regresión repetible se puede además generar un test y correr `npx playwright test`.

## Cuándo usarla
- Con los casos listos (`generar-casos`) y el ambiente preparado (`ambientar`, `preparar-ejecucion`).

## Entradas
- Casos a ejecutar (`plantillas/caso-de-prueba.md`).
- Ambiente, URL, datos y roles.
- Servidor MCP `playwright` (definido en `opencode.json` del workspace).

## Cómo trabajarlo (MCP)
1. Por cada caso, abrí la app con la herramienta de navegación del MCP (`browser_navigate`) a la URL del caso.
2. **Antes de interactuar**, tomá un snapshot de la página (`browser_snapshot`) para ubicar los elementos por rol/etiqueta/texto.
3. Ejecutá los pasos del caso con las herramientas del MCP (`browser_click`, `browser_type`, `browser_select_option`, etc.), verificando en cada paso.
4. Mantené la misma página/contexto entre pasos del mismo caso; al terminar, validá el **resultado esperado**.
5. Capturá evidencia con `browser_take_screenshot` (sobre todo en fallos).
6. Marcá el caso: pasó / falló / bloqueado / no ejecutado (según `convenciones.md`).
7. Para cada fallo, prepará el insumo para `bug` (esperado vs. real + captura).

## Preguntas guía
- ¿Qué elemento exacto necesito? (mirá el snapshot antes de actuar)
- ¿La URL/datos/rol son los del caso?
- ¿El flujo es visual/exploratorio (manual) o repetible (test)?
- ¿Qué evidencia demuestra el resultado?

## Salida
- Tabla de resultados: `Caso | Estado | Evidencia | Nota`.
- Fallos listos para `bug`.
- Línea `Dónde: <ambiente> · versión <build/commit> · <fecha>` (`referencias/contexto-ambiente.md`).

## Modo alternativo (regresión)
Para flujos que se repiten, dejá un test en `playwright/tests/` y corré `npx playwright test`. Registrá igual el resultado en el caso.

## Reglas
- Un caso a la vez: no mezcles pasos de casos distintos en la misma secuencia.
- Localizá por rol/etiqueta/texto del **snapshot**; evitá coordenadas fijas y CSS frágiles.
- Si un elemento no aparece, revisá el snapshot antes de reintentar; **no inventes** selectores.
- Nunca guardes credenciales en el código: usá variables de entorno o el gestor del equipo.
- Un flujo inestable (flaky) no es "pasó": repetilo y documentalo.
- No ejecutes acciones destructivas ni toques datos de producción.
- Si el MCP `playwright` no está disponible, avisá y ofrecé correr un test o ejecución manual; no simules resultados.
