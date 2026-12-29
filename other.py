# The fix's own code, run as an ordinary user, asked about programs of other accounts (Windows' services stand in for "run as different user").
import sys, win32api, win32process
from aw_watcher_window import windows, lib
for pid in map(int, sys.argv[1:]):
    try: win32api.OpenProcess(0x1000, False, pid); limited = "granted"
    except Exception as e: limited = str(e)
    win32process.GetWindowThreadProcessId = lambda h, pid=pid: (0, pid)
    windows.get_active_window_handle = lambda: 1; windows.get_window_title = lambda h: "t"
    calls = windows._wmi.cache_info()
    print(pid, "| limited right:", limited, "| recorded:", lib.get_current_window_windows()["app"], "| asked WMI:", windows._wmi.cache_info() != calls)
