// Pruebas locales del puente (sin red, sin token): node test-local.js
// Comprueba las funciones puras de lib.js con datos de ejemplo de MakeUpStore.
'use strict';

const {
  normalize,
  scoreProduct,
  phoneVariants,
  slimProduct,
  detalleProducto,
  slimOrder,
  cuponVigente,
} = require('./lib');

let pasadas = 0;
function check(nombre, cond) {
  if (!cond) { console.error('FALLO:', nombre); process.exit(1); }
  pasadas += 1;
  console.log('ok -', nombre);
}

// normalize quita acentos y minúsculas
check('normalize quita acentos', normalize('Cortina Luz LED Cálida') === 'cortina luz led calida');
check('normalize limpia símbolos', normalize('Kit 4 Peines & Cepillos!') === 'kit 4 peines cepillos');

// scoreProduct: SKU exacto gana, luego todas las palabras, luego alguna
const prod = slimProduct({
  id: 880694439, sku: '09120', name: 'Cortina Luz led 3x3 Luz Cálida',
  price: 55, quantity: 10, inStock: true, enabled: true,
  url: 'https://makeupstoremx.com/products/cortina', thumbnailUrl: 'https://x/y.jpg',
});
check('SKU exacto = 1000', scoreProduct(prod, ['09120']) === 1000);
check('todas las palabras = 100', scoreProduct(prod, ['cortina', 'luz']) === 100);
check('alguna palabra = 50', scoreProduct(prod, ['cortina', 'zapatos']) === 50);
check('sin coincidencia = 0', scoreProduct(prod, ['zapatos']) === 0);
check('slimProduct marca enStock', prod.enStock === true && prod.precio === 55);

// phoneVariants genera las formas para buscar al cliente
const vars = phoneVariants('+52 1 238 384 7792');
check('variantes incluyen dígitos completos', vars.includes('5212383847792'));
check('variantes incluyen últimos 10 dígitos', vars.includes('2383847792'));
check('variantes sin duplicados', new Set(vars).size === vars.length);

// detalleProducto recorta opciones y variantes
const det = detalleProducto({
  id: 1, name: 'Labial X', price: 49, quantity: 5, inStock: true, enabled: true, sku: '09001',
  description: '<p>Labial <b>mate</b>.</p>',
  options: [{ title: 'Tono', type: 'SELECT', choices: [{ text: 'Rojo' }, { text: 'Rosa' }] }],
  combinations: [{ sku: '09001-R', price: 49, quantity: 2, inStock: true, options: [{ value: 'Rojo' }] }],
});
check('descripcion sin HTML', det.descripcion === 'Labial mate.');
check('opciones recortadas', det.opciones[0].opciones.join(',') === 'Rojo,Rosa');
check('variantes recortadas', det.variantes[0].cantidad === 2);

// slimOrder recorta pedidos
const ped = slimOrder({
  orderNumber: 12283, createDate: '2026-11-30T10:00:00Z', total: 2397,
  paymentStatus: 'PAID', fulfillmentStatus: 'SHIPPED', trackingNumber: '5056646184',
  items: [{ name: 'Termo', quantity: 2, price: 115 }],
});
check('pedido recortado', ped.numero === 12283 && ped.guia === '5056646184' && ped.productos[0].cantidad === 2);

// cuponVigente respeta expiración y habilitado
check('cupón vigente sin expiración', cuponVigente({ enabled: true }) === true);
check('cupón expirado no vigente', cuponVigente({ enabled: true, expirationDate: '2020-01-01' }) === false);
check('cupón deshabilitado no vigente', cuponVigente({ enabled: false, expirationDate: '2099-01-01' }) === false);

console.log(`\nOK — ${pasadas} pruebas pasaron.`);
