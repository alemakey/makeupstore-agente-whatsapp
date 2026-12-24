# Manual de Instalación y Mantenimiento — Agente de WhatsApp de MakeUpStore

> **Actualización vigente mía del 20 de diciembre de 2026:** **Maki** es el nombre comercial de mi agente ante mis clientes; **Nea** es solo el nombre interno histórico del componente técnico y puede seguir apareciendo así en el panel interno. Maki no hace apartados. Mi seguimiento es un solo empujón suave a las 4 horas si la clienta o el cliente no contesta, solo dentro de la ventana de 24 horas, sin insistir más. Mis reglas de pedidos por WhatsApp del 20 de diciembre de 2026 son: pedido mínimo de **500 MXN**, **sin anticipo**; Maki elabora el pedido, una persona verifica la existencia y solo con el pedido confirmado Maki cierra y manda los datos de pago, nunca antes. A mi clientela local de Tehuacán y la región la derivo a la sucursal; a mi clientela no local la derivo a mi tienda en línea, makeupstoremx.com, o le pido foto de cada producto y cantidad para elaborar el pedido con confirmación humana de existencia. Mi rastreo de pedidos Ecwid/Estafeta está instalado para cambios nuevos y mi plantilla `aviso_pedido_makeupstore` sigue en revisión de Meta; no afirmo que la plantilla esté aprobada ni conectada. Cuando Maki pausa o escala a una persona, avisa a la clienta o al cliente que espera atención humana; no se queda en silencio.


> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). El **19 dic 2026** se pegó el **«Token secreto» correcto** de la aplicación Ecwid «Vocero MakeUpStore» por portapapeles local (valor no registrado en documentación ni chat); puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Maki contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Maki **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (dueña y administradora) y Patricia Morales (encargada de sucursal; operadora en mi expediente EC1836) con fecha/hora/asistentes reales; rotación del token Ecwid expuesto en captura el 18 dic y re-pegado por el mismo procedimiento; copia externa semanal del respaldo. Detalle: `../estado-sucursal-2026-12-19.md`.


**Para:** quien despliega, reinstala o mantiene el agente · **Versión del sistema:**
Vocero 2.14.1 · **Última actualización:** 13 de diciembre de 2026

> **Estado vigente al 13 dic 2026:** el agente **ya contesta en WhatsApp real** en la
> laptop HP temporal de demostración (`C:\vocero-pruebas`, Vocero 2.14.1 con
> **v7 instalada**, Groq `qwen/qwen3.8-27b`, Maki y puente Ecwid desplegados),
> atendiendo el número +52 1 33 4942 9617 por el **túnel fijo
> `vocero.makeupstoremx.com`, activo desde ~09:47 CST**: conector `cloudflared`
> en contenedor Docker (no cerrar esa PowerShell; cada mañana se verifica con
> `docker ps`, no es un servicio de Windows), ruta
> `https://host.docker.internal:443` con Host/SNI `localhost` y `noTLSVerify`,
> `APP_BASE_URL=https://vocero.makeupstoremx.com` y `DOMAIN=localhost`
> (certificado público de Cloudflare en el borde; `DOMAIN` con el dominio fijo
> da 502 por ACME), webhook registrado en Meta y Maki en línea. **«Registro
> cerrado» (v7) verificado en vivo 09:53–09:58 CST**; cuentas de equipo solo
> desde Ajustes → Equipo, con contraseña manual. La prueba 8 de roles quedó
> cerrada con v6 en la laptop temporal y se repite en el equipo final. Zoe fue
> capacitada hoy, 13 dic 2026. Probado el 12 dic: agendas con precio, existencia
> y enlace reales de Ecwid; guía solo del pedido enviado más reciente con enlace
> de Estafeta; reclamo con contexto que pasa a una persona. Después el sistema
> se traslada a la sucursal — instalación limpia 2.14.1 en `C:\vocero`, importar
> el respaldo y mover el conector del túnel fijo (nunca dos a la vez) — o a VPS
> si es posible. La instalación vieja de sucursal (2.12.2,
> `C:\Windows\System32\vocero`) queda de reversa y **no** es la producción
> final; la laptop tampoco.

Este manual describe cómo dejar funcionando el agente desde cero y cómo mantenerlo.
Si la instalación ya está hecha, úsalo solo para reinstalar o verificar cada parte.
La etapa histórica con Ollama y la 2.12.2 quedó supersedida; no se sigue.

---

## 1. Qué se instala

