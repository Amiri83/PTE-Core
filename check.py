"""Runs the page in Chrome: python3 pack.py && python3 check.py [folder for screenshots]"""
import http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright

out = sys.argv[1] if len(sys.argv) > 1 else None
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a): super().__init__(*a, directory='site')
    def log_message(s, *a): pass
    def do_GET(s):  # parts of a file, which a browser needs to jump inside a recording
        m = re.match(r'bytes=(\d+)-(\d*)', s.headers.get('Range', '')); f = s.translate_path(s.path)
        if not m or not os.path.isfile(f): return super().do_GET()
        d = open(f, 'rb').read(); a, z = int(m[1]), int(m[2] or len(d) - 1); s.send_response(206); s.send_header('Content-Type', s.guess_type(f)); s.send_header('Accept-Ranges', 'bytes')
        s.send_header('Content-Range', f'bytes {a}-{z}/{len(d)}'); s.send_header('Content-Length', str(z - a + 1)); s.end_headers()
        try: s.wfile.write(d[a:z + 1])
        except OSError: pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Q); threading.Thread(target=srv.serve_forever, daemon=True).start()
# long recordings jump to the last second
SKIP = "const A=window.Audio;window.Audio=function(){const a=new A();window.au=a;a.addEventListener('playing',()=>{if(a.duration>8&&!a.jumped&&!window.noskip){a.jumped=1;a.currentTime=a.duration-1}});a.addEventListener('loadstart',()=>a.jumped=0);return a};const I=window.setInterval;window.setInterval=(f,t,...a)=>I(f,t==1000&&window.fast?15:t,...a);" \
  "class SR{start(){this.t=setTimeout(()=>{this.onresult&&this.onresult({results:[[{transcript:window.say||''}]]})},150)}stop(){setTimeout(()=>this.onend&&this.onend(),20)}abort(){clearTimeout(this.t)}};window.webkitSpeechRecognition=window.SpeechRecognition=SR"  # speech to text is replaced, the microphone is a recording

