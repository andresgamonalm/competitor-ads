#!/usr/bin/env python3
"""competitor-ads — arma build/competitor_ads.html desde la plantilla, los datos y los recortes.

Uso:
    python3 build_competitor_ads.py            arma el panel
    python3 build_competitor_ads.py --hash     calcula el hash de una contraseña nueva

Los usuarios se leen de usuarios_competitor_ads.json, que NO se versiona.
Copia usuarios_competitor_ads.example.json y rellena los hashes con --hash.
"""
import json, os, base64, glob, hashlib, datetime, sys, collections

RAIZ = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(RAIZ, 'datos')
C = os.path.join(RAIZ, 'crops')
M = os.path.join(RAIZ, 'marca')
SRC = os.path.join(RAIZ, 'src')
OUT = os.path.join(RAIZ, 'build')

sha = lambda t: hashlib.sha256(t.encode()).hexdigest()

if '--hash' in sys.argv:
    import getpass
    p = getpass.getpass('Contraseña (no se muestra ni se guarda): ')
    if p != getpass.getpass('Repite la contraseña: '):
        sys.exit('No coinciden.')
    print(sha(p))
    sys.exit(0)

MIME = {'webp':'image/webp','png':'image/png','jpg':'image/jpeg',
        'jpeg':'image/jpeg','svg':'image/svg+xml','ico':'image/x-icon'}

def durl(path):
    ext = os.path.splitext(path)[1].lower().lstrip('.')
    return f"data:{MIME[ext]};base64," + base64.b64encode(open(path,'rb').read()).decode()

def monograma(nombre, color):
    """Sólo para el logotipo de un competidor que no tengamos. Nunca para Zurich ni para
    el aplicativo: esos son oficiales y el build aborta si faltan."""
    ini = ''.join([p[0] for p in nombre.split()[:2]]).upper()
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
           f'<rect width="64" height="64" rx="14" fill="{color}"/>'
           f'<text x="32" y="42" font-family="Arial,Helvetica,sans-serif" font-size="26" '
           f'font-weight="700" fill="#ffffff" text-anchor="middle">{ini}</text></svg>')
    return 'data:image/svg+xml;base64,' + base64.b64encode(svg.encode()).decode()

def exigir(*rutas):
    faltan = [r for r in rutas if not os.path.exists(r)]
    if faltan:
        sys.exit('FALTA un recurso obligatorio:\n  ' + '\n  '.join(faltan) +
                 '\nNo se genera un reemplazo: los lineamientos de marca prohíben sustituir un '
                 'logotipo oficial por una reconstrucción.')

