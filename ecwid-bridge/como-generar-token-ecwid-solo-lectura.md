# Cómo generar el token de Ecwid (solo lectura) para el agente

**Para mí:** Víctor Alfonso Martínez Reyna · **Tienda:** MakeUpStore (Ecwid, ID 34042488) · **Tiempo:** ~10 minutos
**Lo que se genera:** un token secreto que solo permite LEER el catálogo, los clientes, los
pedidos y los cupones. No permite modificar nada: ni stock, ni precios, ni pedidos.

> El token es como una contraseña: **nunca se comparte por chat, correo ni captura**.
> Solo se pega directamente en el archivo `ecwid-bridge/.env` en la PC del negocio.

## Paso 1 — Entra a tu panel de Ecwid

1. Abre en tu navegador: **https://my.ecwid.com**
2. Entra con tu cuenta de la tienda (la misma con la que administras MakeUpStore).
3. Verifica que estás en la tienda correcta: arriba debe decir **MakeUpStore**.

## Paso 2 — Abre la página de aplicaciones propias

1. En el menú de la izquierda, entra a **Aplicaciones** (Apps).
2. Busca el enlace **"Desarrollar aplicaciones"** (en inglés: "Develop apps").
   También puedes abrirlo directo con esta dirección:
   **https://my.ecwid.com/#develop-apps**
3. Ecwid crea automáticamente tu primera aplicación propia. Verás una página con los datos
   de la aplicación (nombre, permisos, token).

> Los nombres exactos de los menús pueden variar un poco según la versión del panel. Si no
> encuentras "Desarrollar aplicaciones", entra a **Configuración → API** y busca ahí la
> sección de aplicaciones o "Legacy API key" (esa última es otra ruta, no la recomendada).

## Paso 3 — Marca SOLO los permisos de lectura

En la sección de permisos de la aplicación, marca **únicamente** estos 5:

- ✅ `read_catalog` — leer productos, precios y existencias
- ✅ `read_customers` — leer clientes (para buscar pedidos por teléfono)
- ✅ `read_orders` — leer pedidos (para dar seguimiento)
- ✅ `read_discount_coupons` — leer cupones vigentes
- ✅ `read_store_profile` — leer los datos de la tienda

**No marques ningún permiso que empiece con `create_`, `update_` o `delete_`**. El puente
solo necesita leer; con permisos de escritura el token sería peligroso y el puente ni
siquiera los usa.

> **Si alguno de estos 5 permisos no aparece o no se deja marcar:** es normal, Ecwid a
> veces los tiene restringidos al inicio. En la misma página, al final, hay una sección
> para pedirlos al equipo de Ecwid (botón **Contact** / **Contactar**). Escríbeles que
> necesitas esos permisos de solo lectura para conectar tu propio agente de WhatsApp a tu
> tienda. Cuando te los activen, vuelves a esta página y los marcas. No hay que pagar nada
> por esto.

## Paso 4 — Instala la aplicación en tu tienda

Si la página muestra un botón **Instalar** (Install), púlsalo para instalar la aplicación
propia en tu tienda. Es tu propia aplicación, no es de nadie más.

## Paso 5 — Copia el token secreto

1. En la página de la aplicación, busca el botón **"Show secret token"** (Mostrar token secreto).
2. Púlsalo: aparecerá el token (empieza con `secret_` seguido de letras y números).
3. **Cópialo y pégalo directamente en el archivo `ecwid-bridge/.env`** en la PC del negocio,
   en la línea `ECWID_TOKEN=` (ver README.md, paso 2). No lo pegues en el chat ni en
   ningún documento.

## Paso 6 — Verifica que el Store ID sea el correcto

El ID de tu tienda es **34042488**. Lo puedes confirmar en **Configuración → API** (ahí se
ve el Store ID) o en la dirección del panel. Si el número que ves es distinto, avísame
antes de seguir: el puente apunta al 34042488.

## Datos que debes saber del token

- **No caduca.** Funciona hasta que tú lo revoques (desinstalando la aplicación).
- **Si se pierde o se filtra:** se genera uno nuevo (mismo proceso) y se actualiza el
  archivo `.env` en la PC. El viejo deja de funcionar cuando desinstalas la aplicación.
- **Para revocarlo:** en la misma página de la aplicación, desinstálala de la tienda.
- **Solo sirve para tu tienda:** no funciona en ninguna otra tienda de Ecwid.

## Si algo no sale como aquí

Mándame captura de la pantalla donde te atoraste y lo vemos juntos. No marques permisos
que no estén en la lista de arriba sin preguntarme antes.
