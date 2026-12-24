# Plantillas de WhatsApp y límites del agente — MakeUpStore
> **Corrección vigente del 20 de diciembre de 2026:** Maki no hace ni ofrece apartados. La plantilla de apartado local incluida en este documento es una propuesta descartada y no debe implementarse ni presentarse como función vigente.


**Proyecto:** agente de WhatsApp de MakeUpStore (Vocero/Nea), evidencia EC1836/FUNDES.
**Fecha de consulta de fuentes:** 20 de diciembre de 2026.
**Alcance:** plantillas útiles para tienda en línea y sucursal, reglas de la ventana de 24 horas, límites y calidad de WhatsApp Business Platform, costos para México y límites relevantes de Groq. No contiene secretos, tokens ni datos de clientes.

> Nota de verificación: el lector automatizado recibió HTTP 403 al abrir directamente varias páginas de Meta for Developers el 20 de diciembre de 2026. Las URL oficiales se citan al final y las cifras/reglas se contrastaron con publicaciones recientes que declaran haberlas leído de esas páginas oficiales entre noviembre y diciembre de 2026. Antes de presupuestar una campaña o afirmar un límite de la cuenta, debe verificarse el valor vigente en WhatsApp Manager y en la tarjeta de tarifas de Meta. Los límites exactos de Groq de la organización deben verificarse en su consola; la tabla pública no sustituye ese dato.

## 1. Regla principal: ventana de servicio de 24 horas

- Cuando una clienta escribe o llama al número de WhatsApp Business Platform, se abre una **ventana de servicio al cliente de 24 horas** entre esa clienta y ese número.
- Cada nuevo mensaje o llamada de la clienta reinicia el conteo a 24 horas.
- Dentro de la ventana, Nea o una persona pueden responder con mensajes libres: texto, imagen, documento, botones o listas. Esos mensajes no plantilla se clasifican como **servicio**.
- Fuera de la ventana, solo se pueden enviar **plantillas aprobadas por Meta**. Un mensaje libre fuera de ventana falla; la documentación y guías recientes identifican el error 131047 para ese caso.
- Enviar una plantilla no abre la ventana: la abre la respuesta de la clienta.
- La ventana es por clienta y por número de la empresa. Que una clienta haya escrito a otro número de MakeUpStore no abre automáticamente la ventana en el número del agente.
- Debe existir consentimiento/opt-in para iniciar mensajes, especialmente promocionales. La plantilla aprobada no sustituye el consentimiento.

### Consecuencia operativa para Nea

1. Si la ventana está abierta, responder con mensaje libre de servicio, breve y completo, en lugar de gastar una plantilla de utilidad, salvo que se necesite el formato aprobado.
2. Si la ventana está cerrada y hay un hecho transaccional real —pago, envío, guía, entrega, incidencia o apartado confirmado— usar plantilla de **utilidad**.
3. Si el objetivo es vender, recuperar un carrito, reactivar o anunciar una llegada general, usar plantilla de **marketing**, con opt-in y control de frecuencia.
4. Nunca disfrazar promoción como utilidad: Meta puede aprobarla como marketing o recategorizarla después, con el costo y límites de marketing.

## 2. Categorías de plantilla

Meta maneja tres categorías de plantilla:

| Categoría | Uso correcto | No usar para |
|---|---|---|
| **Utilidad** | Mensaje no promocional, específico de la clienta y derivado de una acción o solicitud suya: confirmación de pedido, pago, envío, guía, entrega, incidencia, apartado solicitado o aviso de llegada solicitado. | Ofertas, cupones, recomendaciones de compra, venta cruzada o reactivación. |
| **Marketing** | Promociones, novedades, carrito abandonado, recompra, reactivación, llegada de producto anunciada en general y mensajes mixtos o poco claros. | Avisos transaccionales puros, porque cuesta más y tiene límites por usuaria. |
| **Autenticación** | Códigos de un solo uso con el formato de Meta. | Avisos de pedido o promociones. MakeUpStore no necesita esta categoría para el flujo actual. |

