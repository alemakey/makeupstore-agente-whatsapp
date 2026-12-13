# Estado del túnel — 2 de diciembre de 2026

> **Documento histórico de su fecha.** El estado vigente al 13 dic 2026 está en `README.md` y `docs/matriz-ec1836.md`: túnel fijo activo, puente Ecwid desplegado en solo lectura, Nea responde (Groq `qwen/qwen3.8-27b`), v7 instalada y Zoe capacitada; entrega de evidencias 17 ene 2027 23:59. Las URL de túnel rápido citadas aquí son históricas/obsoletas, no vigentes.

## Túnel rápido (histórico al 2 dic 2026)

- **URL histórica/obsoleta:** `https://<túnel-rápido-2026-12-02>.trycloudflare.com`
- **Comando (PowerShell, ventana de Vocero):**
  `cloudflared tunnel --url https://localhost:443 --no-tls-verify --http-host-header localhost`
- **Estado en esa fecha:** funcionando desde el 2 dic 17:10. No es la URL vigente.
- **`--http-host-header localhost` es obligatorio:** Caddy solo responde cuando la petición
  dice `localhost`; sin esa opción la página llega en blanco (HTTP 200 vacío).
- **La URL cambia en cada reinicio de cloudflared.** El webhook registrado en Meta apunta
  a esta URL: si cloudflared se reinicia, hay que actualizar la Callback URL en Developers
  (WhatsApp → Configuración) y verificar que Meta la acepta.
- **No cerrar la ventana de cloudflared** mientras el agente deba recibir mensajes.
- El login al panel **por el túnel puede fallar** (las credenciales solo funcionan en
  https://localhost). Eso no importa: el túnel es solo para que Meta entregue los mensajes;
  el panel se sigue usando en https://localhost.
- Un error recurrente en los registros de cloudflared («Failed to initialize DNS local
  resolver … i/o timeout») no afecta: el túnel queda registrado y sirve.

## Túnel con nombre (pendiente entonces; histórico 2 dic, supersedido: túnel fijo activo desde el 13 dic 2026 ~09:47 CST)

- **Dirección fija:** `https://vocero.<dominio-nuevo>` (por ejemplo
  `vocero.makeupstore.com`). No cambia jamás, ni con reinicios.
- **Requiere:** comprar un dominio nuevo y barato en Cloudflare Registrar, desde la cuenta
  de Valeria (correo retirado de este archivo). Un `.com` cuesta ~$10.46 USD/año a precio de costo,
  mismo precio cada año, privacidad WHOIS gratis. El dominio nace con DNS de Cloudflare:
  **no hay que cambiar nameservers en ningún lado**.
- **makeupstoremx.com NO se toca:** sigue en HostGator (ns90/ns91.hostgator.mx). La zona
  de makeupstoremx.com creada en Cloudflare queda inactiva, sin tocar HostGator; se puede
  eliminar después, sin prisa.
- **Procedimiento completo:** `arranque-un-clic/tunel-con-nombre.md` (login, crear el
  túnel, ruta DNS, `config.yml`, instalar como servicio de Windows, actualizar el webhook
  en Meta **una sola vez**, prueba real por WhatsApp).
- **Después del cambio:** el arranque de un clic (`arranque-un-clic/`) levanta todo solo
  al prender la PC; la URL del webhook no se vuelve a tocar.

## Historial (2 dic 2026)

- 16:57 cloudflared instalado (2026.11.2).
- 16:59 primer túnel rápido: la página cargaba en blanco (faltaba `--http-host-header`).
- 17:09–17:10 segundo túnel con `--http-host-header localhost`: funciona.
- 17:16–17:18 webhook registrado en Meta con esta URL (verificado, campo `messages`
  suscrito).
- 17:52–17:57 dominio makeupstoremx.com agregado a Cloudflare (cuenta de Valeria, plan
  Free, 27 registros DNS verificados) y activado; nameservers asignados
  glen.ns.cloudflare.com y ullis.ns.cloudflare.com. **El cambio de nameservers en
  HostGator quedó aplazado por Victor hasta después de la reunión del 3 dic** y ya no
  hace falta si se compra el dominio nuevo: el túnel con nombre va por esa ruta.
