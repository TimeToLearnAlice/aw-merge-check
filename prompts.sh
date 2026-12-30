# the released app with nothing else of mine running: which windows ask for the local network, and when does its server answer?
# $1 = released: the app as it is. $1 = branch: the same app, its gptme-server replaced by the one of gptme#7758
mkdir -p out; curl -sSL -o g.dmg https://github.com/gptme/gptme/releases/download/v0.41.2/gptme_0.41.2_aarch64.dmg
hdiutil attach -nobrowse -quiet g.dmg; cp -R "$(ls -d /Volumes/*/gptme.app | head -1)" /Applications/; A=/Applications/gptme.app/Contents/MacOS
if [ "$1" = branch ]; then
  pip install -q uv; uv venv -q new; uv pip install -q --python new/bin/python 'gptme[server] @ git+https://github.com/gptme/gptme@fix/server-start-name-lookup'
  new/bin/gptme-server --help >/dev/null  # compiled once, so that this is not measured
  printf '#!/bin/bash\necho "SHIM $*" >> %s/out/shim.log\nexec %s/new/bin/gptme-server "$@"\n' "$PWD" "$PWD" > $A/gptme-server; chmod +x $A/gptme-server
fi
prompts() { osascript -e 'tell application "System Events" to tell (first process whose name is "UserNotificationCenter") to get value of static text 1 of every window' 2>&1 | grep -o 'Allow.*'; }
ps ax -o command | grep -i '[p]ython' | cut -c1-150 | sed 's/^/PYTHON BEFORE: /'; echo "PROMPTS before: $(prompts)"
T=$(date +%s); $A/gptme-tauri > out/app.log 2>&1 & T=$(date +%s); up=
while [ $(($(date +%s)-T)) -lt 75 ]; do n=$(($(date +%s)-T))
  [ -z "$up" ] && curl -s -m 1 -o /dev/null localhost:5700/api/v2 && { up=$n; echo "SERVER ANSWERS after $n s"; }
  p=$(prompts); [ "$p" != "$last" ] && { echo "PROMPTS at $n s: ${p:-none}"; screencapture -x out/prompt-$n.png; last=$p; }; sleep 1
done
screencapture -x out/end.png; echo "SERVER ${up:-never}"; ps ax -o command | grep '[g]ptme' | cut -c1-200; cat out/shim.log 2>/dev/null; grep -iE "serving|running on|error" out/app.log | head; true
