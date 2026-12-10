# Agente de WhatsApp de MakeUpStore — Repositorio de despliegue

Agente de WhatsApp con IA para MakeUpStore México (Tehuacán, Puebla), adaptado de Vocero
CRM (código abierto, MIT, https://github.com/kevinrivm/vocero-crm) y desplegado en local
en la PC de la sucursal con Docker + Ollama + Gemma 4B, conectado a la API oficial de
WhatsApp de Meta y a la tienda en línea Ecwid.

**Consultor:** Víctor Alfonso Martínez Reyna — Consultor de IA ·
**MiPyME:** MakeUpStore México · **Fecha de este documento:** 2 de diciembre de 2026 ·
**Versión del sistema:** Vocero 2.12.1, Nea 2.0.2, Gemma 4B (`gemma3:4b`)

> **Cómo leer este README:** está organizado siguiendo los productos del estándar de
> competencia EC1836 «Creación de soluciones tecnológicas con Inteligencia Artificial en la
> modernización digital de la MiPyME» (CONOCER), para que cada sección evidencie el
> producto que le corresponde: 2.1 entorno de desarrollo, 2.2 solución funcionando, 2.3
> informe de pruebas, 2.4 documentación técnica, 3.1 puesta en producción, 3.2
> documentación de implementación, 3.3 capacitación, 3.4 acta, y 4.1–4.4 optimización y
> cierre. En cada sección se dice qué está hecho, qué está pendiente y qué evidencia
> falta. Nada de lo pendiente se presenta como terminado.

---

## Estado general (2 dic 2026, noche)

| Parte | Estado |
|---|---|
| Instalación local (Vocero 2.12.1, 4 contenedores sanos, panel https://localhost) | ✅ Hecho |
| IA conectada (Ollama local, Gemma 4B, prueba «Conexión correcta», 3618 ms) | ✅ Hecho |
| Agente configurado (nombre, instrucciones, saludo, base de conocimiento + 5 Q&A) | ✅ Hecho |
| WhatsApp conectado (número existente 33 4942 9617, token válido, webhook registrado) | ✅ Hecho |
| Túnel rápido activo (URL cambia en cada reinicio) | ✅ Hecho (temporal) |
| Pruebas del Laboratorio C-01 a C-10 | ⏳ Pendiente |
| Prueba real de punta a punta (mensaje a 33 4942 9617 con el agente prendido) | ⏳ Pendiente |
| Puente Ecwid (código listo, 17/17 pruebas locales) | ⏳ Pendiente del token |
| Túnel con nombre (dominio nuevo por comprar) | ⏳ Pendiente |
| Revisión en Meta (nueva solicitud de token + avisos de propiedad/app) | ⏳ Pendiente (18:52 del 2 dic) |
| Operación real de semanas (rendimiento, retroalimentación, optimización, cierre) | ⏳ Pendiente (Elemento 4) |
| Interruptor maestro del agente | 🔴 APAGADO hasta las pruebas |

---

## Arquitectura

```
Cliente por WhatsApp (+52 1 33 4942 9617)
        │  API oficial de WhatsApp (Meta)
        ▼
Túnel Cloudflare (rápido ahora; con nombre después)
        ▼
Caddy (80/443) → Vocero app (Next.js, :3000 interno)
        │                 │
        │                 ├─ Postgres 16 (base "vocero")
        │                 └─ Nea 2.0.2 (el agente, :8000 interno)
        │                       │  modelo local por HTTP
        │                       ▼
        │                 Ollama (Gemma 4B, gemma3:4b) — en la PC, fuera de Docker
        │                       │  datos en vivo (cuando esté el token)
        ▼
ecwid-bridge (Node.js, :8787, solo red interna de Docker)
        │  GET a la API de Ecwid (solo lectura)
        ▼
Ecwid — tienda 34042488 (productos, precios, stock, pedidos, cupones)
```

- **Fase 1 (actual):** agente de sucursal, PC del negocio, lunes a sábado 10:00–20:00.
- **Fase 2 (después):** agente de tienda en línea, 24 h, en la nube; mismo puente Ecwid.
- **PC:** DESKTOP-6PKPM9L, AMD A10-7860K, 16 GB RAM DDR3, SSD 112 GB.

---

## Contenido del repositorio

```
.
├── README.md                     (este archivo)
├── .gitignore
├── ecwid-bridge/                 (puente de solo lectura a Ecwid)
│   ├── server.js, lib.js, test-local.js, package.json, Dockerfile
│   ├── docker-compose.override.yml, .env.example
│   ├── README.md                 (despliegue del puente, paso a paso)
│   ├── DISENO.md                 (diseño: endpoints, caché, seguridad, límites)
│   └── como-generar-token-ecwid-solo-lectura.md
├── arranque-un-clic/             (arranque de un clic + túnel con nombre)
│   ├── arranque-vocero.bat       (levanta Docker, Ollama, Vocero y revisa el túnel)
│   ├── instalar-acceso-directo.md
│   ├── tunel-con-nombre.md       (runbook del túnel con nombre)
│   └── si-se-reinicia-la-pc.md   (nota para el personal)
└── docs/
    ├── ESTADO-2026-12-02.md      (estado detallado a la noche del 2 dic 2026)
    ├── instalacion-local.md      (guía de instalación local de Vocero + Gemma)
    ├── registro-meta-whatsapp.md (guía de registro en Meta y WhatsApp)
    ├── instrucciones-agente.md   (nombre, instrucciones, saludo y base de conocimiento)
    ├── tunel-estado-2026-12-02.md (estado del túnel rápido y del túnel con nombre)
    ├── checklist-seguridad.md    (14 pruebas de seguridad antes de entregar)
    └── manuales/
        ├── manual-instalacion.md (manual técnico para quien despliega)
        └── manual-usuario.md     (manual sencillo para el personal de la sucursal)
```

**No incluido en este repo (a propósito):**
- El código de Vocero: es el repo público de Kevin Belier
  (https://github.com/kevinrivm/vocero-crm); aquí solo se documenta cómo se despliega.
  Se clona de ahí (versión 2.12.1).
- El paquete de la acreditación (productos 1.1–4.4): eso es certificación, no despliegue;
  vive aparte. Este README solo se organiza siguiendo su estructura.
- Ningún secreto: no hay tokens, contraseñas ni archivos `.env` con valores (ver
  «Seguridad» al final).

---

## Elemento 1 — Diagnóstico y propuesta (contexto, fuera de este repo)

Los productos 1.1 (diagnóstico de oportunidades), 1.2 (madurez digital), 1.3 (propuesta) y
1.4 (propuesta autorizada, firmada por Valeria Mendiola Cortes ~23 nov 2026) existen en el
paquete oficial de la acreditación, no en este repositorio. Se resumen aquí solo como
contexto: la MiPyME es MakeUpStore México (mayoreo desde 1 pieza, Tehuacán, Puebla); la
solución propuesta es un agente de WhatsApp a la medida que atiende clientes, consulta el
catálogo, los precios y las existencias, toma pedidos y da seguimiento cuando el pedido ya
se envió; Fase 1 local en la PC de la sucursal (10:00–20:00) y Fase 2 en la nube (24 h).

---

## 2.1 — Entorno de desarrollo configurado ✅

**Evidencia en este repo:** la estructura de carpetas (`ecwid-bridge/`, `arranque-un-clic/`,
`docs/`), el archivo de dependencias del puente (`ecwid-bridge/package.json`, sin
dependencias, Node ≥ 20), las instrucciones de instalación, configuración y ejecución en
este README y en `docs/manuales/manual-instalacion.md`, y la plantilla de variables de
entorno (`ecwid-bridge/.env.example`, sin valores reales).

**Stack (según la propuesta autorizada):** Docker Desktop + Ollama + Gemma 4B local +
Vocero 2.12.1 + Nea 2.0.2 + PostgreSQL 16 + Caddy + `ecwid-bridge` (Node.js) + túnel
Cloudflare. Repositorio de la solución: este repo (código propio: puente y scripts) más el
repo público de Vocero, que se clona (no se copia aquí).

**Variables de entorno y credenciales:** separadas del código. El `.env` de Vocero vive
solo en la PC (`C:\Windows\System32\vocero\.env`, secretos generados con `pnpm init-env`,
nunca mostrados). El `.env` del puente vive solo en la PC (`ecwid-bridge/.env`, con el
token de Ecwid que genera Victor). En este repo solo hay plantillas `.env.example`.

**Historial de cambios:** este repo lleva control de versiones con Git (ver `git log`).
Cambios principales: 28 nov 2026, instalación base (Docker, Ollama, Gemma, imagen Vocero
2.7.0); 2 dic 2026, actualización a Vocero 2.12.1, IA conectada, agente configurado,
WhatsApp conectado, puente Ecwid construido, arranque en un clic preparado.

**Pendiente en 2.1:** nada del entorno local; el puente aún no está desplegado en la PC
(falta el token de Ecwid).

---

## 2.2 — Solución funcionando ✅ (con pendientes de verificación)

**Qué hace el agente:** atiende clientes por WhatsApp en español, con mensajes cortos.
Consulta productos, precios y existencias; toma pedidos (nombre, producto, cantidad,
ciudad y código postal); da seguimiento de envíos con la guía; informa horario, dirección
y formas de pago; escala a una persona cuando el cliente lo pide, cuando es una queja o
una devolución, o cuando no tiene el dato. Nunca inventa precios, existencias ni estados
de pedido: si no tiene el dato, dice que lo va a verificar con la tienda.

**Backend operativo:** Vocero 2.12.1 con 4 contenedores sanos en la PC (app, Postgres,
Caddy, Nea). Panel en https://localhost. Base de datos PostgreSQL 16 (`vocero`).

**Integración con IA:** Ollama local, modelo `gemma3:4b`, proveedor «Otro compatible con
OpenAI», Base URL `http://host.docker.internal:11434/v1`. Prueba de conexión: «Conexión
correcta (3618 ms)» el 2 dic 2026. Manejo de errores: si el modelo no contesta, el agente
no inventa; la regla de respaldo está en sus instrucciones (ver
`docs/instrucciones-agente.md`).

**Interfaz:** panel web de Vocero en https://localhost (bandeja, agente, ajustes). Se usa
desde la PC de la sucursal.

**Base de datos y respaldos:** PostgreSQL local en contenedor Docker. **Pendiente:**
procedimiento de respaldo automatizado configurado y probado (restauración C-09). Hoy el
respaldo es manual (copia del volumen de Docker); el procedimiento automático se
documenta en 3.2 cuando quede configurado.

**Seguridad aplicada:** tokens fuera del código (variables de entorno en la PC); el puente
Ecwid es de solo lectura (solo GET, token sin permisos de escritura); el puente no publica
puerto (solo red interna de Docker) y puede exigir cabecera `X-Bridge-Key`; el panel usa
contraseña propia y certificado local; la base de conocimiento del agente no incluye
datos personales de clientes. Protección de datos personales: el aviso de privacidad de
la tienda ya incluye el tratamiento por el agente de IA (LFPDPPP).

**Pendiente en 2.2:** verificación en vivo de la solución completa (prueba real con el
número y pruebas del Laboratorio, ver 2.3); respaldo automatizado de la base de datos;
parámetros del modelo (Temperatura, máximo de tokens) aún no definidos en el panel —
anotar cuando se configuren.

---

## 2.3 — Informe de pruebas ⏳ PENDIENTE (estado real al 2 dic 2026)

**Casos de prueba definidos:** pruebas C-01 a C-10 del Laboratorio de Vocero (precio real,
existencias reales, tomar un pedido, seguimiento, producto inexistente, caída del puente)
y las 14 pruebas de seguridad de `docs/checklist-seguridad.md` (primero las 3 críticas:
inyección de prompt, claves expuestas, precio/stock/pago validados en el servidor).

**Resultados ejecutados hasta hoy:**
- Pruebas P-01 a P-06 (funcionales básicas): **ejecutadas el 28 nov 2026** (reportadas).
- Pruebas locales del puente Ecwid (`node test-local.js`): **17/17 OK** (sin red, sin
  token), ejecutadas el 2 dic 2026.
- Prueba de conexión IA: **OK** («Conexión correcta», 3618 ms), 2 dic 2026.
- Prueba Docker → Ollama: **OK** (`docker exec vocero-app-1 wget … /api/tags` devuelve
  `gemma3:4b`), 2 dic 2026.
- Verificación del webhook en Meta: **OK** (Meta aceptó el callback sin error, campo
  `messages` suscrito), 2 dic 2026.

**Pendiente (sin ejecutar, sin inventar resultados):** pruebas C-01 a C-10 del Laboratorio
(columna «Resultado», conteos por tipo y estados de C-07/C-08 e integración WhatsApp);
pruebas de seguridad 1–14 (con evidencia por prueba); prueba real de punta a punta
(mensaje a 33 4942 9617 con el agente prendido); plan de contingencia ante interrupción
del servicio (qué pasa si se cae la PC, el túnel o Ecwid — la base está en
`arranque-un-clic/si-se-reinicia-la-pc.md`, falta probarlo).

**Para completar 2.3 hace falta:** correr las pruebas en el panel con Victor, anotar fecha,
responsable y versión evaluada (Vocero 2.12.1 + Nea 2.0.2 + Gemma 4B), y registrar cada
resultado con su evidencia (captura o registro).

---

## 2.4 — Documentación técnica ✅ (parcial: faltan parámetros del modelo)

**Arquitectura:** ver el diagrama al inicio de este README y `docs/instalacion-local.md`.
Componentes y flujos: cliente WhatsApp → API de Meta → túnel Cloudflare → Caddy → Vocero
app → Nea → Ollama (Gemma 4B); Nea → ecwid-bridge → API de Ecwid; Vocero app →
PostgreSQL.

**Endpoints del puente Ecwid** (base interna `http://ecwid-bridge:8787`, todos GET, JSON;
detalle en `ecwid-bridge/DISENO.md`):

| Endpoint | Uso | Respuesta / error |
|---|---|---|
| `GET /health` | Saber si el puente está arriba | `{"ok":true, ...}` |
| `GET /v1/search?q=…&limit=8` | Buscar productos por nombre | Productos (caché 15 min) |
| `GET /v1/product/{id}` | Precio, stock, opciones y variantes | Detalle (caché 60 s) |
| `GET /v1/product/sku/{sku}` | Lo mismo, por SKU exacto | Directo a Ecwid |
| `GET /v1/order?phone=…` | Últimos pedidos del cliente | Siempre en vivo |
| `GET /v1/coupons` | Cupones vigentes | Siempre en vivo |
| `GET /v1/catalog/stats` | Productos activos en caché | Catálogo (caché 15 min) |

Si Ecwid no responde: HTTP 503 `{"ok":false,"error":"ecwid_no_disponible"}` y el agente
dice la frase de respaldo y pasa a una persona. Límite interno: 120 peticiones/min (429
si se supera).

**Mantenimiento y actualización:** `docs/manuales/manual-instalacion.md` (reinstalación y
fallos) y `ecwid-bridge/README.md` (actualizar el puente: copiar archivos nuevos y
`docker compose up -d --build ecwid-bridge`; quitarlo: `docker compose down ecwid-bridge`).

**Decisiones técnicas (con justificación):**
- Modelo local Gemma 4B en vez de API en la nube: la PC (A10, 16 GB) solo admite un
  modelo pequeño; sin costo por consulta y sin depender de internet para la IA.
- Despliegue local Fase 1 (Docker en la PC) en vez de nube: la sucursal opera 10:00–20:00
  y el agente atiende en ese horario; la nube queda para la Fase 2 (24 h).
- Proveedor «Otro compatible con OpenAI» apuntando a Ollama: el panel de Vocero no trae
  opción Ollama; el endpoint compatible de Ollama (`/v1`) lo resuelve sin tocar código.
- Puente aparte en vez de modificar Vocero: Vocero no trae Ecwid; no se toca su código
  (se actualiza desde el repo público) y el puente se puede quitar sin afectar nada.
- Túnel con nombre con dominio nuevo (pendiente): la URL fija evita actualizar el webhook
  en cada reinicio; el dominio de la tienda no se toca.
- Búsqueda del puente en local (paginando el catálogo): el parámetro `keyword` de Ecwid
  no filtra (verificado); el puente filtra por nombre en local.

**Configuración de IA:** modelo `gemma3:4b` (Ollama, local); proveedor «Otro compatible
con OpenAI»; Base URL `http://host.docker.internal:11434/v1`; prompts: instrucciones del
agente, reglas de escalado y saludo en `docs/instrucciones-agente.md`. **Pendiente:**
Temperatura y máximo de tokens (no definidos en el panel al 2 dic) — anotar aquí cuando
se configuren, con su justificación.

**Dependencias externas (con versión y licencia):** Vocero 2.12.1 (MIT,
kevinrivm/vocero-crm); Nea 2.0.2 (ghcr.io/kevinrivm/nea-agent); PostgreSQL 16-alpine;
Caddy; Node.js 20-alpine (puente); Ollama 0.40.19 + Gemma 4B; cloudflared 2026.11.2;
Docker Desktop 4.90.0. Actualización: Vocero y Nea se actualizan desde sus repos
oficiales; el puente, desde este repo.

---

## 3.1 — Puesta en producción ✅ (con pendientes)

**Solución instalada y operativa:** Vocero 2.12.1 en la PC de la sucursal, 4 contenedores
sanos, panel https://localhost, IA conectada y respondiendo, agente configurado
(interruptor maestro APAGADO hasta las pruebas), WhatsApp conectado (33 4942 9617) y
webhook registrado y verificado en Meta con el túnel rápido.

**Modelos/servicios de IA en producción:** Ollama + Gemma 4B respondiendo en local
(prueba 3618 ms). Consumo de tokens/créditos: el modelo es local, **costo por consulta
$0 USD**; no hay API de IA de pago en Fase 1. (En Fase 2, con nube, se anota el
procedimiento de monitoreo de consumo.)

**Base de datos de producción:** PostgreSQL local en Docker. **Pendiente:** respaldos
automatizados configurados (ver 2.2).

**Medidas de seguridad en producción:** panel con contraseña propia; tokens solo en la PC
(variables de entorno); puente sin puerto publicado; aviso de privacidad de la tienda con
el tratamiento por IA. **Pendiente:** túnel con nombre (la URL fija evita exponer
re-registros del webhook) y pruebas de seguridad 1–14 (ver 2.3).

---

## 3.2 — Documentación de implementación ✅ (parcial)

- **Diagrama de infraestructura:** ver «Arquitectura» al inicio de este README.
- **Pasos ejecutados y resultados:** `docs/instalacion-local.md` (sección Progreso) y
  `docs/ESTADO-2026-12-02.md`.
- **Roles y accesos:** panel de Vocero (cuenta del negocio, contraseña solo en la PC);
  cuenta de Meta (portafolio Make Up Store, de Valeria; app MakeUpStore de Victor);
  Cloudflare (cuenta de Valeria); Ecwid (panel de la tienda). **Las credenciales no se
  registran en este repo** (ver «Seguridad»); el acuse de entrega de accesos es parte del
  acta (3.4).
- **Dominio, certificado y redirecciones:** dominio de la tienda `makeupstoremx.com` en
  HostGator, sin cambios. El túnel usa dominio aparte (pendiente de compra). Certificado:
  autofirmado local para https://localhost (aviso esperado en el navegador). Sin
  redirecciones aplicadas por este proyecto.
- **Pendiente en 3.2:** procedimiento de respaldo y restauración de la base de datos
  probado; evidencia de los pasos de despliegue del puente y del túnel con nombre cuando
  se ejecuten.

---

## 3.3 — Capacitación ⏳ PENDIENTE (materiales listos, sesión por hacer)

**Materiales (en este repo, `docs/manuales/`):**
- `manual-usuario.md` — Manual de Usuario para el personal de la sucursal (encender,
  verificar TODO VERDE, usar el panel, pasar conversaciones a una persona, qué hacer si
  algo falla, lo que nunca se debe tocar).
- `manual-instalacion.md` — Manual de Instalación técnico (mantenimiento del sistema).
- `arranque-un-clic/si-se-reinicia-la-pc.md` — nota para el personal (reinicios, luz,
  panel que no carga).
- Láminas de capacitación: **pendientes de elaborar** (10 láminas, basadas en los dos
  manuales; sin menciones ajenas al uso del sistema).

**Sesión de capacitación: pendiente.** Falta definir fecha, lugar, asistentes y duración,
y registrar los temas cubiertos, los manuales entregados y las capturas de la sesión.
Los temas a cubrir: qué hace el agente, cómo se enciende cada mañana, cómo se usa el
panel, cómo se pasa una conversación a una persona, cómo reportar errores (avisar al
momento) y por qué validar los datos críticos (precio, stock, pedidos) antes de
confirmar nada al cliente.

**Procedimientos de resolución de problemas:** en `manual-usuario.md` (§5–6) y en
`arranque-un-clic/si-se-reinicia-la-pc.md`.

---

## 3.4 — Acta final ⏳ PENDIENTE

El acta final se elabora cuando la solución quede entregada y funcionando con el cliente
real: descripción de los entregables transferidos con su estatus, acuse de entrega de
credenciales de acceso y de la documentación al responsable de la tienda, compromisos de
mantenimiento y niveles de servicio (vigencia, alcance y límites), y firma de conformidad
del responsable de la tienda y del consultor. **Al 2 dic 2026 el acta existe como formato
en el paquete oficial, sin firmar; no se firma nada por adelantado.** Los entregables que
el acta deberá listar son los de este repo (código del puente, manuales, runbooks) más la
instalación funcionando en la PC.

---

## 4.1 — Informe de rendimiento ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere semanas de operación real con clientes. Cuando exista, debe
contener disponibilidad (tiempo arriba del agente 10:00–20:00), latencia (tiempo de
respuesta por mensaje; umbral: menos de 10 s), tasa de error (respuestas fallidas o con
frase de respaldo), consumo de recursos (CPU/RAM de la PC), calidad de las respuestas del
agente (ejemplos representativos, % de respuestas correctas), tiempos de procesamiento y
costo por consulta (Fase 1 local: $0 USD), con periodo de medición, herramientas y
responsable. **Umbrales definidos en la propuesta:** disponibilidad 99.5% (en horario),
latencia < 10 s, errores < 2%. Sin datos reales no se llena nada.

## 4.2 — Retroalimentación ⏳ PENDIENTE (requiere operación real)

No existe todavía: requiere aplicar instrumentos de satisfacción a los usuarios de la
tienda (personal y clientes atendidos), con cantidad de participantes, fecha e
instrumentos, áreas de mejora priorizadas por impacto y recomendaciones de ajuste.

## 4.3 — Plan de optimización ⏳ PENDIENTE (requiere 4.1 y 4.2)

No existe todavía: se elabora con los datos de rendimiento y retroalimentación. Mejoras ya
previstas (sin estimar hasta medir): pasar el agente a VPS (Fase 2, 24 h); ajustes de
prompts y calibración del modelo según la calidad observada; estrategia de actualización
ante cambios de modelos, tecnologías y normatividad.

## 4.4 — Informe de cierre ⏳ PENDIENTE (requiere operación real y acta)

No existe todavía: resumen ejecutivo, entregables transferidos con su estatus, acuse de
entrega de credenciales y documentación actualizados, compromisos de mantenimiento y
niveles de servicio actualizados, recomendaciones de continuidad y firma de conformidad
del responsable de la tienda. Se elabora al cierre del proyecto, después de semanas de
operación real.

---

## Despliegue desde cero (resumen)

1. Seguir `docs/manuales/manual-instalacion.md` (o `docs/instalacion-local.md`).
2. Configurar el agente con `docs/instrucciones-agente.md`.
3. Conectar WhatsApp con `docs/registro-meta-whatsapp.md`.
4. Levantar el túnel (rápido ahora; con nombre después, `arranque-un-clic/`).
5. Desplegar el puente Ecwid (`ecwid-bridge/README.md`) cuando esté el token.
6. Correr las pruebas (`docs/checklist-seguridad.md` + Laboratorio C-01 a C-10).
7. Prender el interruptor maestro del agente solo después del punto 6.

## Operación diaria

Prender la PC → iniciar sesión → esperar 2–3 minutos (o doble clic en «Abrir
MakeUpStore») → leer «TODO VERDE» → abrir https://localhost. El agente atiende
10:00–20:00, lunes a sábado. De noche se apaga con la PC. Detalle en
`docs/manuales/manual-usuario.md`.

## Seguridad

- **Nunca** van en este repo (ni en ningún documento): tokens de Meta (EAAG), token de
  verificación del webhook, tokens de Ecwid, contraseñas (incluidas las temporales) ni
  archivos `.env` con valores. Solo plantillas `.env.example` con placeholders.
- Los identificadores del despliegue (números públicos del negocio, WABA ID, Phone Number
  ID, App ID, Store ID de Ecwid) sí pueden ir: son identificadores, no secretos.
- El puente Ecwid es de solo lectura: nunca modifica stock, nunca activa productos, nunca
  crea ni cambia pedidos.
- Antes de la entrega del 13 de diciembre y después de cada cambio importante: pasar la
  lista de `docs/checklist-seguridad.md` en una copia con datos de prueba.

## Licencia y origen

- Vocero CRM: MIT, https://github.com/kevinrivm/vocero-crm (Kevin Belier). Este repo no
  copia su código; documenta su despliegue y adaptación.
- Código propio de este repo (`ecwid-bridge/`, `arranque-un-clic/`): uso interno de
  MakeUpStore México.
