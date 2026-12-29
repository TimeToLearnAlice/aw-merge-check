# What an ordinary process learns about another process, by each way of asking.
import sys, win32api, win32process
pid = int(sys.argv[1]); out = []
for name, access in ("QUERY_INFORMATION 0x0400", 0x400), ("QUERY_LIMITED_INFORMATION 0x1000", 0x1000):
    try: h = win32api.OpenProcess(access, False, pid); out.append(f"{name}: {win32process.GetModuleFileNameEx(h, 0)}")
    except Exception as e: out.append(f"{name}: {e}")
try:
    import wmi; out.append("WMI: " + repr([(p.Name, p.ExecutablePath) for p in wmi.WMI().query(f"SELECT Name, ExecutablePath FROM Win32_Process WHERE ProcessId = {pid}")]))
except Exception as e: out.append(f"WMI: {e!r}")
open(sys.argv[2], "w").write("\n".join(out))
