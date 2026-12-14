# Skill: Instalar QA

## Propósito
Dejar listo el **entorno QA de un proyecto** siguiendo **su propia documentación de
instalación**. No asume stack, sistema operativo ni herramientas: lee cómo el
proyecto dice que se instala y lo ejecuta paso a paso.

## Cuándo usarla
- La primera vez que vas a probar un proyecto (antes de `ambientar`).
- Cuando cambian requisitos, dependencias o pasos de instalación.

## Entradas
- Documentación de instalación del proyecto (README, INSTALL, `docs/setup`,
  guía de entorno local o de despliegue).
- Requisitos previos que indique esa documentación (runtimes, versiones,
  servicios, variables de entorno).
- `fuentes-verdad/ambientes.md` y `fuentes-verdad/accesos.md`.
- `plantillas/checklist-ambiente.md` (para registrar el resultado).

## Pasos
1. Localiza y lee la **documentación de instalación** del proyecto. Si no existe,
   pídela o márcala como **supuesto**; no improvises un stack.
2. Extrae los **requisitos previos** (versiones, dependencias, servicios,
   variables) tal como los documenta el proyecto.
3. Verifica qué ya está instalado en "tu ambiente" y qué falta.
4. Sigue los pasos **en el orden documentado**, sin saltar avisos ni versiones fijadas.
5. Configura variables y credenciales vía el **gestor de credenciales** o variables
   de entorno; nunca las escribas en el repositorio.
6. Verifica con el **chequeo que indique la documentación** (smoke test, health
   check, comando de arranque). Si no hay, propón uno mínimo y márcalo como supuesto.
7. Registra el resultado en el checklist: hecho / pendiente / bloqueo, con nota
   de desvíos y supuestos.

## Preguntas guía
- ¿Cuál es la fuente de instalación oficial del proyecto?
- ¿Qué requisitos previos faltan en mi ambiente?
- ¿Hay pasos distintos por sistema operativo o versión?
- ¿Cómo sé que quedó bien instalado según la documentación?

## Salida
- Checklist de instalación usando `plantillas/checklist-ambiente.md`
  (agregando una sección "Instalación" si hace falta).
- Lista de desvíos y supuestos.

## Reglas
- La **documentación del proyecto es la verdad**: no inventes pasos, versiones ni dependencias.
- Si la documentación está incompleta o desactualizada, márcala como **supuesto** y pide confirmación.
- Nada de secretos en el repositorio: solo referencias al gestor de credenciales.
- No instales ni ejecutes acciones destructivas sin avisar.
- Si un paso falla, documenta el error y el punto exacto; no ocultes el fallo.
