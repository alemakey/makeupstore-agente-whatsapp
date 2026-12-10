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

// Puntaje de un producto frente a las palabras buscadas.
// 1000 = SKU exacto · 100 = todas las palabras en el nombre · 50 = alguna palabra · 0 = nada.
function scoreProduct(producto, palabras) {
  const nombre = producto.nombreNorm || '';
  const sku = normalize(producto.sku || '');
  const consulta = palabras.join(' ');
  if (sku && (sku === consulta || sku === palabras.join(''))) return 1000;
  if (palabras.every((w) => nombre.includes(w))) return 100;
  if (palabras.some((w) => nombre.includes(w))) return 50;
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
    nombre: p.name,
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

// Recorta un pedido de Ecwid a solo lo que el agente necesita para dar seguimiento.
function slimOrder(o) {
  return {
    numero: o.orderNumber,
    fecha: o.createDate,
    total: o.total,
    estadoPago: o.paymentStatus,
    estadoEnvio: o.fulfillmentStatus,
    guia: o.trackingNumber || '',
    productos: (o.items || []).map((i) => ({
      nombre: i.name,
      cantidad: i.quantity,
      precio: i.price,
    })),
  };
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

function cuponVigente(c) {
  if (!c || c.enabled === false) return false;
  if (!c.expirationDate) return true;
  return new Date(c.expirationDate).getTime() > Date.now();
}

module.exports = {
  normalize,
  stripHtml,
  scoreProduct,
  phoneVariants,
  slimProduct,
  detalleProducto,
  slimOrder,
  slimCoupon,
  cuponVigente,
};
