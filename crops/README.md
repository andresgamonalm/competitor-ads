# crops/ — recortes de las creatividades

**Esta carpeta viaja vacía, y es el pendiente más serio del proyecto.**

Los 247 recortes existen hoy en **una sola copia**: embebidos como data URI dentro del HTML del
panel publicado. No están en ningún otro sitio. Si ese Artifact se sobrescribe con una versión
degradada, el trabajo de captura se pierde entero.

No se pudieron recuperar para este paquete porque la lectura del Artifact está bloqueada por el
allowlist de red del entorno (`*.frame.claudeusercontent.com`).

## Cómo se llena

```
crops/
├─ zurich/CR15816943647137464321.webp
├─ hdi/CR10214478947777773569.webp
└─ ...
```

Una carpeta por marca; el nombre del archivo es el id de la creatividad. El build sólo incluye en
el panel las piezas que tienen recorte.

## Dos vías para recuperarlos

1. **Desde el panel publicado** — habilitar `*.frame.claudeusercontent.com` en el entorno,
   leer el Artifact y volcar cada entrada de `IMGS` a su archivo.
2. **Recapturando** — con el método de hoja de contactos de `docs/manual_competitor_ads.md`,
   sección 5. Es varias horas de trabajo.

La vía 1 es la buena. Hacerla **antes** de la próxima republicación.
