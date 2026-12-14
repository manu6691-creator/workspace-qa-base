# workspace-qa-base

Esqueleto base para que un **QA** pruebe distintos tipos de cosas con ayuda de **IA local**. No está atado a una aplicación, herramienta ni empresa: cada QA lo personaliza.

## Para quién es esto

Pensado para **QAs que todavía no se animaron al mundo de la IA** porque no pueden pagar una
licencia de herramientas como Claude Code. Con esta base, corriendo **100% local y gratis**,
puedes:

- Aprender el flujo profesional de QA asistido por IA (entender, diseñar, ejecutar, documentar).
- Probar aplicaciones reales con un navegador automatizado.
- Usarlo como apoyo para **freelance con empresas pequeñas**, sin costos de licencia.

La idea no es competir con los modelos pagados, sino **bajar la barrera de entrada** y que
entiendas este mundo. Cuando lo domines, pasar a una herramienta paga es solo cambiar el motor.

## Principios

- **Pocas skills, genéricas.** Lo importante son las acciones, no las integraciones con una herramienta concreta.
- **Fuentes de verdad vacías.** Vienen como plantillas; se llenan con la documentación real. Pueden incluir **documentación funcional** (manuales, specs, criterios de aceptación, requerimientos).
- **IA local, sin nube.** Pensado para OpenCode + Ollama. Nada de dependencias externas obligatorias.
- **No técnico.** Se habla de "tu ambiente", "tu gestor de casos", "tu tracker". Cada equipo usa lo que tenga.
- **Verificable.** Cada salida tiene plantilla y trazabilidad.

## Estructura

```
workspace-qa-base/
├── AGENTS.md                 # rol y reglas de la IA local
├── INSTALACION-WINDOWS.md    # paso a paso: Ollama, Qwen, Orca, MCP, Playwright
├── GUIA-PERSONALIZACION.md   # cómo dejar la base lista para tu equipo
├── opencode.json             # MCP de Playwright (navegador)
├── fuentes-verdad/           # plantillas VACÍAS (se personalizan)
│   ├── producto.md · ambientes.md · accesos.md
│   ├── reglas-negocio.md · glosario.md · integraciones.md
│   ├── convenciones.md       # severidades, prioridades, estados, IDs
│   └── documentacion-funcional/   # manuales/specs = fuente de verdad
├── referencias/              # reglas de trabajo transversales
├── dominios/                 # (opcional) contexto por área/módulo
├── skills/                   # 14 acciones genéricas
├── plantillas/               # 7 formatos reutilizables
├── playwright/               # (opcional) ejecución web automatizada
├── .opencode/                # (opcional) comandos para IA local
└── trabajo/                  # casos, ejecuciones, bugs, handoffs
```

## Cómo empezar

> **¿Partes de cero en Windows?** Sigue primero `INSTALACION-WINDOWS.md`: instala Node.js, Ollama,
> los dos modelos Qwen (texto y visión), Orca, Playwright y el MCP, y hace una prueba real.

1. **Leer** `GUIA-PERSONALIZACION.md`.
2. **Personalizar fuentes de verdad.** Completa `fuentes-verdad/*.md` y/o copia tu documentación funcional en `fuentes-verdad/documentacion-funcional/`.
3. **Elegir una skill** de `skills/` según lo que necesites hacer.
4. **Trabajar.** Pídele a la IA que ejecute la skill; guarda resultados en `trabajo/` con las plantillas.

> Si usas OpenCode, cada skill también es un comando: `/entender`, `/auditar`, `/bug`, etc. (ver `.opencode/`). Es opcional.

### Ejecución con Playwright MCP

`opencode.json` define un servidor MCP `playwright`. Al abrir esta carpeta en OpenCode, la IA puede **navegar y ejecutar los casos** (navegar, snapshot, clic, escribir, captura) leyendo `trabajo/casos/`.

- Tras editar `opencode.json`, **reinicia OpenCode** para que cargue el MCP.
- Para regresión repetible también puedes usar `playwright/` con `npx playwright test`.

## Skills incluidas

| Skill | Para qué |
|---|---|
| `entender` | Comprender requerimiento + contexto |
| `auditar` | Detectar huecos e inconsistencias en un requerimiento o caso |
| `consultar-dudas` | Convertir dudas abiertas en consultas claras para el equipo |
| `estimacion` | Estimar esfuerzo de prueba con rangos y supuestos |
| `generar-casos` | Derivar casos de prueba desde criterios de aceptación |
| `consistencia` | Verificar coherencia entre requerimiento, casos, datos y resultados |
| `instalar-qa` | Instalar el entorno QA del proyecto según su documentación |
| `ambientar` | Preparar entorno y datos de prueba |
| `preparar-ejecucion` | Armar el runbook de ejecución |
| `ejecutar-casos` | Ejecutar los casos (Playwright para flujos web) |
| `resumen-ejecucion` | Consolidar resultados y métricas |
| `bug` | Redactar un reporte de bug reutilizable |
| `post-produccion` | Verificar un despliegue en producción sin romper lo crítico |
| `manual-funcional` | Documentar cómo funciona una funcionalidad (fuente de verdad) |

## Referencias de trabajo

Reglas transversales (tool‑agnósticas) que complementan las skills. No son fuentes de verdad del producto: son **cómo trabajar mejor**.

| Referencia | Para qué |
|---|---|
| `diseno-de-casos` | Elegir valores y límites (el defecto vive en el borde) |
| `impacto-y-regresion` | Qué ya existía, piezas compartidas y línea base antes/después |
| `validacion-con-equipo` | Cómo plantear dudas y elegir canal |
| `contexto-ambiente` | Dónde/versión por requerimiento y línea "Dónde" |
| `aprendizajes` | Registrar y reutilizar lo aprendido |

Opcional: `dominios/` guarda contexto por área/módulo si tu producto es grande (ver `dominios/README.md`).

## Plantillas incluidas

| Plantilla | Para qué |
|---|---|
| `caso-de-prueba` | Casos generados/ejecutados |
| `bug` | Reporte de bug |
| `resumen-ejecucion` | Cierre de una ronda |
| `checklist-ambiente` | Preparación de entorno |
| `checklist-post-produccion` | Verificación tras un despliegue |
| `manual-funcional` | Documentación funcional |
| `handoff` | Continuidad entre sesiones/personas |

## Personalización

Cada QA agrega su dominio en `fuentes-verdad/` y ajusta el detalle de las skills. La base **no** contiene datos de ninguna empresa.

## Contribuir

¿Tienes una idea, una mejora o encontraste un error? Lee `CONTRIBUTING.md` y abre un issue
(usando las plantillas) o un pull request. Las contribuciones se publican bajo MIT.

## Agradecimientos

- A **Dmitry Shyshkin** por [Practice Test Automation](https://practicetestautomation.com/), cuyo
  sitio público de práctica (incluido el login de prueba `student` / `Password123`) usamos para el
  ejemplo de este repositorio.
- Practice Test Automation es un sitio de terceros y conserva sus propios derechos de autor
  ("All rights reserved"). Aquí solo se enlaza como sitio público de práctica y no se redistribuye
  su contenido. La licencia MIT de este repositorio cubre únicamente sus propios archivos.

## Licencia

MIT. Ver [LICENSE](LICENSE).
