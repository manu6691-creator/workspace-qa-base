# Requerimiento Funcional: ReservaPro

## 1. Descripción General
ReservaPro es una plataforma web para la gestión de reservas de alojamiento, cálculo automático de tarifas por noches y tipos de habitación, subida de comprobantes de pago y panel de administración para validación (aprobación/rechazo).

## 2. Reglas de Negocio
- **Tipos de Habitación y Tarifas por Noche:**
  - Habitación Standard: $100 / noche
  - Habitación Doble: $150 / noche
  - Suite Deluxe: $250 / noche
  - Experiencia VIP: $350 / noche
- **Cálculo Automático:** El sistema calcula el número de noches entre `Fecha Desde` (Check-in) y `Fecha Hasta` (Check-out) multiplicándolo por la tarifa de la habitación seleccionada.
- **Validación de Fechas:** La `Fecha Hasta` debe ser posterior a la `Fecha Desde`. El sistema impide reservas con fechas inválidas o en el pasado.
- **Campos Obligatorios:** Nombre Completo, Correo Electrónico, Habitación, Fecha Desde, Fecha Hasta.
- **Campo Opcional:** Comentarios adicionales (dietas, alergias, hora de llegada).
- **Flujo de Pago y Comprobante:** Al crear la reserva, el estado inicial es *"En Revisión"*. El usuario o cliente puede adjuntar/actualizar comprobantes de pago (imágenes o PDF).
- **Panel de Administración:** Permite al administrador visualizar el listado de reservas, abrir el comprobante en un modal ("Ver Ticket"), y cambiar el estado de la reserva mediante los botones "Aprobar Pago" o "Rechazar Pago".
