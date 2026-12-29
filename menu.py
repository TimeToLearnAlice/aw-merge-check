"""menu.py state|on|off: what aw-qt's own functions behind "Start at login" do."""
import sys, types, pathlib, subprocess
pkg = types.ModuleType("aw_qt"); pkg.__path__ = [str(pathlib.Path("src/aw_qt").resolve())]
sys.modules["aw_qt"] = pkg  # without __init__, which wants Qt
from aw_qt import autostart as a
a._command = lambda: ["cmd.exe", "/c", r"C:\p\run.cmd"]
if sys.argv[1] != "state":
    try:
        {"on": a.enable, "off": a.disable}[sys.argv[1]]()
    except a.AutostartError as e:
        print(f"   error: {e}")
print(f"   {sys.argv[1]:5} -> menu shows {'on' if a.is_enabled() else 'off'}, own Run entry: {a._windows_run_value() is not None}")
