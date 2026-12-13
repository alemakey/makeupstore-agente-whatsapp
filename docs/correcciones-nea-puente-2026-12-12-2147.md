# Correcciones Nea + puente Ecwid — 12 dic 2026 21:47 CST

Autorización expresa de Víctor para procesar el repositorio propio e implementar todas las correcciones derivadas de preguntas de clientes y clientes nuevos.

## Implementado
- Cliente nuevo/saludo e información general en español de México.
- Producto, precio, stock, foto/color/medidas y enlace: consulta Ecwid obligatoria, solo activos con existencia y enlace; singular/plural y duplicados normalizados; stock sin cantidad numérica ya no se descarta si Ecwid marca disponible.
- Mayoreo desde 1 pieza, envío Estafeta desde $279 MXN hasta 15 kg, sucursal/horario/recogida, mínimo en línea, pago depósito/transferencia/Oxxo y contraentrega no confirmada.
- Cómo comprar, apartado, descuento/promo no confirmada, factura y datos de pago con handoff cuando corresponde.
- Guía/pedido por teléfono de conversación, respaldo por número verificado, varios enviados preguntan cuál, un enviado da número/guía/enlace Estafeta.
- Puente: revisa todos los clientes Ecwid que coinciden con el teléfono, deduplica pedidos y conserva solo estado/guía/enlace.
- Faltantes, daños, medidas/producto distinto, garantía, reembolso y enojo: recopila evidencia y pasa a persona sin prometer reembolso, cambio o descuento.
- Errores de dictado: embio, malloreo, gia, recojer, umano, rembolso, entre otros.

## Pruebas ejecutadas
- Nea correcciones MakeUpStore: 24/24.
- Nea pedido/guía: 13/13.
- Puente local: 24/24.
- Puente HTTP: 16/16.

## Pendiente honesto
Instalar ZIP finales en la laptop y repetición de la prueba en WhatsApp en vivo. No afirmar funcionamiento en vivo hasta esa repetición de la prueba.
