// Pruebas HTTP del puente contra un Ecwid simulado (sin red externa, sin token real):
//   node test-http.js
// Verifica el endurecimiento del 12 dic 2026:
//  1) /v1/* sin X-Bridge-Key o con clave mala -> 401
//  2) /v1/order: artículos/total solo si el teléfono coincide; nunca nombre/correo
//  3) producto desactivado -> 404 por ID y por SKU; activado -> 200
'use strict';

const http = require('node:http');

let pasadas = 0;
function check(nombre, cond) {
  if (!cond) { console.error('FALLO:', nombre); process.exit(1); }
  pasadas += 1;
  console.log('ok -', nombre);
}

const productoActivo = {
  id: 1, sku: '09001', name: 'Labial X', price: 49, quantity: 5,
  inStock: true, enabled: true, description: '<p>Mate.</p>', options: [], combinations: [],
};
const productoApagado = { ...productoActivo, id: 2, sku: '09002', name: 'Apagado', enabled: false };

// Ecwid simulado: responde según la ruta, como la API v3.
const ecwidFalso = http.createServer((req, res) => {
  const url = new URL(req.url, 'http://localhost');
  const json = (obj) => {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify(obj));
  };
  if (url.pathname === '/products/1') return json(productoActivo);
  if (url.pathname === '/products/2') return json(productoApagado);
  if (url.pathname === '/products' && url.searchParams.get('sku') === '09001') {
    return json({ total: 1, count: 1, items: [productoActivo] });
  }
  if (url.pathname === '/products' && url.searchParams.get('sku') === '09002') {
    return json({ total: 1, count: 1, items: [productoApagado] });
  }
  if (url.pathname === '/products') {
    return json({ total: 1, count: 1, items: [productoActivo] });
  }
  if (url.pathname === '/customers') {
    return json({ items: [{ id: 77, name: 'Cliente Secreto', email: 'secreto@example.com' }] });
  }
  if (url.pathname === '/orders/12303') {
    return json({
      orderNumber: 12303, paymentStatus: 'PAID', fulfillmentStatus: 'SHIPPED',
      trackingNumber: '4355909746781780798160', total: 4844.5,
      shippingPerson: { name: 'Cliente Secreto', phone: '+52 238 384 7792' },
      billingPerson: { name: 'Cliente Secreto', phone: '2383847792' },
      items: [{ name: 'Termo', quantity: 1, price: 115 }],
    });
  }
  if (url.pathname === '/orders/12304') {
    return json({
      orderNumber: 12304, paymentStatus: 'PAID', fulfillmentStatus: 'SHIPPED',
      trackingNumber: '9999999999999999999999', customerId: 88,
      shippingPerson: { name: 'Otra Persona', phone: '5512345678' },
      billingPerson: { name: 'Otra Persona', phone: '5512345678' },
    });
  }
  if (url.pathname === '/customers/88') {
    return json({ id: 88, name: 'Otra Persona', phone: '5512345678' });
  }
  if (url.pathname === '/orders') {
    return json({
      items: [{
        orderNumber: 12283, createDate: '2026-12-01T10:00:00Z', total: 2397,
        paymentStatus: 'PAID', fulfillmentStatus: 'SHIPPED',
        trackingNumber: '1234567890123456789012',
        shippingPerson: { name: 'Cliente Secreto', phone: '2383847792' },
        items: [{ name: 'Termo', quantity: 2, price: 115 }],
      }],
    });
  }
  res.writeHead(404); res.end('{}');
});

async function pedir(base, ruta, clave) {
  const headers = clave ? { 'X-Bridge-Key': clave } : {};
  const res = await fetch(base + ruta, { headers });
  return { status: res.status, body: await res.json() };
}

