# Referencia: contexto de ambiente

Para que cualquier persona (o la próxima sesión) sepa **dónde** se probó y **qué versión**
había, cada requerimiento lleva un **contexto de ambiente** único. Lo leen y actualizan
`ambientar`, `preparar-ejecucion`, `ejecutar-casos`, `bug` y `resumen-ejecucion`.

## La idea

Un archivo por requerimiento, en `trabajo/`, con lo mínimo para ubicar la prueba:

- **Ambiente**: en qué entorno se probó (nombre, URL).
- **Versión**: build / rama / commit / fecha de despliegue, si aplica.
- **Datos/roles**: con qué empresa/cliente/usuario se probó, si aplica.
- **Historial**: qué se instaló/desplegó y cuándo (para no perder de vista cambios de versión).

Sin esto, un resultado pierde valor: no sabes si "pasó" en la versión correcta.

## Formato sugerido

Nombre del archivo: `trabajo/contexto-ambiente.<REQ>.md` (o `.json` si prefieres un formato
estructurado). Contenido mínimo:

```jsonc
{
  "requerimiento": "<ID o nombre>",
  "ambiente": { "nombre": "QA", "url": "https://..." },
  "version": { "build": "", "rama": "", "commit": "", "desplegado": "AAAA-MM-DD" },
  "datos": { "empresa": "", "rol": "", "usuario": "" },
  "historial": [
    { "fecha": "AAAA-MM-DD", "que": "instalación/despliegue", "version": "" }
  ]
}
```

No todos los campos aplican siempre: deja vacío lo que no uses. Lo importante es no inventar
versiones ni ambientes.

## Regla del "Dónde"

Al pie de cada bitácora o resumen (ejecución, bug, resumen) agrega **una línea**:

`Dónde: <ambiente> · versión <build/commit> · <fecha>`

Así, en cualquier documento, la prueba queda ubicada en el tiempo y en el entorno.

## Reglas

- Este archivo es la **única fuente** del contexto de ambiente: no lo repitas desincronizado
  en cada documento; referéncialo y pon la línea "Dónde".
- Si el ambiente cambió (nueva versión), **agrega** una entrada al historial; no borres la anterior.
- Nunca escribas credenciales aquí: solo referencias (ver `accesos.md`).