| Parte | Qué es | Dónde vive |
|---|---|---|
| Docker Desktop | Corre los contenedores | Equipo donde corre el agente |
| Vocero 2.14.1 | El CRM de WhatsApp con el agente | Contenedores Docker |
| Maki | Mi agente de IA dentro de Vocero (componente técnico histórico: Nea; fork con Ecwid obligatorio) | Contenedor Docker |
| Groq `qwen/qwen3.8-27b` | Proveedor de IA vigente («Otro compatible con OpenAI») | Servicio externo |
| ecwid-bridge | Puente de solo lectura a Ecwid (productos, precios, stock, pedidos, guías) | Contenedor Docker, misma red |
| cloudflared | El túnel para que Meta entregue los mensajes | Equipo del agente |

**Hoy:** laptop temporal de demostración, solo unidad `C:`, carpeta
`C:\vocero-pruebas`. **Después:** sucursal en `C:\vocero` (la 2.12.2 vieja no se
toca, queda de reversa) o VPS si es posible.

---

## 2. Requisitos previos

Verificar **antes** del primer comando: Git, Node.js y pnpm instalados
(`git --version`, `node --version`, `pnpm --version`), Docker Desktop corriendo,
internet, disco con espacio libre y la carpeta destino decidida. En equipos donde
Guardo todo en `D:`, fijar repo, pnpm, caché, store y Docker en `D:` antes de
instalar; la laptop temporal solo tiene `C:`.

También: acceso a Meta del negocio (app y WABA de MakeUpStore) y la app Ecwid
**Vocero MakeUpStore** de solo lectura. Las demás apps y tokens de Ecwid no se tocan.

---

## 3. Docker Desktop

1. Descargar Docker Desktop para Windows desde la página oficial e instalar.
2. Abrir Docker Desktop y esperar a que el motor esté corriendo.
3. Verificar en PowerShell: `docker --version`.
4. Activar «Start Docker Desktop when you sign in» para que arranque solo al iniciar
   sesión en Windows. Sin iniciar sesión, nada arranca.

---

## 4. Vocero: instalar y levantar

**Versión vigente: 2.14.1, con v7 instalada** (registro cerrado y subidas
seguras, verificada en vivo el 13 dic 09:53–09:58 CST).

1. Clonar/instalar en la carpeta destino (`C:\vocero-pruebas` en la laptop temporal;
   `C:\vocero` en la instalación limpia de sucursal).
2. Crear el entorno con `pnpm init-env`. Los secretos generados nunca se muestran ni
   se comparten por chat, correo ni captura. En local: `DOMAIN=localhost` y
   `APP_BASE_URL=https://localhost`; el panel queda en **https://localhost**.
3. Verificar el entorno con `pnpm doctor` antes de seguir.
4. Levantar el stack: `docker compose up -d --build`.
5. Verificar con `docker ps` que los contenedores están sanos (app, postgres, caddy,
   nea y ecwid-bridge).
6. Abrir el panel en **https://localhost**. El aviso «La conexión no es privada» es
   normal (certificado autofirmado): Avanzado → Continuar.
7. Crear la cuenta inicial del Propietario. La contraseña no se escribe en ningún
   documento ni se comparte por chat.

---

## 5. Roles y cuentas de equipo (v6 verificado; v7 instalada y verificada el 13 dic)

Roles: **Propietario** (todo, incluidos secretos, equipo y roles), **Mantenimiento**
(estado y probar conexión guardada, sin secretos ni Bandeja), **Supervisor** (Bandeja,
Agente, Laboratorio y Resultados, sin Ajustes), **Miembro** (Bandeja, Pipeline y
Contactos, pensado para Zoe/personal) y **Consulta** (solo lectura). El servidor deniega por
defecto: Ajustes y secretos son solo del Propietario, también por URL directa.

- Crear cuentas solo en **Ajustes → Equipo** con su rol y **contraseña manual**
  (las autogeneradas no inician sesión; verificado el 13 dic). Avisar antes a
  quien va a copiar la contraseña temporal: se muestra una sola vez.
- **Restablecer contraseña:** se da una temporal que sí entra y, al primer ingreso, el
  sistema obliga a poner una contraseña nueva. Quitar acceso y cambiar rol funcionan
  (verificado en la laptop el 13 dic). No se puede quitar al único Propietario.
- Zoe entra como **Miembro** (Bandeja, Pipeline y Contactos) con su temporal y
  cambio forzado; nunca con la contraseña del Propietario. Yo capacité a Zoe
  el 13 dic 2026.
