// ecwid-bridge — puente SOLO LECTURA entre Vocero/Nea y la API de Ecwid.
// Sin dependencias. Node 20+.
// El token de Ecwid llega SOLO por variable de entorno (ECWID_TOKEN), nunca va en el código.
// Este servicio NUNCA escribe en Ecwid: solo hace peticiones GET. No toca stock,
// no activa productos, no crea ni modifica pedidos.
'use strict';

const http = require('node:http');
const crypto = require('node:crypto');
const {
  normalize,
  normalizarConsulta,
  scoreProduct,
  phoneVariants,
  slimProduct,
  detalleProducto,
  slimOrder,
  telefonoCoincidePedido,
  slimCoupon,
  cuponVigente,
} = require('./lib');

const PORT = Number(process.env.PORT || 8787);
const STORE_ID = process.env.ECWID_STORE_ID || '34042488';
const TOKEN = process.env.ECWID_TOKEN || '';
const BRIDGE_KEY = process.env.BRIDGE_API_KEY || '';
const CACHE_MINUTOS = Number(process.env.CACHE_MINUTOS || 15);
const ECWID_TIMEOUT_MS = 8000;

if (!TOKEN) {
  console.error('FALTA ECWID_TOKEN. Crea ecwid-bridge/.env con el token (ver README.md).');
  process.exit(1);
}
// Endurecimiento (12 dic 2026): la clave interna es OBLIGATORIA.
// Sin BRIDGE_API_KEY el puente no arranca; nunca sirve /v1/* sin clave.
if (!BRIDGE_KEY || BRIDGE_KEY.length < 16) {
  console.error('FALTA BRIDGE_API_KEY (mínimo 16 caracteres). El puente no arranca sin clave interna.');
  process.exit(1);
}