Meta decide la categoría final según el contenido. Desde el 9 de abril de 2025, una plantilla enviada como utilidad que Meta considera marketing puede aprobarse directamente como marketing. También puede recategorizar plantillas ya aprobadas. La revisión de una plantilla puede tardar hasta 24 horas.

## 3. Plantillas recomendadas para MakeUpStore

Idioma sugerido: **Español (México)**, `es_MX`. Los nombres deben ir en minúsculas, números y guiones bajos. Las variables se numeran en orden y cada una necesita ejemplo al crear la plantilla. No incluir datos de pago, contraseñas ni información sensible en variables.

### 3.1 Ya creada: aviso general de pedido

- **Nombre:** `aviso_pedido_makeupstore`
- **Categoría:** Utilidad.
- **Estado registrado el 20 de diciembre de 2026:** en revisión de Meta.
- **Texto:** “Hola {{1}}, te escribimos de MakeUpStore sobre tu pedido {{2}}. Estado: {{3}}. Te avisaremos por este WhatsApp cuando cambie.”
- **Variables y ejemplos:** `{{1}}` = Ana; `{{2}}` = #1234; `{{3}}` = enviado.
- **Uso:** respaldo genérico mientras se aprueban plantillas específicas. No agregar promoción, porque perdería el carácter de utilidad.

### 3.2 Pedido pagado

- **Nombre:** `pedido_pagado_makeupstore`
- **Categoría:** Utilidad.
- **Texto:** “Hola {{1}}, confirmamos el pago de tu pedido {{2}} por {{3}}. Te avisaremos por este WhatsApp cuando sea enviado.”
- **Variables:** nombre; número de pedido; total pagado.
- **Ejemplo:** Ana; #1234; $850 MXN.
- **Disparador:** cambio verificado a pagado en Ecwid. No enviar por una captura o promesa de pago sin confirmación operativa.

### 3.3 Pedido enviado con guía

- **Nombre:** `pedido_enviado_guia_makeupstore`
- **Categoría:** Utilidad.
- **Texto:** “Hola {{1}}, tu pedido {{2}} ya fue enviado por {{3}}. Tu guía es {{4}}. Puedes rastrearla aquí: {{5}}.”
- **Variables:** nombre; pedido; paquetería; guía; enlace oficial de rastreo.
- **Ejemplo:** Ana; #1234; Estafeta; 1234567890; enlace de rastreo de la paquetería.
- **Disparador:** pedido marcado enviado y guía registrada. No inventar guía ni enlace.

### 3.4 En reparto

- **Nombre:** `pedido_en_reparto_makeupstore`
- **Categoría:** Utilidad.
- **Texto:** “Hola {{1}}, tu pedido {{2}} está en reparto con {{3}}. Guía: {{4}}. Por favor mantente atenta a la entrega.”
- **Variables:** nombre; pedido; paquetería; guía.
- **Ejemplo:** Ana; #1234; FedEx; 1234567890.
- **Disparador:** cambio real de rastreo a en reparto/salió a entrega. Deduplicar para no repetir el mismo estado.

### 3.5 Entregado

- **Nombre:** `pedido_entregado_makeupstore`
- **Categoría:** Utilidad.
- **Texto:** “Hola {{1}}, tu pedido {{2}} aparece como entregado el {{3}}. Si no lo recibiste, respóndenos por este WhatsApp para revisarlo.”
- **Variables:** nombre; pedido; fecha/hora reportada por paquetería.
- **Ejemplo:** Ana; #1234; 20 de diciembre de 2026.
- **Disparador:** estado entregado de la paquetería. Si la clienta reporta no recepción, pasar a una persona; Nea no debe prometer reembolso o reenvío sin autorización.

### 3.6 Incidencia de envío

