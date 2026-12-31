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
SKIP = "const A=window.Audio;window.Audio=function(){const a=new A();window.au=a;a.addEventListener('playing',()=>{if(a.duration>8&&!a.jumped&&!window.noskip){a.jumped=1;a.currentTime=a.duration-1}});a.addEventListener('loadstart',()=>a.jumped=0);return a}"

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
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--autoplay-policy=no-user-gesture-required']); c = b.new_context(viewport=dict(width=390, height=800)); c.add_init_script(SKIP); g = c.new_page()
    errs = []; g.on('pageerror', lambda e: errs.append(str(e))); g.on('response', lambda r: r.status >= 400 and 'favicon' not in r.url and errs.append(r.url))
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
    # exam
    g.click('#exam'); n = 0
    for i in range(8):
        g.wait_for_selector('#pb'); g.wait_for_selector('#pb:has-text("Finished")', timeout=20000); n += 1
        if g.query_selector('#su'): g.fill('#su', 'Hello.')
        elif g.query_selector('#dt'): g.fill('#dt', 'the')
        else: g.click('.opt >> nth=0')
        g.click('#ck')
        if g.query_selector('#er') and g.inner_text('#er') and g.query_selector('#su'): g.click('#ck')
    shot('exam'); g.click('[data-r="0"]'); g.click('#nx'); g.click('#hm'); g.click('#pg'); shot('progress')
    x = g.evaluate('Object.keys(JSON.parse(localStorage.pc1).hist).length'); assert x >= 12, x
    # progress text goes from one device to another
    g.click('summary'); g.click('#cy'); t = g.input_value('#cp'); c2 = b.new_context(); h = c2.new_page(); h.goto(g.url); h.click('#pg'); h.click('summary'); h.fill('#cp', t); h.click('#ad'); assert 'added' in h.inner_text('#pm')
    # the recording stops when the app goes to the background and can be continued
    g.click('#hm'); g.evaluate('noskip=1'); g.click('[data-g=s]'); g.click('[data-i=s3]'); g.wait_for_selector('#pl', timeout=9000); g.wait_for_timeout(500); g.evaluate('appPause()'); assert g.evaluate('au.paused'); g.click('#cont'); g.wait_for_timeout(300); assert g.evaluate('!au.paused'); assert g.evaluate('appBack()'); assert g.is_visible('#dlg')
    assert not errs, errs; b.close(); print('all good')
