
> **Corrección 12 de diciembre de 2026, 23:13 CST (Víctor): la laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, es temporal de hoy — ahí corrieron las pruebas/evidencia y hoy atiende el número +52 1 33 4942 9617; no es la producción final. Producción final: local en la sucursal. Migración pendiente: instalación limpia en la PC de sucursal, restaurar el respaldo verificado, instalar ahí el conector del túnel fijo ya creado `vocero.makeupstoremx.com` (Cloudflare, zona activa; túnel creado e inactivo hasta instalar el conector), actualizar APP_BASE_URL/DOMAIN, reiniciar Docker, actualizar webhook de Meta y registrar el override, y probar agendas, guía y reclamo. No instalar el conector en la laptop temporal. La instalación actual de sucursal 2.12.2 todavía no es la producción final. Donde documentos anteriores digan «producción oficial: laptop» o «sucursal respaldo apagado/no producción», esta corrección los sustituye.**
> **Instalación temporal 12–13 dic 2026:** laptop HP `C:\vocero-pruebas`, Vocero 2.14.1, puente Ecwid desplegado. Sucursal `C:\Windows\System32\vocero` 2.12.2 histórica, todavía no producción final. Lo histórico abajo se conserva fechado.

# Manual de Instalación — Agente de WhatsApp de MakeUpStore

**Para:** quien despliega o reinstala el agente · **Versión del sistema:** Vocero 2.12.2 ·
**Última actualización:** 11 de diciembre de 2026

> **Estado vigente al 11 dic 2026:** el proveedor configurado es Groq `qwen/qwen3.8-27b` (conexión probada y guardada como Activa). Ollama `gemma3:4b` y las secciones 4 y 6 describen la instalación histórica anterior. Los mensajes llegan a Vocero, pero Nea todavía no publica la respuesta del agente. El puente Ecwid está construido y probado localmente (pruebas en repo), pero no desplegado.

Este manual describe cómo dejar funcionando el agente de WhatsApp de MakeUpStore en la PC
de la sucursal, desde cero. Si la instalación ya está hecha, usa este manual solo para
reinstalar o para verificar cada parte.

---

## 1. Qué se instala

| Parte | Qué es | Dónde vive |
|---|---|---|
| Docker Desktop | Corre los contenedores | PC de la sucursal |
| Groq `qwen/qwen3.8-27b` | Proveedor de IA vigente configurado en Vocero | Servicio externo |
| Ollama + `gemma3:4b` | Proveedor histórico anterior | PC de la sucursal |
| Vocero 2.12.2 | El CRM de WhatsApp con el agente | 4 contenedores Docker |
| Nea 2.0.2 | El agente de IA dentro de Vocero | Contenedor `vocero-nea-1` |
| ecwid-bridge | Puente de solo lectura a Ecwid (precios, stock, pedidos, cupones) | Construido y probado localmente; **no desplegado** |
| cloudflared | El túnel para que Meta entregue los mensajes | Servicio de Windows |

**PC de la sucursal:** DESKTOP-6PKPM9L, AMD A10-7860K, 16 GB RAM DDR3, SSD 112 GB.
El agente atiende lunes a sábado de 10:00 a 20:00. De noche la PC se apaga.

---

## 2. Requisitos previos

1. Cuenta de administrador de Windows en la PC.
2. Internet.
3. Disco con al menos 30 GB libres (verificado: 33.3 GB libres el 28 nov 2026).
4. Git, Node.js y pnpm instalados (versiones usadas en la instalación del 2 dic 2026:
   git 2.56.0, node v24.23.0, pnpm 10.33.0). Verificar con:
   `git --version`, `node --version`, `pnpm --version`.
5. Acceso al panel de Ecwid de la tienda (para el token del puente, paso 9) y a la
   cuenta de Meta del negocio (para el token de WhatsApp, paso 7).

---

## 3. Docker Desktop