- **Nombre:** `incidencia_envio_makeupstore`
- **Categoría:** Utilidad.
- **Texto:** “Hola {{1}}, hay una actualización importante de tu pedido {{2}}: {{3}}. Una persona de MakeUpStore te ayudará por este WhatsApp.”
- **Variables:** nombre; pedido; descripción breve y verificada de la incidencia.
- **Ejemplo:** Ana; #1234; la paquetería reportó un intento de entrega no completado.
- **Disparador:** intento fallido, dirección incorrecta, retraso relevante, devolución o daño reportado. Debe crear tarea/handoff humano.

### 3.7 Carrito abandonado

- **Nombre:** `carrito_pendiente_makeupstore`
- **Categoría:** Marketing.
- **Texto:** “Hola {{1}}, dejaste productos en tu carrito de MakeUpStore por {{2}}. Si quieres retomarlo, entra aquí: {{3}}. Si necesitas ayuda, respóndenos por este WhatsApp.”
- **Variables:** nombre; total del carrito; enlace al carrito/tienda.
- **Ejemplo:** Ana; $650 MXN; enlace de la tienda.
- **Reglas:** solo con opt-in, frecuencia baja, exclusión de clientas con reclamos o pedidos pendientes problemáticos y opción clara de no recibir promociones. Aunque la clienta haya creado el carrito, Meta trata el recordatorio de compra como marketing.

### 3.8 Recompra o reactivación

- **Nombre:** `recompra_makeupstore`
- **Categoría:** Marketing.
- **Texto:** “Hola {{1}}, en MakeUpStore tenemos {{2}}. Precio: {{3}}. Puedes verlo aquí: {{4}}. Si ya no quieres recibir novedades, respóndenos y te damos de baja.”
- **Variables:** nombre; producto o beneficio concreto; precio confirmado; enlace.
- **Ejemplo:** Ana; medias afelpadas para temporada; $49 MXN; enlace del producto.
- **Reglas:** producto y precio reales, segmentación por interés/ubicación, opt-in y límite interno de frecuencia. No enviar a toda la base sin control de calidad.

### 3.9 Apartado local confirmado

- **Nombre:** `apartado_local_makeupstore`
- **Categoría:** Utilidad, si la clienta solicitó el apartado y una persona confirmó existencia.
- **Texto:** “Hola {{1}}, tu apartado {{2}} quedó confirmado en sucursal: {{3}}. Puedes recogerlo en Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla, hasta el {{4}}.”
- **Variables:** nombre; folio o referencia; producto/cantidad; fecha límite real.
- **Ejemplo:** Ana; A-123; 2 piezas del producto solicitado; 22 de diciembre de 2026.
- **Reglas:** no prometer apartado antes de verificación humana de existencia. Si se agrega una oferta para comprar más, pasa a marketing.

### 3.10 Aviso de llegada solicitado

- **Nombre:** `aviso_llegada_solicitado_makeupstore`
- **Categoría:** Utilidad solo si la clienta pidió expresamente que se le avisara de ese producto; si es anuncio general de restock, es **marketing**.
- **Texto:** “Hola {{1}}, ya llegó a MakeUpStore el producto que pediste que te avisáramos: {{2}}. Precio confirmado: {{3}}. Respóndenos si quieres que una persona verifique existencia para ti.”
- **Variables:** nombre; producto; precio confirmado.
- **Ejemplo:** Ana; producto solicitado; $99 MXN.
- **Reglas:** registrar fecha y origen de la solicitud. No afirmar existencia apartada sin verificación humana.

### 3.11 Recordatorio de recogida local

- **Nombre:** `recordatorio_recogida_makeupstore`
- **Categoría:** Utilidad.
- **Texto:** “Hola {{1}}, te recordamos que tu pedido/apartado {{2}} está listo para recoger en Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla. Horario de hoy: {{3}}.”
- **Variables:** nombre; referencia; horario confirmado.
- **Ejemplo:** Ana; A-123; 10:00 a 20:00.
- **Disparador:** pedido local listo y aún no recogido.

## 4. Límites de mensajería de WhatsApp Business Platform

### 4.1 Límite por portafolio de negocio

