# Instalación paso a paso en Windows (Verificada)

Guía completa para dejar funcionando este workspace de QA agéntico con un enfoque **Free & Light** (modelos en la nube rápidos y gratuitos) o **IA local** en una PC con Windows.

## Qué vas a lograr

- Un entorno de QA agéntico estilo Claude Code pero 100% gratuito.
- Un **cerebro** potente (`google/gemini-flash-lite-latest` vía API gratuita, `google/gemma-4-31b` como respaldo con alta cuota gratuita, o Qwen vía Ollama local).
- Un **agente** (Orca u OpenCode) que maneja tus herramientas.
- El **MCP de Playwright** para ejecutar pruebas en un navegador real en tu PC.

## Paso 1 — Configurar el Cerebro (Recomendado: Google AI Studio)

Para que el sistema sea rápido en cualquier PC (incluso sin GPU):

1. Ve a [Google AI Studio](https://aistudio.google.com/).
2. Crea una **API Key** gratuita.
3. Agrégala a tus variables de entorno de Windows como `GOOGLE_GENERATIVE_AI_API_KEY`.
4. En tu agente (Orca/OpenCode), selecciona un modelo como `google/gemini-flash-lite-latest` (o `google/gemma-4-31b` como respaldo).

### Opción Secundaria: Ollama (Offline / Privacidad total)

Si prefieres correr todo en tu PC:
1. Descarga e instala **Ollama**.
2. Ejecuta: `ollama pull qwen2.5:7b` y `ollama pull qwen2.5vl:3b`.

## Paso 2 — Instalar Node.js y Playwright

1. Instala **Node.js LTS**.
2. Abre PowerShell y prepara el navegador local:
```powershell
npm install -g @playwright/mcp
npx playwright install chromium
```

## Paso 3 — Instalar el Agente

- **Orca:** Descárgalo e instálalo. Configura el servidor MCP apuntando a `npx -y @playwright/mcp@latest`.
- **OpenCode:** `npm install -g opencode-ai`. Usa el `opencode.json` de la raíz.

---

*(Sigue el resto de la guía original para personalización y uso)*


## Cómo encaja todo (arquitectura)

```text
   Tú (QA)
      │  conversas y pides tareas
      ▼
 ┌─────────────────────────────┐
 │  Agente (Orca / OpenCode)    │  lee tus archivos y decide qué herramienta usar
 └─────────────┬───────────────┘
               │
     ┌─────────┼───────────────────────────┬───────────────────────────────┐
     ▼         ▼                           ▼                               ▼
 Modelos    MCP de Playwright        Workspace de archivos         (Opcional) Python
 (Ollama)         │                  skills/ plantillas/          para scripts de imagen
   • texto        │                  fuentes-verdad/ trabajo/
   • visión       ▼
             Navegador (Chromium)  ◄── abre, hace clic, escribe, capturas
```

En palabras simples: **tú le hablas al agente**; el agente piensa con los **modelos locales**,
usa el **MCP de Playwright** para manejar el **navegador**, y lee/escribe en tu **workspace**.
Nada de eso sale de tu PC.

## Requisitos

### Hardware (mínimos sugeridos)

| Componente | Recomendado | Notas |
|---|---|---|
| RAM | 16 GB (8 GB mínimo) | Con 8 GB usa modelos de 3B |
| Disco libre | 15–20 GB | Modelos + navegadores + Node |
| CPU | Cualquier 4 núcleos reciente | GPU opcional; acelera mucho si la tienes |
| Sistema | Windows 10 u 11 (64 bits) | Esta guía usa PowerShell |

### Software que vas a instalar

1. **Node.js** (para Playwright y su MCP).
2. **Ollama** (para correr los modelos).
3. Los **dos modelos Qwen** (texto + visión).
4. **Playwright** y sus navegadores.
5. **Orca** (el agente) u **OpenCode** (alternativa de consola).
6. El **workspace** `workspace-qa-base`.

> Todo lo anterior es **gratis**. No hay licencia mensual: solo usa tu propia PC (electricidad).

---

## Paso 1 — Instalar Node.js

1. Entra al sitio oficial de Node.js y descarga la versión **LTS para Windows**.
2. Ejecuta el instalador con las opciones por defecto (incluye `npm`).
3. **Cierra y abre** PowerShell para que tome el PATH.
4. Verifica:

```powershell
node -v
npm -v
```

Deberías ver un número de versión en ambos (por ejemplo `v22.x` y `10.x`). Si dice "no se
reconoce", reinicia la PC y vuelve a probar.

---

## Paso 2 — Instalar Ollama

1. Descarga el instalador de Ollama para Windows desde su sitio oficial.
2. Ejecútalo. Al terminar, Ollama queda corriendo en segundo plano.
3. Abre PowerShell y verifica:

```powershell
ollama --version
ollama ps
```

`ollama ps` muestra los modelos cargados. Si no hay ninguno, está bien: es normal al inicio.

> Ollama escucha en `http://localhost:11434`. Muchas herramientas (incluido esto) se conectan
> ahí. Si algo "no encuentra el modelo", casi siempre es que Ollama no está corriendo:
> ábrelo desde el menú Inicio y prueba de nuevo.

---

## Paso 3 — Descargar los dos modelos Qwen

Vas a usar dos modelos con roles distintos. Descárgalos con Ollama:

```powershell
# Modelo de TEXTO (razona, escribe casos, explica)
ollama pull qwen2.5:7b

# Modelo de VISIÓN (lee imágenes y capturas de pantalla)
ollama pull qwen2.5vl:3b
```

Ajuste según tu RAM:

| Tu RAM | Modelo de texto | Modelo de visión |
|---|---|---|
| 8 GB | `qwen2.5:3b` | `qwen2.5vl:3b` |
| 16 GB o más | `qwen2.5:7b` | `qwen2.5vl:7b` (o `3b`) |

Verifica que quedaron instalados:

```powershell
ollama list
```

> Los nombres y tamaños pueden variar entre versiones. Si un `pull` falla, revisa el nombre
> exacto en la biblioteca de modelos de Ollama y usa el más parecido. Lo importante es tener
> **uno de texto** y **uno de visión**.

Prueba rápida del modelo de texto:

```powershell
ollama run qwen2.5:7b "Explícame en 3 líneas qué es un caso de prueba."
```

Escribe `/bye` para salir del chat.

---

## Paso 4 — Instalar Playwright y sus navegadores

El agente usa **Playwright** para manejar el navegador. Instala el MCP (el "puente") y los
navegadores:

```powershell
# Herramienta MCP de Playwright (una vez)
npm install -g @playwright/mcp

# Navegador Chromium para automatización
npx playwright install chromium
```

Verifica que el MCP responde:

```powershell
npx -y @playwright/mcp@latest --version
```

Debe imprimir un número de versión.

> Si más adelante el agente dice que "falta el navegador", vuelve a correr
> `npx playwright install chromium`.

---

## Paso 5 — Instalar el agente (Orca u OpenCode)

El agente es el programa donde conversas con la IA y donde se conectan los modelos y el MCP.

### Opción A — Orca (recomendada si ya lo usas)

1. Instala **Orca** desde su sitio oficial (es una app de escritorio).
2. Ábrela y elige el modelo local que descargaste con Ollama (texto para trabajar; visión si
   quieres que interprete capturas).
3. Orca permite agregar servidores **MCP** en su configuración. Lo configuramos en el Paso 6.

> Si ya tienes Orca instalado, salta la instalación y sigue en el Paso 6.

### Opción B — OpenCode (alternativa por consola, gratis)

Si prefieres algo de línea de comandos:

```powershell
npm install -g opencode-ai
opencode --version
```

OpenCode lee el archivo `opencode.json` que ya viene en este workspace (incluye el MCP de
Playwright), así que con esto casi queda listo.

---

## Paso 6 — Configurar el MCP de Playwright

Un **MCP** (Model Context Protocol) es un "conector" que le da herramientas al agente. El de
Playwright le permite abrir el navegador, hacer clic, escribir y tomar capturas.

### En OpenCode

El workspace ya incluye `opencode.json` con:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "-y", "@playwright/mcp@latest"],
      "enabled": true
    }
  }
}
```

No tienes que tocarlo. Solo **reinicia OpenCode** después de cualquier cambio en ese archivo.

### En Orca (o cualquier cliente MCP)

Agrega un servidor MCP con este esquema (stdio):

```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["-y", "@playwright/mcp@latest"]
    }
  }
}
```

La idea es siempre la misma: **comando** `npx` y **argumentos** para lanzar el MCP. Si tu
versión de Orca usa una pantalla de configuración, busca "MCP" o "Servidores" y agrega ahí el
comando y los argumentos de arriba.

---

## Paso 7 — Obtener el workspace `workspace-qa-base`

Tienes dos caminos:

- **Con Git** (si lo tienes o lo instalas): clona el repositorio en una carpeta, por ejemplo
  `C:\QA\workspace-qa-base`.
- **Sin Git**: descarga el proyecto como **ZIP** desde donde te lo compartan y descomprímelo en
  una carpeta, por ejemplo `C:\QA\workspace-qa-base`.

Asegúrate de que quede una carpeta con `AGENTS.md`, `skills/`, `plantillas/`, `referencias/`,
`fuentes-verdad/` y `opencode.json` en la raíz.

> `trabajo/` es donde vas a guardar casos, ejecuciones, bugs y handoffs.

---

## Paso 8 — Abrir el workspace y hacer la primera prueba

1. **Abre la carpeta** `workspace-qa-base` en Orca (o con `opencode` desde esa carpeta).
2. Pídele al agente algo simple para confirmar que hay modelo y MCP:

```text
Abre https://example.com y dime el título de la página.
```

Si responde con el título, el MCP de Playwright está funcionando.

3. Prueba el ejemplo incluido (login de práctica), en modo visible:

```powershell
cd C:\QA\workspace-qa-base\playwright
npm install
npx playwright install chromium
$env:SLOWMO=800
npx playwright test tests/login-practica.spec.ts --reporter=list --headed --workers=1
```

Deberías ver algo como **3 passed**. Esto confirma que el navegador automatizado funciona.

> Regla general: si algo falla, primero revisa que **Ollama esté corriendo** (`ollama ps`), luego
> que el **navegador esté instalado** (`npx playwright install chromium`), y por último
> **reinicia** el agente.

---

## Paso 9 — Primer flujo de QA real

Ya con todo andando, el ciclo típico es:

```text
entender → auditar → (consultar-dudas) → generar-casos → ambientar
        → preparar-ejecucion → ejecutar-casos → resumen-ejecucion → bug
        → post-produccion → manual-funcional
