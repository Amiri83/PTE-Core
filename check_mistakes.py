"""Tests My mistakes with a wrong answer in every task: python3 pack.py && python3 check_mistakes.py [screenshot folder]"""
import functools, http.server, json, sys, threading
from playwright.sync_api import sync_playwright
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory='site'); http.server.SimpleHTTPRequestHandler.log_message = lambda *a: None
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); out = sys.argv[1] if len(sys.argv) > 1 else '/tmp'
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome'); g = b.new_page(viewport=dict(width=1200, height=900)); err = []; g.on('pageerror', lambda e: err.append(str(e))); g.goto(f'http://127.0.0.1:{srv.server_port}/')
    g.evaluate('''()=>{const h={};let t=1798800000000;const X={b:'["however","fee"]',f:'["leaf","reason"]',l:'["powerfull","begining"]',c:'[0]',g:'[9]',j:'[1]',k:'[]',o:'[1,0,2,3,4]',h:'["0"]',a:'the farmers market opens',r:'the pharmacy',q:'driver',i:'this chart shows the car',t:'music',s:'Garbage will be colected.',w:'Work is good.',m:'Dear Mr. Peters, the heating is brokken.'};
      for(const k in X)h[k+'1']=[{t:t++,s:0,m:T.maxOf(k+'1'),x:k=='g'?'[]':X[k]}];h.e1=[{t:t++,s:0,m:1,a:null,x:''}];h.d1_1=[{t:t++,s:8,m:10,x:'please send me the finel report befor you leave today'}];h.r2=[{t:t++,s:3,m:3,x:'x'}];localStorage.pc1=JSON.stringify({hist:h,live:0})}'''); g.reload()
    assert '19 questions' in g.inner_text('#miss'), g.inner_text('#miss'); g.click('#miss'); assert len(g.query_selector_all('.pm')) == 19; g.screenshot(path=out + '/mistakes.png', full_page=True)
    with g.expect_download() as d: g.click('#xs')
    d.value.save_as(out + '/mistakes.txt'); t = open(out + '/mistakes.txt', encoding='utf-8-sig').read(); assert 'undefined' not in t and '[object' not in t and t.count('===') == 36, t
    for id in g.evaluate('[...document.querySelectorAll("[data-v]")].map(b=>b.dataset.v)'):
        g.evaluate('document.querySelectorAll(".pm").forEach(d=>d.open=true)'); g.click(f'[data-v="{id}"]'); assert not g.query_selector('.pm'), id; g.click('#hm'); assert g.query_selector('.pm'), id
    # right the second time: it leaves the list
    g.evaluate('document.querySelectorAll(".pm").forEach(d=>d.open=true)'); g.click('[data-t=g]'); g.click(f'[data-o="{g.evaluate("BUNDLED.sets.find(s=>s.id==`g1`).a[0]")}"]'); g.click('#ck'); g.click('#nx'); g.click('#hm') if g.query_selector('#hm') else None
    while not g.query_selector('#miss'): g.click('#hm')
    assert '18 questions' in g.inner_text('#miss'); g.screenshot(path=out + '/home.png'); g.click('#miss'); g.click('#go'); assert g.evaluate('T.run.ids.length') == 15; assert not err, err
print('all good')