CASES = [  # sentence, typed, points, of
    ('Our flight leaves from gate thirty-two at half past nine.', 'our flight leaves from gate 32 at half past 9', 10, 10),
    ('The course begins on September fifteenth and lasts eight weeks.', 'The course begins on September 15th and lasts 8 weeks.', 10, 10),
    ('The library is open until six thirty on Saturdays.', 'the library is open until 6:30 on saturdays', 9, 9),
    ('Tickets cost twelve dollars for adults and seven for children.', 'Tickets cost $12 for adults and seven for children', 10, 10),
    ('More than four hundred people applied for the position.', 'more than 400 people applied for the position', 9, 9),
    ('The committee will definitely make a decision tomorrow.', 'The comittee will definately make decision tomorow', 4, 8),
    ('The neighbourhood has changed beyond recognition recently.', 'the neighborhood has changed beyond recognition recently', 7, 7),
    ("Tenants must give two months' notice before moving out.", 'tenants must give two months notice before moving out', 9, 9),
    ('She was promoted to manager after only two years.', '', 0, 9),
    ('Please send me the final report before you leave today.', 'send me the final report please before you leave', 8, 10),
]
import subprocess; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-t', '6', '-i', 'tests/a1/a1_0.mp3', '-af', 'apad=pad_dur=6', '-ar', '48000', '-c:a', 'pcm_s16le', '/tmp/mic.wav'], check=True)
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--autoplay-policy=no-user-gesture-required', '--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream', '--use-file-for-fake-audio-capture=' + os.path.abspath('/tmp/mic.wav')]); c = b.new_context(viewport=dict(width=390, height=800)); c.add_init_script(SKIP); g = c.new_page()
    errs = []; g.on('pageerror', lambda e: errs.append(str(e))); g.on('response', lambda r: r.status >= 400 and 'favicon' not in r.url and 'api/info' not in r.url and errs.append(r.url))
    def shot(n):
        if out: os.makedirs(out, exist_ok=True); g.screenshot(path=f'{out}/{n}.png', full_page=True)
    g.goto(f'http://127.0.0.1:{srv.server_port}/'); shot('home')
    for s, t, pts, m in CASES:
        r = g.evaluate('([s,t])=>{const r=T.compare(s,t);return[r.s,r.m]}', [s, t]); assert r == [pts, m], (s, t, r, [pts, m])
    # every sentence scores full marks against itself, every sample summary gets 6
    assert g.evaluate('BUNDLED.sets.filter(s=>s.type=="d").flatMap(s=>s.lines).every(l=>{const r=T.compare(l,l);return r.s==r.m&&r.w.length==r.m})')
    bad = g.evaluate('BUNDLED.sets.filter(s=>s.type=="s").map(s=>[s.id,T.judge(s,s.model)]).filter(x=>x[1].s!=6||x[1].bad.length||x[1].tips.length)'); assert not bad, bad
    # summary
    g.click('[data-g=s]'); shot('list'); g.click('[data-i=s2]'); shot('s1'); assert g.is_hidden('#tb'); g.fill('#no', 'WFH, new staff alone'); g.wait_for_selector('#su', state='visible', timeout=15000)
    g.fill('#su', 'Working from home saved time but new employes felt alone and some of them left so the compagny now uses a mix of office and home days.'); shot('s2'); g.click('#ck'); shot('s3')
    assert g.inner_text('.score') == '5/6', g.inner_text('.score')
    g.click('.ln >> nth=4'); g.wait_for_timeout(700); assert g.evaluate('!au.paused && au.currentTime>10'); g.click('#nx')
    g.click('#hm')
    # ending
    g.click('[data-g=e]'); g.click('[data-i=e1]'); assert g.is_hidden('#op'); g.wait_for_selector('#gs', state='visible', timeout=15000); g.fill('#gs', 'use the stairs'); shot('e1'); g.click('#sh'); g.click('.opt:has-text("take the stairs")'); shot('e2'); g.click('#ck'); shot('e3')
    assert g.inner_text('.score') == 'Correct'; g.click('#nx'); g.check('#live'); g.click('[data-i=e2]'); assert g.is_visible('.opt'); g.click('#quit'); g.click('#out'); g.uncheck('#live'); g.click('#hm')
    # dictation: ten sentences
    g.click('[data-g=d]'); g.click('[data-i=d11]')
    for i in range(10):
        want = g.evaluate('i=>BUNDLED.sets.find(s=>s.id=="d11").lines[i]', i); g.wait_for_selector('#dt'); g.wait_for_selector('#pb:has-text("Finished")', timeout=15000)
        g.fill('#dt', want.replace('definitely', 'definately').replace('necessary', 'neccessary').replace(' the ', ' ').lower()); i == 0 and shot('d1'); g.press('#dt', 'Enter'); g.wait_for_selector('.dif'); i in (0, 8) and shot(f'd2_{i}'); g.click('#nx')
    shot('d3'); g.click('#hm'); g.click('#miss'); shot('miss'); g.click('#hm')
    # the words typed wrongly in the dictation are in the spelling list
    g.click('#spell'); shot('spell'); t = g.inner_text('#app').lower(); assert 'definately' in t or 'neccessary' in t, t[-400:]
    # a wrong word must be typed correctly and comes back in the same round
    g.click('[data-z=z1]'); n = 0
    while g.query_selector('#sp'):
        w = g.evaluate("(()=>{const[a,b]=T.run.ids[T.run.k].split('_');return BUNDLED.sets.find(s=>s.id==a).words[b]})()"); n += 1
        if n == 1: assert w == 'powerful'; g.fill('#sp', 'powerfull'); g.press('#sp', 'Enter'); shot('spell2'); g.fill('#sp', 'powerfull'); g.press('#sp', 'Enter'); assert 'Not yet' in g.inner_text('#er'); g.fill('#sp', w); g.press('#sp', 'Enter'); continue
        g.fill('#sp', w.upper() if n == 2 else w); g.press('#sp', 'Enter'); g.press('#sp', 'Enter')
    assert n == 19, n; assert g.inner_text('.score') == '17/18', g.inner_text('.score'); shot('spell3'); g.click('#hm'); g.click('#spell'); g.fill('#nw', 'zebra'); g.click('#ad'); assert 'zebra' in g.inner_text('#app'); g.click('[data-d="y-zebra"]'); assert 'zebra' not in g.inner_text('#app'); g.click('#hm')
    assert g.evaluate("T.letters('tomorrow','tommorow')").count('<mark>') == 1
    # commonly misspelled words
    g.click('#common'); shot('common'); assert len(g.query_selector_all('[data-h]')) > 90; g.click('#go'); assert g.query_selector('#sp') and g.evaluate('T.run.ids.length') == 20; g.click('#quit'); g.click('#out'); g.click('#hm')
    # a perfect answer gets full marks in every task, and every sample answer as well
    def perfect(id):
        s = g.evaluate('id=>BUNDLED.sets.find(s=>s.id==id.split("_")[0])', id); t = id[0]
        if t in 'bl': [(g.select_option if t == 'b' else g.fill)(f'[data-n="{i}"]', w) for i, w in enumerate(s['ans'])]
        elif t == 'f': [g.click(f'[data-w="{w.lower()}"]') for w in s['ans']]
        elif t in 'cjgke': [g.click(f'[data-o="{i}"]') for i in (s['a'] if t != 'e' else [s['a']])]
        elif t == 'o': [g.click(f'#ca [data-x="{i}"]') for i in range(len(s['lines']))]
        elif t == 'h': [g.click(f'.hw [data-i="{i}"]') for i in s['bad']]
        elif t in 'wms': g.wait_for_selector('#su', state='visible', timeout=30000); g.fill('#su', s['model'])
        elif t == 'd': g.wait_for_selector('#pb:has-text("Finished")', timeout=15000); g.fill('#dt', s['lines'][int(id.split('_')[1])])
        else: g.evaluate('t=>window.say=t', s['ans'][0] if t == 'q' else s.get('model') or ' '.join(s['lines'])); g.wait_for_selector('#rb:has-text("Completed")', timeout=40000)
    g.evaluate('fast=1'); ids = g.evaluate('BUNDLED.sets.map(s=>s.id).filter(x=>!"sedz".includes(x[0]))')
    for id in ids:
        if id[0] in 'rqat' and int(id[1:]) > 2: continue
        g.click(f'[data-g={id[0]}]'); g.click(f'[data-i={id}]'); perfect(id); id[1:] in '12' and shot(id + '_do'); g.click('#ck'); g.wait_for_selector('.score'); r = g.evaluate('id=>JSON.parse(localStorage.pc1).hist[id].at(-1)', id); assert r['s'] == r['m'] > 0, (id, r)
        id[1:] in '12' and shot(id + '_rev'); g.click('#nx'); g.click('#hm')
    # wrong choices take points away, but never below zero
    g.click('[data-g=c]'); g.click('[data-i=c1]'); [g.click(f'[data-o="{i}"]') for i in range(5)]; g.click('#ck'); assert g.inner_text('.score') == '0/2', g.inner_text('.score'); g.click('#nx'); g.click('#hm')
    # no transcript: check yourself
    g.click('[data-g=i]'); g.click('[data-i=i3]'); g.evaluate('window.say=""'); g.wait_for_selector('#rb:has-text("Completed")', timeout=40000); g.click('#ck'); g.wait_for_selector('[data-k]'); assert 'check yourself' in g.inner_text('.score').lower(); [g.click(f'[data-k="{i}"]') for i in (0, 1)]; assert g.inner_text('.score') == '2/5'; g.click('#me'); g.click('#nx'); g.click('#hm')
    # the clock stays inside Pearson's ranges
    assert g.evaluate("[13,18].map(n=>T.clockFor(T.PARTS[1],Array(n).fill('b1'))/60)") == [27, 37]
    # the whole exam, all right answers
    g.click('#exam'); shot('exam'); g.click('[data-p="123"]'); shot('part1'); g.click('#mt'); g.wait_for_selector('#mp', timeout=12000); g.click('#go'); g.wait_for_selector('#rb:has-text("Completed")', timeout=40000); g.click('#ck'); seen = []
    while not g.query_selector('h1:has-text("Exam result")'):
        g.wait_for_timeout(30)
        if g.query_selector('h1'): shot('part' + g.inner_text('h1')[5]); g.click('#go'); continue
        id = g.evaluate('T.run.ids[T.run.k]'); k = g.evaluate('T.run.k'); assert not g.query_selector('#nx'); seen.append(id); perfect(id); id[0] == 'j' and shot('exam_j'); g.click('#ck'); g.wait_for_function('k=>!T.run||T.run.k!=k', arg=k)
    order = ''.join(dict.fromkeys(x[0] for x in seen)); assert order == 'aritqwmbcofgsjlkehd', order; print('exam:', len(seen), 'questions'); assert 52 <= len(seen) <= 67; shot('result'); t = g.inner_text('table'); assert t.count('100%') == 4, t
    g.click('[data-r="0"]'); g.click('#nx'); assert g.query_selector('h1:has-text("Exam result")'); g.click('#hm')
    # time is over: the answer on the screen counts, the rest gets nothing
    g.click('#exam'); g.click('[data-p="2"]'); g.click('#go'); perfect(g.evaluate('T.run.ids[0]')); g.evaluate('T.run.clock.left=.5'); g.wait_for_selector('h1:has-text("Exam result")'); t = g.inner_text('#app'); assert 'No time' in t and '5/5' in t; g.click('#hm'); g.click('#pg'); shot('progress'); g.evaluate('fast=0')
    x = g.evaluate('Object.keys(JSON.parse(localStorage.pc1).hist).length'); assert x >= 12, x
    # progress text goes from one device to another
    g.click('summary'); g.click('#cy'); t = g.input_value('#cp'); c2 = b.new_context(); h = c2.new_page(); h.goto(g.url); h.click('#pg'); h.click('summary'); h.fill('#cp', t); h.click('#ad'); assert 'added' in h.inner_text('#pm')
    # the recording stops when the app goes to the background and can be continued
    g.click('#hm'); g.evaluate('noskip=1'); g.click('[data-g=s]'); g.click('[data-i=s3]'); g.wait_for_selector('#pl', timeout=9000); g.wait_for_timeout(500); g.evaluate('appPause()'); assert g.evaluate('au.paused'); g.click('#cont'); g.wait_for_timeout(300); assert g.evaluate('!au.paused'); assert g.evaluate('appBack()'); assert g.is_visible('#dlg')
    assert not errs, errs; b.close(); print('all good')