```

Para empezar, completa primero tus **fuentes de verdad** (`fuentes-verdad/*.md`) con datos de
la empresa pequeña que vas a probar: qué es el sistema, ambientes, reglas de negocio, glosario.
Con eso lleno, pídele al agente:

```text
Usa la skill entender con este requerimiento: <pega el requerimiento>.
```

Y sigue con `generar-casos`, `ejecutar-casos`, etc. Guarda los resultados en `trabajo/`.

> Si usas OpenCode, cada skill es un comando: `/entender`, `/generar-casos`, `/ejecutar-casos`,
> `/bug`, etc. Es opcional: la base funciona igual sin esos comandos.

---

## Conceptos clave (para entender este mundo)

- **LLM local:** un modelo de lenguaje que corre en **tu PC**, no en la nube. Gratis y privado;
  la contra es que es más lento/chico que los modelos pagados.
- **Ollama:** el programa que descarga y ejecuta esos modelos y expone una API local.
- **Modelo de texto vs. visión:** el de texto razona y escribe; el de visión "mira" imágenes y
  capturas de pantalla.
- **Agente:** la IA que no solo conversa, sino que **usa herramientas** (leer archivos, abrir un
  navegador) para cumplir la tarea.
- **MCP:** el "enchufe" estándar que le da herramientas al agente (por ejemplo, el navegador).
- **Skill:** una instrucción guardada que define **cómo** hacer una tarea de QA paso a paso.
- **Fuente de verdad:** la documentación que manda. La IA la lee antes de responder y **no debe
  inventar** lo que no está escrito.

### ¿En qué se diferencia de Claude Code u otras herramientas pagas?

| | Esta base (local) | Herramienta paga (ej. Claude Code) |
|---|---|---|
| Costo | Gratis (tu PC) | Licencia mensual |
| Privacidad | Todo queda en tu equipo | Datos van a la nube |
| Calidad del modelo | Menor (según hardware) | Mayor |
| Requisitos | RAM/disco propios | Solo internet |

La idea no es competir en potencia, sino **aprender el flujo profesional de QA con IA** sin
barrera de pago. Cuando lo domines, escalar a una herramienta paga es solo cambiar el motor.

---

## Checklist de verificación

- [ ] `node -v` y `npm -v` responden.
- [ ] `ollama --version` responde y `ollama ps` funciona.
- [ ] `ollama list` muestra un modelo de **texto** y uno de **visión**.
- [ ] `npx -y @playwright/mcp@latest --version` responde.
- [ ] El agente abre `https://example.com` y lee el título.
- [ ] `npx playwright test tests/login-practica.spec.ts --headed` da **3 passed**.
- [ ] Completaste `fuentes-verdad/` para tu primer proyecto.

## Problemas comunes

| Síntoma | Causa probable | Solución |
|---|---|---|
| "No encuentro el modelo" | Ollama no corre | Abre Ollama; verifica `ollama ps` |
| El modelo va lentísimo | RAM insuficiente | Usa un modelo 3B; cierra otros programas |
| El MCP no aparece | Config sin reiniciar | Reinicia Orca/OpenCode |
| "Falta el navegador" | Chromium no instalado | `npx playwright install chromium` |
| `node`/`npm` no se reconoce | PATH no cargado | Reinicia PowerShell o la PC |
| La PC se calienta/muy lento | Modelo grande para el equipo | Baja a 3B y cierra apps pesadas |

## Buenas prácticas

- **Nunca** guardes contraseñas ni secretos en los archivos. En `accesos.md` solo referencias.
- No ejecutes pruebas **destructivas** ni toques datos reales de producción.
- Empieza por flujos críticos y pocos casos; crece cuando el flujo te resulte natural.
- Guarda cada resultado en `trabajo/` para tener trazabilidad.
- Si la IA no sabe algo, debe **marcarlo como supuesto** o preguntar: no inventar.

## Capturas sugeridas (opcional)

Esta guía funciona sin imágenes, pero si la vas a compartir con alguien que empieza de cero,
estas capturas ayudan mucho. Guárdalas en `docs/img/` y enlázalas junto al paso indicado.

| Momento | Qué capturar | Archivo sugerido |
|---|---|---|
| Paso 1 | Ventana de PowerShell con `node -v` y `npm -v` | `docs/img/01-node.png` |
| Paso 2 | `ollama --version` respondiendo | `docs/img/02-ollama.png` |
| Paso 3 | `ollama list` con los dos modelos Qwen | `docs/img/03-modelos.png` |
| Paso 4 | `npx -y @playwright/mcp@latest --version` | `docs/img/04-mcp-version.png` |
| Paso 5 | Orca abierto mostrando el modelo elegido | `docs/img/05-orca.png` |
| Paso 6 | Pantalla de configuración de MCP en Orca | `docs/img/06-mcp-config.png` |
| Paso 8 | Agente respondiendo con el título de `example.com` | `docs/img/07-primera-prueba.png` |
| Paso 8 | Resultado `3 passed` en la terminal | `docs/img/08-3-passed.png` |

> Consejo: recorta solo la zona relevante (la terminal o el panel), sin datos personales ni
> credenciales visibles.
