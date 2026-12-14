# Casos de prueba — REQ-LOGIN-001 (sitio de práctica)

> Casos de EJEMPLO para validar el pipeline QA. Sitio:
> https://practicetestautomation.com/practice-test-login/

## TC-LOGIN-001 — Login válido accede al área privada
- **Requerimiento:** REQ-LOGIN-001 (CA-1)
- **Prioridad:** Alta
- **Precondiciones:** Sitio disponible.
- **Datos:** usuario `student`, contraseña `Password123`.
- **Pasos:**
  1. Abrir la página de login.
  2. Completar usuario y contraseña válidos.
  3. Enviar el formulario.
- **Resultado esperado:** URL con `/logged-in-successfully/` y encabezado
  `Logged In Successfully` visible.
- **Estado:** (a completar en la ejecución)

## TC-LOGIN-002 — Usuario inválido muestra error
- **Requerimiento:** REQ-LOGIN-001 (CA-2)
- **Prioridad:** Alta
- **Precondiciones:** Sitio disponible.
- **Datos:** usuario `incorrectUser`, contraseña `Password123`.
- **Pasos:**
  1. Abrir la página de login.
  2. Completar usuario inválido y contraseña válida.
  3. Enviar el formulario.
- **Resultado esperado:** mensaje `Your username is invalid!`.
- **Estado:** (a completar en la ejecución)

## TC-LOGIN-003 — Contraseña inválida muestra error
- **Requerimiento:** REQ-LOGIN-001 (CA-3)
- **Prioridad:** Alta
- **Precondiciones:** Sitio disponible.
- **Datos:** usuario `student`, contraseña `incorrectPassword`.
- **Pasos:**
  1. Abrir la página de login.
  2. Completar usuario válido y contraseña inválida.
  3. Enviar el formulario.
- **Resultado esperado:** mensaje `Your password is invalid!`.
- **Estado:** (a completar en la ejecución)