1. Descargar Docker Desktop para Windows desde la página oficial de Docker.
2. Instalar con las opciones por defecto. Reiniciar la PC si lo pide.
3. Abrir Docker Desktop y esperar a que el motor esté corriendo.
4. Verificar en PowerShell: `docker --version` (versión instalada: Docker 29.7.2).
5. Activar «Start Docker Desktop when you sign in» (Docker Desktop → Settings →
   General) para que arranque solo al iniciar sesión.

---

## 4. Histórico: Ollama y el modelo `gemma3:4b`

1. Descargar Ollama para Windows desde su página oficial e instalar.
2. Verificar en PowerShell: `ollama --version` (versión instalada: 0.40.19).
3. Bajar el modelo: `ollama pull gemma3:4b` (unos 3.4 GB).
4. Probar el modelo: `ollama run gemma3:4b "Hola, ¿qué eres?"`. Debe responder en español.
5. Ollama queda corriendo como servicio en la PC (icono en la bandeja del sistema).

> La primera respuesta del modelo en este CPU es lenta. Eso es normal: antes de probar la
> conexión de IA en Vocero (paso 6), calienta el modelo con el comando del punto 4.

---

## 5. Vocero: clonar, configurar y levantar

Vocero es de código abierto (MIT), repo: https://github.com/kevinrivm/vocero-crm,
autor Kevin Belier. **Versión a instalar: 2.12.2** (la que traen los docs oficiales).

1. En PowerShell, clonar el repo en la PC (en la instalación quedó en
   `C:\Windows\System32\vocero`):
   `git clone https://github.com/kevinrivm/vocero-crm.git`
2. Entrar a la carpeta del proyecto:
   `cd C:\Windows\System32\vocero`
3. Instalar las dependencias del proyecto:
   `pnpm install`
4. Crear el archivo de entorno (genera los secretos del proyecto, que nunca se muestran
   ni se comparten):
   `pnpm init-env`
   En el `.env` creado debe quedar `DOMAIN=localhost` y
   `APP_BASE_URL=https://localhost`. La variante local es la misma ruta Docker SIN
   dominio: el panel queda en **https://localhost**.
5. Verificar el entorno:
   `pnpm doctor`
   Debe salir 9/9. Si algo falla, no sigas.
6. Levantar el stack (la primera construcción tarda unos 12 minutos):
   `docker compose up -d`
7. Verificar los 4 contenedores:
   `docker ps`
   Deben estar los 4 sanos (healthy):
   - `vocero-app-1` — Vocero 2.12.2 (puerto 3000 interno)
   - `vocero-postgres-1` — base de datos (postgres:16-alpine, base `vocero`)
   - `vocero-caddy-1` — publica 80/443
   - `vocero-nea-1` — el agente Nea 2.0.2 (puerto 8000 interno)
8. Abrir el panel en el navegador: **https://localhost**. El aviso de Chrome «La conexión
   no es privada» es normal (certificado autofirmado): Avanzado → Continuar.
9. Crear la cuenta inicial con el correo y la contraseña del negocio. **La contraseña es
   del negocio: no se escribe en ningún documento ni se comparte por chat.**

---

## 6. Histórico: configuración anterior de la IA (Ollama local)

1. En el panel: **Ajustes → IA**.
2. El desplegable de proveedor **NO trae opción Ollama**. Elegir **«Otro compatible con
   OpenAI»** y llenar:
   - **Base URL:** `http://host.docker.internal:11434/v1`
   - **Modelo:** `gemma3:4b`
   - **Llave:** cualquier texto de 8 o más caracteres (el campo la exige; en la
     instalación se usó una clave tonta local de relleno, sin valor real; Ollama no la valida).
3. Antes de probar, calienta el modelo (paso 4.4).
4. Pulsa **Probar conexión**. Debe decir «Conexión correcta» (en la instalación:
   3618 ms). Pulsa **Guardar**.
