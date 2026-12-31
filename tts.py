"""Records everything in content/ into tests/ with synthetic voices (Kokoro-82M).
Usage: python3 tts.py check            only checks the texts
       python3 tts.py all | s3 e12 d5  records all, or only these tests
Needs: pip install kokoro-onnx soundfile pocketsphinx, ffmpeg, and the model files as in README.md."""
import json, os, random, re, subprocess, sys
sys.path.insert(0, 'content')
import dictation, ending, summary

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
    return out


def main():
    T = tests()
    if sys.argv[1:] == ['check'] or not sys.argv[1:]:
        for s in T: print(s['id'], s['title'], sum(len(words(x)) for x in s['lines']), 'words')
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
        json.dump(s, open(f'tests/{sid}/test.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(sid, s['dur'], s.get('beep', ''), flush=True)


if __name__ == '__main__': main()
