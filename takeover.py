"""First start of an edition with autostart_on_first_run, with real registry and folders.
The shortcut for all users is there, and the Tauri app has its own Run value."""
import shutil, winreg
from pathlib import Path
from aw_core import dirs
from aw_qt import autostart as a

RUN = r"Software\Microsoft\Windows\CurrentVersion\Run"
EXPLORER = r"Software\Microsoft\Windows\CurrentVersion\Explorer"
with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, EXPLORER + r"\Shell Folders") as k:
    lnk = Path(winreg.QueryValueEx(k, "Common Startup")[0]) / "ActivityWatch.lnk"
APPROVED = EXPLORER + r"\StartupApproved\StartupFolder"


def run_values():
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN) as k:
        return sorted(
            n for n in (winreg.EnumValue(k, i)[0] for i in range(winreg.QueryInfoKey(k)[1]))
            if n in ("ActivityWatch", "aw-tauri")
        )


def case(name, shortcut, switch):
    shutil.rmtree(dirs.get_data_dir("aw-qt"), ignore_errors=True)
    with winreg.CreateKey(winreg.HKEY_CURRENT_USER, RUN) as k:
        for n in run_values():
            winreg.DeleteValue(k, n)
        winreg.SetValueEx(k, "aw-tauri", 0, winreg.REG_SZ, "aw-tauri.exe")
    lnk.unlink(missing_ok=True)
    if shortcut:
        lnk.write_bytes(b"lnk")
    with winreg.CreateKeyEx(winreg.HKEY_LOCAL_MACHINE, APPROVED, 0, winreg.KEY_ALL_ACCESS) as k:
        winreg.SetValueEx(k, lnk.name, 0, winreg.REG_BINARY, bytes([switch]) + bytes(11))
    a.ensure_enabled_on_first_run()
    print(f"RESULT {name}: Run values afterwards {run_values()}, for all users: {a._windows_starts_for_all_users()}", flush=True)


case("for all users, on", True, 2)
case("for all users, off by an administrator", True, 3)
case("no shortcut for all users", False, 2)
