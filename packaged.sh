# the Mac app with its server packaged as in a release: seconds until it answers, and which windows ask for the local network
# $1 = released: 0.41.2 as it is. $1 = master: the same app, its server built from gptme's master the way tauri.yml builds it
mkdir -p out; curl -sSL -o g.dmg https://github.com/gptme/gptme/releases/download/v0.41.2/gptme_0.41.2_aarch64.dmg
hdiutil attach -nobrowse -quiet g.dmg; cp -R "$(ls -d /Volumes/*/gptme.app | head -1)" /Applications/; A=/Applications/gptme.app/Contents/MacOS
ls -la $A
if [ "$1" = master ]; then
  pip install -q uv; git clone -q --depth 1 https://github.com/gptme/gptme src; git -C src log -1 --format='BUILT FROM %h %s'
  (cd src && uv sync -q --python 3.13 --extra server --extra pyinstaller --frozen && GPTME_PYINSTALLER_EXCLUDE_WEBUI=1 make build-server-exe) > out/build.log 2>&1 || { tail -30 out/build.log; exit 1; }
  cp src/dist/gptme-server $A/gptme-server; ls -la $A
fi
stamp() { perl -MTime::HiRes=time -ne 'BEGIN{$|=1;$t=time} printf "%6.1f %s", time-$t, $_'; }
prompts() { osascript -e 'tell application "System Events" to tell (first process whose name is "UserNotificationCenter") to get value of static text 1 of every window' 2>&1 | grep -o 'Allow.*'; }
echo "PROMPTS before: $(prompts)"
start() {
  local up= last= n p T=$(date +%s); $A/gptme-tauri 2>&1 | stamp > out/app-$1.log &
  while [ $(($(date +%s)-T)) -lt 75 ]; do n=$(($(date +%s)-T))
    [ -z "$up" ] && curl -s -m 1 -o /dev/null localhost:5700/api/v2 && { up=$n; echo "START $1: SERVER ANSWERS after $n s"; }
    p=$(prompts); [ "$p" != "$last" ] && { echo "START $1: PROMPTS at $n s: ${p:-none}"; screencapture -x out/prompt-$1-$n.png; last=$p; }; sleep 1
  done
  screencapture -x out/end-$1.png; echo "START $1: SERVER ${up:-never}, PROMPTS at the end: $(prompts)"
  pkill gptme-tauri; sleep 3; pkill gptme-server; sleep 3; echo "--- app log $1"; cut -c1-160 out/app-$1.log | head -60
}
start 1; start 2
echo "--- the server alone: unpack and import only, three times"
for i in 1 2 3; do /usr/bin/time -p $A/gptme-server --help 2>&1 >/dev/null | tr '\n' ' '; echo; done
true
