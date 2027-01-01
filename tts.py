"""Checks everything in content/ and records it into tests/ with synthetic voices (Kokoro-82M).
Usage: python3 tts.py check            only checks the texts
       python3 tts.py all | s3 e12 d5  records all, or only these tests
Needs: pip install kokoro-onnx soundfile pocketsphinx, ffmpeg, and the model files as in README.md."""
import json, os, random, re, subprocess, sys
sys.path.insert(0, 'content')
import dictation, ending, images, listening, reading, speaking, spelling, summary, writing

SR = 24000
words = lambda t: re.findall(r"[A-Za-z0-9$][\w'’-]*", t)
hit = lambda text, keys: any(' ' + k.replace('-', ' ') in ' ' + re.sub(r"[^a-z0-9$']+", ' ', text.lower()) for k in keys)
rows = lambda t: [x.strip() for x in t.strip().splitlines() if x.strip()]


def tests():
    out = []
    for i, s in enumerate(summary.SETS, 1):
        L = rows(s['text']); pts = [dict(t=p.split('|')[0], k=p.split('|')[1:]) for p in s['points']]
        assert 20 <= len(words(s['model'])) <= 30, (s['title'], 'sample summary has', len(words(s['model'])), 'words')
        for p in pts:
            assert hit(s['model'], p['k']), (s['title'], 'the sample summary misses', p['t'])
        out.append(dict(id=f's{i}', type='s', title=s['title'], kind=s['kind'], lines=L, points=pts, keys=s['keys'].split(' / '), model=s['model'], voice=s['voice']))
    for i, s in enumerate(ending.SETS, 1):
        L = rows(s['text']); m = re.search(r'\[(.+)\]([.?!])$', L[-1]); assert m, s['title']
        w = [x.split(' ~ ') for x in s['wrong']]; assert 2 <= len(w) <= 4 and all(len(x) == 2 for x in w), s['title']
        r = random.Random('e%d' % i); a = (i * 7 // 3) % (len(w) + 1); r.shuffle(w); w.insert(a, [m[1], ''])
        L[-1] = L[-1].replace('[', '').replace(']', '')
        out.append(dict(id=f'e{i}', type='e', title=s['title'], kind=s['kind'], lines=L, end=m[1], o=[x[0] for x in w], w=[x[1] for x in w], a=a, why=s['why'], voice=s['voice']))
    for i, (title, t) in enumerate(dictation.SETS, 1):
        L = rows(t); assert len(L) == 10, title
        out.append(dict(id=f'd{i}', type='d', title=title, lines=L))
    return out + speaking_writing() + reading_part() + listening_part() + spelling_sets()


def points(P, model=None, name=''):
    pts = [dict(t=p.split('|')[0], k=p.split('|')[1:]) for p in P]
    for p in pts: assert model is None or hit(model, p['k']), (name, 'the sample answer misses', p['t'])
    return pts


def size(name, t, a, b): n = len(words(t)); assert a <= n <= b, (name, n, 'words, not', a, 'to', b)


def speaking_writing():
    out = []; F = ['af_heart', 'am_michael', 'bf_emma', 'af_bella', 'am_fenrir', 'bm_george']
    for i, x in enumerate(rows(speaking.READ), 1):
        title, t = x.split(' | '); size(title, t, 35, 60); out.append(dict(id=f'a{i}', type='a', title=title, lines=re.split(r'(?<=[.?!]) ', t), voice=F[i % 6]))
    for i, x in enumerate(rows(speaking.REPEAT), 1): out.append(dict(id=f'r{i}', type='r', title=f'Sentence {i}', lines=[x], voice=F[i % 6]))
    for i, x in enumerate(images.SETS, 1): size(x['title'], x['model'], 50, 85); out.append(dict(id=f'i{i}', type='i', title=x['title'], svg=x['svg'], points=points(x['points'], x['model'], x['title']), model=x['model']))
    for i, x in enumerate(speaking.SITUATIONS, 1): size(x['title'], x['text'], 25, 60); out.append(dict(id=f't{i}', type='t', title=x['title'], lines=[x['text']], points=points(x['points'], x['model'], x['title']), model=x['model'], voice=x['voice']))
    for i, x in enumerate(rows(speaking.SHORT), 1): q, a = x.split(' | '); out.append(dict(id=f'q{i}', type='q', title=f'Question {i}', lines=[q], ans=a.split(' / '), voice=F[i % 6]))
    for i, x in enumerate(writing.WRITTEN, 1): size(x['title'], x['text'], 120, 200); size(x['title'], x['model'], 25, 50); out.append(dict(id=f'w{i}', type='w', title=x['title'], lines=rows(x['text']), points=points(x['points'], x['model'], x['title']), model=x['model']))
    for i, x in enumerate(writing.EMAILS, 1): size(x['title'], x['model'], 80, 120); out.append(dict(id=f'm{i}', type='m', title=x['title'], lines=[x['text']], points=points(x['points'], x['model'], x['title']), model=x['model']))
    return out


def options(o, seed):
    """Shuffles options; + marks the right ones. Returns the options and the right places."""
    o = o[:]; random.Random(seed).shuffle(o); return [x.lstrip('+') for x in o], [i for i, x in enumerate(o) if x[0] == '+']


def reading_part():
    out = []
    for i, (title, t, why) in enumerate(reading.DROPDOWN, 1):
        p = re.split(r'\{(.+?)\}', t); gaps = [x.split('|') for x in p[1::2]]; assert len(gaps) == len(why) and all(len(set(g)) == 4 for g in gaps), title
        o = [options(['+' + g[0]] + g[1:], f'b{i}{j}') for j, g in enumerate(gaps)]; out.append(dict(id=f'b{i}', type='b', title=title, seg=p[::2], o=[x[0] for x in o], ans=[g[0] for g in gaps], why=why)); size(title, ' '.join(p[::2]), 50, 200)
    for k, S, n in (('c', reading.MULTI, 275), ('g', reading.SINGLE, 110)):
        for i, (title, t, q, o, why) in enumerate(S, 1): size(title, t, 60, n); o, a = options(o, f'{k}{i}'); assert (len(a) > 1) == (k == 'c'), title; out.append(dict(id=f'{k}{i}', type=k, title=title, lines=rows(t), q=q, o=o, a=a, why=why))
    for i, (title, L, why) in enumerate(reading.ORDER, 1):
        size(title, ' '.join(L), 50, 110); m = list(range(len(L))); r = random.Random(f'o{i}')
        while any(b == a + 1 for a, b in zip(m, m[1:])): r.shuffle(m)
        out.append(dict(id=f'o{i}', type='o', title=title, lines=L, mix=m, why=why))
    for i, (title, t, extra) in enumerate(reading.DRAG, 1):
        p = re.split(r'\[(.+?)\]', t); size(title, t, 30, 80); w = [x.lower() for x in p[1::2]] + extra.split(); assert len(set(w)) == len(w), title; random.Random(f'f{i}').shuffle(w); out.append(dict(id=f'f{i}', type='f', title=title, seg=p[::2], ans=p[1::2], box=w))
    return out


def listening_part():
    out = []
    for k, S in (('j', listening.MULTI), ('k', listening.SINGLE)):
        for i, s in enumerate(S, 1): o, a = options(s['o'], f'{k}{i}'); assert (len(a) > 1) == (k == 'j'), s['title']; out.append(dict(id=f'{k}{i}', type=k, title=s['title'], kind=s['kind'], lines=rows(s['text']), q=s.get('q', 'Choose the paragraph that best summarizes the recording.'), o=o, a=a, why=s['why'], voice=s['voice']))
    for i, s in enumerate(listening.GAPS, 1):
        p = re.split(r'\[(.+?)\]', ' '.join(rows(s['text']))); out.append(dict(id=f'l{i}', type='l', title=s['title'], kind=s['kind'], lines=rows(re.sub(r'[\[\]]', '', s['text'])), seg=p[::2], ans=p[1::2], voice=s['voice']))
    for i, s in enumerate(listening.CHANGED, 1):
        t = ' '.join(rows(s['text'])); said = re.sub(r'\{(\w+)\|\w+\}', r'\1', t).split(); shown = re.sub(r'\{\w+\|(\w+)\}', r'\1', t).split(); assert len(said) == len(shown)
        out.append(dict(id=f'h{i}', type='h', title=s['title'], kind=s['kind'], lines=rows(re.sub(r'\{(\w+)\|\w+\}', r'\1', s['text'])), shown=shown, bad={str(j): a.strip('.,:;') for j, (a, b) in enumerate(zip(said, shown)) if a != b}, voice=s['voice']))
    return out


def spelling_sets():
    out = []; seen = set(); wrong = dict(x.split(' | ') for x in rows(spelling.COMMON))
    for i, b in enumerate(re.split(r'^# ', spelling.SETS.strip(), flags=re.M)[1:], 1):
        h, *L = rows(b); title, tip = h.split(' | '); w = [x.split(' | ') for x in L]
        for a, s in w: assert len(re.findall(rf"\b{a}\b", s, re.I)) == 1 and a not in seen, (a, s); seen.add(a)
        assert len(w) == 18, (title, len(w)); out.append(dict(id=f'z{i}', type='z', title=title, tip=tip, lines=[s for _, s in w], words=[a for a, _ in w], slip=[wrong.get(a, '') for a, _ in w]))
    assert set(wrong) <= seen, set(wrong) - seen; return out


def main():
    T = tests()
    if sys.argv[1:] == ['check'] or not sys.argv[1:]:
        for s in T: print(s['id'], s['title'], sum(len(words(x)) for x in s.get('lines', [])), 'words')
        return
    import numpy as np, onnxruntime as rt, soundfile as sf
    from kokoro_onnx import Kokoro
    from pocketsphinx import Decoder
    R = os.environ.get('KOKORO', '../tts') + '/'; o = rt.SessionOptions(); o.intra_op_num_threads = 1
    k = Kokoro.from_session(rt.InferenceSession(R + 'k32.onnx', o, providers=['CPUExecutionProvider']), R + 'voices-v1.0.bin')
    sil = lambda s: np.zeros(int(s * SR))

    def say(t, v, sp=1.0):
        a, _ = k.create(t, voice=v, speed=sp, lang='en-gb' if v[0] == 'b' else 'en-us'); a = a.astype('float64')
        return a * (.09 / np.sqrt(np.mean(a[abs(a) > .01] ** 2)))

    def save(sid, n, parts):
        os.makedirs(f'tests/{sid}', exist_ok=True); w = f'/tmp/{sid}_{n}.wav'
        sf.write(w, np.clip(np.concatenate(parts), -.98, .98), SR)
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', w, '-ac', '1', '-b:a', '40k', f'tests/{sid}/{sid}_{n}.mp3'], check=True); os.remove(w)

    def cut(a, text, n_end):
        """Where the last n_end words of the sentence begin, in samples."""
        w = [re.sub(r"[^a-z']", '', x.lower().replace('’', "'")) for x in text.replace('-', ' ').split()]
        d = Decoder(samprate=16000, lm=None, loglevel='FATAL')
        x = np.interp(np.arange(0, len(a), 1.5), np.arange(len(a)), a); pcm = (np.clip(np.concatenate([np.zeros(3200), x, np.zeros(3200)]), -1, 1) * 32000).astype('int16').tobytes()
        d.set_align_text(' '.join(w)); d.start_utt(); d.process_raw(pcm, full_utt=True); d.end_utt()
        seg = [(s.word, s.start_frame) for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')]
        i = len(w) - n_end; assert [re.sub(r'\(.*', '', x) for x, _ in seg[:i + 1]] == w[:i + 1], (text, seg)  # a short last word is sometimes not reported
        c = int((seg[i][1] / 100 - .2) * SR); best = min(range(c - 1200, c + 721, 60), key=lambda p: np.sum(a[p - 120:p + 120] ** 2))
        return best

    for s in T:
        if sys.argv[1:] != ['all'] and s['id'] not in sys.argv[1:]: continue
        sid = s['id']; r = random.Random(sid); v = s.pop('voice', None)
        if s['type'] == 'd':
            V = ['af_heart', 'am_michael', 'bf_emma', 'af_bella', 'am_fenrir', 'bm_george']; dur = []
            for i, x in enumerate(s['lines']):
                v = V[(i + int(sid[1:])) % 6]; a = say(x, v)
                if not 3 <= len(a) / SR <= 4.9: a = say(x, v, max(.82, min(1.2, len(a) / SR / (4.8 if len(a) / SR > 4 else 3.1))))  # the exam uses 3 to 5 seconds
                dur.append(round(len(a) / SR, 1)); save(sid, i, [sil(.25), a, sil(.2)])
            s['dur'] = dur
        elif s['type'] == 'z':  # the word, a sentence with it, the word again
            V = ['af_heart', 'am_michael', 'bf_emma', 'af_bella']
            for i, (w, x) in enumerate(zip(s['words'], s['lines'])):
                v = V[i % 4]; a = say(w + '.', v, .9); save(sid, i, [sil(.15), a, sil(.45), say(x, v), sil(.45), a, sil(.2)])
        elif s['type'] not in 'seartqjklh': os.makedirs(f'tests/{sid}', exist_ok=True)  # nothing to hear
        else:
            buf, t, times = [sil(.4)], .4, []
            for i, x in enumerate(s['lines']):
                a = say(x, v, .92 if v == 'am_fenrir' else 1.02); d = len(a) / SR
                if s['type'] == 'e' and i == len(s['lines']) - 1:
                    p = cut(a, x, len(s['end'].replace('-', ' ').split())); b = np.sin(2 * np.pi * 750 * np.arange(int(.7 * SR)) / SR) * .12
                    f = np.minimum(1, np.minimum(np.arange(len(b)), np.arange(len(b))[::-1]) / 240); h = a[:p].copy(); h[-240:] *= np.linspace(1, 0, 240)
                    save(sid, 0, buf + [h, sil(.05), b * f, sil(.3)]); s['cut'] = round(t + p / SR, 2); s['beep'] = round(t + p / SR + .75, 1)
                times.append([round(t, 2), round(t + d, 2)]); g = r.uniform(.25, .5); buf += [a, sil(g)]; t += d + g
            save(sid, 1 if s['type'] == 'e' else 0, buf); s['t'] = times; s['dur'] = round(t, 1)
            lim = dict(r=(2, 9), q=(1.5, 9), j=(50, 90), l=(30, 60), k=(30, 60), h=(20, 70)).get(s['type'])
            if lim and not lim[0] <= t <= lim[1]: print('!', sid, 'is', round(t, 1), 'seconds, not', lim)
        json.dump(s, open(f'tests/{sid}/test.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(sid, s.get('dur', ''), s.get('beep', ''), flush=True)


if __name__ == '__main__': main()