El límite de mensajería es el número máximo de **usuarias únicas** a las que la empresa puede entregar mensajes **fuera de una ventana de servicio** en un periodo móvil de 24 horas. No es un límite de mensajes totales ni de respuestas dentro de ventana.

Desde el 7 de octubre de 2025, el límite se asigna al **portafolio de negocio** y lo comparten todos los números del portafolio.

| Nivel | Usuarias únicas fuera de ventana / 24 h móviles | Cómo se alcanza |
|---|---:|---|
| Inicial | 250 | Portafolio nuevo. |
| 2K | 2,000 | Completar una ruta de escalamiento: verificar la empresa, verificación por socio/proveedor, o entregar 2,000 mensajes de plantilla de alta calidad a usuarias únicas fuera de ventana en 30 días móviles; Meta revisa calidad. |
| 10K | 10,000 | Escalamiento automático. |
| 100K | 100,000 | Escalamiento automático. |
| Ilimitado | Sin tope de usuarias únicas por este límite | Escalamiento automático. |

Para subir automáticamente después de 2,000, las fuentes recientes que citan a Meta indican dos condiciones: mensajes de alta calidad en números y plantillas, y haber usado al menos la mitad del límite vigente en los últimos 7 días. El aumento sería de un nivel dentro de aproximadamente 6 horas tras cumplir criterios.

**Importante para MakeUpStore:** no se debe afirmar en la evidencia cuál es el nivel actual sin leerlo en WhatsApp Manager > Herramientas de la cuenta > Límites de mensajería, o mediante el campo de API correspondiente. El nivel inicial general no prueba el nivel real del portafolio.

### 4.2 Velocidad y otros límites

- **Throughput Cloud API:** 80 mensajes por segundo por número registrado por defecto, contando tráfico entrante y saliente. Puede subir automáticamente a 1,000 mensajes por segundo solo en volúmenes muy altos, con portafolio ilimitado, 100,000 usuarias únicas fuera de ventana en 24 horas y calidad media o superior. Para MakeUpStore, el límite práctico no es la velocidad de Meta, sino calidad, consentimiento y capacidad humana/Groq.
- **Límite por pareja empresa-clienta:** aproximadamente 1 mensaje cada 6 segundos a la misma usuaria, con ráfagas cortas. Nea debe agrupar respuestas y no mandar muchos mensajes seguidos.
- **Límite de marketing por usuaria:** WhatsApp puede no entregar plantillas de marketing a una persona que ya recibió demasiados mensajes de marketing o interactúa poco; se reporta el error 131049. No reintentar de inmediato; esperar al menos 24 horas y revisar segmentación/frecuencia.
- **Pacing/calidad de plantilla:** plantillas nuevas o de menor calidad pueden retenerse parcialmente para evaluación. Una plantilla con calidad roja puede pausarse y, si se repite, deshabilitarse. Las guías recientes citan pausa de 3 horas la primera vez, 6 horas la segunda y deshabilitación a la tercera; verificar en WhatsApp Manager si ocurre.
- **Calidad del número y de la plantilla:** se basa en señales como bloqueos, reportes, silencios/archivos, lectura e interacción. Desde octubre de 2025, una caída de calidad del número ya no bajaría automáticamente el límite del portafolio, pero sí puede impedir escalar, pausar plantillas y generar restricciones si hay abuso o mala experiencia.

## 5. Costos Meta para México

Referencia sin verificar: yo no comprobé mis cifras contra la tabla oficial de Meta ni leí esa tabla completa. Yo dejo la tabla y los ejemplos de abajo solo como referencia sin verificar, no como tarifas vigentes comprobadas, y no afirmo exactitud hasta verificar la tabla oficial completa.

Tarifas de lista reportadas para números de México (referencia sin verificar: yo no comprobé mis cifras contra la tabla oficial de Meta):

