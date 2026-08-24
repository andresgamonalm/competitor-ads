# competitor-ads

Panel diario de las creatividades que Zurich y su competencia publican en Google, construido
sobre el **Centro de Transparencia de Anuncios de Google** (región Chile, desde el 1 de junio
de 2026 sin fecha de término).

- **Nombre normalizado:** `competitor_ads`
- **Se distribuye como Artifact publicado**, no como archivo: el HTML resultante pesa varios MB
  porque lleva las creatividades embebidas.

## Qué hay aquí

```
competitor_ads/
├─ build_competitor_ads.py         arma el panel; también calcula hashes (--hash)
├─ usuarios_competitor_ads.json    usuarios y hashes · NO se versiona
├─ src/plantilla_competitor_ads.html
├─ datos/                          universo, 247 creatividades y sus fechas
├─ herramientas/                   cosecha de fechas por RPC y su fusión
├─ marca/                          identidad de competitor-ads + logotipos del cliente
├─ crops/                          recortes de las creatividades (ver crops/README.md)
├─ docs/                           manual y bitácora
├─ ENVATO_ASSETS.md                registro de fotografía licenciada
└─ DECISIONES-VISUALES.md          correcciones y rechazos vigentes
```

## Cómo se arma

```bash
cp usuarios_competitor_ads.example.json usuarios_competitor_ads.json
python3 build_competitor_ads.py --hash      # una vez por contraseña; pégalo en el JSON
python3 build_competitor_ads.py             # → build/competitor_ads.html
```

El build **aborta** si falta un logotipo oficial o si `crops/` está vacío. Es deliberado: publicar
un panel sin creatividades encima del vigente destruiría la muestra.

## Acceso

Dos perfiles: **administrador**, que ve además la sección Configuración, y **equipo**, que ve
Panorama, Creatividades y Comparativa. El usuario no distingue mayúsculas; la contraseña sí.

> **Esto no es un sistema de identidad.** El cotejo ocurre en el navegador contra hashes
> incrustados en una página publicada en la web: quien lea el código fuente los ve y puede
> atacarlos. Es una barrera para que el enlace no circule por error. Las contraseñas deben ser
> exclusivas del panel y en él no debe entrar nada que no pueda ver cualquiera del equipo.

## Identidad

Tres niveles, en este orden:

1. **competitor-ads** — logotipo propio del aplicativo, jerarquía principal.
2. **Zurich** — marca del contenido: es el anunciante propio del análisis y una de las siete
   marcas medidas. Sus logotipos son oficiales; el build aborta si faltan y nunca se sustituyen
   por una reconstrucción.
3. **Desarrollado por Gamonal** — endoso del desarrollador, en posición secundaria.

## Pendientes

Ver `PENDIENTES.md`. El más importante: `crops/` viaja vacío.
