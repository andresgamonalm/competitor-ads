# competitor-ads — manual de operación

Fuente única: **Centro de Transparencia de Anuncios de Google**, región Chile, ventana desde el
2026-06-01 sin fecha de término. Mide **creatividades distintas activas**, no inversión ni
impresiones: Transparency no publica gasto. Más piezas no significa más presupuesto, significa
más variantes en circulación.

## 1. Marcas y anunciantes

| Marca | Anunciante en Transparency | ID |
|---|---|---|
| Zurich (propia) | PHD Chile S.A. — la agencia que compra para zurich.cl | `AR10885888731072430081` |
| HDI Seguros | HDI Seguros S.A. | `AR03885994875077787649` |
| Falabella Seguros | Seguros Falabella Corredores Ltda. | `AR06879741424334536705` |
| ComparaOnline | Compara Online S.A. | `AR00309236683239325697` |
| Consorcio | Cía. de Seguros de Vida Consorcio Nacional de Seguros S.A. | `AR09256660146522685441` |
| SURA | Suramericana Tech S.A.S | `AR04876900326264799233` |
| SURA (secundaria) | Rompecabeza Agencia Digital SPA — 10 anuncios | `AR13819711149291077633` |
| BCI Seguros | BCI Seguros Generales S.A. | `AR07599948186504921089` |

```
https://adstransparency.google.com/advertiser/{ID}?region=CL&start-date=2026-06-01&end-date={HOY}
```

## 2. Universo medido (1 jun – 24 ago 2026)

| Marca | Total | Search | Display | Video |
|---|---|---|---|---|
| Zurich | 77 | 33 | 22 | 22 |
| HDI Seguros | 70 | 45 | 16 | 9 |
| Falabella Seguros | ~800 | ~500 | ~200 | 90 |
| ComparaOnline | ~300 | ~300 | 18 | 12 |
| Consorcio | ~300 | ~200 | ~200 | 45 |
| SURA | ~310 | ~200 | 42 | 32 |
| BCI Seguros | ~500 | ~300 | ~200 | 76 |

Google entrega el conteo **exacto hasta 100** y **redondeado (~) por encima**. Las cifras con `~`
vienen así desde la fuente, no son un cálculo nuestro. 247 piezas capturadas con imagen.

## 3. Cómo se extrae

Requiere el **Chrome del usuario** (`mcp__claude-in-chrome__*`). El contenedor de Claude no tiene
salida a `adstransparency.google.com`, y `WebFetch` no sirve: la página es una SPA.

1. **Conteos.** `&format=VIDEO` sí filtra por URL; `format=IMAGE` y `format=TEXT` **no** se
   aplican al navegar directo. Para Imágenes y Texto hay que **hacer clic** en el filtro «Todos
   los formatos» dentro de la página: los ítems del menú viven en shadow DOM, así que hay que
   recorrerlos con una función `deepAll` que baje por cada `shadowRoot`. Leer `.ads-count` tras
   unos 8 segundos.
2. **Creatividades.** Cada tarjeta es un `<creative-preview>` con un
   `<a href=".../creative/CRxxx">` y un `<img>` que apunta a
   `tpc.googlesyndication.com/.../simgad/...` (display y texto) o a
   `i.ytimg.com/vi/{VIDEO}/hqdefault.jpg` (video). Ambos hosts permiten CORS.
   Un ~15 % de las piezas se renderiza dentro de un `<iframe>` y no se puede capturar por esta vía.
3. **Hoja de contactos.** En la misma pestaña se monta un overlay `position:fixed` con una grilla
   de celdas de tamaño fijo, cada una con un `<img>` de la creatividad. Se toma **una** captura y
   se recorta por geometría. Celdas: 233×200 px (display y video, 4 columnas) y 300×180 px (texto,
   3 columnas), 12 piezas por hoja.
4. **Calibración.** La ventana de Chrome cambia de tamaño sola durante la sesión. Se inserta una
   barra magenta `#FF00FF` de 100 px en `top:0` y el recorte calcula la escala midiendo su ancho
   en la captura. Sin esto los recortes salen descuadrados.
5. **Fechas.** No se raspan del diálogo: se piden al RPC interno. Ver
   `herramientas/rpc_fechas_competitor_ads.md`.
