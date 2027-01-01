"""Tests pc.py, its SQLite database, the phone sync and the text file: python3 pack.py && python3 check_pc.py"""
import subprocess,os,json,time,urllib.request as U,urllib.error,sqlite3,shutil
from playwright.sync_api import sync_playwright
shutil.rmtree('/tmp/pc-check',ignore_errors=True);env=dict(os.environ,XDG_DATA_HOME='/tmp/pc-check',no_proxy='*')
U.install_opener(U.build_opener(U.ProxyHandler({})))
P=subprocess.Popen(['python3','site/pc.py','--no-browser'],env=env,stdout=subprocess.PIPE,text=True);time.sleep(1.5)
def req(path,d=None,h={},host='127.0.0.1'):
    try: r=U.urlopen(U.Request(f'http://{host}:8765{path}',data=None if d is None else json.dumps(d).encode(),headers=h));return r.status,r.read()
    except urllib.error.HTTPError as e:return e.code,b''
i=json.loads(req('/api/info')[1]);print(i);ip=i['url'].split(':')[0]
A={'hist':{'d1_0':[dict(t=1767200000000,s=8,m=10,x='The meating has been moved to three oclock')],"evil":[dict(t=1,s=1,m=1)],'a1':[dict(t=5,s=0,m=0,x='')]}}
assert req('/api/sync',A,host=ip)[0]==401; assert req('/api/info',host=ip)[0]==403
assert req('/api/sync',A,{'Origin':'http://evil.com'})[0]==403; assert req('/api/info',h={'Host':'evil.com:8765'})[0]==403
s,b=req('/api/sync',A,{'X-Code':i['code']},host=ip);assert s==200 and set(json.loads(b)['hist'])=={'d1_0','a1'}
A['hist']['a1'][0].update(s=40,m=46);assert json.loads(req('/api/sync',A)[1])['hist']['a1'][0]['m']==46
assert req('/../../etc/passwd')[0]==404
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome');c=b.new_context(viewport=dict(width=1100,height=900));g=c.new_page();e=[];g.on('pageerror',lambda x:e.append(str(x)))
    g.goto('http://localhost:8765/');g.wait_for_function("document.querySelector('#ss').textContent.includes('Saved on this')");g.click('#pg');g.click('#hm')
    g.click('#spell');g.fill('#nw','zebra');g.click('#ad');g.click('#hm');g.click('#pg');g.click('#hm');g.click('#miss')
    with g.expect_download() as d: g.click('#xs')
    print(d.value.suggested_filename);d.value.save_as('/tmp/m.txt');assert 'should be "meeting"' in open('/tmp/m.txt',encoding='utf-8-sig').read()
    g.reload();g.wait_for_timeout(800)
    # a phone with the native bridge, simulated
    q=b.new_context(viewport=dict(width=390,height=800));q.add_init_script("window.Native={installed:()=>'',data:()=>'',refresh(){},media:()=>'a/',pc(u,c,b){window.sent=[u,c];setTimeout(()=>onNative('pc','done',JSON.stringify(c=='good'?{status:200,body:JSON.stringify({hist:{d2_0:[{t:9,s:1,m:9,x:'x'}]}})}:{status:401,body:''})),50)},saveText(n,t){window.file=[n,t.length];onNative('file','done','')}}")
    h=q.new_page();h.on('pageerror',lambda x:e.append(str(x)));h.goto('http://localhost:8765/');h.click('#pg');h.fill('#pa','http://192.168.1.5:8765/');h.fill('#pk','BAD');h.click('#pc');h.wait_for_function("document.querySelector('#pe')&&document.querySelector('#pe').textContent");print(h.inner_text('#pe'));h.fill('#pk','good');h.click('#pc');h.wait_for_selector('#pn');print(h.inner_text('#ss'),h.evaluate('sent'));h.click('#hm');h.click('#miss');h.click('#xs');print(h.inner_text('#xm'),h.evaluate('file'));assert not e,e
print(sqlite3.connect('/tmp/pc-check/core-practice/progress.db').execute('select item,t,score,max from answers').fetchall());print(subprocess.run(['python3','site/pc.py','--no-browser'],env=dict(env,BROWSER='true'),capture_output=True,text=True).stdout);P.kill()
