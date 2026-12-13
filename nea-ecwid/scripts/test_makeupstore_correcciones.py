import sys, types
sys.modules.setdefault('httpx', types.SimpleNamespace(AsyncClient=object))
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.makeupstore import respuesta_makeupstore
from app.ecwid import consulta_producto_obligatoria, consulta_pedido_obligatoria, respuesta_productos_ecwid, respuesta_pedido_ecwid
checks=[]
def ck(n,c): checks.append((n,bool(c)))
for q in ['hola','info','quiero información']:
 ck(q,'asistente de MakeUpStore' in respuesta_makeupstore(q)[0])
for q,needle in [('¿cuánto cuesta el embio?','$279'),('¿tienen malloreo?','desde 1 pieza'),('¿dónde están?','5 Norte'),('¿abren domingo?','Domingo cerrado'),('¿puedo recojer?','recoger'),('¿aceptan pago contra entrega?','No confirmo'),('¿hay descuento?','No tengo una promoción confirmada'),('¿cómo compro?','cuántas piezas'),('quiero factura','facturación'),('me llegó otro producto','foto'),('tiene garantía','video'),('estoy molesto','persona del equipo'),('gracias','Con gusto')]:
 ck(q,needle in respuesta_makeupstore(q)[0])
ck('humano handoff',respuesta_makeupstore('quiero un umano')[1]=='lead_request')
ck('reclamo no promete','no te prometo' in respuesta_makeupstore('faltaron productos')[0])
ck('agendas singular',consulta_producto_obligatoria('¿qué agendas agendas tiene?')=='agenda')
ck('foto producto',consulta_producto_obligatoria('foto de agenda 2027')=='agenda 2027')
ck('envio no pedido',not consulta_pedido_obligatoria('¿cuánto cuesta el envío?'))
ck('guia pedido',consulta_pedido_obligatoria('me das mi gia'))
prod=respuesta_productos_ecwid({'ok':True,'resultados':[{'nombre':'Agenda flores 2027','precio':45,'enStock':True,'cantidad':None,'habilitado':True,'url':'https://makeupstoremx.com/agenda'}]})
ck('stock sin cantidad', 'disponible' in prod and '$45' in prod)
ped=respuesta_pedido_ecwid({'ok':True,'pedidos':[{'numeroPedido':12304,'estadoEnvio':'SHIPPED','estadoPago':'PAID','guia':'9999999999999999999999','enlaceRastreo':'https://www.estafeta.com/rastrear-envio?rastreo=true&guia=9999999999999999999999'}]})
ck('guia enlace','estafeta.com' in ped and '12304' in ped)
reclamo=respuesta_makeupstore('Mi pedido llegó abierto',['Me das mi guía','12304'],['Este es tu pedido 12304: Guía Estafeta: 9999999999999999999999'])
ck('reclamo contexto 12304','pedido 12304' in reclamo[0] and reclamo[1]=='reclamo')
ck('reclamo pide video fotos','video' in reclamo[0] and 'fotos' in reclamo[0])
ck('reclamo no horario ni lista','Abrimos' not in reclamo[0] and 'varios pedidos' not in reclamo[0] and 'número de pedido' not in reclamo[0])
ck('abierto tienda horario','Abrimos' in respuesta_makeupstore('¿está abierto hoy?')[0])
for n,c in checks: print(('OK ' if c else 'FALLA ')+n)
print(f"{sum(c for _,c in checks)}/{len(checks)}")
raise SystemExit(0 if all(c for _,c in checks) else 1)
