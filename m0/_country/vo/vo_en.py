"""English voice-over for a country build (Kokoro af_bella 1.05, local and free).
usage: python3 vo_en.py <rel>      e.g. my, sg/ms   (the local server must serve /home/claude/PLAN-TDWI on :8767)
1. narration keys without an English recording -> generated; quoted speech uses the voices in content VO_QUOTES
2. every English read-aloud unit of the build -> reused from m0/th, id, br, my and earlier countries, else generated
Then rebuild the country so the audio tables list the new files.
shortcut: needs the session helpers in /home/claude/wo and /home/claude/vo (Kokoro model); move them into the repo before other chats use this."""
import sys, os, json, subprocess, shutil, glob, importlib
sys.path.insert(0, '/home/claude/wo'); from readset import h32
REL = sys.argv[1]; CC = REL.split('/')[0]
M0 = '/home/claude/PLAN-TDWI/m0'; B = f'{M0}/{REL}'; W = f'/tmp/vo_{REL.replace("/", "_")}'; os.makedirs(W, exist_ok=True)
sys.path.insert(0, f'{M0}/{CC}/_src'); C = importlib.import_module(f'content_{CC}')
J = {}
for p in ('pretest', 'lesson', 'posttest'):
    s = open(f'{B}/{p}/index.html').read(); i = s.index('const NARR = ') + 13
    N, _ = json.JSONDecoder().raw_decode(s[i:])
    J[p] = {k: v['en'] for k, v in N.items() if not os.path.exists(f'{B}/{p}/audio/en/{k}.mp3')}
json.dump(J, open(f'{W}/jobs.json', 'w'), ensure_ascii=False)
env = dict(os.environ, REL=REL, OUTJSON=f'{W}/lines.json', VOOUT=f'{W}/out', JOBS=f'{W}/jobs.json', MISS=f'{W}/miss.json',
           VOQ=json.dumps(getattr(C, 'VO_QUOTES', {})))
H = os.path.dirname(os.path.abspath(__file__))
subprocess.run([sys.executable, f'{H}/collect.py'], env=env, check=True)
S = json.load(open(f'{W}/lines.json'))
pool = {}
for f in glob.glob(f'{M0}/*/*/audio/en/r/*.mp3') + glob.glob(f'{M0}/*/*/*/audio/en/r/*.mp3'): pool.setdefault(os.path.basename(f)[:-4], f)
miss = {k: v for k, v in S.items() if h32(k) not in pool}
json.dump(miss, open(f'{W}/miss.json', 'w'), ensure_ascii=False)
print('narration jobs', {p: list(v) for p, v in J.items()}, '| read lines', len(S), 'missing', len(miss))
subprocess.run([sys.executable, f'{H}/gen.py', 'narr'], env=env, check=True)
subprocess.run([sys.executable, f'{H}/gen.py', 'read'], env=env, check=True)
for p in ('pretest', 'lesson', 'posttest'):
    for f in glob.glob(f'{W}/out/{p}/*.mp3'): shutil.copy(f, f'{B}/{p}/audio/en/')
    for f in glob.glob(f'{W}/out/r/*.mp3'): pool[os.path.basename(f)[:-4]] = f
    for k in S:
        d = f'{B}/{p}/audio/en/r/{h32(k)}.mp3'
        if not os.path.exists(d) and h32(k) in pool: shutil.copy(pool[h32(k)], d)
print('done')
