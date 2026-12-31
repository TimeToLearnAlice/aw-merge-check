# the released Mac app $1, opened the way a person opens it: seconds until its server answers, and which windows ask for the local network
mkdir -p out; curl -fsSL -o g.dmg https://github.com/gptme/gptme/releases/download/v$1/gptme_$1_aarch64.dmg || exit 1
hdiutil attach -nobrowse -quiet g.dmg; cp -R "$(ls -d /Volumes/*/gptme.app | head -1)" /Applications/; A=/Applications/gptme.app
sw_vers | tr '\n' ' '; defaults read $A/Contents/Info CFBundleShortVersionString; codesign -dv $A 2>&1 | grep -E "Authority|Team|Signature"
prompts() { osascript -e 'tell application "System Events" to tell (first process whose name is "UserNotificationCenter") to get value of static text 1 of every window' 2>&1 | grep -o 'Allow.*'; }
echo "PROMPTS before: $(prompts)"
start() {
  local up= last= n p T=$(date +%s); open --stdout $PWD/out/app-$1.log --stderr $PWD/out/app-$1.log $A
  while [ $(($(date +%s)-T)) -lt 75 ]; do n=$(($(date +%s)-T))
    [ -z "$up" ] && curl -s -m 1 -o /dev/null localhost:5700/api/v2 && { up=$n; echo "START $1: SERVER ANSWERS after $n s"; sleep 3; screencapture -x out/up-$1.png; }
    p=$(prompts); [ "$p" != "$last" ] && { echo "START $1: PROMPTS at $n s: ${p:-none}"; screencapture -x out/prompt-$1-$n.png; last=$p; }; sleep 1
  done
  screencapture -x out/end-$1.png; echo "START $1: SERVER ${up:-never}, PROMPTS at the end: $(prompts)"
  pkill gptme-tauri; sleep 3; pkill gptme-server; sleep 3; echo "--- app log $1"; cut -c1-170 out/app-$1.log | head -50
}
start 1; start 2; true
