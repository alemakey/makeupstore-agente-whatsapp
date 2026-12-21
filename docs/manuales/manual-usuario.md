# Manual de Usuario — Agente de WhatsApp de MakeUpStore

> **Actualización vigente mía del 20 de diciembre de 2026:** **Maki** es el nombre comercial de mi agente ante mis clientes; **Nea** es solo el nombre interno histórico del componente técnico y puede seguir apareciendo así en el panel interno. Maki no hace apartados. Mi seguimiento es un solo empujón suave a las 4 horas si la clienta o el cliente no contesta, solo dentro de la ventana de 24 horas, sin insistir más. Mis reglas de pedidos por WhatsApp del 20 de diciembre de 2026 son: pedido mínimo de **500 MXN**, **sin anticipo**; Maki elabora el pedido, una persona verifica la existencia y solo con el pedido confirmado Maki cierra y manda los datos de pago, nunca antes. A mi clientela local de Tehuacán y la región la derivo a la sucursal; a mi clientela no local la derivo a mi tienda en línea, makeupstoremx.com, o le pido foto de cada producto y cantidad para elaborar el pedido con confirmación humana de existencia. Mi rastreo de pedidos Ecwid/Estafeta está instalado para cambios nuevos y mi plantilla `aviso_pedido_makeupstore` sigue en revisión de Meta; no afirmo que la plantilla esté aprobada ni conectada. Cuando Maki pausa o escala a una persona, avisa a la clienta o al cliente que espera atención humana; no se queda en silencio.


> **Actualización 19 de diciembre de 2026 — estado vigente en sucursal (supersede notas de migración pendiente/laptop temporal del 13 dic):** migración a la PC de sucursal realizada el **18 dic 2026** (instalación limpia en `C:\Vocero`, 52 tablas, túnel `vocero.makeupstoremx.com` cortado a sucursal, registro Meta del número del agente hecho). El **19 dic 2026** se pegó el **«Token secreto» correcto** de la aplicación Ecwid «Vocero MakeUpStore» por portapapeles local (valor no registrado en documentación ni chat); puente Ecwid sano con **358 productos en caché** y Ecwid en estado ok. Prueba real de WhatsApp ese día: **Maki contestó bien** (confirmado por mí). Media: volumen **escribible**, salud HTTP 200, **0 archivos viejos** (no se copiaron en la migración). Arranque automático al iniciar sesión y respaldo diario **20:30** configurados; respaldo nuevo de sucursal creado el 19 dic con **prueba de restauración OK**. Seguimiento (followup) de Maki **activo y verificado en log** («despacho + seguimiento + envíos pendientes corriendo»): **un solo empujón suave a las 4 horas** si el cliente no contesta, solo dentro de la ventana de 24 h, sin insistir más. **Pendiente, no realizado:** capacitación con Valeria Mendiola Cortes (dueña y administradora) y Patricia Morales (encargada de sucursal; operadora en mi expediente EC1836) con fecha/hora/asistentes reales; rotación del token Ecwid expuesto en captura el 18 dic y re-pegado por el mismo procedimiento; copia externa semanal del respaldo. Detalle: `../estado-sucursal-2026-12-19.md`.


**Para:** el personal de la sucursal · **Última actualización:** 20 de diciembre de 2026

> **Estado vigente al 13 dic 2026:** el agente **ya contesta en WhatsApp real** en la
> laptop temporal de demostración (Vocero 2.14.1 con **v7 instalada**, Groq
> `qwen/qwen3.8-27b`), con el puente Ecwid desplegado y el **túnel fijo
> `vocero.makeupstoremx.com` activo desde ~09:47 CST** (webhook registrado en Meta,
> Maki en línea). **«Registro cerrado» verificado en vivo 09:53–09:58 CST:** las
> cuentas de equipo se crean solo desde Ajustes → Equipo, con contraseña manual.
> Yo capacité a Zoe hoy, 13 dic 2026. Probado el 12 dic: agendas con precio,
> existencia y enlace reales de Ecwid; guía solo del pedido enviado más reciente, con
> enlace de Estafeta; y reclamos que conservan el contexto y pasan a una persona sin
> prometer reembolso. Después el sistema se traslada a la sucursal (o a VPS si es
> posible); tu cuenta y tu rol se conservan.

Este manual explica cómo usar el agente de WhatsApp de la tienda. No necesitas saber de
computadoras: solo sigue los pasos.

---

## 1. Qué es el agente

El agente es un asistente que atiende a los clientes por WhatsApp en español de México,
con mensajes cortos.

**Lo que hace solo:**

- Contesta preguntas generales, saludo, cómo comprar, factura, pago y contacto. **No hace apartados.**
- Consulta Ecwid antes de responder de productos: nombre, precio, existencia y enlace
  reales, solo de productos activos con existencia. Si Ecwid no lo tiene, no inventa.