5. Si la prueba falla con «El proveedor no contestó a tiempo»:
   a. Poner Ollama a escuchar en todas las interfaces (PowerShell):
      `[Environment]::SetEnvironmentVariable("OLLAMA_HOST", "0.0.0.0:11434", "User")`
      y cerrar y volver a abrir Ollama. Verificar que escucha:
      `netstat -ano | findstr 11434` debe mostrar `0.0.0.0:11434 LISTENING`.
   b. Probar la red Docker → Ollama:
      `docker exec vocero-app-1 wget -qO- -T 15 http://host.docker.internal:11434/api/tags`
      Debe devolver `gemma3:4b`.
   c. Calentar el modelo y volver a probar la conexión en el panel.

---

## 7. Configuración del agente

1. En el panel: **Agente**. Nombre del agente: **Asistente de MakeUpStore**.
2. Tono: **Amable, cercano y directo**.
3. Pegar las instrucciones del agente (ver `docs/instrucciones-agente.md`).
4. Pegar las reglas de escalado: «Pasa la conversación a un humano cuando el cliente lo
   pida, cuando sea una queja o una devolución, o cuando no tengas el dato del producto».
5. Saludo: «¡Hola! Soy el asistente de MakeUpStore. ¿En qué te puedo ayudar?»
6. Toggles del rol Calificador: Llenar la ficha ON, Mover de etapa ON, Salida digna ON.
   «Pasar a una persona» aparece fijo en ON por diseño: no se mueve, se deja así.
7. «Cuándo vuelve la IA»: dejar en 24 h (valor por defecto).
8. Base de conocimiento: pegar el bloque de texto libre (datos fijos de la tienda:
   dirección, horarios, WhatsApps, envíos, pagos, políticas) y las 5 preguntas y
   respuestas (envíos, horario, ubicación, pago, mayoreo). Ver
   `docs/instrucciones-agente.md`.
9. **Encender el interruptor maestro del agente** (quedó ENCENDIDO el 9 dic 2026, tras
   corregir el agente a Asistente de MakeUpStore y conectar la app a la WABA). Antes de eso
   estuvo APAGADO hasta tener el número conectado y las pruebas del Laboratorio hechas
   (§11).

---

## 8. Conexión de WhatsApp

**Número que se usa: el EXISTENTE de MakeUpStore, +52 1 33 4942 9617.** Ya tiene cuenta de
WhatsApp Business (WABA 1251991209669039, Phone Number ID 739881572531384, conectado,
calidad alta, cuenta aprobada, negocio verificado). **No se registra ningún número nuevo y
no se migran los números 2383847792 (tienda en línea) ni 2381471590 (sucursal).**

1. En Business Suite, con el usuario del sistema «Makeupstore Vocero» (permisos
   `whatsapp_business_messaging` y `whatsapp_business_management`), generar el token de
   acceso. La solicitud la aprueba Victor. **El token solo se muestra una vez: se pega
   directo en Vocero, nunca por chat, correo ni captura.**
2. En Vocero: **Ajustes → WhatsApp**. Pegar WABA ID, Phone Number ID y el token. El panel
   debe mostrar «Token válido para +52 1 33 4942 9617». Guardar.
3. Si el botón «Registrar en Meta» de Vocero falla con error de permisos sobre la WABA,
   conectar primero la app en Developers: app MakeUpStore (2643576359451450) → Casos de
   uso → WhatsApp → Configuración de la API → «Generar token de acceso», elegir SOLO la
   cuenta «MakeUpStore» 1251991209669039 (no tocar la cuenta de 2383847792 ni la de
   pruebas). **Hecho el 10 dic 00:11–00:15:** Facebook confirmó «Victor Reyna se conectó a
   MakeUpStore»; API Setup muestra el selector «De» con +52 13349429617.
4. Registrar el webhook a mano en Developers si hace falta: app MakeUpStore → WhatsApp →
   Configuración, Callback URL = URL del túnel + `/api/webhooks/wa/<token>` (el token es
   el que muestra Vocero en Ajustes → WhatsApp), Verify token = el mismo token de
   verificación. «Verificar y guardar»: Meta debe aceptarlo sin error. Suscribir el campo
   **messages** (v27.0).