6. **Fallos de captura.** `Page.captureScreenshot` se cuelga con frecuencia. Mitigaciones:
   pestaña nueva por marca, `computer hover` antes de capturar, y reintento.

## 4. Restricción del panel publicado

El CSP del Artifact **bloquea imágenes externas** (comprobado: `tpc.googlesyndication.com` e
`i.ytimg.com` devuelven BLOQUEADA). Por eso las creatividades van **embebidas como data URI WebP**
dentro del HTML. No intentar enlazarlas.

## 5. Actualización diaria

1. Leer el Artifact publicado y recuperar de su HTML los objetos `DATA` e `IMGS` ya embebidos:
   evita recapturar lo que no cambió.
2. Recorrer las 7 marcas: refrescar conteos por formato y listar los `CR…` actuales.
3. Capturar **sólo** las creatividades nuevas, con el método de la sección 3.
4. Reconstruir con `end-date` = hoy y republicar **con la misma `url`**, para conservar el enlace
   y la sesión del equipo.

**Nunca republicar a ciegas.** Si el paso 1 falla, no reconstruir desde la plantilla ni republicar
con la fecha cambiada: el HTML iría sin creatividades, encima del bueno y en el mismo enlace que
ve el equipo. Dejar el Artifact intacto, anotar la pasada en la bitácora y avisar.

## 6. Identidad visual

**competitor-ads** — logotipo propio en `marca/`. El símbolo son tres teselas: los tres formatos
que el panel mide, con la de video en turquesa `#20B6B6`. Contenedor `#040764` en tema claro y
blanco en oscuro. Ícono, favicon, ICO multirresolución y PNG 1000×1000 derivan del mismo símbolo.

**Zurich** — marca del contenido. Azul de Zúrich `#2167AE`; tipografía **Arial**, que el brandbook
autoriza cuando Zurich Sans no está disponible; cabecera en versión secundaria (fondo blanco,
logotipo a color, filete inferior de 2 px azul). Logotipos oficiales en `marca/zurich/`, tomados
del repositorio de marca del cliente. **Nunca** se sustituyen por una reconstrucción ni por una
versión encontrada en internet: el build aborta si faltan.

**Gamonal** — endoso del desarrollador, en posición secundaria y menor tamaño.

**Formatos** *[Convención]*, validada contra daltonismo con el validador del skill `dataviz`:

- Claro: Search `#2167AE` · Display `#B07203` · Video `#B0348A`
- Oscuro: Search `#4E90CC` · Display `#C08A18` · Video `#C558A0`

Las marcas no se codifican por color: Zurich va en azul héroe y la competencia en un neutro, con
logotipo en cada fila para que la identidad nunca dependa del color.

**Galería.** Columna mínima 240 px, `gap` 18 px, caja `5/4` con `padding:38px 14px 14px` — la
franja superior es de las etiquetas de formato y fecha — y la creatividad con radio 4 px y filete
de 1 px, para que los anuncios de texto, que son blancos, no floten sobre el gris.

**Nota de CSS.** La plantilla lleva `[hidden]{display:none!important}`. Sin esa regla el
`display:flex` de los componentes le gana al atributo `hidden` y el enlace de Configuración queda
visible para el rol equipo.

## 7. Rutas

`#/login` · `#/home` (Panorama) · `#/creatividades` · `#/comparativa` · `#/configuracion`
(sólo administrador; forzarla por URL devuelve a `#/home`). `#/panorama` redirige a `#/home`.

## 8. Requisitos de la pasada programada

1. **Tiene que correr en el computador del usuario.** Una tarea programada en la nube no tiene
   puente al equipo local: `mcp__claude-in-chrome__*` no existe ahí. Es estructural; reintentar
   no sirve.
2. **El entorno debe permitir leer el panel publicado:** `*.frame.claudeusercontent.com` en la
   lista de dominios permitidos. Sin eso, el paso 1 de la sección 5 falla.

## 9. Estado

Lo que falta está en `../PENDIENTES.md`. Las decisiones visuales vigentes, en
`../DECISIONES-VISUALES.md`. Ninguna propuesta nueva debe repetir algo marcado ahí como rechazado.
