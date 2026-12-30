import glob,os,subprocess,sys,time,traceback
from pathlib import Path
from PIL import ImageGrab
from playwright.sync_api import sync_playwright
def shot(n): ImageGrab.grab(all_screens=True).save(f'out/{n}.png')
F=Path.home()/'Documents'/'Our house, bills å'; F.mkdir(parents=True); (F/'notes.txt').write_text('Ask Vattenfall about the November bill.\n',encoding='utf-8')
subprocess.Popen([sys.executable,'model.py'])
exe=[e for r in (os.environ['LOCALAPPDATA'],os.environ['ProgramFiles']) for e in glob.glob(r+r'\gptme*\*.exe')]; print(exe)
app=next(e for e in exe if 'server' not in e.lower() and 'uninst' not in e.lower())
subprocess.Popen([app],env={**os.environ,'WEBVIEW2_ADDITIONAL_BROWSER_ARGUMENTS':'--remote-debugging-port=9222'})
with sync_playwright() as p:
    for i in range(60):
        try: b=p.chromium.connect_over_cdp('http://127.0.0.1:9222'); page=b.contexts[0].pages[0]; break
        except Exception as e: err=e; time.sleep(1)
    else: shot('0-no-cdp'); sys.exit(f'no page: {err}')
    print('page after',i,'s',page.url); page.set_default_timeout(30000)
    def step(n,f):
        try: r=f(); print('OK',n,'' if r is None else r)
        except Exception: print('FAILED',n); traceback.print_exc(limit=1)
        time.sleep(1); shot(n)
    folder=page.locator('[aria-label^="Folder for this chat"]')
    def ready():
        for _ in range(60):
            t=page.inner_text('body')
            if 'Connected' in t or folder.count(): break
            time.sleep(1)
        time.sleep(4)
        s=page.get_by_text('Skip for now')
        if s.count(): s.first.click()
        return page.inner_text('body')[:300].replace('\n',' | ')
    step('1-ready',ready)
    step('2-menu',lambda: folder.click())
    print('MENU',page.locator('[role=menuitem]').all_inner_texts())
    step('3-dialog',lambda: page.get_by_role('menuitem',name='Choose a folder').click())
    from pywinauto import Desktop
    def choose():
        time.sleep(2)
        print('WINDOWS',[w.window_text() for w in Desktop(backend='win32').windows() if w.is_visible() and w.window_text()])
        d=Desktop(backend='win32').window(title='Choose a folder for this chat'); d.wait('ready',15)
        print('CONTROLS',[(c.friendly_class_name(),c.window_text()) for c in d.descendants() if c.window_text()][:25])
        e=d.child_window(control_id=1152,class_name='Edit'); e.set_edit_text(str(F)); time.sleep(.5); shot('4-typed')
        d.child_window(control_id=1,class_name='Button').click()
    step('5-chosen',choose)
    print('BADGE',page.evaluate("[...document.querySelectorAll('[aria-label^=\"Remove workspace\"]')].map(e=>[e.ariaLabel,e.parentElement.innerText,e.parentElement.title])"))
    def send():
        page.get_by_test_id('chat-input').fill('What is in my notes?'); page.keyboard.press('Enter'); time.sleep(12); return page.inner_text('body')[-700:]
    step('6-chat',send)
for f in glob.glob(str(Path.home()/'**'/'gptme'/'logs'/'*'/'config.toml'),recursive=True): print('CONFIG',f,[l for l in open(f,encoding='utf-8') if 'workspace' in l])
