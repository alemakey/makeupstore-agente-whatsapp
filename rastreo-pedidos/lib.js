'use strict';
const crypto=require('node:crypto');
const PAY={PAID:'pagado',AWAITING_PAYMENT:'esperando pago',PARTIALLY_PAID:'pago parcial',REFUNDED:'reembolsado',PARTIALLY_REFUNDED:'reembolso parcial',CANCELLED:'cancelado',INCOMPLETE:'incompleto'};
const FUL={AWAITING_PROCESSING:'en preparación',PROCESSING:'en preparación',READY_FOR_PICKUP:'listo para recoger en sucursal',OUT_FOR_DELIVERY:'en reparto',SHIPPED:'enviado',DELIVERED:'entregado',WILL_NOT_DELIVER:'sin entrega',RETURNED:'devuelto'};
const digits=v=>String(v||'').replace(/\D/g,'');
function phoneVariants(v){const d=digits(v),out=[];const push=x=>{if(x&&x.length>=10&&!out.includes(x))out.push(x)};
 if(d.length===10){push('52'+d);push('521'+d)} push(d); if(d.startsWith('521'))push('52'+d.slice(3)); if(d.startsWith('52'))push('521'+d.slice(2)); push(d.slice(-10)); return out}
function orderPhone(o){return digits((o.shippingPerson&&o.shippingPerson.phone)||(o.billingPerson&&o.billingPerson.phone)||o.phone||'')}
function slimOrder(o){return {id:String(o.orderNumber||o.id||''),paymentStatus:o.paymentStatus||'',fulfillmentStatus:o.fulfillmentStatus||'',trackingNumber:digits(o.trackingNumber||''),phone:orderPhone(o),updateDate:o.updateDate||o.createDate||null}}
function eventKey(o){return crypto.createHash('sha256').update([o.id,o.paymentStatus,o.fulfillmentStatus,o.trackingNumber].join('|')).digest('hex')}
function trackingLink(g){return [10,22].includes(g.length)?`https://www.estafeta.com/rastrear-envio?rastreo=true&guia=${g}`:''}
function orderMessage(o,prev){const lines=[`Hola, te escribimos de MakeUpStore sobre tu pedido ${o.id}.`];
 if(!prev||prev.paymentStatus!==o.paymentStatus)lines.push(`Pago: ${PAY[o.paymentStatus]||o.paymentStatus}.`);
 if(!prev||prev.fulfillmentStatus!==o.fulfillmentStatus||prev.trackingNumber!==o.trackingNumber)lines.push(`Envío: ${FUL[o.fulfillmentStatus]||o.fulfillmentStatus}.`);
 if(o.trackingNumber&&(o.fulfillmentStatus==='SHIPPED'||o.fulfillmentStatus==='OUT_FOR_DELIVERY')){lines.push(`Guía Estafeta: ${o.trackingNumber}`);const l=trackingLink(o.trackingNumber);if(l)lines.push(`Rastrea tu paquete aquí:\n${l}`)}
 if(o.fulfillmentStatus==='DELIVERED')lines.push('Tu pedido aparece como entregado. Si no lo recibiste, respóndenos por aquí y una persona del equipo lo revisa.');
 else if(['WILL_NOT_DELIVER','RETURNED'].includes(o.fulfillmentStatus))lines.push('Vemos una incidencia con la entrega. Una persona del equipo lo revisa y te contacta por este medio.');
 else lines.push('Te avisaremos por este WhatsApp cuando cambie el estatus.');
 return lines.join('\n\n')}
function classifyTracking(text){const t=String(text||'').toLowerCase();
 if(/incidencia|no entreg|rechaz|devuel|return|direcci[oó]n incorrecta|ausente/.test(t))return 'incidencia';
 if(/entregad|delivered/.test(t))return 'entregado';
 if(/reparto|out for delivery|en ruta de entrega/.test(t))return 'en_reparto';
 if(/tr[aá]nsito|transit|recibid|en camino|salida|arribo|llegada/.test(t))return 'en_transito';
 return 'actualizacion'}
function trackingMessage(o,ev){const label={entregado:'entregado',en_reparto:'en reparto',incidencia:'con una incidencia',en_transito:'en tránsito',actualizacion:'con una actualización'}[ev.kind]||'actualizado';
 const lines=[`Hola, actualización de tu pedido ${o.id} de MakeUpStore.`,`Estafeta reporta tu paquete ${label}.`];
 if(ev.description)lines.push(String(ev.description).slice(0,300));
 if(ev.location)lines.push(`Ubicación reportada: ${String(ev.location).slice(0,160)}`);
 if(o.trackingNumber){lines.push(`Guía Estafeta: ${o.trackingNumber}`);const l=trackingLink(o.trackingNumber);if(l)lines.push(l)}
 if(ev.kind==='incidencia')lines.push('Una persona del equipo lo revisa y te contacta por este medio.');
 else if(ev.kind==='entregado')lines.push('Si no lo recibiste, respóndenos por aquí y una persona del equipo lo revisa.');
 return lines.join('\n\n')}
function getPath(obj,path){return String(path||'').split('.').filter(Boolean).reduce((a,k)=>a==null?a:a[k],obj)}
module.exports={digits,phoneVariants,slimOrder,eventKey,trackingLink,orderMessage,classifyTracking,trackingMessage,getPath,PAY,FUL};
