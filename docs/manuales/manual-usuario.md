# Manual de Usuario — Agente de WhatsApp de MakeUpStore

**Para:** el personal de la sucursal · **Última actualización:** 11 de diciembre de 2026

> **Estado al 11 dic 2026:** los mensajes de WhatsApp llegan a la bandeja y la IA aparece en «Respondiendo», pero el agente todavía no publica respuestas reales por un problema abierto en Nea. Hasta corregirlo, el personal debe revisar la bandeja y contestar manualmente. El puente Ecwid tampoco está desplegado, así que no hay consulta automática en vivo de precios ni existencias.

Este manual explica cómo usar el agente de WhatsApp de la tienda. No necesitas saber de
computadoras: solo sigue los pasos.

---

## 1. Qué es el agente

El agente es un asistente configurado para atender a los clientes por WhatsApp en español, con mensajes cortos. Al 11 dic 2026 todavía no contesta mensajes reales; ver la nota de estado al inicio.

**Lo que hace solo:**
- Cuando la respuesta automática esté corregida, podrá contestar preguntas generales y ayudar a tomar datos de pedidos.
- Precios, existencias, pedidos y cupones en vivo dependen del puente Ecwid, hoy no desplegado; el personal debe verificar esos datos.
- Dice el horario, la dirección de la sucursal y cómo pagar.

**Lo que NO hace:**
- No da descuentos generales. Puede haber promos esporádicas de envío; no se promete ninguna promo o cupón sin confirmación de la tienda.
- No debe inventar precios ni existencias: si no tiene el dato confirmado, debe decir que lo va a confirmar con la tienda.
- No cobra ni recibe pagos: los pagos son por depósito, transferencia u Oxxo, como siempre.

**Horario del agente:** lunes a sábado de 10:00 a 20:00. Domingo cerrado. De noche la PC
se apaga y no hay atención automática hasta el siguiente horario de operación.

---

## 2. Cómo se enciende cada mañana

1. Prende la PC e inicia sesión con tu usuario.
2. Espera 2–3 minutos. Todo arranca solo.
3. Si quieres, haz doble clic en el icono del escritorio **Abrir MakeUpStore**.
4. Se abre una ventana negra que va revisando todo. Al final debe decir **TODO VERDE**.
   Eso significa que el agente ya está listo.
5. Abre el navegador y entra a **https://localhost**. Ahí se ve el panel del agente.

Si la ventana no dice TODO VERDE y marca algo con **[X]**, ve al punto 6.

---

## 3. Cómo se ve que todo está bien

- La ventana de «Abrir MakeUpStore» dice **TODO VERDE**.
- El panel abre en https://localhost y se ve la bandeja de conversaciones.
- El interruptor del agente está prendido en el panel.

Si algo de esto no se ve, ve al punto 6.

---

## 4. Cómo se pasa una conversación a una persona

El agente pasa la conversación a un humano solo cuando:

- El cliente lo pide.
- Es una queja o una devolución.
- El agente no tiene el dato del producto.

Cuando eso pasa, la conversación queda marcada para que alguien del personal la atienda.
**Tú la atiendes desde el mismo panel**, contestando como siempre lo haces por WhatsApp.

También puedes pasar una conversación a mano desde el panel cuando veas que el cliente
necesita ayuda de una persona.

---

## 5. Qué hacer si el agente no responde o dice que lo va a confirmar

- Si el agente le dice al cliente «Déjame confirmarlo con el equipo de la tienda y te
  escribo en un momento», **tú tienes que contestar ese mensaje**. Busca la conversación
  en el panel, verifica el dato (precio, existencia o estado del pedido) y responde.
- Si el agente no responde nada a un cliente:
  1. Revisa que el interruptor del agente esté prendido en el panel.
  2. Revisa que la PC tenga internet (abre cualquier página en el navegador).
  3. Si todo eso está bien y sigue sin contestar, avisa a Victor. Puede ser el túnel o el
     número o Nea, y eso no se arregla desde la tienda.

---

## 6. Si el panel no carga

Haz esto, en orden, **una sola cosa a la vez**:

1. **¿Está abierto Docker Desktop?** Busca el icono de la ballena en la bandeja del
   sistema (junto al reloj, abajo a la derecha). Si no está, ábrelo desde el menú Inicio
   y espera 2 minutos.
2. **Haz doble clic en Abrir MakeUpStore** (icono del escritorio) y lee lo que dice la
   ventana.
3. **Si sigue sin cargar, reinicia la PC** y repite desde el paso 1.
4. **Si después del reinicio sigue igual, avisa a Victor.** No toques nada más.

### Si se va la luz o se reinicia la PC a mitad del día

1. Prende la PC e inicia sesión.
2. Espera 2–3 minutos (o haz doble clic en **Abrir MakeUpStore**).
3. Abre https://localhost: si carga el panel, ya quedó todo.
4. Si la ventana dice **TODO VERDE**, listo.

**Los mensajes de WhatsApp que llegaron mientras la PC estaba apagada no se pierden:**
vuelven a llegar cuando todo ya está arriba.

**Una condición:** alguien tiene que **iniciar sesión en Windows**. Si la PC se queda en
la pantalla de inicio de sesión sin que nadie entre, el agente no arranca.

---

## 7. Datos de la tienda (para cuando atiendas tú)

- **Sucursal:** Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla.
- **Horario:** lunes a sábado de 10:00 a 20:00. Domingo cerrado.
- **WhatsApp tienda en línea:** 238 384 7792. **WhatsApp sucursal:** 238 147 1590.
- **Envíos:** a todo México por Estafeta, desde $279, hasta 15 kg. Salen de lunes a viernes.
- **Compra mínima en línea:** $500.
- **Pagos:** depósito, transferencia u Oxxo. No hay descuentos generales; puede haber promos esporádicas de envío confirmadas por la tienda.
- **Mayoreo:** desde 1 pieza.
- **Si un pedido llega dañado:** el cliente debe reportarlo en 48 horas con video de cómo
  recibe y abre el pedido. Los cambios son solo con crédito de tienda, no hay devoluciones
  en efectivo.

---

## 8. Lo que el personal NUNCA debe tocar

- No borrar contenedores ni imágenes de Docker.
- No cambiar nada del túnel ni de Cloudflare.
- No tocar archivos `.env` ni copiar tokens o contraseñas.
- No reinstalar Docker ni Vocero, ni cambiar el proveedor de IA.
- No apagar el agente desde el panel sin avisar a Victor.
- No compartir la contraseña del panel con nadie.

Si algo de esto hace falta, avisa a Victor y él lo hace.
