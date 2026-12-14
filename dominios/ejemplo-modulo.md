# Dominio: ejemplo de área

> Nota de EJEMPLO para mostrar el uso de `dominios/`. No describe un producto real.

## Qué es
Módulo genérico de "gestión de solicitudes": el usuario crea solicitudes y un aprobador las
revisa.

## Alcance
- Crear, editar y aprobar solicitudes.
- Fuera de alcance: reportes y facturación.

## Reglas clave
- Una solicitud aprobada no se puede editar (ver `fuentes-verdad/reglas-negocio.md`).

## Particularidades / rarezas
- El estado "pendiente" puede tardar unos segundos en reflejarse tras guardar.
- El aprobador solo ve las solicitudes de su área.

## Datos de prueba típicos
- Un usuario solicitante y un usuario aprobador del mismo ámbito.

## Dónde se prueba
- Ambiente QA, pantalla "Solicitudes".

## Enlaces
- `fuentes-verdad/documentacion-funcional/solicitudes-flujo.md`

## Aprendizajes del área
- Confirmar por el texto de la pantalla, no por el aviso de guardado.