5. **Campo «ID de la Cuenta de mensajes (recomendado)» en Vocero:** si queda vacío, se
   busca en Business Settings → Cuentas → Cuentas de mensajes y se pega.

---

## 9. El túnel

Meta necesita llegar a la PC por internet para entregar los mensajes (webhook). La PC no
tiene dirección pública fija, así que se usa un túnel de Cloudflare (`cloudflared`,
versión instalada: 2026.11.2).

### 9.1 Túnel rápido (mecanismo usado; URL temporal)

```powershell
cloudflared tunnel --url https://localhost:443 --no-tls-verify --http-host-header localhost
```

- `--http-host-header localhost` es necesario: Caddy solo responde cuando la petición dice
  `localhost`; sin él la página llega en blanco.
- La URL que da (`https://<nombre>.trycloudflare.com`) **cambia si cloudflared se reinicia**. En ese caso hay que actualizar el override/callback correspondiente y verificar de nuevo la entrega.
- No cerrar la ventana de cloudflared mientras el agente deba recibir mensajes.
- El login al panel **por el túnel puede fallar**; el panel se usa en https://localhost.
  El túnel es solo para que Meta entregue los mensajes.

### 9.2 Túnel con nombre (PENDIENTE)

Dirección fija `https://vocero.<dominio-nuevo>`, que nunca cambia. Requiere comprar un
dominio nuevo y barato en Cloudflare Registrar (cuenta de Valeria, ~$10.46 USD/año un
.com). **makeupstoremx.com NO se toca** (sigue en HostGator). Procedimiento completo en
`arranque-un-clic/tunel-con-nombre.md`. Después de hacerlo, el webhook de Meta se
actualiza **una sola vez** a la dirección fija.

---

## 10. Puente Ecwid — datos en vivo (construido; NO desplegado)

El agente, sin el puente desplegado, solo tiene los datos fijos de su base de conocimiento y hoy no consulta precios, existencias, pedidos ni cupones en vivo. El puente `ecwid-bridge` está diseñado para dar esos datos desde Ecwid cuando se despliegue y se verifique; es un servicio aparte, de solo lectura, en la misma red Docker. No debe afirmarse que el agente nunca inventa datos mientras esa integración no esté operando.

1. Victor genera el token de **solo lectura** en su panel de Ecwid (ver
   `ecwid-bridge/como-generar-token-ecwid-solo-lectura.md`; permisos: `read_catalog`,
   `read_customers`, `read_orders`, `read_discount_coupons`, `read_store_profile`; nada de
   `create_`/`update_`/`delete_`). El token se pega directo en el archivo `.env` del
   puente, nunca por chat.
2. Copiar la carpeta `ecwid-bridge/` y `docker-compose.override.yml` dentro de
   `C:\Windows\System32\vocero\`.
3. Crear `ecwid-bridge/.env` desde `.env.example`, con el token y una `BRIDGE_API_KEY`
   inventada.
4. Probar el código sin Docker: `cd C:\Windows\System32\vocero\ecwid-bridge` y
   `node test-local.js` (debe salir «OK — 17 pruebas pasaron»).
5. Levantar el puente: `docker compose up -d --build ecwid-bridge` (no toca los demás
   contenedores).
6. Verificar desde dentro de Docker:
   `docker exec vocero-app-1 wget -qO- http://ecwid-bridge:8787/health`
7. Registrar las 4 herramientas en el panel (Agente → Herramientas, si la versión trae esa
   sección): `buscar_productos`, `detalle_producto`, `estado_pedido`, `cupones_vigentes`
   (base `http://ecwid-bridge:8787`, cabecera `X-Bridge-Key`). Si la sección no existe,
   hace falta la Fase 2 (servicio «cerebro» aparte); el puente ya deja los endpoints
   listos. Detalle completo en `ecwid-bridge/README.md` y `ecwid-bridge/DISENO.md`.
