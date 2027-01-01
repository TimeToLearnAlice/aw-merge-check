set -eo pipefail
sw_vers | tr '\n' ' '; mkdir -p ~/w; cd ~/w
git clone -q -b join/window-209-207-208 https://github.com/TimeToLearnAlice/aw-merge-check src; cd src; git log --format=%H -1
(python3 -m venv v && v/bin/pip -q install . pytest) > pip.log 2>&1 & make build-swift > build.log 2>&1 || { tail -20 build.log; exit 1; }; make test-swift 2>&1 | tail -3; wait $! || { tail pip.log; exit 1; }
PYTHONPATH=$PWD v/bin/python -m pytest -q -rs 2>&1 | tail -20
