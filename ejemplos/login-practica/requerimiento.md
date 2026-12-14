# REQ-LOGIN-001 — Inicio de sesión (sitio de práctica)

> Requerimiento de EJEMPLO para validar el pipeline QA
> (requerimiento → casos → ejecución → evidencia). No pertenece a un producto real.

- **ID:** REQ-LOGIN-001
- **Fuente:** Practice Test Automation — https://practicetestautomation.com/practice-test-login/
  (sitio público pensado para practicar automatización)
- **Prioridad:** Media
- **Módulo:** Autenticación

## Descripción
El sistema debe permitir iniciar sesión con usuario y contraseña.
Con credenciales válidas el usuario accede a un área privada; con
credenciales inválidas se muestra un mensaje de error y no se accede.

## Reglas de negocio
- **RN-1:** Usuario `student` + contraseña `Password123` → acceso concedido.
- **RN-2:** Usuario inválido → mensaje `Your username is invalid!`.
- **RN-3:** Contraseña inválida → mensaje `Your password is invalid!`.

## Criterios de aceptación
- **CA-1:** Con credenciales válidas se redirige a una URL que contiene
  `/logged-in-successfully/` y se muestra el encabezado `Logged In Successfully`.
- **CA-2:** Con usuario inválido se muestra `Your username is invalid!`
  y se permanece en el login.
- **CA-3:** Con contraseña inválida se muestra `Your password is invalid!`
  y se permanece en el login.

## Fuera de alcance
Registro, recuperación de contraseña, roles/permisos y bloqueo por intentos.
