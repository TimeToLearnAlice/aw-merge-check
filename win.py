import glob,os,subprocess,sys,time,traceback
from pathlib import Path
from PIL import ImageGrab
def shot(n): ImageGrab.grab(all_screens=True).save(f'out/{n}.png')
F=Path.home()/'Documents'/'Our house, bills å'; F.mkdir(parents=True); (F/'notes.txt').write_text('Ask Vattenfall about the November bill.\n',encoding='utf-8')
subprocess.Popen([sys.executable,'model.py'])
exe=[e for r in (os.environ['LOCALAPPDATA'],os.environ['ProgramFiles']) for e in glob.glob(r+r'\gptme*\*.exe')]; print(exe)
app=next(e for e in exe if 'server' not in e.lower() and 'uninst' not in e.lower())
subprocess.Popen([app])
from pywinauto import Desktop, keyboard
import urllib.request
def step(n,f):
    try: r=f(); print('OK',n,'' if r is None else r,flush=True)
    except Exception: print('FAILED',n,flush=True); traceback.print_exc(limit=2,file=sys.stdout)
    time.sleep(1.5); shot(n)
for i in range(60):
    try: urllib.request.urlopen('http://127.0.0.1:5700/api/v2',timeout=2); break
    except Exception: time.sleep(1)
print('server after',i,'s'); time.sleep(6)
win=Desktop(backend='uia').window(title='gptme',class_name_re='Tauri.*|.*')
def texts(): return [t for t in (c.window_text() for c in win.descendants()) if t.strip()]
def click(rx,types=None):
    import re
    for _ in range(10):
        for c in win.descendants():
            if re.search(rx,c.window_text()) and (not types or c.element_info.control_type in types): c.click_input(); return c.element_info.control_type+' '+c.window_text()
        time.sleep(1)
    raise LookupError(rx)
step('1-skip',lambda: click('^Skip for now',['Button']))
step('2-menu',lambda: click('^Folder for this chat'))
step('3-dialog',lambda: click('^Choose a folder',['MenuItem']))
def choose():
    d=Desktop(backend='win32').window(title='Choose a folder for this chat'); d.wait('ready',15)
    print('CONTROLS',[(c.friendly_class_name(),c.control_id(),c.window_text()) for c in d.descendants() if c.friendly_class_name() in('Edit','Button')])
    d.child_window(control_id=1152,class_name='Edit').set_edit_text(str(F)); time.sleep(.5); shot('4-typed')
    d.child_window(control_id=1,class_name='Button').click()
step('5-chosen',choose)
print('AFTER',[t for t in texts() if 'house' in t.lower() or 'folder' in t.lower()])
def send():
    eds=[c for c in win.descendants() if c.element_info.control_type in('Edit','Document')]
    print('EDITS',[(c.element_info.control_type,c.window_text()[:60],str(c.rectangle())) for c in eds])
    e=[c for c in eds if c.element_info.control_type=='Edit'][-1]; e.click_input(); keyboard.send_keys('What is in my notes?{ENTER}',with_spaces=True); time.sleep(12); return texts()[-45:]
step('6-chat',send)
for f in glob.glob(str(Path.home()/'**'/'gptme'/'logs'/'*'/'config.toml'),recursive=True): print('CONFIG',f,[l for l in open(f,encoding='utf-8') if 'workspace' in l])
