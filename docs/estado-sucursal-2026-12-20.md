# Estado Vocero/Maki en sucursal — 20 de diciembre de 2026

Estado vigente al cierre del 20 dic 2026. Complementa y actualiza
`estado-sucursal-2026-12-19.md` (migración 18 dic, token Ecwid correcto,
358 productos en caché, WhatsApp contestando bien, media escribible,
respaldo 20:30 con restauración OK, followup de un empujón a las 4 h).
Sin secretos: ningún valor de token, llave o contraseña se registra aquí.

## 1. Arranque automático: falló en la mañana real y quedó corregido y probado

- **20 dic 2026, mañana:** Yo reporté «no se inicio vocero» en la PC de
  sucursal. Causa verificada: el `.bat` de Startup apuntaba a una ruta
  equivocada de Docker Desktop. Ruta real en sucursal:
  `%LOCALAPPDATA%\Programs\DockerDesktop\Docker Desktop.exe`.
- Yo abrí Docker manualmente; Docker Engine corriendo y contenedores
  de Vocero en verde.
- Corrector v1 aplicado el 20 dic (~14:25 CST). Yo reinicié la PC y a
  las ~14:30 CST Chrome abrió en la Bandeja de
  `https://vocero.makeupstoremx.com/inbox`: **arranque probado tras
  reinicio** (Docker → Vocero → Bandeja en Chrome).
- Corrector v2 aplicado el 20 dic (~14:35 CST): espera a que el motor de
  Docker responda de verdad (hasta 5 min, en lugar de espera fija de 60 s),
  reintenta levantar Vocero, espera a que Vocero responda, abre Chrome en
  la Bandeja y deja bitácora con hora en
  `Documentos\VoceroBackups\inicio-vocero.log`. La siguiente prueba real
  es el próximo encendido en frío.
- Pendiente menor sin confirmar: desactivar «Open Docker Dashboard when
  Docker Desktop starts» en Docker Desktop (Settings > General) para que
  Docker inicie minimizado; en captura del 20 dic seguía activado.
- Para evidencia EC1836 registrar esta secuencia real (fallo → causa →
  corrección → prueba), no una narrativa limpia.

## 2. Reglas de pedidos por WhatsApp de Maki (configuradas y verificadas)

Definidas por mí el 20 dic 2026 y guardadas en Vocero, Agente de IA →
Comportamiento (Instrucciones y Reglas de escalado), con «Guardado ✓» y
verificación tras recargar la página (~14:46–14:47 CST):

- **Pedido mínimo por WhatsApp: $500 MXN. Sin anticipo.**
- **Flujo obligatorio:** 1) el cliente manda su pedido; Maki lo elabora
  (productos y cantidades) sin confirmar existencia todavía; 2) Maki pasa
  el pedido elaborado a una persona del equipo para verificar existencia;
  3) solo cuando la persona confirma la existencia y el pedido queda
  confirmado, Maki cierra la venta y manda los datos de pago. **Nunca
  datos de pago antes de la confirmación humana.**
- **Cliente local (Tehuacán o la región):** derivar a sucursal, Calle 5
  Norte 112 C, Col. Centro, Tehuacán, Puebla.
- **Cliente foráneo:** darle el enlace de la tienda en línea
  (makeupstoremx.com) para que pida ahí; si no quiere pedir ahí, pedirle
  **foto de cada producto y la cantidad**, Maki arma el pedido y espera la
  confirmación humana de existencia antes de cerrar o mandar datos de
  pago.
- No inventar existencia ni precios: consultar Ecwid antes de afirmar
  disponibilidad, precio o cualquier dato de producto/pedido.
- Regla de escalado equivalente: todo pedido elaborado por Maki pasa a una
  persona para verificar existencia; no cerrar ni mandar datos de pago
  hasta su confirmación, incluido el caso foráneo foto/cantidad.

## 3. Rastreo de pedidos Ecwid/Estafeta instalado en sucursal

Servicio nuevo `rastreo-pedidos/` en este repo (`server.js`, `lib.js`,
`Dockerfile`, `.env.example`, `docker-compose.rastreo.yml`,
`INSTALAR-RASTREO.bat`, `README.md`, pruebas). Pruebas locales del parche:
`npm test` 4/4 y `node --check` OK. ZIP entregado el 20 dic:
`vocero-rastreo-estafeta-2026-12-20.zip`.

Cómo trabaja:

- Cada 5 minutos lee pedidos Ecwid actualizados y detecta cambios de
  pago, envío y guía; deduplica con estado persistente en volumen Docker.
- **Primera corrida = línea base, sin avisar pedidos viejos.**
- Al enviarse un pedido guarda la guía y manda WhatsApp con guía y enlace
  oficial de rastreo Estafeta.
