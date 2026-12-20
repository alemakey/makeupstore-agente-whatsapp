@echo off
cd /d C:\Vocero
if not exist rastreo-pedidos\.env copy rastreo-pedidos\.env.example rastreo-pedidos\.env
echo Revisa rastreo-pedidos\.env y pega tokens localmente. NOTIFY_ENABLED=false primero.
echo Servicios actuales:
docker compose ps
echo.
echo Cuando .env este listo, pulsa una tecla para levantar en modo prueba.
pause
if exist docker-compose.override.yml (
 docker compose -f docker-compose.yml -f docker-compose.override.yml -f docker-compose.rastreo.yml up -d --build rastreo-pedidos
) else (
 docker compose -f docker-compose.yml -f docker-compose.rastreo.yml up -d --build rastreo-pedidos
)
docker logs --tail 50 vocero-rastreo-pedidos-1
echo RASTREO LEVANTADO EN MODO PRUEBA
pause
