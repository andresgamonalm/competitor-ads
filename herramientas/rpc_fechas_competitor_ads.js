/* competitor-ads — cosecha de fechas vía el RPC interno del Centro de Transparencia.
   Pegar en la consola (o en javascript_tool) estando en adstransparency.google.com.
   Descubierto 2026-08-24. Reemplaza al raspado del diálogo: mucho más rápido y fiable. */

// 1) Capturar el token XSRF: se envía como cabecera en cada XHR a SearchCreatives.
(function(){
  if (window.__XT) return;
  const oo = XMLHttpRequest.prototype.open, osr = XMLHttpRequest.prototype.setRequestHeader;
  XMLHttpRequest.prototype.open = function(m,u){ this.__u=u; return oo.apply(this,arguments); };
  XMLHttpRequest.prototype.setRequestHeader = function(k,v){
    try{ if(String(k).toLowerCase()==='x-framework-xsrf-token' && String(this.__u).indexOf('SearchCreatives')>=0) window.__XT=v; }catch(e){}
    return osr.apply(this,arguments);
  };
})();
// Para forzar el disparo: history.pushState({},'','/advertiser/<AR>?region=CL');
//                        window.dispatchEvent(new PopStateEvent('popstate',{state:{}}));

// 2) Llamada al RPC. 2152 = código de región Chile.
window.__rpc = async function(adv, pageSize, token){
  const req = {"2": pageSize||40, "3":{"8":[2152],"12":{"1":"","2":true},"13":{"1":[adv]}}, "7":{"1":1,"2":0,"3":2152}};
  if (token) req["4"] = token;                       // token de paginación (viene en j["2"])
  const r = await fetch('/anji/_/rpc/SearchService/SearchCreatives', {
    method:'POST',
    headers:{'content-type':'application/x-www-form-urlencoded;charset=UTF-8','x-same-domain':'1','x-framework-xsrf-token':window.__XT},
    body:'f.req='+encodeURIComponent(JSON.stringify(req)),
    credentials:'include'
  });
  return {s:r.status, t:await r.text()};
};

/* Estructura de la respuesta (JSON):
   j["1"] = array de creatividades, cada una:
       "1"  advertiser id (AR...)
       "2"  creative id (CR...)
       "3"  contenido (iframe/preview)
       "4"  formato  (1=texto, 2=imagen, 3=video)  <-- verificar por marca
       "6"  {"1": epoch_s, "2": nanos}  primera vez que se mostró
       "7"  {"1": epoch_s, "2": nanos}  ÚLTIMA vez que se mostró   <-- la fecha del panel
       "12" nombre legal del anunciante
       "13" número de variaciones
   j["2"] = token de la página siguiente (string). Ausente/vacío = fin.
   j["5"] = total aproximado de anuncios.                                          */

window.__fmt = e => new Date(Number(e)*1000).toLocaleDateString('sv-SE').replace(/-/g,'');

window.__harvest = async function(adv, maxPages){
  const M={}, F={}; let tok=null, pages=0;
  while (pages < (maxPages||40)){
    const o = await window.__rpc(adv, 40, tok);
    if (o.s !== 200) break;
    let j; try{ j = JSON.parse(o.t); }catch(e){ break; }
    const arr = j["1"] || [];
    for (const it of arr){
      const id = it["2"], ls = it["7"] && it["7"]["1"];
      if (id && ls){ M[id] = window.__fmt(ls); F[id] = it["4"]; }
    }
    pages++;
    tok = (typeof j["2"]==='string' && j["2"]) ? j["2"] : null;
    if (!tok || !arr.length) break;
    await new Promise(r=>setTimeout(r,200));
  }
  window.__M = M; window.__F = F;
  return 'paginas='+pages+' n='+Object.keys(M).length;
};

// 3) Devolver fechas en el mismo orden que la lista enviada.
//    IMPORTANTE: javascript_tool bloquea salidas que parecen base64 -> nunca devolver los CR.
window.__ask = ids => ids.map(i => window.__M[i] || '0').join(',');
