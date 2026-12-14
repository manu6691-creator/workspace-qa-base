# Resultado de ejecución — REQ-LOGIN-001 (ejemplo)

- **Fecha:** 2026-12-13
- **Ambiente:** sitio público de práctica —
  https://practicetestautomation.com/practice-test-login/
- **Ejecución:** Playwright + Chromium, **modo visible** (`--headed`, cámara lenta 800 ms)
- **Comando:** `$env:SLOWMO=800; npx playwright test tests/login-practica.spec.ts --headed --workers=1`

| Caso | Estado | Evidencia |
|---|---|---|
| TC-LOGIN-001 | Pasó | Redirige a `/logged-in-successfully/` y muestra `Logged In Successfully` |
| TC-LOGIN-002 | Pasó | Muestra `Your username is invalid!` |
| TC-LOGIN-003 | Pasó | Muestra `Your password is invalid!` |

**Resultado:** 3/3 pasaron (17.1 s). Sin fallos → no se generan bugs.

> Este es un ejemplo para validar el pipeline (requerimiento → casos →
> ejecución → resultado). En trabajo real, los casos van a `trabajo/casos/`
> y el resumen a `trabajo/ejecuciones/`.
