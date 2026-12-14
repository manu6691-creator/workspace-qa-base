# Skill: Consultar dudas

## Propósito
Convertir las **dudas abiertas** de un requerimiento o de una ronda en consultas claras para
las personas correctas, eligiendo el camino (tracker o mensaje directo) y **sin publicar nada
a ciegas**. Cierra el hueco entre "detecté que falta algo" y "lo resolví con quien decide".

## Cuándo usarla
- `auditar` o `entender` dejaron dudas/supuestos que bloquean la prueba.
- Antes de dar por buenos los casos, o al toparse con un comportamiento ambiguo al ejecutar.
- Cuando hay que confirmar una regla de negocio con el negocio o con desarrollo.

## Entradas
- Las dudas/supuestos pendientes (de `entender`, `auditar`, ejecución o un caso).
- `fuentes-verdad/` (para no preguntar lo que ya está documentado).
- `referencias/validacion-con-equipo.md`.

## Pasos
1. **Filtra**: descarta lo que ya está en `fuentes-verdad/`; queda solo lo realmente abierto.
2. Por cada duda, define **qué falta decidir** y **quién** puede decidirlo (rol/persona).
3. Elige el **camino**: tracker (debe quedar registro) o mensaje directo (respuesta rápida).
   Deja escrito el motivo.
4. Redacta la consulta siguiendo `validacion-con-equipo.md`: **contexto mínimo → pedido primero
   → detalle/evidencia → opciones si ayudan**.
5. Prepara el **mensaje listo** (o el texto para el tracker) y qué **desbloquea** cada respuesta.
6. **No lo envíes ni publiques** salvo que el humano lo confirme.

## Preguntas guía
- ¿Esta duda cambia un resultado esperado o solo es cosmética?
- ¿Ya está respondida en alguna fuente de verdad?
- ¿Conviene una pregunta cerrada (A o B) en vez de abierta?
- ¿Quién decide esto y en qué canal queda trazable?

## Salida
Tabla: `Duda | Qué falta decidir | Quién decide | Camino (con motivo) | Desbloquea`.
Más: el/los **mensajes listos para enviar**.

## Reglas
- No inventes la respuesta ni "elijas la más razonable" en silencio.
- Una consulta = un tema. El pedido va **primero**.
- Menciones reales a personas cuando la herramienta lo permita.
- Nada de secretos ni datos sensibles en el mensaje.
- La IA **prepara**; el humano **envía**.
