"""Загрузка базы мода Actual Arrow (папка actual) и удобные выборки."""
import json, collections, os
class DB:
    def __init__(self, path):
        L = lambda n: json.load(open(os.path.join(path, n + '.json'), encoding='utf-8-sig'))
        self.U = {u['Id']: u for u in L('Units')}
        self.M = {m['Id']: m for m in L('Modifications')}
        self.O = {o['Id']: o for o in L('Options')}
        self.W = {w['Id']: w for w in L('Weapons')}
        self.A = {a['Id']: a for a in L('Ammunitions')}
        self.Ar = {a['Id']: a for a in L('Armors')}
        self.Mob = {a['Id']: a for a in L('Mobility')}
        self.Sen = {a['Id']: a for a in L('Sensors')}
        self.Ab = {a['Id']: a for a in L('Abilities')}
        self.T = {a['Id']: a for a in L('Turrets')}
        self.mods = collections.defaultdict(list)
        for m in self.M.values(): self.mods[m['UnitId']].append(m)
        self.opts = collections.defaultdict(list)
        for o in self.O.values(): self.opts[o['ModificationId']].append(o)
        for v in self.opts.values(): v.sort(key=lambda o: o['Order'])
        self.repl = {}
        for o in self.O.values():
            if o.get('ReplaceUnitId'): self.repl[o['ReplaceUnitId']] = o
        def grp(name, key):
            g = collections.defaultdict(list)
            for r in L(name): g[r[key]].append(r)
            return g
        self.squadW = grp('SquadWeapons', 'UnitId')
        self.members = grp('SquadMembers', 'UnitId')
        self.turU = grp('TurretUnits', 'UnitId')
        self.turW = grp('TurretWeapons', 'TurretId')
        self.wAmmo = grp('WeaponAmmunitions', 'UnitId')
        self.uArm = grp('UnitArmors', 'UnitId')
        self.uProp = grp('UnitPropulsions', 'UnitId')
        self.uSens = grp('SensorUnits', 'UnitId')
        self.uAb = grp('UnitAbilities', 'UnitId')
        self.specAv = grp('SpecializationAvailabilities', 'UnitId')
        self.spec = {s['Id']: s for s in L('Specializations')}

    def owner_price(self, uid):
        """Цена юнита: для варианта отряда — цена владельца + опция."""
        if uid in self.repl:
            o = self.repl[uid]; own = self.U[self.M[o['ModificationId']]['UnitId']]
            return own['Cost'] + o['Cost']
        u = self.U[uid]
        return u['Cost'] + sum(o['Cost'] for m in self.mods[uid] for o in self.opts[m['Id']] if o['IsDefault'] and not o.get('ReplaceUnitId'))

def turret_ids(db, uid, opt_ids=()):
    """Башни юнита: из TurretUnits; опции с TurretNId подменяют башню по номеру слота."""
    base = sorted(db.turU[uid], key=lambda r: r['Order'])
    return [r['TurretId'] for r in base]

def weapons_of_turret(db, tid):
    return [db.W[r['WeaponId']] for r in sorted(db.turW[tid], key=lambda r: r['Order'])]

def ammo_of(db, uid, wid):
    return [(r['Quantity'], db.A[r['AmmunitionId']]) for r in sorted(db.wAmmo[uid], key=lambda r: r['Order']) if r['WeaponId'] == wid]

import itertools, re
def combos(db, uid):
    """Все сочетания опций (по одной в каждой модификации), кроме замены юнита."""
    mods = [m for m in db.mods[uid] if not any(o.get('ReplaceUnitId') for o in db.opts[m['Id']])]
    lists = [db.opts[m['Id']] for m in mods]
    for combo in itertools.product(*lists) if lists else [()]:
        yield combo

def resolve(db, uid, combo):
    """Башни и оружие для сочетания опций."""
    tops = [db.T[r['TurretId']] for r in sorted(db.turU[uid], key=lambda r: r['Order'])]
    order = {r['TurretId']: r['Order'] for r in db.turU[uid]}
    top = [t for t in tops if not t['ParentTurretId']]
    slots = {}
    for o in combo:
        for k, v in o.items():
            if k.startswith('Turret') and k.endswith('Id') and v:
                slots[int(k[6:-2])] = v
    chosen = []
    byorder = {}
    for t in top: byorder.setdefault(order[t['Id']], []).append(t)
    for od, ts in sorted(byorder.items()):
        if od in slots: chosen.append(slots[od]); continue
        d = [t for t in ts if t['IsDefault']]
        chosen.append((d or ts)[0]['Id'])
    for s, v in slots.items():
        if v not in chosen and s not in byorder: chosen.append(v)
    allT = set(chosen); grow = True
    while grow:
        grow = False
        for r in db.turU[uid]:
            t = db.T[r['TurretId']]
            if t['ParentTurretId'] in allT and t['Id'] not in allT:
                allT.add(t['Id']); grow = True
    ws = []
    for tid in sorted(allT, key=lambda x: (order.get(x, 99), x)):
        ws += weapons_of_turret(db, tid)
    price = db.owner_price(uid) - sum(o['Cost'] for m in db.mods[uid] for o in db.opts[m['Id']] if o['IsDefault'] and not o.get('ReplaceUnitId')) + sum(o['Cost'] for o in combo)
    ab = [db.Ab[a] for o in combo for a in (o['Ability1Id'], o['Ability2Id'], o['Ability3Id']) if a]
    return dict(turrets=sorted(allT), weapons=ws, price=price, ab=ab, combo=combo)
