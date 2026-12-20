'use strict';
// Servicio separado: NO modifica Ecwid ni Vocero. Solo GET a Ecwid y
// POST /api/bot/messages|handoff al CRM (contrato ya usado por Nea en app/crm.py).
const fs=require('node:fs');const path=require('node:path');
const {phoneVariants,slimOrder,eventKey,orderMessage,classifyTracking,trackingMessage,getPath}=require('./lib');
const env=(k,d='')=>process.env[k]||d;
const CFG={storeId:env('ECWID_STORE_ID','34042488'),ecwidToken:env('ECWID_TOKEN'),crmBase:env('CRM_BASE_URL','http://crm:3000').replace(/\/$/,''),crmKey:env('CRM_BOT_API_KEY'),
 notify:env('NOTIFY_ENABLED','false')==='true',pollMs:Number(env('POLL_SECONDS','300'))*1000,trackMs:Number(env('TRACKING_POLL_SECONDS','7200'))*1000,
 lookbackDays:Number(env('LOOKBACK_DAYS','14')),stateFile:env('STATE_FILE','/data/state.json'),baseline:env('BASELINE_ON_FIRST_RUN','true')==='true',
 trackUrl:env('ESTAFETA_TRACKING_URL'),trackMethod:env('ESTAFETA_TRACKING_METHOD','GET'),trackHeaders:env('ESTAFETA_TRACKING_HEADERS_JSON','{}'),
 trackBody:env('ESTAFETA_TRACKING_BODY_TEMPLATE'),statusPath:env('ESTAFETA_STATUS_PATH','status'),descPath:env('ESTAFETA_DESCRIPTION_PATH','description'),
 locPath:env('ESTAFETA_LOCATION_PATH','location'),datePath:env('ESTAFETA_DATE_PATH','date'),humanWebhook:env('HUMAN_ALERT_WEBHOOK_URL')};
function loadState(){try{return JSON.parse(fs.readFileSync(CFG.stateFile,'utf8'))}catch{return {orders:{},sent:{},pendingHuman:[],lastEcwidPoll:null,initialized:false}}}
function saveState(s){fs.mkdirSync(path.dirname(CFG.stateFile),{recursive:true});const tmp=CFG.stateFile+'.tmp';fs.writeFileSync(tmp,JSON.stringify(s,null,2));fs.renameSync(tmp,CFG.stateFile)}
async function req(url,opts={},timeout=15000){const c=new AbortController();const t=setTimeout(()=>c.abort(),timeout);
 try{const r=await fetch(url,{...opts,signal:c.signal});const text=await r.text();let data;try{data=JSON.parse(text)}catch{data={raw:text}}
  if(!r.ok){const e=new Error(`${url} -> ${r.status}`);e.status=r.status;e.data=data;throw e}return data}finally{clearTimeout(t)}}
async function ecwidOrders(){const from=new Date(Date.now()-CFG.lookbackDays*864e5).toISOString();let offset=0,total=Infinity;const out=[];
 while(offset<total){const q=new URLSearchParams({limit:'100',offset:String(offset),updatedFrom:from});
  const d=await req(`https://app.ecwid.com/api/v3/${CFG.storeId}/orders?${q}`,{headers:{Authorization:`Bearer ${CFG.ecwidToken}`,Accept:'application/json'}});
  total=d.total||0;for(const o of d.items||[])out.push(slimOrder(o));offset+=d.count||0;if(!d.count)break}return out}
async function crmContext(phone){for(const id of phoneVariants(phone)){try{const d=await req(`${CFG.crmBase}/api/bot/context?waIdentity=${encodeURIComponent(id)}`,{headers:{'X-API-Key':CFG.crmKey}});
   const conv=d.conversation||{};if(conv.id)return {id:String(conv.id),windowOpen:conv.windowOpen!==false,aiEnabled:conv.aiEnabled!==false,identity:id}}catch(e){if(e.status!==404)throw e}}return null}
async function handoff(state,order,reason,detail,conv){const item={at:new Date().toISOString(),orderId:order.id,reason,detail};
 if(!state.pendingHuman.some(x=>x.orderId===item.orderId&&x.reason===reason&&x.detail===detail))state.pendingHuman.push(item);
 console.error('HUMANO',JSON.stringify(item));
 if(conv&&CFG.notify){try{await req(`${CFG.crmBase}/api/bot/handoff`,{method:'POST',headers:{'X-API-Key':CFG.crmKey,'Content-Type':'application/json'},body:JSON.stringify({conversationId:conv.id,reason:'error'})})}catch(e){console.error('handoff CRM falló',e.message)}}
 if(CFG.humanWebhook){try{await req(CFG.humanWebhook,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(item)})}catch(e){console.error('webhook humano falló',e.message)}}}
async function notify(state,order,text,key){if(state.sent[key])return 'duplicado';
 if(!CFG.notify){console.log('DRY-RUN aviso',order.id,text.replace(/\n/g,' | '));state.sent[key]={at:new Date().toISOString(),dryRun:true};return 'dry-run'}
 const conv=await crmContext(order.phone);
 if(!conv){await handoff(state,order,'sin_conversacion_vocero','No hay conversación Vocero para el teléfono del pedido; no se puede mandar WhatsApp libre ni plantilla con la API actual.',null);return 'humano'}
 if(!conv.windowOpen||!conv.aiEnabled){await handoff(state,order,conv.windowOpen?'ia_pausada':'ventana_24h_cerrada','Se requiere plantilla aprobada o atención humana; la API bot actual solo manda texto libre.',conv);return 'humano'}
 await req(`${CFG.crmBase}/api/bot/messages`,{method:'POST',headers:{'X-API-Key':CFG.crmKey,'Content-Type':'application/json'},body:JSON.stringify({conversationId:conv.id,text})});
 state.sent[key]={at:new Date().toISOString(),conversationId:conv.id};return 'enviado'}
