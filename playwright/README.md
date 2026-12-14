# Ejecución con Playwright (opcional)

Automatiza los **casos web repetibles** de `trabajo/casos/`. Adaptá esto a tu aplicación.

## Instalar

```bash
npm install
npx playwright install
```

## Ejecutar

```bash
npx playwright test            # sin interfaz
npx playwright test --headed   # viendo el navegador
npx playwright show-report     # reporte HTML
```

## Estructura

- `tests/` — un archivo por caso o flujo.
- `tests/ejemplo.spec.ts` — plantilla mínima para copiar.
- Credenciales y URL por **variables de entorno** (nunca en el repo).
- Evidencia (capturas, trace) se genera en `test-results/` (no versionar).

Ver `skills/ejecutar-casos.md` para el flujo de trabajo y cómo registrar resultados.
