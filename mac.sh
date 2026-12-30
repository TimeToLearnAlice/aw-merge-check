mkdir -p out ~/Documents/household; echo 'Ask Vattenfall about the November bill.' > ~/Documents/household/notes.txt
python3 model.py & 
curl -sSL -o g.dmg https://github.com/gptme/gptme/releases/download/v0.41.2/gptme_0.41.2_aarch64.dmg
hdiutil attach -nobrowse -quiet g.dmg; A=$(ls -d /Volumes/*/gptme.app | head -1); cp -R "$A" /Applications/; A=/Applications/gptme.app
spctl -a -vv $A 2>&1; codesign -dv $A 2>&1 | grep -E "Signature|Authority|Team"; ls $A/Contents/MacOS
B=$(ls $A/Contents/MacOS/* | grep -v server | head -1); "$B" > out/app.log 2>&1 &
s() { screencapture -x out/$1.png; }
cat > ax.js <<'J'
// osascript -l JavaScript ax.js TEXT : centre of the first element with that text
function run(a){
  const se=Application('System Events'), p=se.processes.whose({name:{_contains:'gptme'}})[0]; const out=[]
  const names=e=>['name','description','title','value'].map(k=>{try{return String(e[k]()||'')}catch(_){return ''}})
  function walk(e,d){ let k=[]; try{k=e.uiElements()}catch(_){}
    for(const c of k){ const n=names(c); if(a[0]&&n.some(t=>t.includes(a[0]))){ const q=c.position(),z=c.size(); return [q[0]+z[0]/2|0,q[1]+z[1]/2|0].join(',') }
      if(!a[0]) out.push('  '.repeat(d)+n.join('|').slice(0,120)); if(d<40){const r=walk(c,d+1); if(r) return r} } return null }
  const wins=p.windows(); for(const w of wins){ const r=walk(w,1); if(r) return r } return a[0]?'':(wins.map(w=>names(w).join('|')).join(' / ')+'\n'+out.slice(0,120).join('\n'))
}
J
brew install -q cliclick >/dev/null 2>&1; which cliclick
hit() { p=$(osascript -l JavaScript ax.js "$1" 2>&1 | tail -1); echo "HIT $1 -> $p"; [[ "$p" =~ ^[0-9]+,[0-9]+$ ]] && cliclick c:$p; sleep 2; }
sleep 20; s 1-start
for i in 1 2 3; do osascript -e 'tell application "System Events" to tell (first process whose name is "UserNotificationCenter")
set t to value of every static text of window 1
click (first button of window 1 whose name starts with "Don")
return t
end tell' 2>&1; sleep 2; s 1-prompt$i; done
for i in $(seq 25); do curl -s -m 2 localhost:5700/api/v2 >/dev/null && break; sleep 2; done; echo "SERVER after loop $i"; sleep 5; time osascript -l JavaScript ax.js "" 2>&1 | head -70
hit "Skip for now"; s 2-skipped
osascript -l JavaScript ax.js "" 2>&1 | grep -iE "folder|options|attach"; hit "Folder for this chat"; s 3-menu
hit "Choose a folder"; sleep 2; s 4-dialog
osascript -e 'tell application "System Events" to get name of every window of (first process whose name contains "gptme")' 2>&1
osascript -e 'tell application "System Events" to keystroke "g" using {command down, shift down}'; sleep 1.5
osascript -e "tell application \"System Events\" to keystroke \"$HOME/Documents/household\""; sleep 1.5; s 5-typed
osascript -e 'tell application "System Events" to key code 36'; sleep 1.5; s 6-there
osascript -e 'tell application "System Events" to key code 36'; sleep 2; s 7-chosen
osascript -l JavaScript ax.js "" 2>&1 | grep -iE "household|workspace"
hit "What's on your mind"; osascript -e 'tell application "System Events" to keystroke "What is in my notes?"'; sleep 1; osascript -e 'tell application "System Events" to key code 36'; sleep 12; s 8-chat
osascript -l JavaScript ax.js "" 2>&1 | grep -iE "Vattenfall|household|notes" | head
find ~ -path '*gptme/logs/*/config.toml' 2>/dev/null | while read f; do echo "CONFIG $f"; grep workspace "$f"; done; tail -5 out/app.log
true
