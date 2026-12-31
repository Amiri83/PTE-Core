"""Turns tests/ into what the app reads:
assets/ data.js, words.js and a/ (recordings inside the APK), dist/ (the `packs` branch: updates for the app), site/ (the website)."""
import glob, hashlib, io, json, os, re, shutil, time, zipfile

MIN_APP = 1  # versionCode of the oldest app that understands this data
S = []
for t, name in (('s', 'summary'), ('e', 'ending'), ('d', 'dictation')):
    for p in sorted(glob.glob(f'tests/{t}*/test.json'), key=lambda p: int(re.search(r'[sed](\d+)/', p)[1])):
        s = json.load(open(p, encoding='utf-8')); d = os.path.dirname(p)
        for i in range({'s': 1, 'e': 2, 'd': len(s['lines'])}[t]):
            if not os.path.exists(f"{d}/{s['id']}_{i}.mp3"): raise SystemExit(f"{d}/{s['id']}_{i}.mp3 is missing")
        if t == 'e' and (s['o'][s['a']] != s['end'] or len(set(s['o'])) != len(s['o']) or not s['lines'][-1].rstrip('.?!').endswith(s['end'])): raise SystemExit(f'{p}: check the options and the ending')
        if t == 's' and not 20 <= len(s['model'].split()) <= 30: raise SystemExit(f'{p}: the sample summary needs 20 to 30 words')
        S.append(s)
for d in ('dist', 'site', 'assets/a'): shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
packs = []
for t, name in (('s', 'summary'), ('e', 'ending'), ('d', 'dictation')):
    ids = [s['id'] for s in S if s['type'] == t]; b = io.BytesIO()
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_STORED) as z:
        for i in ids:
            for f in sorted(glob.glob(f'tests/{i}/{i}_*.mp3')):
                n = os.path.basename(f); z.writestr(zipfile.ZipInfo(n, (2026, 1, 1, 0, 0, 0)), open(f, 'rb').read()); shutil.copy(f, 'assets/a/' + n)
    h = hashlib.sha256(b.getvalue()).hexdigest(); n = f'{name}-{h[:10]}.zip'; open('dist/' + n, 'wb').write(b.getvalue())
    packs.append(dict(f=n, size=len(b.getvalue()), sha=h, ids=ids))
j = json.dumps(dict(v=int(time.time()), min=MIN_APP, sets=S, packs=packs), ensure_ascii=False, separators=(',', ':'))
open('dist/data.json', 'w', encoding='utf-8').write(j); open('assets/data.js', 'w', encoding='utf-8').write('const BUNDLED=' + j + ';\n')
open('assets/words.js', 'w').write('const WORDS=' + json.dumps(open('words.txt').read().strip()) + ';\n')
shutil.copytree('assets', 'site', dirs_exist_ok=True); open('site/.nojekyll', 'w').close()
q = '?' + hashlib.sha256(j.encode()).hexdigest()[:10]; h = open('site/index.html', encoding='utf-8').read(); open('site/index.html', 'w', encoding='utf-8').write(h.replace('src="data.js"', f'src="data.js{q}"'))
print(len(S), 'tests', round(sum(p['size'] for p in packs) / 1e6, 1), 'MB')
