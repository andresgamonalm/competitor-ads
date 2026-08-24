# Pendientes de competitor-ads

Auditado el 24-08-2026 contra `reglas-creacion-aplicativos` (y su complemento obligatorio) y
`lineamientos-marca-gamonal`. Lo que está hecho no aparece aquí; esto es lo que falta.

## Bloqueantes

| # | Regla | Pendiente | Bloqueado por |
|---|---|---|---|
| 1 | — | **`crops/` viaja vacío.** Los 247 recortes existen sólo dentro del HTML publicado | El allowlist del entorno bloquea `*.frame.claudeusercontent.com`, así que no se puede leer el Artifact |
| 2 | `[08]` | 3 capturas reales 1920×1080 + `portada_presentacion_competitor_ads.jpg` | Dependen de un build real, y el build necesita los recortes del punto 1 |

## Ejecutables, en orden

| # | Regla | Pendiente |
|---|---|---|
| 3 | `[18]` | `/login` con fotografía real licenciada vía Envato. Hoy hay un mosaico de creatividades, que `[19]` prohíbe expresamente como decoración de login. Ver `ENVATO_ASSETS.md` |
| 4 | `[09]` | `documentacion_general_tecnica_competitor_ads.docx` — Word real. El contenido ya está en `docs/manual_competitor_ads.md`; falta el documento |
| 5 | `[10]` | `descripcion_publicitaria_competitor_ads.docx` — Word real |
| 6 | marca | Tres incumplimientos de `paleta-y-usos.md` heredados de la primera versión: sombras cromáticas (`--shadow` en azul), cards separadas por borde en vez de por fondo sólido, y dos radios (`10px` y `6px`) cuando la regla pide un solo valor entre 5 y 10 px. Ver DEC-009 |
| 7 | `[14]` | Verificación en tablet y móvil. Sólo se probó desktop |
| 8 | `[17]` | Investigar tres productos comparables y registrar qué patrón aporta cada uno |
| 9 | `logotipo.md` | El endoso va hoy **como texto**, «Desarrollado por Gamonal». Falta el logotipo oficial de Gamonal: no está en los recursos disponibles y **no se reconstruye** |
| 10 | `[12]` | `descripcion_archivos_competitor_ads.docx`, sólo después de la aprobación final |

## Fuera del repositorio

| # | Pendiente |
|---|---|
| 11 | Rotar la contraseña de administrador: tiene forma de contraseña personal reutilizada. `python3 build_competitor_ads.py --hash` y reemplazar el valor en `usuarios_competitor_ads.json` |
| 12 | Dejar una sola variante de contraseña para `andres`: hoy se aceptan dos, con y sin el punto final |
| 13 | La tarea programada debe correr **en el computador del usuario**. Una tarea en la nube no tiene Chrome y no puede leer Transparency |
| 14 | Habilitar `*.frame.claudeusercontent.com` en el entorno para poder leer y republicar el panel |
