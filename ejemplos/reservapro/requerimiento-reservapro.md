# Requerimiento Funcional: ReservaPro (Supabase Auth & Roles)

## 1. Descripción General
ReservaPro es una plataforma web para la gestión de reservas de alojamiento, cálculo dinámico de tarifas, subida de comprobantes de pago y control de acceso basado en roles con **Supabase Auth**.

## 2. Reglas de Negocio y Nuevas Funcionalidades
- **Autenticación y Roles:** 
  - Sistema de login seguro con Supabase Auth.
  - Control de acceso por roles: `admin` vs `client`.
  - Botones de **Ingreso Rápido Demo** (Admin, Cliente 1, Cliente 2, Cliente 3) para evaluación rápida.
- **Aislamiento de Datos:** 
  - Un usuario con rol `client` solo visualiza, gestiona y administra sus propias reservas.
  - El usuario con rol `admin` visualiza todas las reservas del sistema en el Panel Admin y puede aprobar o rechazar pagos.
- **Cálculo Dinámico del Monto Total:**
  - `monto_total = tarifa_por_noche × cantidad_de_noches × cantidad_de_personas`
  - Tarifas: Standard ($100), Doble ($150), Suite Deluxe ($250), Experiencia VIP ($350).
- **Campos de Reserva:**
  - Nombre Completo, Correo Electrónico, Servicio/Habitación, Fecha Desde (Check-in), Fecha Hasta (Check-out), Cantidad de Huéspedes / Personas, Comentarios adicionales (Opcional).
- **Flujo de Pago y Comprobante:**
  - Subida de comprobante de pago (imagen o PDF), pasando la reserva a estado "En Revisión".
