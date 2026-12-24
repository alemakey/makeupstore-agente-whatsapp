# Registro en Meta y número nuevo de WhatsApp — Guía para el viernes 27 nov 2026

Preparada la noche del 26 nov 2026. Fuentes al final.

> **ESTADO AL 11 DIC 2026: LO QUE REALMENTE PASÓ ES DISTINTO A ESTA GUÍA.**
>
> - **NO se registró ningún número nuevo.** Yo decidí el 2 dic usar el número EXISTENTE
>   de MakeUpStore **+52 1 33 4942 9617** (WABA 1251991209669039, Phone Number ID
>   739881572531384, conectado, calidad alta, cuenta aprobada, negocio verificado). El
>   número que se había elegido antes para el demo ya NO se necesita. Los números 2383847792
>   y 2381471590 NO se migran.
> - **Token:** el usuario del sistema «Makeupstore Vocero» se creó con permisos
>   whatsapp_business_messaging + whatsapp_business_management. La solicitud de token
>   28687892550885046 fue APROBADA por mí mismo el 2 dic 15:47; el token se pegó en
>   Vocero 16:35 y es válido para 33 4942 9617. **El token solo se muestra una vez: nunca
>   va por chat, correo ni captura.**
> - **App conectada (CORREGIDO):** la nota del 2 dic decía que la app MakeUpStore
>   (2643576359451450) se había conectado a la WABA el 2 dic 17:09, pero eso no era así:
>   la app seguía sin activos conectados. **La conexión real se completó el 10 dic 00:11–00:15**
>   en Developers (WhatsApp > API Setup): «Generar token de acceso» → inicio de sesión con
>   Facebook para empresas → «Editar configuración» con solo la cuenta MakeUpStore marcada
>   → continuar con mi cuenta → permisos «Administrar tus cuentas de WhatsApp» y
>   «Administrar y acceder a conversaciones en WhatsApp» → Facebook confirmó la conexión de mi cuenta a MakeUpStore. API Setup ahora muestra el selector «De» con +52 13349429617
>   y Phone ID 739881572531384.
> - **Webhook:** el botón «Registrar en Meta» de Vocero falló dos veces (la app no tenía
>   permisos sobre la WABA). Se registró a mano en Developers el 2 dic 17:16–17:18 con el
>   túnel rápido de ese día (Meta lo verificó sin error; campo `messages` suscrito, v27.0).
>   **Re-verificado el 9 dic 23:14–23:17** con el túnel nuevo
>   una URL de túnel rápido de esa fecha, hoy histórica/obsoleta (ver
>   `docs/tunel-estado-2026-12-09.md`).
> - **Prueba real:** falló el 9 dic ~23:27 porque el mensaje no llegó. El diagnóstico posterior encontró que ninguna app estaba suscrita a la WABA y no existía `override_callback_uri`; no era un override viejo de Brevo. El 11 dic se corrigieron permisos/acceso y se hizo la suscripción manual con override al túnel rápido; desde las 17:28 los mensajes llegan a la bandeja. **(Histórico 11 dic, supersedido: Nea responde desde el 12 dic, puente Ecwid desplegado en solo lectura y túnel fijo activo desde el 13 dic ~09:47 CST con webhook registrado en Meta.)** Ver `docs/pruebas-y-evidencia-incidentes.md`.
> - **Pendiente de Meta (sin resolver):** alerta «Método de pago no vinculado o no apto en 2
>   de tus cuentas» en API Setup. No está verificado si bloquea la respuesta del agente
>   dentro de una conversación iniciada por el usuario. No se agregó ningún método de pago.
> - **Tech Provider: APLAZADO** por mí hasta después de la entrega de evidencias del 17 ene 2027.
> - El resto de esta guía se conserva como referencia (costos, límites, qué no hacer).

## Lo primero: son DOS trámites, y solo uno urge para el demo del 3 de diciembre