- Mensajes deterministas: Groq/Nea no inventa estatus; Vocero detecta y
  manda, el modelo solo redactaría texto si se le pide.
- Usa los contratos reales del repo: Ecwid v3 y CRM `/api/bot/context`,
  `/api/bot/messages`, `/api/bot/handoff`.
- Los tokens se copiaron localmente en sucursal desde `C:\Vocero\.env` a
  `C:\Vocero\rastreo-pedidos\.env` con script, sin mostrarlos en la
  instalación (mapeo `BOT_API_KEY` → `CRM_BOT_API_KEY`; `CRM_BASE_URL`
  interno `http://app:3000`). Valores no registrados aquí.

Instalación y prueba reales del 20 dic 2026:

- Extraído en `C:\Vocero` e instalado con `INSTALAR-RASTREO.bat`. Log
  (~15:03–15:05 CST): `rastreo-pedidos arriba notify=false poll=300s
  tracking=7200s`; **«Ecwid: 12 pedidos revisados (línea base, sin avisos
  viejos)»**; «Rastreo Estafeta: sin ESTAFETA_TRACKING_URL, solo se manda
  enlace oficial al enviarse».
- **Prueba DRY-RUN con pedido real:** Yo marqué como pagado el pedido
  Ecwid **12312** (Mayra Guadalupe Ramírez Cobian, $4,103 MXN) ~15:12 CST.
  El servicio detectó el cambio y generó en log el aviso en modo prueba:
  «DRY-RUN aviso 12312 … Pago: pagado. Te avisaremos por este WhatsApp
  cuando cambie el estatus.» No se envió mensaje (notify=false).
- Verificación en Bandeja de Vocero (~15:13 CST): **no existe conversación
  con esa clienta** en el número del agente (solo 2 conversaciones, ninguna de
  ese día). Sin conversación/ventana de 24 h, el aviso proactivo exige
  plantilla aprobada (ver §4).
- **Activación real ~15:15 CST:** contenedor recreado y log verificado
  `rastreo-pedidos arriba notify=true`. El aviso de ese pedido ya quedó
  consumido en DRY-RUN (no se reenvía); el siguiente cambio de estatus
  intentará WhatsApp real si hay conversación/ventana o plantilla.
  No manda a todos: la línea base de 12 pedidos ya quedó registrada y
  solo avisa cambios nuevos.

Límites honestos del rastreo hoy:

1. **Consulta automática de rastreo Estafeta/FedEx aún no activa:**
   requiere credenciales PullTracking de Estafeta o de un agregador (y
   credenciales FedEx si se quiere ese carrier). El adaptador configurable
   está incluido (`ESTAFETA_TRACKING_URL` y afines en `.env`); sin
   credenciales, al enviarse se manda guía + enlace oficial, pero no hay
   eventos periódicos de paquetería (en tránsito, en reparto, entregado,
   incidencia). Diseño acordado: consultar guía cada 2 h, comparar con el
   último estatus guardado y avisar solo si cambió; incidencia → humano.
2. **WhatsApp proactivo fuera de ventana 24 h o sin conversación** exige
   plantilla aprobada y un endpoint de envío de plantilla; sin eso el
   servicio deja pendiente humano/handoff, no finge el envío.
3. Al reiniciar la PC, el arranque debe levantar también
   `rastreo-pedidos` (compose con `docker-compose.yml` +
   `docker-compose.rastreo.yml`); verificar en el próximo encendido en
   frío junto con la bitácora de inicio.

## 4. Plantilla de WhatsApp creada y en revisión Meta

