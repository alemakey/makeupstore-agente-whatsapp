'use strict';const test=require('node:test');const assert=require('node:assert');
const {phoneVariants,slimOrder,eventKey,orderMessage,classifyTracking,trackingMessage}=require('../lib');
test('teléfono MX variantes',()=>{assert.deepEqual(phoneVariants('238 147 1590').slice(0,2),['522381471590','5212381471590'])});
test('pedido enviado trae guía y enlace, sin datos personales',()=>{const o=slimOrder({orderNumber:12312,paymentStatus:'PAID',fulfillmentStatus:'SHIPPED',trackingNumber:'1234567890',shippingPerson:{phone:'6861235639',name:'X'}});
 const m=orderMessage(o,{paymentStatus:'PAID',fulfillmentStatus:'PROCESSING',trackingNumber:''});assert.match(m,/Guía Estafeta: 1234567890/);assert.match(m,/estafeta\.com/);assert.doesNotMatch(m,/6861235639/)});
test('dedupe key estable y cambia con estatus',()=>{const a={id:'1',paymentStatus:'PAID',fulfillmentStatus:'PROCESSING',trackingNumber:''};
 assert.equal(eventKey(a),eventKey({...a}));assert.notEqual(eventKey(a),eventKey({...a,fulfillmentStatus:'SHIPPED'}))});
test('clasifica rastreo e incidencia',()=>{assert.equal(classifyTracking('En reparto'),'en_reparto');assert.equal(classifyTracking('No entregado, dirección incorrecta'),'incidencia');
 assert.match(trackingMessage({id:'1',trackingNumber:'1234567890'},{kind:'incidencia',description:'Dirección incorrecta'}),/persona del equipo/)});
