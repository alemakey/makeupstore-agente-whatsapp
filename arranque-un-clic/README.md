# Arranque en un clic — índice

Carpeta: `~/workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/`

## Archivos

| Archivo | Para qué es |
|---|---|
| [arranque-vocero.bat](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/arranque-vocero.bat) | El script de arranque: revisa y enciende Docker, Ollama, los contenedores de Vocero y el túnel. Se puede correr dos veces sin problema. Sin secretos ni tokens. |
| [instalar-acceso-directo.md](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/instalar-acceso-directo.md) | Instalación única (~10 min): copiar el `.bat`, crear el acceso directo **Abrir MakeUpStore** en el escritorio y ponerlo en Inicio para que arranque solo al iniciar sesión. |
| [tunel-con-nombre.md](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/tunel-con-nombre.md) | Runbook del túnel con nombre con **dominio nuevo comprado en Cloudflare Registrar** (~$10.46 USD/año, cuenta de Valeria). Sin cambio de nameservers, sin tocar `makeupstoremx.com` ni HostGator. El webhook de Meta se actualiza una sola vez. |
| [si-se-reinicia-la-pc.md](sandbox://workspace/goals/vocero-crm-trial-deployment/files/arranque-un-clic/si-se-reinicia-la-pc.md) | Nota para el personal: qué vuelve solo tras un reinicio, qué hacer si el panel no carga (una sola revisión) y qué no tocar nunca. |

## Estado

- **Pendiente de Victor:** elegir el nombre del dominio nuevo y comprarlo en Cloudflare (~$10.46 USD/año). Sin eso, el túnel con nombre no se puede crear.
- **Pendiente (una sola vez, con Victor):** pasos del runbook `tunel-con-nombre.md` (crear el túnel, instalar el servicio, actualizar el webhook en Meta).
- **No se hizo nada en vivo:** no se tocó DNS, ni HostGator, ni Meta, ni Vocero, ni la PC. Todo lo de esta carpeta son archivos para instalar cuando Victor diga.
- **El túnel rápido actual** (`trycloudflare.com`) sigue como está para la demo del 3 de diciembre.