8. Agregar al final de las instrucciones del agente la regla del puente (ver
   `docs/instrucciones-agente.md`, nota de pendiente).

---

## 11. Pruebas antes de prenderlo con clientes (EN CURSO)

1. **Pruebas del Laboratorio de Vocero** (meta: 80+, menos de 10 segundos por respuesta),
   pruebas C-01 a C-10. Estado al 10 dic: **iniciada el 9 dic 23:42 (8 personas, 1/8 a las
   23:45); resultado final sin registrar.** Esa corrida fue con Ollama `gemma3:4b`; debe
   repetirse con Groq `qwen/qwen3.8-27b` cuando Nea publique respuestas. Detalle en
   `docs/informe-pruebas.md`.
2. **Pruebas de seguridad** (`docs/checklist-seguridad.md`, 14 pruebas; primero las 3
   críticas: inyección de prompt, claves expuestas, precio/stock/pago validados en el
   servidor). Estado al 10 dic: **no corridas**. Se hacen en una copia con datos de prueba,
   antes de la entrega.
3. **Prueba real de punta a punta:** con el agente prendido, mandar un WhatsApp real al
   33 4942 9617 y verificar que responde con datos reales. Estado histórico al 10 dic: **FALLIDA el
   9 dic ~23:27 (no llegó; Meta sin intentos de entrega); pendiente de repetir en la
   sucursal.** Actualización 11 dic: los mensajes ya llegan, pero Nea no publica la respuesta; la prueba sigue incompleta. Detalle en `docs/informe-pruebas.md` y `docs/pruebas-y-evidencia-incidentes.md`.
4. El interruptor maestro del agente ya está ENCENDIDO (9 dic). Si la prueba real vuelve a
   fallar, se revisa la conexión (paso 8) antes de atender clientes.

---

## 12. Arranque en un clic (operación diaria)

Ver `arranque-un-clic/`: el script `arranque-vocero.bat` y el acceso directo
«Abrir MakeUpStore» es un script histórico que revisa Docker, Ollama, los contenedores y el túnel; está pendiente de actualizar al proveedor vigente y no prueba que el agente conteste.
Instalación única en `arranque-un-clic/instalar-acceso-directo.md`.

Operación diaria: prender la PC → iniciar sesión → esperar 2–3 minutos (o doble clic en
«Abrir MakeUpStore») → leer «TODO VERDE» → abrir el panel en https://localhost.
De noche se apaga con la PC.

---

## 13. Qué hacer si algo falla

| Síntoma | Qué revisar |
|---|---|
| `docker ps` no muestra los 4 contenedores | Docker Desktop corriendo; `docker compose up -d` en `C:\Windows\System32\vocero` |
| El panel no carga en https://localhost | Docker + contenedores arriba; aviso de certificado → Avanzado → Continuar |
| La conexión del proveedor falla | Revisar la configuración vigente en Ajustes → IA; la sección 6 solo aplica a la etapa histórica con Ollama |
| El proveedor conecta pero el Asistente de MakeUpStore no contesta | Revisar Nea y sus registros (`vocero-nea-1`); al 11 dic 2026 este problema sigue abierto |
| El túnel carga la página en blanco | Falta `--http-host-header localhost` en el comando de cloudflared |
| El login por el túnel falla | Normal: el panel se usa en https://localhost |
| Vocero dice «Token válido» pero el webhook falla | Conectar la app a la WABA en Developers (paso 8.3) y registrar el webhook a mano (paso 8.4) |
| `FALTA ECWID_TOKEN` en los logs del puente | El archivo `ecwid-bridge/.env` no existe o el token está vacío |
| El puente responde `ecwid_no_disponible` (503) | Sin internet, o token inválido/sin permisos (revisar paso 10.1) |

## 14. Qué NO hacer nunca