(async () => {
  await new Promise((r) => ecwidFalso.listen(0, '127.0.0.1', r));
  process.env.ECWID_TOKEN = 'token-de-prueba-local';
  process.env.BRIDGE_API_KEY = 'clave-de-prueba-local-1234';
  process.env.ECWID_BASE_URL = `http://127.0.0.1:${ecwidFalso.address().port}`;
  const { server } = require('./server');
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const base = `http://127.0.0.1:${server.address().port}`;
  const clave = process.env.BRIDGE_API_KEY;
  try {
    let r = await pedir(base, '/v1/search?q=labial');
    check('sin clave -> 401', r.status === 401);
    r = await pedir(base, '/v1/search?q=labial', 'clave-mala-larga-0000');
    check('clave mala -> 401', r.status === 401);
    r = await pedir(base, '/v1/search?q=labial', clave);
    check('con clave -> 200 y encuentra', r.status === 200 && r.body.resultados.length === 1);

    r = await pedir(base, '/v1/product/1', clave);
    check('producto activado por ID -> 200', r.status === 200 && r.body.producto.nombre === 'Labial X');
    r = await pedir(base, '/v1/product/2', clave);
    check('producto desactivado por ID -> 404', r.status === 404);
    r = await pedir(base, '/v1/product/sku/09001', clave);
    check('producto activado por SKU -> 200', r.status === 200);
    r = await pedir(base, '/v1/product/sku/09002', clave);
    check('producto desactivado por SKU -> 404', r.status === 404);

    r = await pedir(base, '/v1/order?phone=5212383847792', clave);
    const texto = JSON.stringify(r.body);
    check('pedido -> 200 con estado y guía',
      r.status === 200 && r.body.pedidos[0].estadoEnvio === 'SHIPPED' &&
      r.body.pedidos[0].guia === '1234567890123456789012');
    check('pedido trae enlace Estafeta con guía',
      r.body.pedidos[0].enlaceRastreo === 'https://www.estafeta.com/rastrear-envio?rastreo=true&guia=1234567890123456789012' &&
      r.body.pedidos[0].numeroPedido === 12283);
    check('pedido teléfono coincide: artículos y total, sin nombre ni correo',
      !texto.includes('Cliente Secreto') && !texto.includes('secreto@example.com') &&
      r.body.pedidos[0].totalPedido === 2397 &&
      r.body.pedidos[0].articulos[0].nombre === 'Termo' &&
      r.body.pedidos[0].articulos[0].cantidad === 2 &&
      r.body.pedidos[0].articulos[0].subtotal === 230 && !('cliente' in r.body));
    r = await pedir(base, '/v1/order?phone=5212383847792');
    check('pedido sin clave -> 401', r.status === 401);

    // Respaldo por número de pedido (12 dic 2026): guía solo si teléfono coincide.
    r = await pedir(base, '/v1/order?phone=5212383847792&orderId=12303', clave);
    check('respaldo teléfono coincide -> guía',
      r.status === 200 && r.body.verificacion === 'telefono_coincide' &&
      r.body.pedidos[0].numeroPedido === 12303 &&
      r.body.pedidos[0].guia === '4355909746781780798160');
    check('respaldo verificado: artículos y total, sin nombre ni correo',
      !JSON.stringify(r.body).includes('Cliente Secreto') &&
      r.body.pedidos[0].totalPedido === 4844.5 &&
      r.body.pedidos[0].articulos[0].nombre === 'Termo');
    r = await pedir(base, '/v1/order?phone=5212383847792&orderId=12304', clave);
    check('respaldo teléfono NO coincide -> sin guía, artículos ni existencia',
      r.status === 200 && r.body.verificacion === 'no_coincide' &&
      r.body.pedidos.length === 0 &&
      !JSON.stringify(r.body).includes('9999999999999999999999') &&
      !JSON.stringify(r.body).includes('articulos'));
    r = await pedir(base, '/v1/order?phone=5212383847792&orderId=99999', clave);
    check('respaldo pedido inexistente -> misma respuesta vacía',
      r.status === 200 && r.body.verificacion === 'no_coincide' && r.body.pedidos.length === 0);
    r = await pedir(base, '/v1/order?phone=5212383847792&orderId=abc', clave);
    check('respaldo orderId inválido -> 400', r.status === 400);
  } finally {
    server.close();
    ecwidFalso.close();
  }
  console.log(`\nOK — ${pasadas} pruebas HTTP pasaron.`);
})().catch((e) => { console.error(e); process.exit(1); });
