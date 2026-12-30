# which step makes macOS ask for the local network? The branch's server alone first, a loopback request to it, then the name lookup alone
mkdir -p out; pip install -q uv
uv venv -q new; uv pip install -q --python new/bin/python 'gptme[server] @ git+https://github.com/gptme/gptme@fix/server-start-name-lookup'
export GPTME_SERVER_TOKEN=t
prompts() { osascript -e 'tell application "System Events" to tell (first process whose name is "UserNotificationCenter") to get value of every static text of every window' 2>&1; }
echo "PROMPTS before: $(prompts)"
new/bin/gptme-server serve --port 5802 >out/new.log 2>&1 &
sleep 12; new/bin/python -c "import urllib.request as u; print('ANSWER', u.urlopen('http://127.0.0.1:5802/api/v2').status)"; sleep 25
echo "PROMPTS after the server without the lookup: $(prompts)"; screencapture -x out/1-server.png
new/bin/python -c "import socket,time; t=time.time(); print('getfqdn', socket.getfqdn('127.0.0.1'), round(time.time()-t,1),'s')" &
sleep 10; echo "PROMPTS during the lookup: $(prompts)"; screencapture -x out/2-lookup.png; wait %2
echo "PROMPTS after the lookup: $(prompts)"; tail -3 out/new.log
true