**1. Dar de alta la cuenta de WhatsApp Business de MakeUpStore y registrar el número nuevo (URGENTE, para mañana).**
Es lo que hace falta para que el agente funcione en vivo el 3 de diciembre. Se hace por Embedded Signup y queda en 10–15 minutos. Sin verificación de empresa se pueden mandar mensajes hasta a 250 clientes distintos por día, que sobra para el demo y para la tienda.

**2. Darse de alta como Meta Tech Provider (PARA DESPUÉS, no bloquea el demo).**
Es lo que permite dar de alta a OTROS negocios como clientes más adelante. Pide verificación de empresa de Meta, que según Meta puede tardar de 10 minutos a 14 días hábiles (lo típico es 1–10 días hábiles). Conviene empezarla mañana también, porque es lo más lento, pero el demo del 3 de diciembre NO la necesita.

## Trámite 1 — Mañana: cuenta de WhatsApp y número nuevo

### Qué tener a la mano antes de empezar
- Sesión de Facebook como Alemakey, con la app de autenticación a la mano (los códigos duran ~30 segundos).
- El número libre elegido (tiene que ser un número que NO esté en WhatsApp; los candidatos son los de Bromovil). La línea tiene que estar activa para recibir el SMS o la llamada con el código de 6 dígitos.
- Una tarjeta Visa o Mastercard para la facturación de Meta (Meta cobra por mensaje, el registro es gratis).
- El nombre que se va a mostrar en WhatsApp: MakeUpStore (Meta lo revisa; tarda de inmediato a 24 horas).
- Acceso de control total al portafolio comercial Make Up Store (ya lo tienes).

### Pasos
1. Antes de empezar, verificar que el número elegido NO está en WhatsApp: mandarle un mensaje desde otro teléfono; si dice que el número no está en WhatsApp, es nuevo.
2. Entrar a Meta for Developers (developers.facebook.com) con la cuenta de Alemakey y crear una app de tipo **Business**; o entrar a WhatsApp Manager desde business.facebook.com.
3. Agregar el producto **WhatsApp** a la app.
4. En WhatsApp > API Setup (o en WhatsApp Manager), crear la cuenta de WhatsApp Business (WABA) nueva en el portafolio Make Up Store.
5. Agregar el número nuevo. El número NO debe estar en ningún WhatsApp (ni personal ni Business).
6. Verificar el número con el código de 6 dígitos que llega por SMS o llamada.
7. Registrar el número con un PIN de 6 dígitos (elegirlo antes). Ojo: máximo 10 intentos de registro por número en 72 horas; al onceavo se bloquea 72 horas. Si algo falla, revisar el error antes de reintentar.
8. Guardar los datos que da Meta: **ID de la cuenta (WABA ID), ID del número (Phone Number ID) y el token de acceso** (primero uno temporal; luego se saca el permanente con un usuario del sistema, porque el temporal dura 24 horas y el agente se caería al día siguiente).
9. Agregar el **método de pago** en la cuenta de mensajería (WABA); sin facturación los mensajes no salen.
10. En la app, configurar el webhook de Vocero (la URL de Railway + el token de verificación) y suscribirse a los eventos de mensajes.
11. Crear al menos una **plantilla utility** en WhatsApp Manager (por ejemplo, seguimiento de pedido enviado); la aprobación tarda de minutos a 24 horas.
12. En Vocero (Railway), actualizar las variables con el token, el Phone Number ID y el WABA ID, redesplegar y probar mandando un mensaje al número nuevo.

### Qué NO hacer
- No registrar el número nuevo primero en la app de WhatsApp del teléfono: si queda en la app, Meta no lo deja registrar en la API y hay que borrarlo.
- No usar los números de la tienda (2383847792) ni de la sucursal (2381471590): la decisión es número nuevo.
- No esperar la verificación de empresa para probar: el límite de 250 clientes por día alcanza para el demo.
- No registrar el número en el portafolio equivocado: el número queda atado al portafolio donde se registró y no se puede mover a otro después. Para el demo va en Make Up Store.
- No usar el token temporal en producción (dura 24 horas).
- No hacer el flujo de Embedded Signup a medias: la sesión expira tras 60 minutos de inactividad y hay que reiniciar.