- **v7 instalada y verificada en vivo el 13 dic (09:53–09:58 CST):** con la
  organización ya creada, `/register` muestra **«Registro cerrado»** y el alta
  por API responde 403; subidas seguras — logo SVG sin script ni referencias
  externas (tope 256 KB), CSV de contactos sin fórmulas (tope 5 MB) y adjuntos
  validados por contenido real. Una instancia vacía sí puede crear la cuenta
  inicial. La prueba 8 de roles quedó cerrada con v6 en la laptop temporal;
  repetirla, junto con la matriz Supervisor/Mantenimiento/Consulta, en el
  equipo final.

---

## 6. Configuración de la IA (Groq)

1. En el panel: **Ajustes → IA**, proveedor **«Otro compatible con OpenAI»**.
2. Base URL `https://api.groq.com/openai/v1`, modelo `qwen/qwen3.8-27b`, llave Groq
   pegada directo en el panel, nunca por chat.
3. **Probar conexión** y **Guardar**; debe quedar como proveedor activo.
4. Laboratorio: corrida preliminar Score 71 con Groq en instalación limpia 2.14.1.
   No es el resultado final C-01 a C-10; repetir la corrida final antes de la
   evaluación.

---

## 7. Configuración del agente

1. En el panel: **Agente**. Nombre: **Maki, asistente virtual de MakeUpStore**, tono amable,
   cercano y directo. Saludo: «¡Hola! Soy Maki, asistente virtual de MakeUpStore. ¿En qué te
   puedo ayudar?»
2. Instrucciones y base de conocimiento: ver `docs/instrucciones-agente.md`. Reglas
   que no se negocian: español de México obligatorio salvo que el cliente escriba
   claramente otro idioma; Ecwid obligatorio para producto, precio, stock, enlace,
   pedido y guía; no inventar datos; mayoreo desde 1 pieza en sucursal; pedido mínimo por WhatsApp de 500 MXN sin anticipo, con verificación humana de existencia antes de mandar datos de pago; sin apartados; Estafeta desde $279 hasta 15 kg, envíos lun–vie; garantía con video
   recibiendo/abriendo; reclamos pasan a una persona sin prometer reembolso.
3. Encender el interruptor maestro del agente y verificar: agente encendido, Maki en
   línea, despacho al agente activo.

---

## 8. Puente Ecwid (desplegado, solo lectura)

App Ecwid **Vocero MakeUpStore** de la tienda, permisos de solo lectura
`read_orders`, `read_catalog`, `read_customers`. Sin escritura. **Las demás apps y
tokens de Ecwid no se tocan.**

1. `ecwid-bridge/.env` limpio con solo `ECWID_STORE_ID`, `ECWID_TOKEN`,
   `BRIDGE_API_KEY` (mínimo 16 caracteres; sin clave el puente no arranca) y `PORT`.
   Los valores se pegan directo en el archivo, nunca por chat ni captura.
2. Levantar: `docker compose up -d --build ecwid-bridge`.
3. Verificar salud y que Maki consulta **antes** del LLM: producto/precio/stock/enlace
   solo de activos con existencia y enlace; guía solo del pedido enviado más
   reciente del teléfono de la conversación (nunca del modelo), con enlace de
   Estafeta; si el cliente da número de pedido, solo se entrega si el teléfono
   coincide. Sin lista de pedidos y sin confirmar pedidos ajenos.
4. Pruebas del puente: CI 25/25 locales + 16/16 HTTP, en verde.

---

## 9. Conexión de WhatsApp (Meta)

**Número del agente: +52 1 33 4942 9617** (en el portafolio de Valeria; los
identificadores internos de Meta se consultan en Developers, no se copian en
este manual). **No se migran los números 2383847792 (tienda) ni 2381471590
(sucursal).**

1. El token del usuario del sistema no caduca; se pega directo en Vocero, nunca por
   chat ni captura. Primero verificar en Developers que el número esté conectado a
   la app (WhatsApp → API Setup); sin esa conexión Meta ni siquiera intenta entregar
   y no aparece error de webhook.
2. En Vocero: **Ajustes → WhatsApp**, guardar y **Registrar en Meta**; verificar que
   las entregas de Meta están al día.
3. La URL ya es fija (`vocero.makeupstoremx.com`); solo si cambia el equipo o el
   webhook se registra en Meta otra vez.

---

## 10. El túnel

**Activo desde el 13 dic 2026 (laptop temporal):** túnel fijo
`vocero.makeupstoremx.com` (Cloudflare, zona activa; tienda Ecwid y correo
sin cambios). Conector como contenedor Docker en la laptop, con el comando que da
Cloudflare (el token nunca va en chat):

```powershell
docker run cloudflare/cloudflared:latest tunnel --no-autoupdate run --token <TOKEN>
```

