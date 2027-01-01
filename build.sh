# Build ActivityWatch's Python modules with aw-watcher-window from branch $WIN (empty: master).
O=$PWD/out; P=$PWD/probe; mkdir -p "$O"; T=$SECONDS; export POETRY_INSTALLER_PARALLEL=false
git clone -q --recursive -j8 https://github.com/ActivityWatch/activitywatch.git 2>/dev/null; cd activitywatch || exit 1
git -C aw-watcher-window fetch -q https://github.com/TimeToLearnAlice/aw-watcher-window "${WIN:-master}"
if [ -n "$WIN" ]; then git -C aw-watcher-window checkout -q FETCH_HEAD; else git -C aw-watcher-window fetch -q https://github.com/ActivityWatch/aw-watcher-window master && git -C aw-watcher-window checkout -q FETCH_HEAD; fi
echo "@@ $(python --version), watcher: $(git -C aw-watcher-window log --oneline -1)"
python -m pip install -q poetry==2.2.1; python -m venv venv; source venv/Scripts/activate
[ "$PACK" = yes ] && poetry install -q
make build SKIP_WEBUI=true SKIP_SERVER_RUST=true > "$O/build.log" 2>&1; rc=$?
echo "@@ make build: exit $rc after $((SECONDS-T)) s"; [ $rc = 0 ] || { grep -n -i -E 'error|unable|failed|not supported|requires' "$O/build.log" | tail -25 | sed 's/^/@@ /'; tail -30 "$O/build.log"; exit 0; }
pip list 2>/dev/null | grep -i -E 'pywin32|^wmi|pyinstaller|pyqt6 ' | sed 's/^/@@ /'
(cd aw-watcher-window && python -m pytest -q tests 2>&1 | tail -3 | sed 's/^/@@ tests: /')
if [ "$PACK" = yes ]; then
  mkdir pk; m=aw-watcher-input; (cd $m; [ -z "$(pip list 2>/dev/null | grep -i $m)" ] && poetry install; echo "@@ $(git log --oneline -1)"; pyinstaller --clean --noconfirm $m.spec > "$O/$m.log" 2>&1; echo "@@ package $m: exit $?"; cp -r dist/$m ../pk/)
  pip list 2>/dev/null | grep -i -E 'pywin32|pynput' | sed 's/^/@@ /'; find pk -iname '*pywin*' -o -iname 'win32*' -o -iname 'pythoncom*' | sed 's/^/@@ contains /'
  7z a "$O/pk.7z" ./pk/* -mx1 > /dev/null; echo "@@ packaged after $((SECONDS-T)) s"
else
  python "$P/src.py" "$O"
fi
exit 0
