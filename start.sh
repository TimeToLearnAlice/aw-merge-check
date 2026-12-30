# gptme-server on a Mac: 0.41.2 from PyPI and the branch, in turn; then each as an app of its own, to see which one asks for the local network
mkdir -p out; pip install -q uv
uv venv -q old; uv pip install -q --python old/bin/python 'gptme[server]==0.41.2'
uv venv -q new; uv pip install -q --python new/bin/python 'gptme[server] @ git+https://github.com/gptme/gptme@fix/server-start-name-lookup'
export GPTME_SERVER_TOKEN=t
python3 -c "import socket,time; t=time.time(); print('getfqdn', socket.getfqdn('127.0.0.1'), round(time.time()-t,1),'s')"
one() { python3 - $1 $2 <<'P'
import subprocess,sys,time,urllib.request as u
v,p=sys.argv[1:]; t=time.time(); s=subprocess.Popen([f'{v}/bin/gptme-server','serve','--port',p],stdout=open(f'out/{v}{p}.log','w'),stderr=subprocess.STDOUT)
while time.time()-t<90:
    try: u.urlopen(f'http://127.0.0.1:{p}/api/v2',timeout=1); break
    except Exception: time.sleep(.1)
print('START',v,round(time.time()-t,1),'s',flush=True); s.kill()
P
}
one old 5801; one new 5802; one old 5803; one new 5804
prompts() { osascript -e 'tell application "System Events" to tell (first process whose name is "UserNotificationCenter") to get value of every static text of every window' 2>&1; }
for v in new old; do
  A=~/Applications/Start$v.app; mkdir -p $A/Contents/MacOS
  printf '#!/bin/bash\nexport GPTME_SERVER_TOKEN=t HOME=%s OPENAI_BASE_URL=http://127.0.0.1:9/v1 OPENAI_API_KEY=x MODEL=local/m\nexec %s/bin/gptme-server serve --port 59%s >%s/out/app-%s.log 2>&1\n' "$HOME" "$PWD/$v" $([ $v = old ] && echo 01 || echo 02) "$PWD" $v > $A/Contents/MacOS/run; chmod +x $A/Contents/MacOS/run
  /usr/libexec/PlistBuddy -c "Add CFBundleExecutable string run" -c "Add CFBundleIdentifier string org.example.start$v" -c "Add CFBundleName string Start$v" -c "Add CFBundlePackageType string APPL" $A/Contents/Info.plist >/dev/null
  open $A; sleep 45; echo "PROMPTS $v: $(prompts)"; screencapture -x out/app-$v.png; tail -2 out/app-$v.log
done
true
