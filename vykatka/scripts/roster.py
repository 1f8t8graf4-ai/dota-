"""Convert appendix A and the QWERTZ bindings in appendix C to structured data."""
import re,sys,json
from pathlib import Path
lines=Path(sys.argv[1]).read_text().splitlines()
rows=[];kind=-1
for line in lines[342:862]:
 if re.search(r'\(\d+\)$',line) and not line.startswith(' '):kind+=1
 if 'Ранг ' in line:rank=int(line.strip().split()[1])
 if ' · ' in line:
  name,br,key,*extra=line.strip().split(' · ')
  assert re.fullmatch('[a-zA-Z0-9._-]+',key),key
  rows.append([name,br,key,kind,rank,*extra])
keymap={}
for line in lines[1201:1451]:
 if line in ('САМОЛЁТ','ВЕРТОЛЁТ','ТАНК','ЗЕНИТКА'):
  cat=line.capitalize();keymap[cat]=[]
 elif ' · ' in line:
  fields=line.strip().split(' · ');keymap[cat].append(fields[:2])
print(len(rows),len(set(k[2] for k in rows)),[sum(k[3]==i for k in rows) for i in range(11)],list(map(len,keymap.values())))
def out(data):
 return json.dumps(data,ensure_ascii=False).replace('<','\\u003c').replace('], [','],\n[')
Path('dist/data/roster.js').write_text('const roster='+out(rows)+';\nconst bindings='+out(keymap)+';\n')
