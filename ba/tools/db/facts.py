"""База мода -> dbfacts.json: оружие каждой комплектации техники, ракеты, лазер, арта."""
import json, sys, re, collections
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mdb import *
DBP, DATA, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
db = DB(DBP)
d = json.load(open(DATA))
CYR = str.maketrans('АВЕКМНОРСТХаеокмнорстхуі', 'ABEKMHOPCTXaeokmhopctxyi')
def norm(s):
    s = s.translate(CYR).lower().replace('мм', 'mm').replace('mm', '')
    return re.sub(r'[^a-z0-9а-я]', '', s)

def site_rows(c):
    s = [x for x in c['secs'] if x['k'].startswith('Вооружение')]
    if not s: return collections.Counter()
    t = [b for b in s[0]['b'] if b['t'] == 'table']
    if not t: return collections.Counter()
    out = collections.Counter()
    for r in t[0]['rows']:
        if r[0].startswith('Вместе'): continue
        nm = r[0].split(' · ')[0]; m = re.match(r'^(\d+) × (.*)$', nm); n = 1
        if m: n = int(m.group(1)); nm = m.group(2)
        out[nm] += n
    return out

def comp_price(u, c):
    return next((v['p'] for v in c.get('vars', []) if v['n'] == c['cn']), c.get('now'))

def match(a, b):
    a, b = norm(a), norm(b)
    return a == b or (len(a) > 3 and (a in b or b in a))

FACT = {}
for u in d['units']:
    if u['k'] != 'v': continue
    uid = int(u['id'][1:])
    cands = [resolve(db, uid, cb) for cb in combos(db, uid)]
    for ci, c in enumerate(u['comps']):
        sw = site_rows(c)
        if sw is None: continue
        price = comp_price(u, c)
        best = None
        pc = [r for r in cands if r['price'] == price]
        for r in (pc or cands):
            hud = [w['HUDName'].strip() for w in r['weapons']]
            sc = sum(1 for k in sw if any(match(k, h) for h in hud)) * 2 - abs(len(set(map(norm, sw))) - len(set(map(norm, hud)))) + (3 if r['price'] == price else 0)
            # комплектация называется по опции: слово из названия опции
            if c['cn'] and any(norm(c['cn'])[:4] and norm(c['cn'])[:4] in norm(o['Name']) for o in r['combo']): sc += 1
            if best is None or sc > best[0]: best = (sc, r)
        r = best[1]
        cnt = collections.Counter(); info = {}
        for w in r['weapons']:
            h = w['HUDName'].strip(); n = 2 if 'Double' in w['Name'] else 1
            cnt[h] += n
            am = ammo_of(db, uid, w['Id'])
            info[h] = dict(wid=w['Id'], name=w['Name'],
                           ammo=[dict(q=q, n=a['Name'], hud=a['HUDName'], pen=a['PenetrationAtGroundRange'], dmg=a['Damage'],
                                      rng=a['GroundRange'] * 2, sup=a['SupplyCost'], top=a['TopArmorAttack'], guided=bool(a['Seeker'] or a['LaserGuided']),
                                      missile=a['Name'].startswith('Missile')) for q, a in am])
        laser = max([a['LaserMaxRange'] for a in r['ab'] if a['IsLaserDesignator']] + [0])
        radar = any(a['IsRadar'] for a in r['ab'])
        FACT[f"{u['id']}~{ci}"] = dict(price=r['price'], opts=[o['Name'] for o in r['combo']], w=cnt, info=info,
                                        laser=laser * 2 if laser else 0, radar=radar, site=sw, score=best[0])
# ракеты пехоты
MSL = {}
for u in d['units']:
    if u['k'] != 'i': continue
    uid = int(u['id'][1:])
    for r in db.wAmmo[uid]:
        a = db.A[r['AmmunitionId']]
        if a['Name'].startswith('Missile'):
            MSL.setdefault(u['id'], []).append(dict(w=db.W[r['WeaponId']]['HUDName'], q=r['Quantity'], n=a['HUDName'] or a['Name'],
                                                     pen=a['PenetrationAtGroundRange'], dmg=a['Damage'], rng=a['GroundRange'] * 2,
                                                     sup=a['SupplyCost'], top=a['TopArmorAttack'], air=a['HighAltRange'] > 0 or a['LowAltRange'] > 0))
# арта: все боеприпасы
ART = {}
for u in d['units']:
    if u['k'] != 'a': continue
    uid = int(u['id'][1:])
    ART[u['id']] = [dict(w=db.W[r['WeaponId']]['Name'], q=r['Quantity'], n=db.A[r['AmmunitionId']]['Name'], hud=db.A[r['AmmunitionId']]['HUDName'],
                         sup=db.A[r['AmmunitionId']]['SupplyCost'], dmg=db.A[r['AmmunitionId']]['Damage'], R=db.A[r['AmmunitionId']]['HealthAOERadius'] * 2,
                         pen=db.A[r['AmmunitionId']]['PenetrationAtGroundRange'], guided=bool(db.A[r['AmmunitionId']]['Seeker'] or db.A[r['AmmunitionId']]['LaserGuided']),
                         top=db.A[r['AmmunitionId']]['TopArmorAttack'], rng=db.A[r['AmmunitionId']]['GroundRange'] * 2)
                    for r in db.wAmmo[uid]]