- Dice mayoreo (desde 1 pieza), envío, horario, dirección de la sucursal y cómo pagar.
- Si el cliente pide su guía, consulta su pedido y da **solo el pedido enviado más
  reciente**, con su guía y el enlace de rastreo de Estafeta. Si quiere otro pedido,
  le pide el número de pedido.
- Si el cliente reporta que su pedido llegó abierto, dañado o incompleto, usa el
  pedido del que ya se estaba hablando, pide fotos/video y pasa la conversación a una
  persona.

**Lo que NO hace:**

- No da descuentos generales. Puede haber promos esporádicas de envío; no se promete
  ninguna promo o cupón sin confirmación de la tienda.
- No inventa precios, existencias, enlaces, guías ni fechas: si no tiene el dato
  confirmado, lo pasa a una persona.
- No cobra ni recibe pagos: los pagos son por depósito, transferencia u Oxxo, como siempre.
- No promete reembolso ni cambio en reclamos: eso lo revisa una persona.

**Horario de la tienda:** lunes a sábado de 10:00 a 20:00; domingo cerrado, salvo
horarios especiales anunciados. El agente atiende mientras el equipo donde corre esté
encendido y con internet.

**Cómo viaja un mensaje** (diagrama vigente, 13 de diciembre de 2026):

![Diagrama de flujo de mensajes: cliente WhatsApp, Meta, túnel fijo vocero.makeupstoremx.com, Vocero, puente Ecwid de solo lectura antes del LLM, Maki/Groq y respuesta al cliente](../../diagramas/04-diagrama-3.3-flujo-mensajes-laminas-2026-12-13.png)

---

## 2. Tu cuenta y tu rol

- Entras con **tu propia cuenta**, rol **Miembro**: solo ves **Bandeja, Pipeline y
  Contactos**. No ves Ajustes ni secretos, y si escribes la dirección de Ajustes el
  sistema te regresa a la Bandeja. Eso es normal, no es una falla.
- La primera vez entras con una contraseña temporal que te da el Propietario y el
  sistema **te obliga a cambiarla por una tuya** antes de dejarte trabajar.
- **Nunca uses la contraseña del Propietario ni compartas la tuya.** Si olvidas tu
  contraseña, el Propietario te la restablece y entras con una temporal nueva.
- **Registro cerrado (v7, instalada y verificada el 13 dic 09:53–09:58 CST):**
  nadie se crea una cuenta solo; las cuentas las crea el Propietario en
  Ajustes → Equipo, con **contraseña manual** (no autogenerada).
- **Subidas seguras (v7):** el logo, el CSV de contactos y los adjuntos se validan;
  los archivos falsos o maliciosos se rechazan.

---

## 3. Cómo se ve que todo está bien

- El panel abre y se ve la bandeja de conversaciones.
- El interruptor del agente está prendido y Maki aparece en línea.
- El agente contesta en español y, de productos, da precio y enlace de la tienda.

El panel se abre en **https://vocero.makeupstoremx.com** (dirección fija).
Mientras la laptop temporal atienda el número: **no cierres Docker, Vocero ni la
ventana del túnel (`cloudflared`)**. Si algo deja de contestar, avisa a mí; no
toques archivos `.env`, tokens ni Cloudflare.

---

## 4. Cómo se pasa una conversación a una persona

El agente pasa la conversación a un humano cuando:

- El cliente lo pide.
- Es una queja, un daño, un faltante o una devolución.
- El agente no tiene el dato confirmado.

Cuando eso pasa, la conversación queda marcada y **tú la atiendes desde la Bandeja**,
contestando como siempre lo haces por WhatsApp. En reclamos pide fotos/video de cómo
recibió y abrió el paquete, y **no prometas reembolso ni cambio** hasta que yo lo
autorice.

También puedes tomar una conversación a mano desde el panel cuando veas que el cliente
necesita ayuda de una persona.

---

## 5. Qué hacer si el agente no responde o dice que lo va a confirmar

- Si el agente le dice al cliente que lo va a confirmar con la tienda, **tú tienes que
  contestar ese mensaje**: busca la conversación en la Bandeja, verifica el dato
  (precio, existencia o estado del pedido) y responde.
- Si el agente no responde nada a un cliente:
  1. Revisa que el interruptor del agente esté prendido en el panel.
  2. Revisa que el equipo tenga internet (abre cualquier página en el navegador).
  3. Si todo eso está bien y sigue sin contestar, avisa a mí. Puede ser el túnel,
     el número o Maki, y eso no se arregla desde la tienda.

---

## 6. Si el panel no carga

Haz esto, en orden, **una sola cosa a la vez**:

1. **¿Está abierto Docker Desktop?** Busca el icono de la ballena en la bandeja del
   sistema (junto al reloj, abajo a la derecha). Si no está, ábrelo desde el menú
   Inicio y espera 2 minutos.
2. **La dirección es fija** (`https://vocero.makeupstoremx.com`): reiniciar el
   equipo **no la cambia** y no hay que registrar una dirección nueva. Si el panel
   sigue sin cargar, avisa a mí antes de reiniciar nada más.