- No compartir tokens, contraseñas ni archivos `.env` por chat, correo ni captura.
- No modificar el stock ni activar productos en Ecwid desde este proyecto (el puente es
  de solo lectura; los cambios de catálogo se hacen en el panel de Ecwid).
- No migrar ni registrar los números 2383847792 ni 2381471590 en la API.
- No subir archivos `.env` con valores reales a ningún repositorio (solo plantillas
  `.env.example`).

---

## 15. Respaldo y restauración de la base de datos (manual, SIN PROBAR)

La base de datos (`vocero`, PostgreSQL 16) vive en el contenedor `vocero-postgres-1`. El
procedimiento automático aún no está configurado; este es el respaldo manual hasta que
quede. **Estado al 10 dic: procedimiento escrito, sin probar.** Probarlo es parte de
3.1/2.3 (restauración C-09).

### Respaldo

1. En la PC, abrir PowerShell y ver el usuario de Postgres en
   `C:\Windows\System32\vocero\.env` (variable `POSTGRES_USER`).
2. Correr (sustituyendo `<usuario>` por ese valor):
   `docker exec -t vocero-postgres-1 pg_dump -U <usuario> -d vocero > C:\Respaldo\vocero-YYYY-MM-DD.sql`
   (crear antes la carpeta `C:\Respaldo`).
3. Verificar que el archivo `.sql` no está vacío y guardarlo fuera de la PC (USB o Drive).

### Restauración (probar en una copia, nunca directo en producción sin respaldo previo)

1. Parar el stack desde la carpeta del proyecto (`C:\Windows\System32\vocero`):
   `docker compose down`
2. Levantar solo la base de datos: `docker compose up -d postgres` (verificar el nombre
   del servicio en el `docker-compose.yml` del proyecto).
3. Restaurar:
   `docker exec -i vocero-postgres-1 psql -U <usuario> -d vocero < C:\Respaldo\vocero-YYYY-MM-DD.sql`
4. Levantar todo: `docker compose up -d` y verificar en https://localhost que la bandeja
   y el agente están como antes.

### Frecuencia

- Manual, al menos una vez por semana, y siempre antes de un cambio importante
  (actualización de Vocero, cambio de prompts, despliegue del puente).


## Impacto roles v6 verificados — 13 dic 2026, 00:37–00:41 CST

- Roles Propietario/Mantenimiento/Supervisor/Miembro/Consulta
  instalados en la laptop temporal con
  `roles-vocero-laptop-2026-12-12-v6.zip` (SHA-256
  `fbce118165bc0a9d3585567d0fd9c4f3403da999c3f862fa8542f3bc6285dfc0`);
  servidor deniega por defecto y Ajustes/secretos son solo del
  Propietario.
- Verificado en vivo: selector 5 roles, cambio de rol persistente,
  **Miembro sin Ajustes (acceso directo redirige a Bandeja)**,
  **restablecer contraseña y quitar acceso confirmados** con
  diálogos propios, temporal de una sola vista + copiar, sesiones
  revocadas y cambio forzado al primer ingreso (Víctor restableció
  y cambió la contraseña 00:39 CST).
- Seguridad prueba 8: de falla crítica (Miembro veía secretos
  WhatsApp) a **cerrada en la laptop temporal**; repetir matriz
  completa por rol en la migración a sucursal, donde producción
  final aplicará el mismo paquete.
- Manuales/diagramas: la arquitectura no cambia (Meta → túnel →
  Vocero 2.14.1 → Groq/Nea/Ecwid/Backup); cambia el control de
  acceso interno del panel. Zoe entra como Miembro (solo Bandeja),
  nunca con la contraseña del Propietario.
- Pendiente: Supervisor/Mantenimiento/Consulta en vivo, quitar
  cuentas desechables, rotación de secretos y bloqueo `/register`.
- Evidencia: Drive `25-roles-v6-verificados-0039.md` + ZIP v6;
  detalle en `docs/roles-implementados-2026-12-12.md`.