json.dump(dict(veh=FACT, msl=MSL, art=ART), open(OUT, 'w'), ensure_ascii=False, indent=0)
print('veh comps', len(FACT), 'msl units', len(MSL), 'art', len(ART))

# ---------- лёгкая броня: что пробивает и сколько попаданий ----------
import math
def pen_at(a, dist):
    rng = a['GroundRange'] * 2 or 1
    return a['PenetrationAtMinRange'] - (a['PenetrationAtMinRange'] - a['PenetrationAtGroundRange']) * min(1, dist / rng)
def frac(a, pen, kin, heat):
    if a['ArmorTargeted'] == 2:
        return pen * pen / (pen * pen + heat * heat) if heat else 1
    arm = kin
    if pen >= arm: return 1
    if pen <= arm / 2: return 0
    return 2 - arm / pen
def hits(a, dist, kin, heat, hp):
    if a['GroundRange'] * 2 < dist: return None
    f = frac(a, pen_at(a, dist), kin, heat)
    dmg = a['Damage'] * f
    return math.ceil(hp / dmg - 1e-9) if dmg > 0.05 else None

def armor_of(uid, combo):
    for o in combo:
        if o.get('ArmorId'): return db.Ar[o['ArmorId']]
    a = [db.Ar[r['ArmorId']] for r in db.uArm[uid]]
    d = [x for x in a if x['IsDefault']]
    return (d or a or [None])[0]

REF = [  # чем стреляют по лёгкой броне
    ('винтовка 7,62', 'InfBullet 7.62x39 T1 200', 200),
    ('пулемёт 7,62', 'Bullet 7.62x54 MG Vehicles', 400),
    ('12,7 (Корд, M2)', 'Bullet 12.7x108RU', 400),
    ('14,5 КПВТ', 'Bullet 14.5 ', 400),
    ('30 мм', 'Round 30 2A72 T1', 400),
]
def ref_ammo(name):
    xs = [a for a in db.A.values() if a['Name'].startswith(name)]
    if name == 'Bullet 12.7x108RU': xs = [db.A[90003]]
    return xs
TGT = [('джип (Humvee)', 'Armor HMMWV Base'), ('БТР-80', 'Armor BTR80 Base [HP -3 IFV/APC]'), ('Stryker', 'Armor Stryker Base [HP -3 IFV/APC]')]
TGA = {n: [a for a in db.Ar.values() if a['Name'] == an][0] for n, an in TGT}

def best_hits(ammos, dist, kin, heat, hp):
    hs = [h for a in ammos for h in [hits(a, dist, kin, heat, hp)] if h]
    return min(hs) if hs else None

for u in d['units']:
    if u['k'] != 'v': continue
    uid = int(u['id'][1:])
    for ci, c in enumerate(u['comps']):
        k = f"{u['id']}~{ci}"
        if k not in FACT: continue
        f = FACT[k]
        # сочетание опций заново (по названиям)
        combo = [o for m in db.mods[uid] for o in db.opts[m['Id']] if o['Name'] in f['opts']]
        ar = armor_of(uid, combo)
        if not ar: continue
        f['arm'] = dict(n=ar['Name'], hp=ar['MaxHealthPoints'], kf=ar['KinArmorFront'], ks=ar['KinArmorSides'], hf=ar['HeatArmorFront'], hs=ar['HeatArmorSides'])
        sv = []
        for nm, an, dist in REF:
            am = ref_ammo(an)
            sv.append(dict(w=nm, front=best_hits(am, dist, ar['KinArmorFront'], ar['HeatArmorFront'], ar['MaxHealthPoints']),
                           side=best_hits(am, dist, ar['KinArmorSides'], ar['HeatArmorSides'], ar['MaxHealthPoints']),
                           kin=[x for x in [best_hits([a for a in am if a['ArmorTargeted'] == 1], dist, ar['KinArmorFront'], ar['HeatArmorFront'], ar['MaxHealthPoints'])]][0]))
        f['surv'] = sv
        # чем бьёт лёгкую технику
        uammo = []
        for wid in {db.W[i]['Id'] for i in [w['wid'] for w in f['info'].values()]}:
            for q, a in ammo_of(db, uid, wid):
                if not a['Name'].startswith('Missile'): uammo.append(a)
        f['vsl'] = [dict(t=n, front=best_hits(uammo, 400, TGA[n]['KinArmorFront'], TGA[n]['HeatArmorFront'], TGA[n]['MaxHealthPoints']),
                         side=best_hits(uammo, 400, TGA[n]['KinArmorSides'], TGA[n]['HeatArmorSides'], TGA[n]['MaxHealthPoints'])) for n, _ in TGT]
json.dump(dict(veh=FACT, msl=MSL, art=ART), open(OUT, 'w'), ensure_ascii=False, indent=0)
print('light done')
