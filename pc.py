#!/usr/bin/env python3
"""Core Practice on this computer: the web app, the progress in a SQLite file, and sync with the phone over Wi-Fi.
Usage: python3 pc.py             starts it and opens the browser (stop: Ctrl+C)
       python3 pc.py --install   also puts it in the Ubuntu applications menu
       python3 pc.py --local     this computer only, no phone
       python3 pc.py --port N    another port than 8765
Needs only Python 3.8 or newer. The progress is in ~/.local/share/core-practice/progress.db"""
import argparse, hmac, http.server, ipaddress, json, os, re, secrets, socket, sqlite3, subprocess, sys, threading, time, urllib.request, webbrowser

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.join(os.environ.get('XDG_DATA_HOME') or os.path.expanduser('~/.local/share'), 'core-practice')
ID = re.compile(r"(?:[abce-moqrstw]\d{1,3}|d\d{1,3}_\d|z\d{1,2}_\d{1,2}|y-[a-z][a-z'-]{1,29}|x[123])")
MAX = 30_000_000


class Store:
    """One row for each answer. The same answer from two devices is kept once."""
    def __init__(self, path):
        self.lock = threading.Lock(); self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.executescript('CREATE TABLE IF NOT EXISTS answers(item TEXT, t INTEGER, score REAL, max REAL, data TEXT, PRIMARY KEY(item, t)); CREATE TABLE IF NOT EXISTS settings(name TEXT PRIMARY KEY, value TEXT);')
        r = self.db.execute("SELECT value FROM settings WHERE name='code'").fetchone()
        self.code = r[0] if r else ''.join(secrets.choice('abcdefghjkmnpqrstuvwxyz23456789') for _ in range(8))
        with self.db: self.db.execute("INSERT OR IGNORE INTO settings VALUES('code', ?)", (self.code,))

    def sync(self, hist):
        num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and abs(x) < 1e15; rows = []
        for k, L in hist.items():
            if ID.fullmatch(k) and isinstance(L, list):
                rows += [(k, int(a['t']), a['s'], a['m'], json.dumps(a, ensure_ascii=False)) for a in L if isinstance(a, dict) and all(num(a.get(f)) for f in 'tsm') and len(str(a.get('x', ''))) < 5000]
        out = {}
        with self.lock, self.db:
            # a speaking answer that is scored later by its owner replaces the one without a score
            self.db.executemany('INSERT INTO answers VALUES(?,?,?,?,?) ON CONFLICT(item, t) DO UPDATE SET score=excluded.score, max=excluded.max, data=excluded.data WHERE answers.max=0 AND excluded.max>0', rows)
            for k, d in self.db.execute('SELECT item, data FROM answers ORDER BY item, t'): out.setdefault(k, []).append(json.loads(d))
        return out


