import json, re, sys
sys.path.insert(0, '/home/claude/wo')
from readset import normS, sents, h32, JUNK
from playwright.sync_api import sync_playwright
import os
REL=os.environ['REL']; ROOT='/home/claude/PLAN-TDWI/m0/'+REL
S = {}
IDV=set()
for _p in ('pretest','lesson','posttest'):
    _e=open(f'{ROOT}/{_p}/tr_extra.js').read(); IDV|=set(json.loads(_e[_e.index('TDWI_EXTRA = ')+13:_e.index(';\nwindow.TDWI_PAT')]).values())
def add(t):
    if not isinstance(t, str) or re.search(r'[\u0E00-\u0E7F]', t) or t.startswith(('data:', 'img/', 'http', '#', 'var(', 'linear')) or len(t) > 1500 or t in IDV: return
    for s in sents(t):
        if JUNK.match(s) or re.fullmatch(r'[a-z_]+|[A-Z][a-z]+_[a-z_]+', s): continue
        S.setdefault(normS(s), s)
cov = {}
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1600, 'height': 900})
    for part in ('pretest', 'lesson', 'posttest'):
        src = open(f'{ROOT}/{part}/index.html').read()
        CONSTS = sorted(set(re.findall(r'^const ([A-Z][A-Z0-9_]+) =', src, re.M)) - {'IMG', 'NARR', 'FILES', 'RD'})
        pg.goto(f'http://localhost:8767/m0/{REL}/{part}/index.html?lang=en'); pg.wait_for_timeout(2500)
        for c in CONSTS:
            try: [add(x) for x in pg.evaluate(f"(function L(o){{return typeof o==='string'?[o]:o&&typeof o==='object'?Object.values(o).flatMap(L):[]}})(JSON.parse(JSON.stringify({c})))")]
            except Exception: pass
        for x in pg.evaluate("""[...document.querySelectorAll('#stage *')].flatMap(n=>{const r=[];['aria-label','alt'].forEach(a=>{const v=n.getAttribute&&n.getAttribute(a);if(v)r.push(v)});
            [...n.childNodes].forEach(c=>{if(c.nodeType===3&&c.textContent.trim())r.push(c.textContent.trim())});return r;})"""): add(x)
        V = pg.evaluate("typeof VALUES!=='undefined'?VALUES.filter(v=>v.st).map(v=>[v.name,v.st,v.body||'']):[]")
        N = pg.evaluate("window.__NARR")
        for v in N.values(): add(v['en'])
        ex = open(f'{ROOT}/{part}/tr_extra.js').read(); [add(k) for k in json.loads(ex[ex.index('TDWI_EXTRA = ')+13:ex.index(';\nwindow.TDWI_PAT')])]
        ORD = ['first', 'second', 'third', 'fourth', 'fifth']
        for name, st, body in V:
            add(name); add(st); add(f'Looks like you prioritize {name}!'); add(f'You put “{st.rstrip(".")}” first. ' + body)
            for j in range(5): add(f'{name} is put in the {ORD[j]} rank.')
            for d in ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'): add(f'On {d}, {st}')
            add(f'{name}. {st} Rank 1')
        for n in range(0, 7):
            for w in ('chosen', 'placed', 'explored', 'found'):
                for m in (3, 4, 5): add(f'{n} of {m} {w}')
            for t in (f'{n} of 6 correct', f'Rank {n}', f'Rank {n}. Remove', f'Post-test score: {n} out of 4.', f'Pre-test score: {n} / 4', f'Total diamonds: {n}', f'You got {n} diamonds'): add(t)
        for x in ('Remove', 'Plus', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'End of screen'): add(x)
        old = set(pg.evaluate("Object.keys(window.__RDEN||{})") or [])
        s2 = src[src.index('const RD = ')+11:]; R = json.JSONDecoder().raw_decode(s2)[0]
        cov[part] = len({h32(k) for k in S} & set(R['en'])), len(R['en'])
    b.close()
json.dump(S, open(os.environ['OUTJSON'], 'w'), ensure_ascii=False, indent=0)
print('lines', len(S), 'chars', sum(len(v) for v in S.values()), 'old coverage', cov)
