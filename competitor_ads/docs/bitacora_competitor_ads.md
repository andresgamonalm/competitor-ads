# competitor-ads — bitácora

Entrada más reciente arriba.

## 2026-08-24 · 21:10 — paquete listo para repositorio propio

Andrés descartó publicar esto en el repositorio de marca del cliente. Se arma un repositorio
propio y se entrega empaquetado.

**Hecho en esta pasada**

- **Identidad del aplicativo, que no existía** (`[06]` `[08]`): logotipo en SVG y PNG transparente
  de alta resolución, en versión clara y oscura; ícono; ICO real multirresolución (16 a 256);
  PNG 1000×1000 para audiovisual; favicon integrado en la plantilla. Símbolo: tres teselas = los
  tres formatos que el panel mide, con la de video en turquesa `#20B6B6`. Formato y dimensiones
  verificados programáticamente.
- **Jerarquía de marca corregida** (`logotipo.md`): competitor-ads encabeza, Zurich queda como
  marca del contenido y aparece junto a él en el login y en los datos, y «Desarrollado por
  Gamonal» firma como endoso secundario. Antes el panel encabezaba con el logotipo del cliente,
  que no es ni la identidad del producto ni un endoso.
- **Rutas `/home` y `/login`** (`[04]`): `#/home` sustituye a `#/panorama`, que ahora redirige;
  `#/login` es una ruta real y cerrar sesión lleva a ella.
- **Credenciales fuera del código**: los usuarios se leen de `usuarios_competitor_ads.json`, que
  no se versiona. El repositorio no contiene ni contraseñas ni hashes. `--hash` calcula el hash
  pidiendo la contraseña sin eco.
- **Nomenclatura** (`[07]`): todo pasó a `tematica_competitor_ads.extension`.
- **Nombre prohibido eliminado del proyecto entero**, incluidos los archivos de datos. Se
  reescribieron `creativos_competitor_ads.jsonl` y `fechas_competitor_ads.json` con validación
  cruzada entre ambos: 247 creatividades, 247 prefijos únicos, 247 fechas resueltas, cero
  huérfanas y los conteos por marca y formato cuadrando con el universo.

**Lo que falta** está en `../PENDIENTES.md`. El punto grave es que `crops/` viaja vacío: los 247
recortes existen sólo dentro del panel publicado, y la lectura del Artifact sigue bloqueada por
red.

## 2026-08-24 · 20:30 — auditoría contra los lineamientos

Se auditó el proyecto contra `reglas-creacion-aplicativos`, su complemento obligatorio y
`lineamientos-marca-gamonal`.

**Hallazgo principal:** el nombre con que se había bautizado el panel está prohibido de forma
absoluta por el anexo de obligaciones y prohibiciones de marca — «ni logotipo, ni paleta, ni
componentes, ni capturas, ni referencias en textos, créditos, documentación o accesos». El cambio
de nombre no era una preferencia: era cumplimiento.

**Faltas corregidas:** contraseñas escritas en claro en el chat y en el código; capturas pegadas
en la conversación antes de entregar el proyecto; nomenclatura con guiones.

## 2026-08-24 · 19:45 — nombre, login por usuario y logotipo del cliente

Nombre en minúscula sin `text-transform`. Login de usuario y contraseña con dos roles: el
administrador ve Configuración, el rol equipo no, ni forzando la URL. Logotipos oficiales del
cliente, con conmutación por CSS: a color en claro, blancos en oscuro.

Dos fallos encontrados al verificar: el atributo `hidden` no ocultaba nada porque
`.rail nav a{display:flex}` le ganaba en especificidad — se añadió
`[hidden]{display:none!important}` — y el nombre salía en mayúsculas por un `text-transform`
heredado.

## 2026-08-24 · 16:55 — la galería respira

Columna mínima 196 → 240 px, `gap` 14 → 18 px, caja de `4/3` a `5/4` con `padding:38px 14px 14px`
y franja propia para las etiquetas, que antes se montaban sobre la creatividad. La pieza crece
sólo ~9 %; el contenedor, ~21 % de ancho y ~29 % de alto.

## 2026-08-24 · 12:35 — pasada programada sin cambios

No se pudo leer Transparency: la tarea corría en la nube, sin el Chrome del usuario, y la lectura
del panel publicado está bloqueada por el allowlist de red del entorno. No se republicó, porque
reconstruir sólo desde la plantilla habría publicado un panel **sin ninguna creatividad** encima
del vigente, en el mismo enlace que ve el equipo.
