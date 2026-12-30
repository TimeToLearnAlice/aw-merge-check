# how long until "gptme-auth grok-subscription" shows its link? The released version and the branch in turn, twice each
pip install -q uv
uv venv -q old & uv venv -q new & wait
uv pip install -q --python old/bin/python 'gptme==0.41.2' &
uv pip install -q --python new/bin/python 'gptme @ git+https://github.com/gptme/gptme@fix/sign-in-name-lookup' & wait
for v in old new; do $v/bin/gptme-auth --help >/dev/null; done  # compiled once, so that this is not measured
one() {
  $1/bin/gptme-auth grok-subscription --no-browser > out.txt 2>&1 & p=$!; t=$(perl -MTime::HiRes=time -e 'print time')
  for i in $(seq 600); do grep -q 'Waiting for callback' out.txt && break; sleep 0.1; done
  perl -MTime::HiRes=time -e 'printf "%s: link after %.1f s\n", $ARGV[0], time-$ARGV[1]' $1 $t; kill $p; wait $p 2>/dev/null
}
for v in old new old new; do one $v; done; grep -vi 'http' out.txt | head; true