Ruta publicada: `vocero.makeupstoremx.com` →
`https://host.docker.internal:443`, HTTP Host Header `localhost`, Origin
Server Name/SNI `localhost`, Disable TLS verification activado. En `.env`:
`APP_BASE_URL=https://vocero.makeupstoremx.com` y **`DOMAIN=localhost`**. El usuario final entra a `https://vocero.makeupstoremx.com` y el **certificado público TLS lo emite y gestiona Cloudflare en el borde**; el túnel va cifrado hasta `cloudflared`. `DOMAIN=localhost` es solo el nombre interno del origen (Caddy con certificado interno para `localhost`, salto interno con Host/SNI `localhost` y `noTLSVerify`), no el dominio ni el certificado que ve el usuario final (con
el dominio fijo en `DOMAIN`, Caddy falla el certificado ACME detrás del túnel
y el panel da 502; verificado el 13 dic). Panel:
https://vocero.makeupstoremx.com/login. Webhook ya registrado en Meta, Maki en
línea y respuesta de WhatsApp verificada. No cerrar esa PowerShell ni Docker.

**Estado 13 dic 2026, 13:31 CST: migración a sucursal EN CURSO.** Yo inicié en la laptop temporal la preparación del paquete con instalación limpia v5 (SHA-256 `88ff824c6767473cec5dcb7eed2f670aa1b4f4c876bff2b901890af3e18bc1a0`); respaldo fresco verificado con `pg_restore`: **52 tablas**. Sin USB: el paquete cifrado se guarda en `Documentos\VoceroMigracion` y se transferirá por Drive o red local. Al corte de esta nota estaba comprimiendo/cifrando; la laptop sigue atendiendo. No se afirma instalación en sucursal, corte de túnel ni registro en Meta hasta tener evidencia.

**Después (sucursal o VPS):** detener el conector de la laptop e instalarlo en
el equipo final (nunca dos a la vez), reverificar tienda y correo, registrar
en Meta otra vez y probar agendas, guía y reclamo.

---

## 11. Respaldo y restauración (probado)

- Respaldo diario cifrado en `Documentos\VoceroBackups` (tarea diaria 20:30) y
  prueba de restauración semanal (domingos 21:00), sin tocar producción.
- Restauración probada el 12 dic: **OK, 52 tablas**, producción intacta.
- Copia externa semanal fuera del equipo: pendiente operativo.
- **Migración:** el respaldo diario cifrado con DPAPI de la laptop no se puede
  descifrar en otro equipo. Para trasladar se usa el paquete de migración con frase
  de paso (exportar en la laptop a `Documentos\VoceroMigracion` y transferir por Drive o red local —USB opcional, no requisito único—, importar en el equipo final), que ajusta
  `APP_BASE_URL` al dominio fijo y `DOMAIN=localhost` sin mostrar valores. Antes de migrar, borrar las cuentas
  de prueba `@example.com` y repetir la matriz de roles en el equipo final.

---

## 12. Pruebas de aceptación

Antes de dar por bueno un cambio o el traslado, en este orden:

1. Panel carga, agente encendido, Maki en línea, entregas de Meta al día.
2. «¿Qué agendas tiene?» → precio, existencia y enlace reales de Ecwid.
3. «Me das mi guía» → solo el pedido enviado más reciente, guía y enlace Estafeta.
4. «Mi pedido llegó abierto» → usa el pedido del contexto, pide fotos/video y pasa a
   una persona sin prometer reembolso.
5. Roles: Miembro sin Ajustes (URL directa redirige a Bandeja), restablecer temporal
   + cambio forzado, quitar acceso. Con v7: `/register` cerrado y subidas rechazadas
   si son falsas o maliciosas.
6. Respaldo fresco y prueba de restauración en el equipo final.

Seguridad 1–14: corrida inicial 9 pasan / 4 parciales; cupón de un solo uso,
intentos de acceso y roles cerrados después con hallazgos (el checkout rechaza el
segundo uso del cupón; la API manual de pedidos no lo bloquea, solo es un bypass
privilegiado y el puente es de solo lectura). v7 verificada en vivo el 13 dic
(`/register` cerrado, Maki en línea). Queda la corrida final del Laboratorio.

---

## 13. Qué hacer si algo falla