def address():
    """The address of this computer in the home network."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try: s.connect(('192.0.2.1', 9)); return s.getsockname()[0]
    except OSError: return ''
    finally: s.close()


def handler(folder, store, port, lan):
    class H(http.server.SimpleHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        def __init__(self, *a): super().__init__(*a, directory=folder)
        def log_message(self, *a): pass

        def known(self):
            """Only this computer's own names, so that a web page cannot reach the progress through a name of its own."""
            h = (self.headers.get('Host') or '').rsplit(':', 1)[0].strip('[]'); o = self.headers.get('Origin')
            try: ok = h == 'localhost' or bool(ipaddress.ip_address(h))
            except ValueError: ok = False
            return ok and (o is None or o == 'http://' + self.headers['Host'])

        def here(self): return ipaddress.ip_address(self.client_address[0]).is_loopback

        def reply(self, n, o):
            b = json.dumps(o, ensure_ascii=False).encode(); self.send_response(n); self.send_header('Content-Type', 'application/json; charset=utf-8'); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)

        def do_GET(self):
            if self.path.split('?')[0] == '/api/info':
                if not self.known() or not self.here(): return self.reply(403, {})
                return self.reply(200, dict(app='core-practice', code=store.code, url=f'{address()}:{port}' if lan and address() else ''))
            f = self.translate_path(self.path); m = re.fullmatch(r'bytes=(\d+)-(\d*)', self.headers.get('Range', ''))
            if not m or not os.path.isfile(f): return super().do_GET()
            n = os.path.getsize(f); a, z = int(m[1]), min(int(m[2] or n - 1), n - 1)  # parts of a recording, to jump inside it
            if a > z: self.send_response(416); self.send_header('Content-Length', '0'); self.end_headers(); return
            self.send_response(206); self.send_header('Content-Type', self.guess_type(f)); self.send_header('Accept-Ranges', 'bytes'); self.send_header('Content-Range', f'bytes {a}-{z}/{n}'); self.send_header('Content-Length', str(z - a + 1)); self.end_headers()
            with open(f, 'rb') as x: x.seek(a); self.wfile.write(x.read(z - a + 1))

        def end_headers(self):
            self.send_header('Cache-Control', 'no-cache'); super().end_headers()

        def list_directory(self, path): self.send_error(404)

        def do_POST(self):
            self.close_connection = True; n = self.headers.get('Content-Length', '')
            if self.path != '/api/sync' or not self.known(): return self.reply(403, {})
            if not self.here() and not hmac.compare_digest((self.headers.get('X-Code') or '').encode('latin-1', 'replace'), store.code.encode()): time.sleep(1); return self.reply(401, {})
            if not n.isdigit() or int(n) > MAX: return self.reply(413, {})
            try: hist = json.loads(self.rfile.read(int(n)))['hist']; assert isinstance(hist, dict)
            except (ValueError, KeyError, TypeError, AssertionError): return self.reply(400, {})
            self.reply(200, dict(hist=store.sync(hist)))
    return H


def install():
    d = os.path.join(os.environ.get('XDG_DATA_HOME') or os.path.expanduser('~/.local/share'), 'applications'); os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'core-practice.desktop'), 'w') as f:
        f.write(f'[Desktop Entry]\nType=Application\nName=Core Practice\nComment=PTE Core practice and phone sync\nExec="{sys.executable}" "{os.path.join(HERE, "pc.py")}"\nIcon=accessories-dictionary\nTerminal=true\nCategories=Education;\n')
    print('Core Practice is now in your applications menu.')


def main():
    p = argparse.ArgumentParser(); p.add_argument('--install', action='store_true'); p.add_argument('--local', action='store_true'); p.add_argument('--port', type=int, default=8765); p.add_argument('--no-browser', action='store_true'); a = p.parse_args()
    if a.install: install()
    folder = HERE if os.path.exists(os.path.join(HERE, 'data.js')) else os.path.join(HERE, 'site')
    if folder != HERE: subprocess.run([sys.executable, 'pack.py'], cwd=HERE, check=True)  # started from the source code
    url = f'http://localhost:{a.port}/'; os.makedirs(HOME, mode=0o700, exist_ok=True); store = Store(os.path.join(HOME, 'progress.db'))
    http.server.ThreadingHTTPServer.daemon_threads = True
    try: srv = http.server.ThreadingHTTPServer(('127.0.0.1' if a.local else '0.0.0.0', a.port), handler(folder, store, a.port, not a.local))
    except OSError:
        try: running = json.load(urllib.request.urlopen(url + 'api/info', timeout=3)).get('app') == 'core-practice'
        except (OSError, ValueError): running = False
        if not running: sys.exit(f'Port {a.port} is used by another program. Try: python3 pc.py --port {a.port + 1}')
        print('It is already running.'); webbrowser.open(url); return
    print(f'Core Practice: {url}\nProgress: {os.path.join(HOME, "progress.db")}')
    if not a.local: print(f'\nPhone (same Wi-Fi), in the app under Progress:\n  Address  {address()}:{a.port}\n  Code     {store.code}\n\nIf the phone cannot connect: sudo ufw allow {a.port}/tcp')
    print('\nStop: Ctrl+C', flush=True)
    if not a.no_browser: threading.Timer(.5, webbrowser.open, [url]).start()
    try: srv.serve_forever()
    except KeyboardInterrupt: print()


if __name__ == '__main__': main()