def main():
    # ---- usuarios (fuera del repositorio) ----
    fu = os.path.join(RAIZ, 'usuarios_competitor_ads.json')
    if not os.path.exists(fu):
        sys.exit('FALTA usuarios_competitor_ads.json.\n'
                 'Copia usuarios_competitor_ads.example.json, renómbralo y pon los hashes '
                 '(python3 build_competitor_ads.py --hash).')
    usuarios = json.load(open(fu, encoding='utf-8'))
    for u in usuarios:
        if not u.get('h') or any(len(x) != 64 for x in u['h']):
            sys.exit(f"El usuario {u.get('u')} no tiene hashes SHA-256 válidos.")

    uni = json.load(open(os.path.join(D, 'universo_competitor_ads.json'), encoding='utf-8'))

    creativos, vistos = [], set()
    fc = os.path.join(D, 'creativos_competitor_ads.jsonl')
    if os.path.exists(fc):
        for linea in open(fc, encoding='utf-8'):
            linea = linea.strip()
            if not linea:
                continue
            o = json.loads(linea)
            if o['id'] in vistos:
                continue
            vistos.add(o['id']); creativos.append(o)

    ff = os.path.join(D, 'fechas_competitor_ads.json')
    fechas = json.load(open(ff, encoding='utf-8')) if os.path.exists(ff) else {}
    for c in creativos:
        c['visto'] = fechas.get(c['id'], c.get('visto', 0))

    # ---- recortes de las creatividades ----
    imgs = {}
    for m in uni['marcas']:
        for f in sorted(glob.glob(os.path.join(C, m['id'], '*.webp'))):
            imgs[os.path.splitext(os.path.basename(f))[0]] = durl(f)
    creativos = [c for c in creativos if c['id'] in imgs]
    if not creativos:
        print('AVISO: no hay recortes en crops/. El panel saldría sin ninguna creatividad.')
        print('       No se publica un panel así encima del vigente. Aborta.')
        sys.exit(1)

    ordenM = {m['id']: i for i, m in enumerate(uni['marcas'])}
    ordenF = {'video': 0, 'imagen': 1, 'texto': 2}
    creativos.sort(key=lambda c: (ordenM.get(c['marca'], 99), ordenF.get(c['formato'], 9), c['id']))

    # ---- logotipos de las marcas medidas ----
    logos = {}
    for m in uni['marcas']:
        hit = next((os.path.join(M, 'competidores', m['id'] + e)
                    for e in ('.svg', '.png', '.webp')
                    if os.path.exists(os.path.join(M, 'competidores', m['id'] + e))), None)
        logos[m['id']] = durl(hit) if hit else monograma(m['nombre'], m['color'])

    # ---- identidad del aplicativo y marca del cliente ----
    app   = os.path.join(M, 'logo_competitor_ads.png')
    appb  = os.path.join(M, 'logo_competitor_ads_blanco.png')
    fav   = os.path.join(M, 'favicon_competitor_ads_180.png')
    lz    = os.path.join(M, 'zurich', 'zurich_logo_horizontal.png')
    lzb   = os.path.join(M, 'zurich', 'zurich_logo_horizontal_blanco.png')
    exigir(app, appb, fav, lz, lzb)

    hoy = datetime.date.today().isoformat()
    meta = {
        'generado': datetime.datetime.now().strftime('%d-%m-%Y %H:%M'),
        'periodo': {'inicio': uni['periodo']['inicio'], 'fin': hoy},
        'region': 'CL',
        'fuente': uni['fuente'],
        'usuarios': usuarios,
        'nota': uni.get('nota_conteos', ''),
        'notaFechas': 'Las piezas sin fecha leída aparecen al final con «—» y se completan en la próxima actualización.',
        'notaMuestra': f"Las {len(creativos)} piezas están embebidas en este panel —no se cargan desde Google—; las estadísticas cubren el 100% del universo.",
        'actualizacion': 'Una tarea programada vuelve a leer Transparency cada día y republica este mismo enlace. La fecha de la barra lateral indica la última pasada.',
    }
    for m in uni['marcas']:
        m['dominioVista'] = m['id'] in ('zurich', 'sura', 'falabella')

    data = {'meta': meta, 'marcas': uni['marcas'], 'creativos': creativos}
    html = open(os.path.join(SRC, 'plantilla_competitor_ads.html'), encoding='utf-8').read()
    for marcador, valor in (
        ('__DATA__', json.dumps(data, ensure_ascii=False)),
        ('__IMGS__', json.dumps(imgs)),
        ('__LOGOS__', json.dumps(logos)),
        ('__LOGO_APP_BLANCO__', durl(appb)),
        ('__LOGO_APP__', durl(app)),
        ('__FAVICON__', durl(fav)),
        ('__LOGO_ZURICH_BLANCO__', durl(lzb)),
        ('__LOGO_ZURICH__', durl(lz)),
    ):
        html = html.replace(marcador, valor)

    for m in ('__DATA__','__IMGS__','__LOGOS__','__LOGO_APP__','__LOGO_APP_BLANCO__',
              '__FAVICON__','__LOGO_ZURICH__','__LOGO_ZURICH_BLANCO__'):
        if m in html:
            sys.exit(f'ERROR: quedó {m} sin reemplazar; el panel no funcionaría.')

    os.makedirs(OUT, exist_ok=True)
    destino = os.path.join(OUT, 'competitor_ads.html')
    open(destino, 'w', encoding='utf-8').write(html)

    porMarca = collections.Counter(c['marca'] for c in creativos)
    print(f"OK  {destino}  {len(html)/1024/1024:.2f} MB · {len(creativos)} creatividades con imagen")
    print("    usuarios: " + ', '.join(f"{u['u']} ({u['rol']})" for u in usuarios))
    for m in uni['marcas']:
        print(f"    {m['nombre']:20} {porMarca.get(m['id'], 0):3} piezas")


if __name__ == '__main__':
    main()
