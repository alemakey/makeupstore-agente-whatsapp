# Arranque en un clic — índice

Carpeta: `~/workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/`

## Archivos

| Archivo | Para qué es |
|---|---|
| [arranque-vocero.bat](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/arranque-vocero.bat) | Script histórico de arranque: revisa Docker, Ollama, los contenedores de Vocero y el túnel. Pendiente de actualizar al proveedor vigente (Groq) y al túnel rápido/override; no prueba que Jaime conteste. |
| [instalar-acceso-directo.md](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/instalar-acceso-directo.md) | Instalación única (~10 min): copiar el `.bat`, crear el acceso directo **Abrir MakeUpStore** en el escritorio y ponerlo en Inicio para que arranque solo al iniciar sesión. |
| [tunel-con-nombre.md](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/tunel-con-nombre.md) | Runbook del túnel con nombre con **dominio nuevo comprado en Cloudflare Registrar** (~$10.46 USD/año, cuenta de Valeria). Sin cambio de nameservers, sin tocar `makeupstoremx.com` ni HostGator. El webhook de Meta se actualiza una sola vez. |
| [si-se-reinicia-la-pc.md](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/si-se-reinicia-la-pc.md) | Nota para el personal: qué vuelve solo tras un reinicio, qué hacer si el panel no carga (una sola revisión) y qué no tocar nunca. |

## Estado

- **Túnel con nombre / VPS: pendiente.** El runbook `tunel-con-nombre.md` queda como mejora posterior.
- **No se hizo nada en vivo:** no se tocó DNS, ni HostGator, ni Meta, ni Vocero, ni la PC. Todo lo de esta carpeta son archivos para instalar cuando Victor diga.
- **Túnel rápido:** su URL cambia si cloudflared se reinicia; en ese caso hay que actualizar el override y verificar la entrega. No se registra aquí una URL como vigente permanente.
