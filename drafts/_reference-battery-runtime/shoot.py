import sys,os,http.server,threading
from playwright.sync_api import sync_playwright
mode=sys.argv[1]; args=sys.argv[2:]
d=os.path.abspath('..')
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=d,**k)
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1920})
    pg.on('console', lambda m: print('console:',m.text))
    pg.on('pageerror', lambda e: print('pageerror:',e))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/v4/reel.html')
    pg.wait_for_function("document.body.dataset.ready==='1'",timeout=20000)
    ok=pg.evaluate("document.fonts.check('72px CalB') && document.fonts.check('22px CalR')"); print('fonts',ok)
    if not ok: sys.exit('font failed')
    if mode=='stills':
        os.makedirs('stills',exist_ok=True)
        for t in args:
            pg.evaluate(f'render({t})'); pg.screenshot(path=f'stills/t{float(t):05.2f}.png')
    elif mode=='cover':
        pg.evaluate('renderCover()'); pg.screenshot(path=args[0])
    else:
        fps=int(args[1]); n=int(float(args[0])*fps)
        os.makedirs('frames',exist_ok=True)
        st=int(args[2]) if len(args)>2 else 0
        for i in range(st,n):
            pg.evaluate(f'render({i/fps})'); pg.screenshot(path=f'frames/{i:05d}.png')
    b.close()
