# runs on the locked screen itself and moves the mouse there, as a worn mouse or a controller would
import ctypes, time
u = ctypes.windll.user32; end = time.time() + 20; i = 0
while time.time() < end: i += 1; u.mouse_event(1, 3 if i % 2 else -3, 0, 0, 0); time.sleep(.5)
