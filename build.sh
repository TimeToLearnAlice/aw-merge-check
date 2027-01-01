# The guide (docs: installing-from-source), line by line, in Git Bash.
mkdir -p out; O=$PWD/out; P=$PWD/probe
if [ "$MAKEV" = 3.81 ]; then
  curl -sL -o m.exe 'https://sourceforge.net/projects/gnuwin32/files/make/3.81/make-3.81.exe/download'
  MSYS2_ARG_CONV_EXCL='*' ./m.exe /VERYSILENT /SUPPRESSMSGBOXES /NORESTART; sleep 3
  export PATH="/c/Program Files (x86)/GnuWin32/bin:$PATH"
fi
echo "@@ $(command -v make): $(make --version | head -1)"; python --version; echo "@@ autocrlf: $(git config --get core.autocrlf)"
T=$SECONDS
git clone -q --recursive https://github.com/ActivityWatch/activitywatch.git > "$O/clone.log" 2>&1; cd activitywatch || exit 1
[ -n "$QT" ] && git -C aw-qt fetch -q https://github.com/TimeToLearnAlice/aw-qt "$QT" && git -C aw-qt checkout -q FETCH_HEAD; echo "@@ aw-qt: $(git -C aw-qt log --oneline -1)"
python3 -m pip install -q poetry; poetry --version
python3 -m venv venv; source ./venv/Scripts/activate
X=; [ "$RUST" = no ] && X='SKIP_SERVER_RUST=true'
[ "$WEB" = no ] && X="$X SKIP_WEBUI=true"
make build $X > "$O/build.log" 2>&1; echo "@@ make build: exit $? after $((SECONDS-T)) s"
tail -25 "$O/build.log"
ls venv/Scripts | grep -i '^aw-' | sed 's/^/@@ in Scripts: /'
timeout 240 python "$P/run.py" "$O" > "$O/run.log" 2>&1 < /dev/null; echo "@@ run.py: exit $?"; cat "$O/run.log"
for n in python cmd aw-server aw-qt; do taskkill //F //IM $n.exe > /dev/null 2>&1; done
exit 0
