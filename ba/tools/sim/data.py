# -*- coding: utf-8 -*-
"""Профили юнитов из базы мода: оружие, боеприпасы, темп, броня, размеры, скорость."""
import sys, os, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from paths import DBDIR
sys.path.insert(0, DBDIR)
from mdb import DB, combos, resolve, ammo_of

# цели по битам TargetType: 1 — пехота, 4 — бронетехника, 8 — вертолёты, 16 — самолёты
INF_BIT, VEH_BIT = 1, 4

def ammo_dict(q, a):
    return dict(id=a['Id'], q=q, name=a['Name'], hud=a['HUDName'] or a['Name'], dmg=a['Damage'],
                pmin=a['PenetrationAtMinRange'], pg=a['PenetrationAtGroundRange'], R=a['GroundRange'] * 2,
                rmin=a['MinimalRange'] * 2, aoe=a['HealthAOERadius'], disp=a['DispersionHorizontalRadius'], vdisp=a['DispersionVerticalRadius'],
                aim=((a['AimTimeMinOverride'] or 0) + (a['AimTimeMaxOverride'] or a['AimTimeMinOverride'] or 0)) / 2 or None,
                kin=a['ArmorTargeted'] == 1, tt=a['TargetType'], top=bool(a['TopArmorAttack'] or a.get('IsTopArmorArmorAttack')),
                guided=bool(a['Seeker'] or a['LaserGuided']), missile=a['Name'].startswith(('Missile', 'Rocket', 'InfRocket', 'MLRS')),
                speed=a['MaxSpeed'] or a['MuzzleVelocity'] or 300, sup=a['SupplyCost'], crit=a['CriticMultiplier'],
                icpt=bool(a['CanBeIntercepted']), hudm=a.get('HUDMultiplier') or 1, inf=bool(a['TargetType'] & INF_BIT), veh=bool(a['TargetType'] & VEH_BIT), smoke=bool(a['GenerateSmoke']))

def weapon_dict(db, uid, w, n=1):
    am = [ammo_dict(q, a) for q, a in ammo_of(db, uid, w['Id'])]
    return dict(id=w['Id'], name=w['Name'], hud=(w['HUDName'] or w['Name']).strip(), n=n,
                aim=(w['AimTimeMin'] + w['AimTimeMax']) / 2, mag=max(1, w['MagazineSize']),
                reload=(w['MagazineReloadTimeMin'] + w['MagazineReloadTimeMax']) / 2,
                burst=max(1, (w['ShotsPerBurstMin'] + w['ShotsPerBurstMax']) / 2),
                tbb=(w['TimeBetweenBurstsMin'] + w['TimeBetweenBurstsMax']) / 2, tbs=w['TimeBetweenShotsInBurst'],
                main=w['Name'].startswith('MainGun'), ammo=[a for a in am if not a['smoke']])

def rate(w):
    """Выстрелов в секунду с учётом очередей и перезарядки (на один ствол)."""
    m, b = w['mag'], min(w['burst'], w['mag'])
    nb = max(1.0, m / b)
    cyc = nb * (b - 1) * w['tbs'] + (nb - 1) * w['tbb'] + w['reload']
    if cyc <= 0.05: cyc = max(w['tbb'], w['tbs'], 0.5) * nb
    return m / cyc

def armor_of(db, uid, combo):
    for o in combo:
        if o.get('ArmorId'): return db.Ar[o['ArmorId']]
    a = [db.Ar[r['ArmorId']] for r in db.uArm[uid]]
    d = [x for x in a if x['IsDefault']]
    return (d or a)[0]

def mob_of(db, uid, combo):
    for o in combo:
        if o.get('MobilityId'): return db.Mob[o['MobilityId']]
    m = [db.Mob[r['MobilityId']] for r in db.uProp[uid] if r['MobilityId'] in db.Mob]
    d = [x for x in m if x['IsDefault']]
    return (d or m or [None])[0]

def optics_of(db, uid, combo):
    for o in combo:
        if o.get('MainSensorId'): return db.Sen[o['MainSensorId']]['OpticsGround'] * 2
    s = [db.Sen[r['SensorId']] for r in db.uSens[uid] if r['SensorId'] in db.Sen]
    d = [x for x in s if x['IsDefault']]
    return ((d or s or [{'OpticsGround': 0}])[0]['OpticsGround']) * 2

def veh_profile(db, uid, combo):
    r = resolve(db, uid, combo)
    cnt = collections.OrderedDict()
    for w in r['weapons']:
        cnt.setdefault(w['Id'], [w, 0])[1] += 2 if 'Double' in w['Name'] else 1
    W = [weapon_dict(db, uid, w, n) for w, n in cnt.values()]
    W = [w for w in W if w['ammo']]
    ar = armor_of(db, uid, combo); mb = mob_of(db, uid, combo); u = db.U[uid]
    ab = list(r['ab']) + [a for a in (db.Ab.get(x['AbilityId']) for x in db.uAb.get(uid, [])) if a and (a['IsDefault'] or 'Default' in a['Name'])]
    aps = max(((a['APSQuantity'], a['APSCooldown']) for a in ab if a['IsAPS']), default=(0, 0))
    smoke = any(a['IsSmoke'] for a in ab)
    return dict(k='v', uid=uid, name=u['HUDName'] or u['Name'], price=r['price'], hp=ar['MaxHealthPoints'],
                kf=ar['KinArmorFront'], ks=ar['KinArmorSides'], hf=ar['HeatArmorFront'], hs=ar['HeatArmorSides'],
                kt=ar['KinArmorTop'], ht=ar['HeatArmorTop'], kr=ar['KinArmorRear'], hr=ar['HeatArmorRear'],
                L=u['Length'] or 6, Wd=u['Width'] or 3, H=u['Height'] or 2.3, stealth=u['Stealth'],
                speed=mb['MaxSpeedRoad'] if mb else 0, optics=optics_of(db, uid, combo), weapons=W,
                seats=u['InfantrySlots'], opts=[o['Name'] for o in combo], aps=aps, smoke=smoke)

def inf_profile(db, uid):
    u = db.U[uid]
    ar = [db.Ar[r['ArmorId']] for r in db.uArm[uid]]
    ar = ([x for x in ar if x['IsDefault']] or ar)[0]
    mem = db.members[uid]
    cnt = collections.Counter()
    for m in mem:
        for wid in (m['PrimaryWeaponId'], m['SpecialWeaponId']):
            if wid and wid in db.W: cnt[wid] += 1
    W = [weapon_dict(db, uid, db.W[wid], n) for wid, n in cnt.items()]
    W = [w for w in W if w['ammo']]
    mb = mob_of(db, uid, ())
    n = len(mem) or 1
    return dict(k='i', uid=uid, name=u['HUDName'] or u['Name'], price=db.owner_price(uid), hp=ar['MaxHealthPoints'],
                men=n, shield=ar['ArmorValue'], weapons=W, speed=mb['MaxSpeedRoad'] if mb else 0,
                optics=optics_of(db, uid, ()), stealth=u['Stealth'])