3. **No toques** contenedores, archivos `.env`, tokens ni Cloudflare.

### Si se va la luz o se reinicia el equipo

1. Prende el equipo e inicia sesión en Windows (sin iniciar sesión, nada arranca).
2. Espera 2–3 minutos y abre el panel: si carga la bandeja, ya quedó.
3. Sigue el arranque diario de la sección 9 (Docker Desktop → contenedores →
   contenedor `cloudflared` → panel fijo). Solo se vuelve a registrar en Meta si
   cambió el equipo/webhook o Meta deja de entregar.

Los mensajes de WhatsApp que llegaron mientras el equipo estaba apagado no se pierden:
vuelven a llegar cuando todo ya está arriba.

---

## 7. Datos de la tienda (para cuando atiendas tú)

- **Sucursal:** Calle 5 Norte 112 C, Col. Centro, Tehuacán, Puebla.
- **Horario:** lunes a sábado de 10:00 a 20:00; domingo cerrado salvo especiales.
- **WhatsApp tienda en línea:** 238 384 7792. **WhatsApp sucursal:** 238 147 1590.
- **Envíos:** a todo México por Estafeta, desde $279, hasta 15 kg. Salen de lunes a viernes.
- **Pedido mínimo por WhatsApp y compra mínima en línea:** 500 MXN, sin anticipo.
  En sucursal se vende desde 1 pieza. Maki elabora el pedido, una persona verifica
  la existencia y solo con el pedido confirmado Maki manda los datos de pago.
- **Pagos:** depósito, transferencia u Oxxo. No hay descuentos generales; puede haber
  promos esporádicas de envío confirmadas por la tienda.
- **Mayoreo:** desde 1 pieza.
- **Si un pedido llega dañado:** el cliente debe mandar video de cómo recibe y abre el
  pedido. No hay devoluciones en efectivo; el daño de paquetería lo revisa una persona
  sin prometer reembolso.

---

## 8. Lo que el personal NUNCA debe tocar

- No borrar contenedores ni imágenes de Docker.
- No cambiar nada del túnel ni de Cloudflare, y no cerrar su ventana.
- No tocar archivos `.env` ni copiar tokens o contraseñas.
- No reinstalar Docker ni Vocero, ni cambiar el proveedor de IA.
- No apagar el agente desde el panel sin avisar a mí.
- No compartir tu contraseña del panel con nadie.

Si algo de esto hace falta, avisa a mí y él lo hace.

---

## 9. Arranque diario (cada mañana)

Resumen; el procedimiento completo está en el [manual de arranque diario](MANUAL-ARRANQUE-DIARIO-VOCERO.md)
(documento acompañante en esta misma carpeta; no va incrustado en este
archivo), con el [diagrama de arranque y túnel fijo](../../diagramas/diagrama-arranque-tunel-fijo.png):

1. Enciende la laptop, inicia sesión en Windows y verifica internet.
2. Abre **Docker Desktop** y espera a que el motor esté corriendo.
3. En PowerShell: `cd C:\vocero-pruebas` y `docker compose up -d`.
4. Verifica el conector del túnel fijo con `docker ps` (contenedor
   `cloudflare/cloudflared`; **no es un servicio de Windows**). No cierres esa
   PowerShell ni Docker Desktop mientras atienda el número.
5. Abre https://vocero.makeupstoremx.com/login y verifica: Bandeja, agente
   encendido, Maki en línea, despacho activo y entregas de Meta al día.

Fallas frecuentes: **1033** = conector `cloudflared` detenido; **502** =
Docker/Vocero apagado u origen mal apuntado. En ambos casos avisa a mí; el
personal no toca Cloudflare, `.env` ni tokens.

---

## Capturas de referencia (no incrustadas)

Las capturas **no están incrustadas** en este manual (ni en su versión `.docx`):
se citan por nombre para localizarlas en la carpeta de evidencias que se entregue
junto al manual.

- Instalación paso a paso: capturas numeradas **01–56** en la carpeta local
  `manual-instalacion-capturas/` (fuera de `docs/manuales/`; no forman parte de
  este archivo).
- Agendas Ecwid correctas (12 dic 21:18): citada como
  `01-agendas-ecwid-correctas-2118.jpg`; en la carpeta local de capturas la
  equivalente es `52-whatsapp-agendas-ecwid.jpg`.
- Guía solo último pedido (12 dic 22:03): `08-guia-solo-ultimo-2203.jpg`
  (Drive https://drive.google.com/file/d/1gosOH9nhzGIXbImWCaPPGRywEr52F8ZZ/view?usp=drivesdk).
- Reclamo con contexto (12 dic 22:04): `09-reclamo-contexto-2204.jpg`
  (Drive https://drive.google.com/file/d/1P1wQ7X5erYbtr3DQFU6E15KnFiwFo_Iu/view?usp=drivesdk).
