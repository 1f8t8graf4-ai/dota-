import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import DB, veh_profile, inf_profile
from paths import HERE, MODDB, DATA, FACTS, DIFF
db = DB(MODDB)
D = json.load(open(DATA))
F = json.load(open(FACTS))['veh']
BAD = set(l.split()[0] + '~' + l.split()[1] for l in open(DIFF) if l.startswith('v'))   # оружие на сайте ≠ базе
def combo_of(uid, names):
    return tuple(o for m in db.mods[uid] for o in db.opts[m['Id']] if o['Name'] in names and not o.get('ReplaceUnitId'))
def comp_profile(u, ci):
    uid = int(u['id'][1:])
    return veh_profile(db, uid, combo_of(uid, F[f"{u['id']}~{ci}"]['opts']))
def default_veh(uid):
    from data import combos
    best = None
    for cb in combos(db, uid):
        if all(o['IsDefault'] for o in cb): best = cb
    return veh_profile(db, uid, best or ())
def num(s):
    s = str(s).replace('\u00a0', '').replace(' ', '').replace(',', '.')
    m = re.match(r'^[≈≥<>]?(-?\d+(?:\.\d+)?)', s)
    return float(m.group(1)) if m else None
