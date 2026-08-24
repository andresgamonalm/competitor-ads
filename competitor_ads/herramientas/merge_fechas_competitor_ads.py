#!/usr/bin/env python3
"""Fusiona las fechas devueltas por el RPC (lista separada por comas, en el mismo orden
que los ids enviados) dentro de datos/fechas_competitor_ads.json.

Uso:  python3 herramientas/merge_fechas_competitor_ads.py <marca> "20260824,20260823,0,..."
"""
import json, sys, pathlib, collections

RAIZ = pathlib.Path(__file__).resolve().parent.parent
D = RAIZ / 'datos'

marca = sys.argv[1]
vals = [v.strip() for v in sys.argv[2].split(',')]

ids = [json.loads(l)['id'] for l in open(D / 'creativos_competitor_ads.jsonl', encoding='utf-8')
       if l.strip() and json.loads(l)['marca'] == marca]
if not ids:
    sys.exit(f'ERROR: no hay creatividades de la marca "{marca}"')
if len(ids) != len(vals):
    sys.exit(f'ERROR: {marca} espera {len(ids)} valores, llegaron {len(vals)}')

f = json.load(open(D / 'fechas_competitor_ads.json', encoding='utf-8'))
nuevas = act = sin = 0
for i, v in zip(ids, vals):
    if v == '0' or len(v) != 8 or not v.isdigit():
        sin += 1
        continue
    if i not in f:
        nuevas += 1
    elif f[i] != v:
        act += 1
    f[i] = v

json.dump(f, open(D / 'fechas_competitor_ads.json', 'w', encoding='utf-8'), indent=0)
faltan = [i for i in ids if i not in f]
print(f'{marca}: +{nuevas} nuevas, {act} actualizadas, {sin} sin dato, {len(faltan)} siguen sin fecha')