## Trámite 2 — Tech Provider (empezar mañana, sin prisa)

1. Ser desarrollador de Meta (developers.facebook.com) y tener la app Business con el producto WhatsApp.
2. Activar la autenticación en dos pasos (2FA) en el portafolio.
3. Completar la **verificación de empresa** en Meta Business Suite > Centro de seguridad: piden documentos que prueben que la empresa existe y que quien la representa está autorizado (código al teléfono o correo de la empresa, o verificación del dominio). Ojo: el portafolio Make Up Store está a nombre legal de Valeria Mendiola Cortes, así que los documentos serían los de ella.
4. **Decisión que falta: ¿bajo qué persona o empresa será Tech Provider?** Si el proveedor es mi consultoría («Víctor Martínez Reyna — Consultor de IA»), conviene un portafolio propio a mi nombre y verificarlo con mis documentos (persona física con actividad empresarial: RFC/constancia de situación fiscal, INE, comprobante de domicilio). Para el demo esto no importa; para el trámite de Tech Provider sí, y hay que decidirlo antes de verificar.
5. En la app: WhatsApp > Quickstart > **Become a Tech Provider** > Start onboarding > aceptar términos > elegir **Independent Tech Provider** (o con un Solution Partner).
6. Pasar la revisión de la app (App Review): piden acceso avanzado a dos permisos (`whatsapp_business_messaging` y `whatsapp_business_management`) y dos videos de demostración (un mensaje enviado desde su app y una plantilla creada en WhatsApp Manager). La decisión tarda en promedio ~24 horas y puede llegar a una semana.
7. Configurar Embedded Signup en la app para dar de alta a clientes después.

La verificación es lo que tarda (10 min a 14 días hábiles). Si se empieza mañana 27 nov, en el peor caso cae ~17 dic; no afecta el demo del 3 dic ni la evaluación de enero.

## Costos (México, referencia sin verificar; antes de impuestos; Meta factura en MXN)

Referencia sin verificar: yo no comprobé mis cifras contra la tabla oficial de Meta. Yo tomo las tarifas de abajo solo como referencia sin verificar, no como tarifas vigentes comprobadas.

- Registro, app, WABA y número: gratis.
- Plantillas de marketing: **MX$0.7298** por mensaje entregado.
- Plantillas utility y autenticación: **MX$0.1565** por mensaje entregado.
- Respuestas dentro de la ventana de 24 h (service): **1,000 gratis al mes por número**; desde el mensaje 1,001, MX$0.1565.
- Los mensajes que el cliente envía al negocio son gratis. Se cobra por mensaje entregado, no por conversación.

## Si algo se atora mañana
- El código no llega: revisar que la línea Bromovil esté activa y pueda recibir SMS; probar con llamada de voz.
- "El número ya está en WhatsApp": ese número no sirve, hay que usar otro de los libres.
- La verificación de empresa se queda en revisión: es normal, puede tardar días; el demo no la necesita.

## Fuentes (consultadas 26 nov 2026)
- Twilio, WhatsApp Tech Provider program integration guide — https://www.twilio.com/docs/whatsapp/isv/tech-provider-program/integration-guide
- Plivo, Tech Provider Integration — https://www.plivo.com/docs/messaging/concepts/whatsapp/resellers
- Telnyx, WhatsApp Embedded Signup — https://developers.telnyx.com/docs/messaging/whatsapp/embedded-signup
- Vonage, WhatsApp Business API Embedded Sign-Up — https://api.support.vonage.com/hc/en-us/articles/31055547542044
- 360Dialog, Meta Business Verification: Step-by-Step Guide — https://360dialog.com/blog/how-to-get-whatsapp-green-tick-verification/
- Varta, Meta business verification for WhatsApp — https://www.vartaapi.com/guides/whatsapp-business-verification/
- MyOperator, How long is WhatsApp API approval? — https://support.myoperator.com/portal/en/kb/articles/how-long-is-whatsapp-api-approval
