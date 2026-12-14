# Guía de personalización

> Si partes de cero (sin Node.js, API Keys o agente instalado), empieza por la guía de tu sistema —
> `INSTALACION-WINDOWS.md`, `INSTALACION-MAC.md` (básica) o `INSTALACION-LINUX.md` (básica) — y
> vuelve aquí cuando tengas todo funcionando.

Esta base viene **vacía a propósito**. Sigue estos pasos para dejarla lista para tu equipo.

## 0. Configurar el "Cerebro" (Enfoque Free & Light)

Para que el entorno sea rápido y gratuito sin depender de tu GPU:

1.  **Google AI Studio:** Obtén una API Key gratuita en [Google AI Studio](https://aistudio.google.com/).
2.  **Variable de Entorno:** Guarda tu clave en la variable `GOOGLE_GENERATIVE_AI_API_KEY`.
3.  **Configura tu agente:** Elige un modelo ligero como `google/gemini-flash-lite-latest` (o `google/gemma-4-31b` como respaldo con alta cuota gratuita).

Si prefieres privacidad total, usa **Ollama** con los modelos Qwen sugeridos en las guías de instalación.

## 1. Completar las fuentes de verdad

| Archivo | Qué poner |
|---|---|
| `fuentes-verdad/producto.md` | Qué es el sistema y para quién |
| `fuentes-verdad/ambientes.md` | Entornos disponibles y cómo se accede |
| `fuentes-verdad/accesos.md` | Roles y **dónde** se obtienen (nunca contraseñas) |
| `fuentes-verdad/reglas-negocio.md` | Reglas que hay que validar (idealmente con ID) |
| `fuentes-verdad/glosario.md` | Términos del dominio que generan dudas |
| `fuentes-verdad/integraciones.md` | Sistemas conectados y sus riesgos |
| `fuentes-verdad/convenciones.md` | Severidades, prioridades, estados e IDs |

## 2. Sumar documentación funcional

Copia manuales, especificaciones, criterios de aceptación o requerimientos en
`fuentes-verdad/documentacion-funcional/` (mejor en `.md`). La IA los trata como verdad.

## 3. Definir convenciones

Ajustá `fuentes-verdad/convenciones.md` a tu equipo: cómo nombrás estados, cuándo algo es
"bloqueante" y cómo numerás casos, bugs y requerimientos. Sin esto, cada salida usa criterios distintos.

## 4. Adaptar las skills a tu vocabulario

Las skills son genéricas. Si tu equipo dice "historia" en vez de "requerimiento", o "defecto" en
vez de "bug", cambiá las palabras en `skills/` para que se sientan propias.

Las **referencias** de `referencias/` son reglas de trabajo (diseño de casos, impacto/regresión,
validación, contexto de ambiente, aprendizajes). Puedes ajustar su tono igual que las skills, pero
no son fuentes de verdad del producto.

Si tu producto tiene **varias áreas o módulos**, puedes usar `dominios/` (opcional): un archivo
por área con su contexto particular. Si es pequeño, no lo uses.

## 5. (Opcional) Activar comandos de OpenCode

Si usás OpenCode, en `.opencode/command/` cada skill queda como comando (`/entender`, `/bug`, ...).
Si usas otra herramienta, borra esa carpeta: la base funciona igual.

## 6. Primer ciclo de ejemplo

1. `/entender` un requerimiento (o la doc funcional).
2. `/auditar` para detectar huecos.
3. Si quedan dudas que bloquean, `/consultar-dudas`.
4. `/generar-casos` desde los criterios de aceptación.
5. La primera vez, `/instalar-qa`; después `/ambientar` y `/preparar-ejecucion`.
6. Ejecutá los casos con `/ejecutar-casos` (Playwright para flujos web) y luego `/resumen-ejecucion`.
7. Por cada fallo, `/bug`.
8. Si se despliega, `/post-produccion`.
9. Al cerrar, `/manual-funcional` para actualizar la documentación.

## Reglas de oro

- **Nada de secretos** en el repo: en `accesos.md` solo referencias.
- **Nada de datos reales de producción** versionados.
- Si falta información, la IA debe **marcar supuestos**, no inventar.