async function pollEcwid(state){const orders=await ecwidOrders();const first=!state.initialized;
 for(const o of orders){if(!o.id)continue;const prev=state.orders[o.id];const key='ecwid:'+eventKey(o);
  const changed=!prev||prev.paymentStatus!==o.paymentStatus||prev.fulfillmentStatus!==o.fulfillmentStatus||prev.trackingNumber!==o.trackingNumber;
  if(changed&&!(first&&CFG.baseline)){try{await notify(state,o,orderMessage(o,prev),key);
    if(['WILL_NOT_DELIVER','RETURNED'].includes(o.fulfillmentStatus))await handoff(state,o,'incidencia_ecwid',o.fulfillmentStatus,await crmContext(o.phone).catch(()=>null));
   }catch(e){console.error('aviso Ecwid falló',o.id,e.message);await handoff(state,o,'error_aviso_ecwid',e.message,null);continue}}
  state.orders[o.id]={...o,lastSeenAt:new Date().toISOString(),tracking:prev&&prev.trackingNumber===o.trackingNumber?prev.tracking:null,nextTrackingAt:prev&&prev.trackingNumber===o.trackingNumber?prev.nextTrackingAt:null}}
 state.initialized=true;state.lastEcwidPoll=new Date().toISOString();saveState(state);
 console.log(`Ecwid: ${orders.length} pedidos revisados${first&&CFG.baseline?' (línea base, sin avisos viejos)':''}`)}
async function fetchTracking(guia){if(!CFG.trackUrl)return null;const url=CFG.trackUrl.replaceAll('{guia}',encodeURIComponent(guia));
 let headers={Accept:'application/json'};try{headers={...headers,...JSON.parse(CFG.trackHeaders)}}catch{throw new Error('ESTAFETA_TRACKING_HEADERS_JSON inválido')}
 const opts={method:CFG.trackMethod,headers};
 if(CFG.trackMethod!=='GET'&&CFG.trackBody){opts.body=CFG.trackBody.replaceAll('{guia}',guia);headers['Content-Type']=headers['Content-Type']||'application/json'}
 const d=await req(url,opts);const status=getPath(d,CFG.statusPath),desc=getPath(d,CFG.descPath);
 const text=[status,desc].filter(Boolean).join(' - ');if(!text)throw new Error('respuesta Estafeta sin estatus en rutas configuradas');
 return {kind:classifyTracking(text),description:desc||status,location:getPath(d,CFG.locPath)||'',date:getPath(d,CFG.datePath)||'',rawStatus:String(status||'')} }
async function pollTracking(state){if(!CFG.trackUrl){console.log('Rastreo Estafeta: sin ESTAFETA_TRACKING_URL, solo se manda enlace oficial al enviarse.');return}
 const now=Date.now();
 for(const o of Object.values(state.orders)){if(!o.trackingNumber||!['SHIPPED','OUT_FOR_DELIVERY'].includes(o.fulfillmentStatus))continue;
  if(o.nextTrackingAt&&Date.parse(o.nextTrackingAt)>now)continue;
  try{const ev=await fetchTracking(o.trackingNumber);const sig=[ev.kind,ev.description,ev.location,ev.date].join('|');
   if(!o.tracking||o.tracking.sig!==sig){await notify(state,o,trackingMessage(o,ev),'estafeta:'+o.id+':'+Buffer.from(sig).toString('base64url'));
    if(ev.kind==='incidencia')await handoff(state,o,'incidencia_estafeta',ev.description,await crmContext(o.phone).catch(()=>null));
    o.tracking={...ev,sig,at:new Date().toISOString()}}
   o.nextTrackingAt=new Date(now+(ev.kind==='entregado'?864e5:CFG.trackMs)).toISOString();
  }catch(e){console.error('rastreo falló',o.id,e.message);o.nextTrackingAt=new Date(now+CFG.trackMs).toISOString();
   await handoff(state,o,'error_rastreo_estafeta',e.message,null)}}
 saveState(state)}
async function main(){if(!CFG.ecwidToken||!CFG.crmKey){console.error('Faltan ECWID_TOKEN o CRM_BOT_API_KEY');process.exit(1)}
 const state=loadState();console.log(`rastreo-pedidos arriba notify=${CFG.notify} poll=${CFG.pollMs/1000}s tracking=${CFG.trackMs/1000}s`);
 const run=async(fn,name)=>{try{await fn(state)}catch(e){console.error(name,e.message)}};
 await run(pollEcwid,'Ecwid');await run(pollTracking,'Estafeta');
 setInterval(()=>run(pollEcwid,'Ecwid'),CFG.pollMs);setInterval(()=>run(pollTracking,'Estafeta'),Math.min(CFG.trackMs,3600000));}
if(require.main===module)main();
module.exports={CFG,loadState,saveState,fetchTracking};
