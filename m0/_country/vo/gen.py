import sys, os, re, json, subprocess
sys.path.insert(0, '/home/claude/wo'); sys.path.insert(0, '/home/claude/vo')
from readset import normS, h32
import kk
from kk import K, clean
import soundfile as sf, numpy as np
VOICE, SPEED = 'af_bella', 1.05
ROOT = '/home/claude/PLAN-TDWI/m0/th'
OUT = os.environ['VOOUT']
Q = json.loads(os.environ.get('VOQ', '{}')); Q = {p: Q.get(p, {}) for p in ('pretest', 'lesson', 'posttest')}
def wav2mp3(w, out, trim=False):
    af = ['-af', 'silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse,apad=pad_dur=0.12'] if trim else []
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w] + af + ['-ac', '1', '-ar', '44100', '-b:a', '96k' if not trim else '64k', out], check=True)
def tts_text(s):
    s = s.replace('★', ' star ').replace('(!)', '(exclamation mark)').replace('✓', '').replace('→', '').replace('←', '').replace('⟳', '').replace('·', ',')
    s = re.sub(r'[\U0001F300-\U0001FAFF☀-➿]', '', s).replace('player_', 'player ').replace('_', ' ')
    s = re.sub(r'(\d+)%–(\d+)%', r'\1 to \2 percent', s).replace('%', ' percent').replace('&', 'and').replace(' / ', ' out of ')
    return re.sub(r'\s+', ' ', s).strip(' ,') or 'blank'
def say(text, voice, out, speed):
    a, sr = K.create(clean(text), voice=voice, speed=speed, lang='en-us'); sf.write(out, a, sr)
def say_expr(text, out, qv, qs):
    if '“' not in text: return say(text, VOICE, out, SPEED)
    audio = []; sr = 24000
    for p in re.split(r'(“[^”]+”)', text):
        p = p.strip(' ,')
        if not p: continue
        q = p.startswith('“'); a, sr = K.create(clean(p.strip('“”')), voice=qv if q else VOICE, speed=qs if q else SPEED, lang='en-us')
        audio += [np.zeros(int(sr * .18), dtype=a.dtype), a]
    sf.write(out, np.concatenate(audio[1:]), sr)
what = sys.argv[1]
if what == 'narr':
    jobs = json.load(open(os.environ['JOBS']))
    for part, items in jobs.items():
        d = f'{OUT}/{part}'; os.makedirs(d, exist_ok=True)
        for k, t in items.items():
            out = f'{d}/{k}.mp3'
            if os.path.exists(out): continue
            q = Q[part].get(k)
            if q: say_expr(t, '/tmp/_n.wav', *q)
            else: say(t, VOICE, '/tmp/_n.wav', SPEED)
            wav2mp3('/tmp/_n.wav', out); print(part, k, flush=True)
else:
    L = json.load(open(os.environ['MISS'])); d = f'{OUT}/r'; os.makedirs(d, exist_ok=True); n = 0
    for k, s in L.items():
        out = f'{d}/{h32(k)}.mp3'
        if os.path.exists(out): continue
        say(tts_text(s), VOICE, '/tmp/_r.wav', SPEED); wav2mp3('/tmp/_r.wav', out, trim=True); n += 1
        if n % 50 == 0: print(n, flush=True)
print('DONE', flush=True)
