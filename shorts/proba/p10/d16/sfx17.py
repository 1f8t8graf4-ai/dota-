#!/usr/bin/env python3
"""«Духless» 10.5 — звуки событий из ElevenLabs Sound Effects (Андрей, 07.12: «около 30 звуков — да, трек свой будет»).
  python3 d16/sfx17.py            — сгенерировать, чего нет в d16/sfx/ (файл <имя>.mp3, список — d16/sfx/sfx.json)
  python3 d16/sfx17.py <имя> ...  — перегенерировать эти
Ключ — сетевой секрет окружения api.elevenlabs.io (прокси подставит), модель eleven_text_to_sound_v2, ≈ 11 кредитов за секунду."""
import json, os, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'sfx')
H = {'xi-api-key': os.environ.get('ELEVENLABS_API_KEY') or 'proxy-injected', 'Content-Type': 'application/json'}
# имя: (секунд, петля, описание) — описания по-английски (так модель понимает точнее), без слов и названий марок
S = {
 'press':      (6, 0, 'Garbage truck compactor blade pressing down hard on trash inside the hopper: deep hydraulic groan, crunching plastic bags and cardboard, creaking bending metal, heard from inside'),
 'hydraulic':  (3, 0, 'Hydraulic pump of a garbage truck compactor starting up: rising whine, hiss of pressure, heavy industrial'),
 'truck_idle': (8, 1, 'Garbage truck diesel engine idling in an early morning street, low rumble heard from inside the metal body'),
 'truck_beep': (3, 0, 'Garbage truck reversing beeper alarm outdoors, steady beeps'),
 'dump':       (5, 0, 'Garbage truck tipping its load at a landfill: hydraulics rumble, an avalanche of trash bags and debris slides out and crashes to the ground'),
 'landfill':   (10, 1, 'Landfill at dawn: many seagulls and crows calling, light wind, a distant bulldozer'),
 'dawn':       (8, 1, 'Early morning birds chirping on quiet city outskirts, calm, no traffic'),
 'dial':       (3, 0, 'Mobile phone keypad tones: three digits dialed, then a call connecting ringback tone'),
 'ring':       (3, 0, 'A mobile phone ringing with a simple generic ringtone in a quiet room'),
 'busy':       (3, 0, 'Telephone busy signal: repeated short beeps on the line'),
 'vibrate':    (2, 0, 'A smartphone vibrating on a wooden table'),
 'office':     (8, 1, 'Modern open-space bank office ambience: keyboard typing, a distant phone, air conditioning, soft murmur without words'),
 'pen':        (2, 0, 'A pen quickly signing a document on paper, scratchy signature stroke'),
 'paper':      (1.5, 0, 'A stack of documents slid fast across a glass table'),
 'club_in':    (8, 1, 'Inside a packed nightclub: pounding four-on-the-floor bass, crowd cheering and shouting, loud and energetic'),
 'club_wall':  (8, 1, 'Nightclub music heard muffled through a thick wall from a restroom: deep bass thumps, faint crowd'),
 'breaker':    (2, 0, 'A heavy industrial circuit breaker lever thrown by hand: loud metallic clunk, then the electrical hum dies out'),
 'register':   (2, 0, 'An old cash register drawer sliding open with a bell ding'),
 'champagne':  (3, 0, 'Champagne cork pops, bubbly poured into two glasses, glasses clink'),
 'money':      (3, 0, 'A banknote counting machine riffling through a stack of money fast'),
 'kids':       (6, 1, 'Small group of children laughing and clapping in a hospital playroom, cheerful'),
 'kick':       (2, 0, 'A swift kick to a person\'s backside with a soft thud, then a group of children gasp and burst out laughing'),
 'horn':       (1.5, 0, 'Clown bicycle horn: two quick squeaky honks'),
 'bill':       (1.5, 0, 'A single paper banknote fluttering down and landing on a tiled floor'),
 'sink':       (4, 0, 'Tap water running into a sink, someone washing their face with splashes'),
 'monitor':    (6, 1, 'Intensive care room: heart rate monitor beeping steadily, soft ventilator hiss'),
 'paint':      (2.5, 0, 'A bucket of red paint thrown, wet heavy splat onto a fur coat, a woman gasps'),
 'protest':    (8, 1, 'Street protest crowd chanting in the distance, police whistles, a megaphone, no clear words'),
 'siren':      (5, 0, 'Police car siren passing by on a city street at night'),
 'rain':       (10, 1, 'Heavy night rain on a city street: puddles, gutters, distant traffic'),
 'car':        (4, 0, 'A car accelerating hard at night, tires screeching on wet asphalt'),
 'station':    (10, 1, 'Large railway station hall: crowd murmur, footsteps, rolling suitcases, a distant announcement chime, no speech'),
 'train':      (6, 0, 'Train doors hiss shut, then the train departs and accelerates away along the platform'),
 'shot_far':   (3, 0, 'A single pistol gunshot far away in a city at night, with a long echo, then silence'),
 'bag':        (2, 0, 'A heavy sports bag full of money dropped on a floor, zipper rattle'),
 'dumpster':   (3, 0, 'Someone climbs into a metal dumpster, trash rustles, the heavy lid slams shut'),
 'plane':      (6, 0, 'A passenger jet taking off, engine roar fading into the distance'),
 'whoosh':     (1.5, 0, 'A fast cinematic whoosh transition'),
 'impact':     (2.5, 0, 'A deep cinematic boom impact with sub bass and a short tail'),
 'rewind':     (2, 0, 'Cassette tape rewinding fast, cinematic rewind effect'),
}
def gen(k):
    d, loop, text = S[k]
    body = {'text': text, 'duration_seconds': d, 'prompt_influence': .5, 'model_id': 'eleven_text_to_sound_v2'}
    if loop: body['loop'] = True
    r = urllib.request.Request('https://api.elevenlabs.io/v1/sound-generation?output_format=mp3_44100_192', data=json.dumps(body).encode(), headers=H, method='POST')
    for a in range(4):
        try:
            with urllib.request.urlopen(r, timeout=180) as f:
                open(os.path.join(D, k + '.mp3'), 'wb').write(f.read()); return f.headers.get('character-cost')
        except urllib.error.HTTPError as e:
            msg = e.read()[:300]
            if e.code == 400 and loop and b'loop' in msg: body.pop('loop'); r = urllib.request.Request(r.full_url, data=json.dumps(body).encode(), headers=H, method='POST'); continue
            print('ошибка', k, e.code, msg); time.sleep(3 * (a + 1))
        except Exception as e: print('ошибка', k, e); time.sleep(3 * (a + 1))
if __name__ == '__main__':
    os.makedirs(D, exist_ok=True); ks = sys.argv[1:] or [k for k in S if not os.path.exists(os.path.join(D, k + '.mp3'))]
    tot = 0
    for k in ks:
        c = gen(k); tot += int(c or 0); print(k, S[k][0], 'с', 'петля' if S[k][1] else '', 'кредитов', c, flush=True)
    json.dump({k: {'sec': v[0], 'loop': bool(v[1]), 'text': v[2]} for k, v in S.items()}, open(os.path.join(D, 'sfx.json'), 'w'), ensure_ascii=False, indent=1)
    print('итого кредитов', tot)
