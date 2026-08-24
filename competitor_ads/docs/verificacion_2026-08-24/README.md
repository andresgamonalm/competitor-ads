# Verificación del 24-08-2026

**Estas imágenes NO son las capturas del entregable.** Son la evidencia de que el build funciona
de extremo a extremo: se generaron con recortes de relleno, porque los 247 recortes reales están
bloqueados (ver `../../PENDIENTES.md`, punto 1). Las tarjetas de colores no son creatividades.

Las capturas del entregable —`pantalla_*_competitor_ads.jpg` en 1920×1080 con contenido real— y
la portada de presentación siguen pendientes, y sólo pueden hacerse cuando `crops/` esté lleno.

## Qué se comprobó

19 comprobaciones en verde y cero errores de consola:

- arranca en el login; el favicon del aplicativo queda incrustado;
- los tres niveles de marca aparecen donde deben: competitor-ads, Zurich y el endoso de Gamonal;
- entran los dos perfiles; el rol equipo no ve Configuración ni forzando `#/configuracion`;
- `#/home` es la ruta por defecto y `#/panorama` redirige; `#/login` muestra el acceso aunque
  hubiera sesión abierta;
- las 247 creatividades quedan embebidas;
- sin scroll horizontal en tablet (834 px) ni en móvil (390 px);
- en tema oscuro se usa la versión blanca del logotipo.
