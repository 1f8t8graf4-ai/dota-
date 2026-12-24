import json, re, sys
sys.path.insert(0, 'db')
D = json.load(open('data.json')); F = json.load(open('dbfacts.json'))['veh']
CYR = str.maketrans('АВЕКМНОРСТХаеокмнорстхуі', 'ABEKMHOPCTXaeokmhopctxyi')
def norm(s):
    s = s.translate(CYR).lower().replace('мм', 'mm').replace('mm', '')
    return re.sub(r'[^a-z0-9а-я]', '', s)
def match(a, b):
    a, b = norm(a), norm(b)
    return a == b or (len(a) > 3 and (a in b or b in a))
n = 0
for u in D['units']:
    if u['k'] != 'v': continue
    for ci, c in enumerate(u['comps']):
        f = F[f"{u['id']}~{ci}"]
        site, dbw = f['site'], f['w']
        out = []
        for k, v in site.items():
            m = [h for h in dbw if match(k, h)]
            dv = sum(dbw[h] for h in m)
            if dv != v: out.append(f'{k}: сайт {v} база {dv}')
        for h, v in dbw.items():
            if not any(match(k, h) for k in site):
                mis = [a for a in f['info'][h]['ammo'] if a['missile']]
                out.append(f'+{h} ×{v}' + (' (ракеты)' if mis else ''))
        if out:
            n += 1
            print(u['id'], ci, u['name'], '·', c['cn'], '|', '; '.join(out))
print(n)