| Síntoma | Qué revisar |
|---|---|
| Contenedores no sanos en `docker ps` | Docker Desktop corriendo; `docker compose up -d --build` en la carpeta del proyecto |
| El panel no carga en el dominio fijo | 1033 = conector `cloudflared` detenido; 502 = Docker/Vocero apagado, origen mal apuntado o `DOMAIN` cambiado (debe ser `localhost`) |
| El agente no contesta | Interruptor encendido, Maki en línea, despacho activo; si Groq da 429, la IA se pausa y hay que reactivarla en la conversación |
| Contesta sin datos de Ecwid | Puente arriba y `.env` del puente limpio; la búsqueda Ecwid es obligatoria antes del LLM |
| Meta no entrega mensajes | Primero la conexión app–número en Developers (API Setup), después webhook/override y URL del túnel vigente |
| Meta deja de entregar tras traslado | Conector solo en el equipo final, origen `host.docker.internal:443` Host/SNI `localhost`, Registrar en Meta otra vez |
| Una cuenta no entra | Restablecer en Ajustes → Equipo: temporal nueva y cambio forzado al entrar |
| Miembro no ve Ajustes | Normal: Ajustes y secretos son solo del Propietario |

## 14. Qué NO hacer nunca

- No compartir tokens, contraseñas ni archivos `.env` por chat, correo ni captura.
- No tocar las demás apps ni tokens de Ecwid; solo la app Vocero MakeUpStore.
- No modificar stock ni activar productos desde el puente (es de solo lectura).
- No migrar ni registrar los números 2383847792 ni 2381471590 en la API.
- No correr dos conectores del mismo túnel a la vez (laptop y equipo final).
- No cerrar Docker, Vocero ni `cloudflared` mientras la laptop atienda el número.
- No subir archivos `.env` con valores reales a ningún repositorio.

---

## 15. Arranque diario (cada mañana)

Resumen; el procedimiento completo está en el [manual de arranque diario](MANUAL-ARRANQUE-DIARIO-VOCERO.md)
(documento acompañante en esta misma carpeta; no va incrustado en este
archivo), con el [diagrama de arranque y túnel fijo](../../diagramas/diagrama-arranque-tunel-fijo.png)
(corregido el 13 de diciembre de 2026):

![Diagrama de arranque y túnel fijo: Docker, conector cloudflared en contenedor, vocero.makeupstoremx.com, laptop temporal Vocero 2.14.1 v7 y verificación](../../diagramas/diagrama-arranque-tunel-fijo.png)

1. Iniciar sesión en Windows y verificar internet.
2. Abrir **Docker Desktop** y esperar a que el motor esté corriendo.
3. En PowerShell: `cd C:\vocero-pruebas` (equipo final: su carpeta) y
   `docker compose up -d`.
4. Verificar el contenedor del conector con `docker ps` (filtro
   `ancestor=cloudflare/cloudflared`). Es un contenedor Docker, **no un servicio
   de Windows**; no cerrar esa PowerShell mientras atienda el número. Si no
   corre, relanzar el comando Docker de Cloudflare con `--token <TOKEN>`.
5. Abrir https://vocero.makeupstoremx.com/login y verificar Bandeja, agente
   encendido, Maki en línea, despacho activo y entregas de Meta al día.

Fallas: **1033** = conector `cloudflared` detenido; **502** = Docker/Vocero
apagado, origen mal apuntado o `DOMAIN` cambiado (debe ser `localhost`).

---

## Capturas e índice de evidencia (no incrustadas)

Las capturas **no están incrustadas** en este manual (ni en su versión `.docx`):
se citan por nombre y viven en las carpetas indicadas, fuera de
`docs/manuales/`.

- Instalación paso a paso: capturas numeradas **01–56** en la carpeta local
  `manual-instalacion-capturas/` (01–36 instalación, 37–51 puente/Maki/errores,
  52 agendas Ecwid `52-whatsapp-agendas-ecwid.jpg`, 53–56 errores/correcciones).
- Agendas Ecwid correctas: citada como `01-agendas-ecwid-correctas-2118.jpg`;
  en la carpeta local es `52-whatsapp-agendas-ecwid.jpg`.
- Guía solo último pedido: `08-guia-solo-ultimo-2203.jpg`
  (Drive https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk).
- Reclamo con contexto: `09-reclamo-contexto-2204.jpg`
  (Drive https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk).
- Respaldo/restauración OK: `12-respaldo-restauracion-ok-2221.png` (en el repo,
  `docs/evidencia/`; Drive https://drive.google.com/file/d/1pIr9i109yjCtgHxxNs-O7_rEj_m2Htsj/view?usp=drivesdk).
- Diagrama de arranque y túnel fijo (corregido el 13 de diciembre de 2026, incrustado en la sección 15): [`diagramas/diagrama-arranque-tunel-fijo.png`](../../diagramas/diagrama-arranque-tunel-fijo.png)
  (en el repo, junto al [manual de arranque diario](MANUAL-ARRANQUE-DIARIO-VOCERO.md)).
