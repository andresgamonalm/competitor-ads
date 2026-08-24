# Cosecha de fechas por RPC

El Centro de Transparencia **no publica la fecha en la grilla**: sólo dentro de la ficha
individual de cada anuncio. Abrir 247 fichas una por una es lento y se cuelga.

En su lugar se llama al RPC interno que la propia página usa para pintar la grilla:

```
POST /anji/_/rpc/SearchService/SearchCreatives
```

Devuelve, por creatividad, el `id`, el formato y **la última vez que se mostró** — que es la fecha
que aparece en cada tarjeta del panel.

## Cómo se usa

1. Abrir `adstransparency.google.com` en el Chrome del usuario y navegar a un anunciante.
2. Pegar `rpc_fechas_competitor_ads.js` en la consola. El script engancha `XMLHttpRequest` para
   capturar el token XSRF (`x-framework-xsrf-token`), que la página envía en cada llamada.
   Si el token no aparece, forzar una navegación interna:
   ```js
   history.pushState({},'','/advertiser/AR10885888731072430081?region=CL');
   window.dispatchEvent(new PopStateEvent('popstate',{state:{}}));
   ```
3. Cosechar todas las páginas de un anunciante:
   ```js
   await __harvest('AR10885888731072430081')   // → "paginas=3 n=77"
   ```
4. Pedir las fechas en el orden de una lista de ids:
   ```js
   __ask(ids)   // → "20260824,20260823,0,..."
   ```
5. Fusionar en el proyecto:
   ```bash
   python3 herramientas/merge_fechas_competitor_ads.py zurich "20260824,20260823,0,..."
   ```

## Detalles que importan

- `2152` es el código de región de Chile dentro del RPC.
- El campo `"7"` es la última exhibición; el `"6"` es la primera. El panel usa el `"7"`.
- El campo `"4"` trae el formato (1 texto, 2 imagen, 3 video). Conviene contrastarlo por marca:
  no siempre coincide con el filtro de la interfaz.
- `j["2"]` es el token de la página siguiente; ausente o vacío significa que no hay más.
- `__ask` devuelve **fechas, nunca los `CR…`**: la herramienta de JavaScript bloquea salidas que
  parecen base64, y una lista de identificadores lo parece.
