// ecwid-bridge — lib.js
// Funciones puras (sin red): se pueden probar sin token con `node test-local.js`.
// Nada de este archivo toca Ecwid ni modifica stock.
'use strict';

// Quita acentos, pasa a minúsculas y deja solo letras, números y espacios.
function normalize(texto) {
  return String(texto || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9\s]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

// Quita etiquetas HTML de la descripción de Ecwid.
function stripHtml(html) {
  return String(html || '')
    .replace(/<[^>]*>/g, ' ')
    .replace(/&nbsp;/g, ' ')
    .replace(/&amp;/g, '&')
    .replace(/\s+/g, ' ')
    .replace(/\s+([.,;:!?])/g, '$1')
    .trim();
}

// Singular aproximado en español: agendas->agenda, flores->flor, luces->luz.
function raizPalabra(palabra) {
  const w = String(palabra || '');
  if (w.length > 4 && w.endsWith('ces')) return w.slice(0, -3) + 'z';
  if (w.length > 4 && /(les|res|nes|des)$/.test(w)) return w.slice(0, -2);
  if (w.length > 3 && w.endsWith('s')) return w.slice(0, -1);
  return w;
}

// Consulta canónica: singular y sin duplicados («agendas agendas» -> [agenda]).
// Caso real 12 dic 2026: /v1/search corrió, Nea respondió sin LLM, pero cero
// resultados porque el catálogo dice «Agenda ...» en singular.
function normalizarConsulta(texto) {
  const vistas = new Set();
  const palabras = [];
  for (const w of normalize(texto).split(/\s+/).filter(Boolean)) {
    const raiz = raizPalabra(w);
    if (raiz && !vistas.has(raiz)) { vistas.add(raiz); palabras.push(raiz); }
  }
  return palabras;
}

// Puntaje de un producto frente a las palabras buscadas.
// 1000 = SKU exacto · 100 = todas las palabras en el nombre · 50 = alguna palabra · 0 = nada.
function scoreProduct(producto, palabrasCrudas) {
  const palabras = normalizarConsulta((palabrasCrudas || []).join(' '));
  if (!palabras.length) return 0;
  const nombre = normalize(producto.nombreNorm || producto.nombre || '');
  const destino = nombre.split(/\s+/).filter(Boolean).map(raizPalabra);
  const sku = normalize(producto.sku || '');
  const consulta = palabras.join(' ');
  if (sku && (sku === consulta || sku === palabras.join(''))) return 1000;
  // Parcial por prefijo: agenda/agen encuentra Agenda; agenda 2027 exige ambas.
  const coincide = (w) => destino.some((d) => d.startsWith(w) || (d.length >= 3 && w.startsWith(d)));
  if (palabras.every(coincide)) return 100;
  if (palabras.some(coincide)) return 50;
  return 0;
}

// Variantes del teléfono para buscar al cliente en Ecwid.
// WhatsApp llega como 521238... o +52 1 238...; en Ecwid el teléfono quedó como se capturó en el pedido.
function phoneVariants(telefono) {
  const digitos = String(telefono || '').replace(/\D/g, '');
  const variantes = [];
  const push = (v) => { if (v && v.length >= 10 && !variantes.includes(v)) variantes.push(v); };
  push(digitos);                 // tal cual
  if (digitos.startsWith('521')) push(digitos.slice(3));   // sin 521
  if (digitos.startsWith('52')) push(digitos.slice(2));    // sin 52
  push(digitos.slice(-10));      // últimos 10 dígitos
  return variantes;
}

// Recorta el objeto de producto de Ecwid a solo lo que el agente necesita.
function slimProduct(p) {
  return {
    id: p.id,
    // Seguridad 11 (12 dic 2026): el nombre sale sin etiquetas HTML; un
    // <script> en el nombre no debe viajar crudo al agente/panel.
    nombre: stripHtml(p.name || ''),
    nombreNorm: normalize(p.name),
    sku: p.sku || '',
    precio: p.price,
    precioComparacion: p.compareToPrice || null,
    enStock: p.inStock === true && (p.quantity === undefined || p.quantity > 0),
    cantidad: typeof p.quantity === 'number' ? p.quantity : null,
    habilitado: p.enabled === true,
    url: p.url || '',
    foto: p.thumbnailUrl || '',
  };
}

// Detalle completo de un producto (precio, opciones y variantes con su stock).
function detalleProducto(p) {
  const base = slimProduct(p);
  base.descripcion = stripHtml(p.description || '').slice(0, 500);
  base.opciones = (p.options || []).map((o) => ({
    nombre: o.title || '',
    opciones: (o.choices || []).map((c) => c.text || ''),
  }));
  base.variantes = (p.combinations || []).map((c) => ({
    sku: c.sku || '',
    precio: c.price,
    cantidad: typeof c.quantity === 'number' ? c.quantity : null,
    enStock: c.inStock === true,
    opciones: (c.options || []).map((o) => o.value || ''),
  }));
  return base;
}

// Enlace oficial de rastreo Estafeta con la guía en la URL (12 dic 2026,
// captura 21:41: la respuesta daba guía sin enlace). Solo guía/código de
// 10 o 22 dígitos; otro formato no se disfraza de enlace de rastreo.
function enlaceEstafeta(guia) {
  const digitos = String(guia || '').replace(/\D/g, '');
  if (![10, 22].includes(digitos.length)) return '';
  return `https://www.estafeta.com/rastrear-envio?rastreo=true&guia=${digitos}`;
}

// Recorta un pedido a número, fecha, estado, guía y enlace de rastreo.
// 19 dic 2026 (caso VR): artículos/cantidad/precio/total SOLO cuando el
// servidor ya verificó que el teléfono de WhatsApp coincide con el pedido
// (incluirDetalle=true). Por defecto nunca salen; nombre/correo/dirección
// nunca salen en ningún caso.
function slimOrder(o, incluirDetalle = false) {
  const guia = String(o.trackingNumber || '').replace(/\D/g, '');
  const pedido = {
    numeroPedido: o.orderNumber || o.id || null,
    fechaPedido: o.createDate || null,
    estadoPago: o.paymentStatus,
    estadoEnvio: o.fulfillmentStatus,
    guia,
    enlaceRastreo: enlaceEstafeta(guia),
  };
  if (incluirDetalle) {
    pedido.articulos = (Array.isArray(o.items) ? o.items : []).slice(0, 50).map((it) => {
      const cantidad = Number(it && it.quantity) || 0;
      const precio = Number(it && it.price) || 0;
      return {
        nombre: stripHtml((it && it.name) || ''),
        cantidad,
        precio,
        subtotal: Math.round(cantidad * precio * 100) / 100,
      };
    }).filter((it) => it.nombre && it.cantidad > 0);
    pedido.totalPedido = typeof o.total === 'number' ? o.total : null;
  }
  return pedido;
}

// Recorta un cupón a lo vigente.
function slimCoupon(c) {
  return {
    codigo: c.code || '',
    nombre: c.name || '',
    tipoDescuento: c.discountType || '',
    descuento: c.discount,
    expira: c.expirationDate || null,
    habilitado: c.enabled !== false,
  };
}

// ¿El teléfono de WhatsApp coincide con el del pedido? Compara últimos 10
// dígitos contra envío/facturación (y cliente, si el puente lo trae).
// Respaldo 12 dic 2026: sin pedidos por teléfono se pide número de pedido,
// pero la guía SOLO sale si el teléfono coincide; si no, no se confirma
// ni que el pedido exista.
function telefonoCoincidePedido(pedido, telefono, telefonoCliente) {
  const ult10 = (v) => String(v || '').replace(/\D/g, '').slice(-10);
  const buscado = ult10(telefono);
  if (buscado.length < 10) return false;
  const candidatos = [
    pedido && pedido.shippingPerson && pedido.shippingPerson.phone,
    pedido && pedido.billingPerson && pedido.billingPerson.phone,
    pedido && pedido.phone,
    telefonoCliente,
  ];
  return candidatos.some((c) => ult10(c) === buscado);
}

function cuponVigente(c) {
  if (!c || c.enabled === false) return false;
  if (!c.expirationDate) return true;
  return new Date(c.expirationDate).getTime() > Date.now();
}

module.exports = {
  normalize,
  raizPalabra,
  normalizarConsulta,
  stripHtml,
  scoreProduct,
  phoneVariants,
  slimProduct,
  detalleProducto,
  slimOrder,
  enlaceEstafeta,
  telefonoCoincidePedido,
  slimCoupon,
  cuponVigente,
};