function claveValida(recibida) {
  const a = Buffer.from(String(recibida || ''));
  const b = Buffer.from(BRIDGE_KEY);
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

// ECWID_BASE_URL solo existe para pruebas HTTP locales con un Ecwid simulado;
// en producción no se define y se usa la API oficial.
const BASE = process.env.ECWID_BASE_URL || `https://app.ecwid.com/api/v3/${STORE_ID}`;

// ---------- cliente Ecwid (solo GET) ----------
async function ecwid(path) {
  const ctrl = new AbortController();
  const t = setTimeout(() => ctrl.abort(), ECWID_TIMEOUT_MS);
  try {
    const res = await fetch(BASE + path, {
      headers: { Authorization: `Bearer ${TOKEN}`, Accept: 'application/json' },
      signal: ctrl.signal,
    });
    if (!res.ok) {
      const err = new Error(`Ecwid respondió ${res.status}`);
      err.status = res.status;
      throw err;
    }
    return res.json();
  } finally {
    clearTimeout(t);
  }
}

// ---------- caché del catálogo ----------
// Se descarga el catálogo completo paginado (limit=100) y se guarda en memoria.
// Solo productos ACTIVADOS (enabled=true): el agente nunca debe ofrecer productos apagados.
// NOTA VERIFICADA: el parámetro `keyword` de Ecwid NO filtra; por eso se pagina todo
// y se filtra por nombre aquí, en local.
let catalogo = { items: [], fetchedAt: 0, ok: false, error: '' };
let refrescando = null;

async function refrescarCatalogo() {
  if (refrescando) return refrescando;
  refrescando = (async () => {
    const items = [];
    let offset = 0;
    let total = Infinity;
    while (offset < total) {
      const data = await ecwid(`/products?limit=100&offset=${offset}&enabled=true`);
      total = data.total || 0;
      for (const p of data.items || []) items.push(slimProduct(p));
      offset += data.count || 0;
      if (!data.count) break;
    }
    catalogo = { items, fetchedAt: Date.now(), ok: true, error: '' };
    return catalogo;
  })();
  try {
    return await refrescando;
  } catch (e) {
    catalogo = { items: catalogo.items, fetchedAt: catalogo.fetchedAt, ok: false, error: String(e.message || e) };
    throw e;
  } finally {
    refrescando = null;
  }
}

function catalogoVigente() {
  return catalogo.ok && Date.now() - catalogo.fetchedAt < CACHE_MINUTOS * 60 * 1000;
}

async function obtenerCatalogo() {
  if (catalogoVigente()) return catalogo;
  return refrescarCatalogo();
}

// ---------- caché corto de detalle de producto (60 s) ----------
const detalleCache = new Map();
async function obtenerDetalle(id) {
  const ahora = Date.now();
  const cached = detalleCache.get(id);
  if (cached && ahora - cached.at < 60 * 1000) return cached.data;
  const p = await ecwid(`/products/${id}`);
  if (!p || p.enabled !== true) {
    const err = new Error('producto_no_encontrado');
    err.status = 404;
    throw err;
  }
  const data = detalleProducto(p);
  detalleCache.set(id, { data, at: ahora });
  return data;
}

// ---------- pedidos por teléfono ----------
async function pedidosPorTelefono(telefono) {
  for (const variante of phoneVariants(telefono)) {
    const data = await ecwid(`/customers?phone=${encodeURIComponent(variante)}&limit=5`);
    const clientes = data.items || [];
    if (!clientes.length) continue;
    const listas = await Promise.all(clientes.map(async (cliente) => ({
      cliente,
      pedidos: (await ecwid(`/orders?customerId=${cliente.id}&limit=10`)).items || [],
    })));
    const vistos = new Set();
    const lista = listas.flatMap(({ cliente, pedidos }) =>
      pedidos.map((o) => ({ o, telefonoCliente: cliente.phone }))).filter(({ o }) => {
      const id = o.orderNumber || o.id;
      if (vistos.has(id)) return false;
      vistos.add(id); return true;
    }).sort((a, b) => new Date(b.o.createDate) - new Date(a.o.createDate)).slice(0, 10);
    // Artículos/total solo si el teléfono de WhatsApp coincide con el del
    // pedido o la ficha; si no, solo estado/guía como antes. Sin nombre,
    // correo ni id del cliente en ningún caso.
    return { pedidos: lista.map(({ o, telefonoCliente }) =>
      slimOrder(o, telefonoCoincidePedido(o, telefono, telefonoCliente))) };
  }
  return { pedidos: [] };
}

// Respaldo por número de pedido: consulta /orders/{id} y SOLO devuelve
// estado/guía si el teléfono de WhatsApp coincide con el del pedido
// (envío, facturación o ficha de cliente). Si no coincide o no existe,
// misma respuesta vacía: no se confirma existencia ajena.
async function pedidoPorNumero(telefono, numeroPedido) {
  let pedido;
  try {
    pedido = await ecwid(`/orders/${encodeURIComponent(numeroPedido)}`);
  } catch (e) {
    if (e && e.status === 404) return { pedidos: [], verificacion: 'no_coincide' };
    throw e;
  }
  let telefonoCliente = '';
  if (!telefonoCoincidePedido(pedido, telefono) && pedido.customerId) {
    try {
      const cliente = await ecwid(`/customers/${encodeURIComponent(pedido.customerId)}`);
      telefonoCliente = cliente && cliente.phone;
    } catch (e) {
      if (!(e && e.status === 404)) throw e;
    }
  }
  if (!telefonoCoincidePedido(pedido, telefono, telefonoCliente)) {
    return { pedidos: [], verificacion: 'no_coincide' };
  }
  // Teléfono ya verificado arriba: aquí sí van artículos y total.
  return { pedidos: [slimOrder(pedido, true)], verificacion: 'telefono_coincide' };
}

// ---------- límite de peticiones (protección simple) ----------
let ventanaInicio = Date.now();
let contadorVentana = 0;
function limiteOk() {
  const ahora = Date.now();
  if (ahora - ventanaInicio > 60 * 1000) { ventanaInicio = ahora; contadorVentana = 0; }
  contadorVentana += 1;
  return contadorVentana <= 120; // 120 peticiones por minuto, suficiente para el agente
}

// ---------- servidor HTTP ----------
function responder(res, status, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(body);
}

// Si Ecwid falla, el agente NO debe inventar: devolvemos 503 y el agente responde
// con la frase de respaldo (ver DISENO.md).
function ecwidNoDisponible(res, detalle) {
  responder(res, 503, {
    ok: false,
    error: 'ecwid_no_disponible',
    detalle: detalle || 'No se pudo consultar Ecwid en este momento.',
  });
}

const server = http.createServer(async (req, res) => {
  const inicio = Date.now();
  const url = new URL(req.url, 'http://localhost');
  const ruta = url.pathname;
  try {
    if (req.method !== 'GET') return responder(res, 405, { ok: false, error: 'solo_get' });

    // Salud: no pide clave, no toca Ecwid (usa el último estado conocido).
    if (ruta === '/health') {
      return responder(res, 200, {
        ok: true,
        servicio: 'ecwid-bridge',
        ecwid: catalogo.ok ? 'ok' : 'sin_verificar',
        productosEnCache: catalogo.items.length,
        ultimaActualizacion: catalogo.fetchedAt ? new Date(catalogo.fetchedAt).toISOString() : null,
        segundosActivo: Math.floor(process.uptime()),
      });
    }

    if (!ruta.startsWith('/v1/')) return responder(res, 404, { ok: false, error: 'ruta_no_existe' });

    // Clave interna obligatoria en todo /v1/* (el arranque ya exige BRIDGE_API_KEY).
    if (!claveValida(req.headers['x-bridge-key'])) {
      return responder(res, 401, { ok: false, error: 'no_autorizado' });
    }
    if (!limiteOk()) return responder(res, 429, { ok: false, error: 'demasiadas_peticiones' });

    // GET /v1/search?q=labial&limit=8 — busca productos por nombre (filtra en local).
    if (ruta === '/v1/search') {
      const q = url.searchParams.get('q') || '';
      const limit = Math.min(Math.max(Number(url.searchParams.get('limit') || 8), 1), 20);
      const palabras = normalizarConsulta(q);
      if (!palabras.length) return responder(res, 400, { ok: false, error: 'falta_q' });
      const cat = await obtenerCatalogo();
      const scored = [];
      for (const p of cat.items) {
        const s = scoreProduct(p, palabras);
        if (s > 0) scored.push({ p, s });
      }
      scored.sort((a, b) => b.s - a.s);
      return responder(res, 200, {
        ok: true,
        consulta: palabras.join(' '),
        resultados: scored.slice(0, limit).map((x) => x.p),
      });
    }

    // GET /v1/product/123 — detalle de un producto por ID (precio, stock, opciones, variantes).
    const mId = ruta.match(/^\/v1\/product\/(\d+)$/);
    if (mId) {
      const data = await obtenerDetalle(mId[1]);
      return responder(res, 200, { ok: true, producto: data });
    }

    // GET /v1/product/sku/08791 — detalle por SKU exacto.
    const mSku = ruta.match(/^\/v1\/product\/sku\/([A-Za-z0-9\-_]+)$/);
    if (mSku) {
      const data = await ecwid(`/products?sku=${encodeURIComponent(mSku[1])}`);
      const p = (data.items || []).find((x) => x && x.enabled === true);
      if (!p) return responder(res, 404, { ok: false, error: 'producto_no_encontrado' });
      return responder(res, 200, { ok: true, producto: detalleProducto(p) });
    }

    // GET /v1/order?phone=521238... — últimos pedidos del cliente (por teléfono de WhatsApp).
    // Respaldo: &orderId=12303 — ese pedido, solo si el teléfono coincide.
    if (ruta === '/v1/order') {
      const phone = url.searchParams.get('phone') || '';
      if (!phone) return responder(res, 400, { ok: false, error: 'falta_phone' });
      const orderId = url.searchParams.get('orderId') || '';
      if (orderId) {
        if (!/^\d{3,10}$/.test(orderId)) {
          return responder(res, 400, { ok: false, error: 'order_id_invalido' });
        }
        const r = await pedidoPorNumero(phone, orderId);
        return responder(res, 200, { ok: true, ...r });
      }
      const r = await pedidosPorTelefono(phone);
      return responder(res, 200, { ok: true, ...r });
    }

    // GET /v1/coupons — cupones vigentes (solo los que no han expirado).
    if (ruta === '/v1/coupons') {
      const data = await ecwid('/discountcoupons?limit=100');
      const vigentes = (data.items || []).filter(cuponVigente).map(slimCoupon);
      return responder(res, 200, { ok: true, cupones: vigentes });
    }

    // GET /v1/catalog/stats — conteo del catálogo (para monitoreo).
    if (ruta === '/v1/catalog/stats') {
      const cat = await obtenerCatalogo();
      return responder(res, 200, {
        ok: true,
        totalActivos: cat.items.length,
        ultimaActualizacion: new Date(cat.fetchedAt).toISOString(),
      });
    }

    return responder(res, 404, { ok: false, error: 'ruta_no_existe' });
  } catch (e) {
    if (e && e.status === 404) {
      return responder(res, 404, { ok: false, error: 'producto_no_encontrado' });
    }
    // 401/403 de Ecwid = token inválido o sin permisos: no se imprime el token, solo el aviso.
    if (e && (e.status === 401 || e.status === 403)) {
      console.error('Ecwid devolvió 401/403: revisa el token y los permisos (solo lectura).');
      return ecwidNoDisponible(res, 'Ecwid rechazó el token. Revisa el token y los permisos.');
    }
    console.error('Error:', e && e.message ? e.message : e);
    return ecwidNoDisponible(res);
  } finally {
    const ms = Date.now() - inicio;
    console.log(`${new Date().toISOString()} ${req.method} ${ruta} ${res.statusCode} ${ms}ms`);
  }
});

if (require.main === module) server.listen(PORT, () => {
  console.log(`ecwid-bridge escuchando en puerto ${PORT} (tienda ${STORE_ID})`);
  // Calienta el catálogo en segundo plano para que la primera búsqueda sea rápida.
  refrescarCatalogo().catch((e) => {
    console.error('No se pudo cargar el catálogo al arrancar (se reintentará en la primera búsqueda):', e.message);
  });
});

process.on('SIGTERM', () => server.close(() => process.exit(0)));

module.exports = { server };
