# Usage (from drafts/off-grid-vs-hybrid): python3 shoot.py <ver> stills t1 t2 ... | cover out.png | frames <dur> <fps> [start]
# Serves drafts/ so the page can reach ../../assets and ../CalSansUI-*.woff2. Stops if Cal Sans UI fails to load.
import sys,os,http.server,threading
from playwright.sync_api import sync_playwright
ver=sys.argv[1]; mode=sys.argv[2]; args=sys.argv[3:]
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here); topic=os.path.basename(here)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=root,**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
out=os.path.join(here,ver)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.on('console', lambda m: print('console:',m.text))
    pg.on('pageerror', lambda e: print('pageerror:',e))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/{topic}/{ver}/reel.html')
    pg.wait_for_function("document.body.dataset.ready==='1'",timeout=20000)
    ok=pg.evaluate("document.fonts.check('72px CalB') && document.fonts.check('22px CalR') && [...document.fonts].every(f=>f.status==='loaded')")
    print('fonts',ok)
    if not ok: sys.exit('font failed')
    pg.wait_for_timeout(300)
    if mode=='stills':
        d=os.path.join(out,'stills'); os.makedirs(d,exist_ok=True)
        for t in args:
            pg.evaluate(f'render({t})'); pg.screenshot(path=f'{d}/t{float(t):05.2f}.png')
    elif mode=='cover':
        pg.evaluate('renderCover()'); pg.screenshot(path=args[0])
    else:
        fps=int(args[1]); n=int(round(float(args[0])*fps))
        d=os.path.join(out,'frames'); os.makedirs(d,exist_ok=True)
        st=int(args[2]) if len(args)>2 else 0
        for i in range(st,n):
            pg.evaluate(f'render({i/fps})'); pg.screenshot(path=f'{d}/{i:05d}.png')
    b.close()
