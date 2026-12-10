#!/usr/bin/env python3
"""«Духless» — минута (10.12): звук ролика m60 из готового микса 10.5 (голос + герои + звуки + трек, d16/mix17.py).
  python3 m60/mix60.py <Духless-10.5-звук-голос-герои-звуки-трек.mp3> <выход.wav>
Берём 0–67,60 с (до «Ты уезжаешь в Питер»), на «месяц» звук обрывается, дальше — глухой удар (d16/sfx/impact) и два писка монитора
(синус 1046 Гц) — в такт пикам линии на экране (финал m60.js: 67,78 и 68,58 с). monitor.mp3 не берём: там сплошной тон — как остановка сердца.
Итог −14 LUFS, пик не выше −1 дБ. Микс и голоса — приватный my-skills, в git не кладём."""
import subprocess, sys, os, re
MIX, OUT = sys.argv[1:3]; HERE = os.path.dirname(os.path.abspath(__file__)); SFX = os.path.join(HERE, '..', 'd16', 'sfx')
CUT, END = 67.60, 69.40
fc = (f"[0:a]atrim=0:{CUT},asetpts=N/SR/TB,afade=t=out:st={CUT-0.05}:d=0.05[m];"
      f"[1:a]lowpass=f=180,volume=-13dB,adelay={int(CUT*1000)}|{int(CUT*1000)}[i];"
      "aevalsrc='0.32*sin(2*PI*1046*t)*exp(-pow((t-0.06)/0.035,2))':d=0.14:s=48000,asplit=2[b1][b2];"
      f"[b1]adelay=67780|67780[e1];[b2]adelay=68580|68580[e2];"
      f"[m][i][e1][e2]amix=inputs=4:normalize=0:duration=longest,atrim=0:{END},apad=whole_dur={END}[x]")
tmp = OUT + '.raw.wav'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', MIX, '-i', f'{SFX}/impact.mp3', '-filter_complex', fc,
                '-map', '[x]', '-ar', '48000', '-ac', '2', tmp], check=True)
st = subprocess.run(['ffmpeg', '-v', 'info', '-nostats', '-i', tmp, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', st)[-1]); tp = float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS', st)[-1])
g = min(-14.0 - I, -1.0 - tp)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', f'volume={g:.2f}dB', OUT], check=True); os.remove(tmp)
print(f'готово: {OUT}  было {I:.1f} LUFS, пик {tp:.1f} → поправка {g:+.2f} дБ')