- 20 dic 2026 (~15:16–15:18 CST), en Vocero Configuración → Plantillas:
  **`aviso_pedido_makeupstore`**, categoría **Utilidad**, idioma Español
  (México). Texto: «Hola {{1}}, te escribimos de MakeUpStore sobre tu
  pedido {{2}}. Estado: {{3}}. Te avisaremos por este WhatsApp cuando
  cambie.» Ejemplos de variables completados (Ana, #1234, enviado).
- Estado al cierre del 20 dic: **«En revisión»** en Meta (suele tardar de
  minutos a 24 h). No se envió ningún mensaje a clientes.
- Pendiente tras aprobación: conectar el envío de plantilla al servicio
  de rastreo para avisos fuera de ventana y probar con un cambio real.
- La plantilla de promo de envío del fin de semana puede reutilizarse
  como plantilla de **marketing** para otras promos cambiando promo,
  vigencia y enlace (con opt-in y control de frecuencia; nunca disfrazar
  promoción como utilidad).

## 5. Plantillas y límites documentados para EC1836/FUNDES

- Nuevo documento: `docs/plantillas-whatsapp-limites-2026-12-20.md`
  (262 líneas, sin secretos, fuentes oficiales Meta/Groq citadas con URL
  y fecha de consulta 20 dic 2026).
- Contiene 11 plantillas propuestas (aviso general ya creado/en revisión,
  pagado, enviado/guía, en reparto, entregado, incidencia, carrito,
  recompra, apartado local, aviso de llegada solicitado, recordatorio de
  recogida) con categoría utilidad/marketing, variables y ejemplos.
- Ventana de servicio de 24 h: dentro, mensaje libre de servicio; fuera,
  solo plantilla aprobada; la plantilla no abre ventana, la respuesta sí.
- Límites Meta documentados: niveles de portafolio 250 → 2,000 → 10,000
  → 100,000 → ilimitado usuarias únicas fuera de ventana/24 h móviles;
  throughput 80 msg/s; límite por pareja ~1/6 s; límite marketing por
  usuaria y calidad/pausa de plantillas.
- Yo tomo mis costos México solo como referencia sin verificar: marketing $0.7298 MXN,
  utilidad/autenticación $0.1565 MXN, servicio $0.1565 MXN tras 1,000. Yo no leí la tabla oficial completa ni comprobé esas cifras; mi fuente consultada el 21 de diciembre de 2026 es Meta, https://developers.facebook.com/docs/whatsapp/pricing.
  gratis/mes/número, con ejemplos. IVA/CFDI no verificado.
- Groq `qwen/qwen3.8-27b`: contexto 131,072, salida máx. 16,384; tabla
  pública base 10 RPM, 100 RPD, 8K TPM, 200K TPD, con advertencia de
  verificar límites exactos de la organización en consola. Observación
  operativa del 19 dic (~5,869 tokens/turno, límite reportado 7,000
  tokens de entrada/minuto y 429) marcada como no oficial hasta
  contrastarla. Consecuencia: contexto corto y pedidos sin LLM cuando se
  pueda; pagar solo si sigue tronando por volumen real.
- Nota honesta del documento: Meta devolvió 403 al lector automatizado;
  reglas/tarifas contrastadas con fuentes recientes que citan las páginas
  oficiales. Falta verificar nivel real del portafolio/calidad en
  WhatsApp Manager y límites exactos en Groq antes de afirmarlos como
  estado de la cuenta.

## 6. Difusión del nuevo número del agente (20 dic 2026)

- Yo ordené agregar el número de Vocero **33 4942 9617** en las
  publicaciones de MakeUpStore desde el 20 dic 2026, además de sucursal
  238 147 1590 y tienda en línea 238 384 7792.
- **Reel caja registradora de juguete rosa con accesorios, $169 MXN**
  (precio confirmado por mí): publicado y verificado en vivo en la
  fan page Make Up Store (como página, no perfil personal):
  https://www.facebook.com/reel/3209185495938010 — texto con emoji por
  bloque, los tres WhatsApp (incluido Vocero), dirección completa,
  enlace makeupstoremx.com, hashtags y pregunta de cierre.
- Compartido como página, espaciado, en 5 grupos locales existentes:
  2 publicados (Compras y ventas Tehuacan; Ventas en todo Tehuacán) y
  3 pendientes de aprobación de administradores (compro vendo cambio
  altepexi ajalpan tehuacan zinacatepec; Liquidaciones TEHUACÁN Puebla;
  ventas San José Miahuatlán, Coxcatlán, Zinacatepec, Ajalpan, Altepexi
  y Tehuacán), sin enlace público entregado por Facebook.
- **Imagen y texto del nuevo WhatsApp con agente de IA** generados el
  20 dic (MakeUpStore México, «¡NUEVO WHATSAPP!», 33 4942 9617,
  precios/productos/pedidos, dirección completa) y **enviados por Gmail
  a Valeria Mendiola Cortes** con asunto «Nuevo WhatsApp MakeUpStore
  33 4942 9617», imagen adjunta y texto listo para compartir en grupos de
  WhatsApp, tras confirmación expresa mía.

## 7. Seguridad: exposición en captura y rotación pendiente

- El 20 dic 2026 una captura de la PC de sucursal mostró valores de
  secretos del `.env` de Vocero al diagnosticar nombres de variables. Los
  valores **no se reproducen ni se registran** en este repo, chat de
  trabajo ni memoria.
- Pendiente: **rotar los secretos expuestos** (incluido el token Ecwid ya
  pendiente de rotación desde el 18 dic) y actualizarlos en Vocero y en
  `rastreo-pedidos` con script local sin mostrarlos, reiniciando
  contenedores y verificando Ecwid/Nea/rastreo después.
- Regla reforzada: para diagnosticar `.env` se listan solo nombres de
  variables, nunca valores ni capturas con valores.

## 8. Pendiente (no realizado, no inventar)

- Aprobación Meta de `aviso_pedido_makeupstore` y conexión del envío de
  plantilla al rastreo; prueba real de aviso fuera de ventana.
- Credenciales de rastreo Estafeta (PullTracking/agregador) y FedEx para
  eventos periódicos de paquetería; hoy solo guía + enlace al enviarse.
- Siguiente cambio de estatus Ecwid con `notify=true` y conversación/
  ventana abierta, para verificar el WhatsApp real de extremo a extremo.
- Próximo encendido en frío: arranque v2 + Docker minimizado + servicio
  de rastreo arriba; revisar `inicio-vocero.log`.
- Confirmación clara de la prueba «qué pedí / qué artículos pedí» tras el
  parche de artículos del 19 dic (Nea debe listar artículos, no repetir
  solo la guía).
- Capacitación con Valeria Mendiola Cortes, dueña y administradora, y Patricia
  Morales, encargada de sucursal con fecha, hora, asistentes y evidencia reales.
  No retroceder fechas.
- Rotación de secretos expuestos (18 y 20 dic) y copia externa semanal
  del respaldo (USB/nube).
- Pruebas C-01 a C-10, medición Elemento 4 y costo Groq medido.
- Reducir contexto/tokens por turno y evitar reintentos que quemen cuota
  Groq.

## Notas operativas

- PC sucursal DESKTOP-6PKPM9L, Windows 10 22H2 x64, sin unidad D:;
  PowerShell viejo truena: usar CMD y `pwsh`. No reinstalar Vocero:
  corregir en sitio. Acceso por dominio `vocero.makeupstoremx.com`, no
  `localhost`.
- Compose de rastreo en sucursal quedó en raíz `C:\Vocero`
  (`docker-compose.rastreo.yml`), no dentro de `rastreo-pedidos\`; el
  `.env` del servicio sí vive en `C:\Vocero\rastreo-pedidos\.env`.
- Números: agente/Vocero 33 4942 9617; sucursal 238 147 1590; tienda en
  línea 238 384 7792. No migrar sucursal ni tienda al agente.
- Manuales de cliente no nombran EC1836/FUNDES/certificación; este
  documento es interno del proyecto.


## 9. Identidad pública Maki y funciones autorizadas

- El 20 de diciembre de 2026 decidí que el agente se presente como **Maki, asistente virtual de MakeUpStore**. El nombre nace de **Ma**keUpStore y representa belleza, cercanía y atención. Ya no se presenta como Nea ante las clientas y los clientes; «Nea» puede permanecer solo como nombre interno histórico del componente técnico.
- Configuré y verifiqué en Vocero, en Agente de IA → Comportamiento, el nombre, el saludo y las instrucciones de Maki.
- Maki puede enviar aviso de llegada solo cuando la clienta o el cliente lo haya solicitado, ofrecer paquetes y productos complementarios, sugerir recompra, dar seguimiento a un carrito abandonado y dar seguimiento al envío de un pedido.
- Maki no hace ni ofrece apartados.
- Antes de afirmar producto, precio, existencia, pedido o guía, Maki debe verificar la información en Ecwid y no inventar datos.

## 10. Elemento 1, diagrama, PDF y Drive emparejados

- Corregí el Elemento 1 en ec-builder en primera persona, con redacción profesional, acentos correctos y sin notas internas.
- Registré como colaboradores a Valeria Mendiola Cortes, dueña y administradora; Patricia Morales, encargada de sucursal; y Alexis Mendiola Cortes, encargado de bodega y envíos.
- Cerré 1.1-B con la sesión del 23 de noviembre de 2026 a las 11:00 en la sucursal; 1.2-C con disposición alta al cambio; 1.3-D con el diagrama de arquitectura actualizado; y 1.3-G con costos de instalación y operación, tarifas de Meta para México y Groq según consumo de tokens.
- El Elemento 1 quedó **20/20** y el avance interno total en **44/84**.
- Inserté el diagrama Archify en 1.3-D, descargué el PDF completo del proyecto y subí el diagrama y el PDF como archivos nuevos a la carpeta de Drive «EC1836 - Entrega puntos 1 al 3 - MakeUpStore», sin borrar ni sustituir la propuesta firmada.
- El diagrama del 20 de diciembre en `diagramas/diagrama-1.3-arquitectura-maki-2026-12-20.jpg` quedó histórico el 21 de diciembre de 2026; mi diagrama vigente es `diagramas/diagrama-arquitectura-maki-tecnico-2026-12-21.svg`, solo «Maki», con PostgreSQL, flecha punteada a Estafeta y leyenda de pasos 1 a 8.
