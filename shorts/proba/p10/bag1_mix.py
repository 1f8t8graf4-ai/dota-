#!/usr/bin/env python3
"""«Сумка», 30 с (12.12): общий звук (bag1 nb/gp и bag2 v3) — без голоса. v3: встряска 15,95 / 16,55 / 17,15 с, свист на 20,0 с — сумку отдёргивают.
  python3 bag1_mix.py <трек-Андрея-07.12.mp3> <выход.wav>
Трек: дроп (21,05 с трека) ложится на «твой лучший друг» (2,6 с ролика); на «последний» (27,4 с) бит обрывается — остаются дождь и удар.
Дождь глухо в салоне, громко на улице (10,6–21,6 с). Звуки — d16/sfx (сумка, машина, свист), сообщения и дворники — синтез. Итог ≈ −14 LUFS, пики — лимитер −1,5 дБ.
Трек — приватный my-skills, в git не кладём."""
import subprocess, sys, os, re
TR, OUT = sys.argv[1:3]
SFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'd16', 'sfx')
DUR, OFS, CUT = 30.2, 18.45, 27.40
ins = ['-i', TR, '-i', f'{SFX}/rain.mp3', '-i', f'{SFX}/car.mp3', '-i', f'{SFX}/bag.mp3', '-i', f'{SFX}/whoosh.mp3', '-i', f'{SFX}/impact.mp3']
d = lambda s: int(s * 1000)
fc = [
  f"[0:a]atrim={OFS}:{OFS+CUT+0.06},asetpts=N/SR/TB,afade=t=in:st=0:d=0.4,afade=t=out:st={CUT-0.02}:d=0.08,volume=-3dB[mu]",
  f"[1:a]aloop=loop=-1:size=2e6,atrim=0:{DUR},asplit=2[r1][r2]",
  "[r1]lowpass=f=700,volume='if(between(t,10.6,21.6),0,1)':eval=frame,volume=-8dB[rin]",
  "[r2]volume='if(between(t,10.6,21.6),1,0)':eval=frame,volume=-6dB[rout]",
  f"[2:a]asplit=2[c1][c2];[c1]lowpass=f=300,atrim=0:3.5,afade=t=out:st=2.5:d=1,volume=-16dB[hum];[c2]atrim=0:4,afade=t=out:st=3:d=1,adelay={d(21.7)}|{d(21.7)},volume=-4dB[go]",
  "[3:a]atrim=0:0.45,afade=t=out:st=0.3:d=0.15,asplit=3[b1][b2][b3]",
  f"[b1]adelay={d(15.95)}|{d(15.95)}[bb1];[b2]adelay={d(16.55)}|{d(16.55)}[bb2];[b3]adelay={d(17.15)}|{d(17.15)}[bb3]",
  "[4:a]volume=-14dB,asplit=4[w1][w2][w3][w4]",
  f"[w1]adelay={d(7.5)}|{d(7.5)}[ww1];[w2]adelay={d(10.5)}|{d(10.5)}[ww2];[w3]adelay={d(21.5)}|{d(21.5)}[ww3];[w4]adelay={d(20.0)}|{d(20.0)},volume=4dB[ww4]",
  f"[5:a]atrim=0:2.5,volume=-7dB,adelay={d(CUT)}|{d(CUT)}[imp]",
  # два сообщения и перевод — короткие колокольчики
  "aevalsrc='0.25*sin(2*PI*1318*t)*exp(-t*14)+0.12*sin(2*PI*1976*t)*exp(-t*18)':d=0.45:s=48000,asplit=3[p1][p2][p3]",
  f"[p1]adelay={d(4.75)}|{d(4.75)}[pp1];[p2]adelay={d(5.95)}|{d(5.95)}[pp2];[p3]asetrate=48000*0.75,aresample=48000,adelay={d(6.75)}|{d(6.75)}[pp3]",
  # дворники: глухой мягкий шлепок туда-обратно
  "anoisesrc=d=0.18:c=pink:a=0.5:r=48000,lowpass=f=260,afade=t=out:st=0.05:d=0.13,asplit=2[n1][n2]",
  f"[n1]adelay={d(8.7)}|{d(8.7)},volume=-6dB[wp1];[n2]adelay={d(9.25)}|{d(9.25)},volume=-6dB[wp2]",
  f"[mu][rin][rout][hum][go][bb1][bb2][bb3][ww1][ww2][ww3][ww4][imp][pp1][pp2][pp3][wp1][wp2]amix=inputs=18:normalize=0:duration=longest,atrim=0:{DUR},apad=whole_dur={DUR}[x]",
]
tmp = OUT + '.raw.wav'
subprocess.run(['ffmpeg', '-y', '-v', 'error', *ins, '-filter_complex', ';'.join(fc), '-map', '[x]', '-ar', '48000', '-ac', '2', tmp], check=True)
st = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', tmp, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', st)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', st)[-1])
g = -14.0 - I
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=disabled', OUT], check=True); os.remove(tmp)
print(f'готово: {OUT}  было {I:.1f} LUFS, пик {tp:.1f} → поправка {g:+.2f} дБ')