| Tipo | Costo por mensaje entregado |
|---|---:|
| Plantilla de marketing (referencia sin verificar) | $0.7298 MXN (US$0.0397) |
| Plantilla de utilidad (referencia sin verificar) | $0.1565 MXN (US$0.0085) |
| Plantilla de autenticación (referencia sin verificar) | $0.1565 MXN (US$0.0085) |
| Servicio, después de 1,000 mensajes gratis al mes por número (referencia sin verificar) | $0.1565 MXN (US$0.0085) |

Reglas de costo relevantes:

- Cada número de empresa incluye **1,000 mensajes de servicio gratis por mes**; desde el 1,001 se cobra la tarifa de servicio. No se acumulan al mes siguiente.
- Desde el 1 de octubre de 2026, una plantilla de utilidad enviada dentro de la ventana también se cobra como utilidad; no consume los 1,000 mensajes de servicio gratis.
- Por eso, dentro de ventana conviene responder con mensaje libre de servicio cuando sea suficiente. Fuera de ventana, la plantilla de utilidad es la vía para avisos transaccionales.
- Con mis cifras de referencia sin verificar, marketing costaría aproximadamente 4.66 veces la utilidad en México: $0.7298 / $0.1565 ≈ 4.66.
- Ejemplos con mis cifras de referencia sin verificar, sin impuestos ni cargos de proveedor: 1,000 plantillas de utilidad entregadas = $156.50 MXN; 1,000 de marketing = $729.80 MXN; 5,000 respuestas de servicio en un mes por un número = 4,000 cobrables × $0.1565 = $626.00 MXN.
- Existen descuentos por volumen para utilidad/autenticación en volúmenes mensuales muy altos, irrelevantes para el volumen inicial de MakeUpStore. Marketing y servicio no tendrían descuento por volumen según las fuentes consultadas.
- Mis cifras de referencia sin verificar pueden cambiar. Yo no verifiqué en esta consulta si el cargo final incluye IVA o si Meta emite CFDI para este caso; debe confirmarse en facturación/contabilidad antes de registrarlo como costo final.

## 6. Límites relevantes de Groq para Nea

Modelo documentado en el proyecto: `qwen/qwen3.8-27b` en Groq.

Datos públicos de Groq consultados el 20 de diciembre de 2026:

| Concepto | Valor público consultado |
|---|---:|
| Ventana de contexto | 131,072 tokens |
| Salida máxima del modelo | 16,384 tokens |
| Imágenes por solicitud | Máximo 3 |
| Tamaño máximo de archivo de imagen | 20 MB |
| Tokens por imagen | 2,048 tokens de entrada por imagen |
| Precio público de entrada | US$0.80 por 1 millón de tokens |
| Precio público de salida | US$4.00 por 1 millón de tokens |

Tabla pública de límites base para `qwen/qwen3.8-27b` en la página de rate limits de Groq:

| RPM | RPD | TPM | TPD |
|---:|---:|---:|---:|
| 10 solicitudes/minuto | 100 solicitudes/día | 8,000 tokens/minuto | 200,000 tokens/día |

Advertencias:

- Groq indica que los límites se aplican a nivel organización, no por usuaria final, y que el límite exacto de la organización se consulta en la página de límites de la cuenta. Por tanto, **no debe afirmarse que MakeUpStore tiene exactamente la tabla pública** sin verificar la consola.
- Algunas organizaciones pueden tener límites separados de tokens de entrada por minuto (ITPM) y salida por minuto (OTPM), además del TPM combinado.
- Al exceder un límite, Groq responde HTTP 429. La respuesta puede incluir `retry-after` y encabezados de límites/restantes/reinicio.
- En la operación del 19 de diciembre de 2026 se observó en el proyecto un fallo por límite de tokens de entrada por minuto con turnos de aproximadamente 5,869 tokens y un límite reportado de 7,000 tokens de entrada por minuto. Ese dato es una observación operativa del proyecto, no una tarifa ni un límite público general; debe contrastarse con la consola de la organización antes de usarlo como cifra oficial en evidencia.
- Implicación: aunque la ventana de contexto sea 131,072 tokens, el cuello de botella real puede ser TPM/ITPM. Nea debe usar contexto corto, consultar Ecwid/pedidos con herramientas deterministas antes del LLM, limitar historial, evitar reintentos que quemen cuota y no usar Groq para redactar avisos transaccionales que pueden salir con plantilla fija.

