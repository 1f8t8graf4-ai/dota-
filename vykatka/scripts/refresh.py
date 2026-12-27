"""Rebuild the Su-25 game data snapshot. Run from the project root."""
import subprocess, re, json, html, datetime
from pathlib import Path
from sys import argv
def load(name,url):
    if len(argv)>1:return (Path(argv[1])/name).read_text()
    return subprocess.check_output(['curl','-fLsS','--retry','2',url]).decode()
def plain(s):return html.unescape(re.sub('<[^>]+>',' ',s)).strip()
def numeric(s):return float(re.search(r'[0-9.,]+',s)[0].replace(',','.'))
def write(file,var,data):
    Path('dist/data/'+file+'.js').write_text('const '+var+' = '+json.dumps(data,ensure_ascii=False,indent=2)+';\n')
url='https://raw.githubusercontent.com/gszabi99/War-Thunder-Datamine/master/aces.vromfs.bin_u/gamedata/flightmodels/su_25.blkx'
fm=json.loads(load('su.json',url))
web=load('su.html','https://wiki.warthunder.com/unit/su_25')
ru=load('suru.html','https://wiki.warthunder.ru/unit/su_25')
text=' '.join(plain(re.sub(r'<(style|script)\b.*?</\1>','',web,flags=re.S|re.I)).split())
def find(pattern):return re.search(pattern,text)[1]
rank=find('Su-25 ([IVX]+) Rank')
br=re.findall(r'RB ([\d.]+)',text.split('Battle rating')[0])
write('rating','RATING',dict(day=datetime.date.today().isoformat(),air=br[0],ground=br[1],rank=rank,version=find(r'Basic (\d+\.\d+\.\d+\.\d+)')))
ws=fm['WeaponSlots']
arm=ws['WeaponSlot'][0]['WeaponPreset']['Weapon']
assert all(fm[key] for key in ['haveCCIPForRocket','haveCCIPForGun','haveCCIPForBombs','haveCCRPForBombs'])
assert 'spo-15lm' in str(fm['sensors'])
rows=[]
for row in ru.split('game-unit_slot-list table-bordered">')[1].split('</table>')[0].split('</tr>')[1:]:
    cells=re.findall(r'<td[^>]*>(.*?)</td>',row,re.S)
    if not cells: continue
    assert len(cells)==13 and '<img' not in cells[7]
    slots=[n+1 for n,v in enumerate(cells[2:7]+cells[8:]) if '<img' in v]
    rows.append([plain(cells[0]),numeric(cells[1]),slots])
assert len(rows)==23 and 'Х-29Л' in rows[-1][0] and 'Р-60М' in rows[1][0]
write('flight','AIR',dict(source=url,limit=ws['maxloadMass'],side=ws['maxloadMassLeftConsoles'],difference=ws['maxDisbalance'],speed=find(r'at 1,000 m (\d+)'),price=find(r'Research ([\d,]+) Purchase').replace(',',' '),span=find(r'Wingspan ([\d.]+)'),length=find(r'Length ([\d.]+)'),ammo=arm[0]['bullets'],cm=sum(i['bullets'] for i in arm if i.get('trigger')=='countermeasures'),rate=find('Fire rate ([0-9,]+)').replace(',',' '),stores=rows))
