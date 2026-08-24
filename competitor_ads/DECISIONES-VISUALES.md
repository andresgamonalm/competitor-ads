# Decisiones visuales — competitor-ads

Registro de correcciones y rechazos. Se lee **antes** de presentar cualquier propuesta y se
amplía después de cada ronda de correcciones. `VIGENTE` rige; `SUPERADA` se conserva para no
volver a proponer lo descartado.

| ID | Pieza o pantalla | Corrección o rechazo | Decisión vigente | Estado |
|---|---|---|---|---|
| DEC-001 | Todo el proyecto | El panel se bautizó con una marca cuyo uso está prohibido por `obligaciones-y-prohibiciones-de-marca.md` | El producto se llama **competitor-ads**, en minúscula y sin `text-transform`. Ningún archivo, ruta, variable, comentario ni documento conserva el nombre anterior | VIGENTE |
| DEC-002 | Galería de creatividades | La tarjeta iba apretada: la creatividad pegada a los bordes y las etiquetas montadas sobre la pieza | Columna mínima 240 px, `gap` 18 px, caja `5/4` con `padding:38px 14px 14px` y franja propia para las etiquetas | VIGENTE |
| DEC-003 | Acceso | Clave única compartida | Usuario y contraseña con dos roles: `andres` (administrador) y `ecommerce` (equipo). El administrador ve Configuración; el rol equipo no, ni forzando la URL | VIGENTE |
| DEC-004 | Cabecera y login | El panel encabezaba con el logotipo del cliente, que no es la identidad del producto | Jerarquía de `logotipo.md`: **1)** logotipo de competitor-ads, **2)** Zurich como marca del contenido, **3)** «Desarrollado por Gamonal» como endoso secundario | VIGENTE |
| DEC-005 | Logotipo del aplicativo | Sin identidad propia | Símbolo de tres teselas = los tres formatos que el panel mide (Search, Display, Video), con la tercera en turquesa `#20B6B6`. Contenedor azul `#040764` en claro y blanco en oscuro | VIGENTE |
| DEC-006 | Logotipo de Zurich | Se dibujó un texto «ZURICH» a mano en una copia de prueba | Sólo los PNG oficiales del cliente. El build **aborta** si faltan, en vez de generar un reemplazo | VIGENTE |
| DEC-007 | Tema oscuro | El logotipo a color quedaba invisible sobre el fondo oscuro | Conmutación por CSS: versión a color en claro, versión blanca en oscuro. Nunca logotipo a color sobre fondo oscuro | VIGENTE |

## Pendientes de decisión

- **DEC-008** — `/login` necesita fotografía real de Envato (ver `ENVATO_ASSETS.md`). El mosaico
  actual está prohibido como decoración de login.
- **DEC-009** — El panel arrastra tres incumplimientos de `paleta-y-usos.md` heredados de su
  primera versión: sombras cromáticas (`--shadow` en azul), separación de cards por borde en vez
  de por fondo sólido, y dos radios distintos (`10px` y `6px`) cuando la regla pide un solo valor
  entre 5 y 10 px. Corregirlo cambia el aspecto del panel entero: conviene decidirlo antes de
  tocarlo.