### Diseño recomendado para no chocar con Groq

1. Avisos de pago/envío/entrega/incidencia: plantilla determinista, sin Groq.
2. Preguntas de pedido/guía/artículos: consulta estructurada primero; LLM solo si hace falta explicar.
3. Historial: resumir o recortar; no mandar toda la conversación en cada turno.
4. Salida: respuestas cortas; configurar un máximo de salida mucho menor que 16,384 para atención al cliente.
5. Reintentos: máximo controlado, respetar `retry-after`, registrar 429 y pasar a humano con mensaje de espera si no se puede responder.
6. Medición EC1836: registrar solicitudes, tokens de entrada/salida, errores 429, latencia, handoffs y costo estimado por periodo, sin datos personales innecesarios.

## 7. Orden recomendado de implementación

1. Aprobar y usar `aviso_pedido_makeupstore` como respaldo genérico de utilidad.
2. Crear plantillas específicas de utilidad: pagado, enviado/guía, en reparto, entregado e incidencia.
3. Crear apartado local y recordatorio de recogida, atados a confirmación humana de existencia.
4. Crear aviso de llegada solo con registro de solicitud; si no hay solicitud, tratarlo como marketing.
5. Dejar carrito y recompra para una fase de marketing con opt-in, segmentación, exclusiones y medición de bloqueos/lecturas.
6. Verificar en WhatsApp Manager: nivel de mensajería del portafolio, calidad del número, calidad/estado de cada plantilla y método de pago.
7. Verificar en Groq: plan, RPM/RPD/TPM/TPD e ITPM/OTPM exactos de la organización.
8. Probar con un pedido controlado: cambio en Ecwid, detección, deduplicación, plantilla fuera de ventana, respuesta de clienta, apertura de ventana y handoff si hay incidencia.

## 8. Fuentes consultadas el 20 de diciembre de 2026

### Oficiales Meta / WhatsApp

- Meta for Developers, “Messaging limits”: https://developers.facebook.com/documentation/business-messaging/whatsapp/messaging-limits
- Meta for Developers, “Pricing on the WhatsApp Business Platform”: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- Meta for Developers, “Template categorization”: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization

Nota: esas páginas devolvieron HTTP 403 al lector automatizado en la consulta del 20 de diciembre de 2026; por eso las reglas y cifras se contrastaron con las fuentes secundarias siguientes, que citan esas páginas oficiales y fechas de revisión recientes.

### Contraste reciente de reglas y tarifas Meta

- ChatStack MX, “WhatsApp Business API Pricing in Mexico (2026), Explained”, tarifas México de referencia sin verificar y fuentes Meta revisadas el 10 de noviembre de 2026: https://chatstackmx.com/guides/whatsapp-business-api-pricing-mexico-explained/
- Rapid Sender, “WhatsApp API Messaging Limits: 250 to Unlimited (2026)”, fuente Meta revisada el 17 de diciembre de 2026: https://rapid-sender.com/guides/whatsapp-api-messaging-limits
- Elevatre/ARC, “WhatsApp template categories: marketing vs utility”, actualizado el 13 de diciembre de 2026: https://arc.elevatre.ai/en/articles/whatsapp-template-marketing-vs-utility/
- Wabee, “WhatsApp 24-hour rule and customer service window (2026)”, actualizado el 12 de diciembre de 2026: https://wabee.chat/blog/whatsapp-24-hour-window

### Oficiales Groq

- GroqDocs, “Rate Limits”: https://console.groq.com/docs/rate-limits
- GroqDocs, “Qwen 3.8 27B”: https://console.groq.com/docs/model/qwen/qwen3.8-27b
