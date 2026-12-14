# Skill: Ambientar

## Propósito
Dejar el **entorno y los datos de prueba** listos para ejecutar, sin depender de una herramienta concreta.

## Cuándo usarla
- Antes de una ronda de ejecución.
- Cuando los casos requieren datos o estados específicos.

## Entradas
- Casos a ejecutar.
- `fuentes-verdad/ambientes.md`, `accesos.md`, `documentacion-funcional/`.
- `plantillas/checklist-ambiente.md`.

## Pasos
1. Lee los casos y lista **precondiciones** (datos, roles, estados).
2. Verifica disponibilidad del **ambiente** y de los **accesos** necesarios.
3. Define qué datos hay que **crear, cargar o reutilizar**.
4. Arma el checklist y marca cada punto como listo/pendiente.
5. Señala bloqueos (accesos faltantes, ambiente caído, datos inexistentes).
6. Registrá o actualizá el **contexto de ambiente** (ambiente, versión, datos/roles) en `trabajo/contexto-ambiente.<REQ>.md` (`referencias/contexto-ambiente.md`).

## Preguntas guía
- ¿El ambiente es el correcto para estos casos?
- ¿Hay datos suficientes o hay que prepararlos?
- ¿Los roles de prueba alcanzan?

## Salida
Checklist completo usando `plantillas/checklist-ambiente.md`.

## Reglas
- Nunca inventes credenciales ni datos de producción.
- Si falta un acceso o dato, márcalo como bloqueo, no como supuesto silencioso.
