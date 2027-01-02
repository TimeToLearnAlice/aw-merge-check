#!/usr/bin/env python3
"""Does each open pull request still work once it is merged into today's master?

A green check on GitHub says how a pull request did on the day it was last pushed. By the
time somebody merges it, master may have moved on by a hundred commits. So this merges every
open pull request of ActivityWatch into today's master, one at a time, runs that project's
own tests on the result, and compares with the same tests on master alone.

    check.py plan                    trial merges, writes plan.json and the job matrix
    check.py run REPO OS N,N,...     tests on master, then on each merged pull request
    check.py stack REPO OS N,N,...   merges them on top of each other; which ones break the rest?
    check.py batch REPO=N,N;...      job matrix for exactly these, in this order, all together
    check.py report DIR              puts the results together: results.json and RESULTS.md

12@owner:branch instead of 12 takes that pull request from a branch of owner's fork, to try a
repaired copy of it before it is pushed.
"""

from __future__ import annotations

import datetime as dt
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ORG = "ActivityWatch"
LINUX, WINDOWS, MAC = "ubuntu-24.04", "windows-latest", "macos-latest"
# macOS machines are scarce, so there a project's pull requests are only tested all together.
BOTH = [LINUX, WINDOWS]
# Not every project lists pytest itself.
POETRY = "poetry install -q --no-interaction && (poetry run python -c 'import pytest' || poetry run pip install -q pytest)"
# On Windows a plain "bash" is the one of WSL, which has nothing installed.
BASH = shutil.which("bash") or "bash"
PYTEST = "poetry run python -m pytest -q -p no:cacheprovider"

# As in aw-tauri's own build.yml: without this manifest the test program doesn't start on Windows.
TAURI_WINDOWS = r"""if [ "$RUNNER_OS" = Windows ]; then
CARGO_ENCODED_RUSTFLAGS=$(printf '%s\x1f%s' '-Clink-arg=/MANIFEST:EMBED' "-Clink-arg=/MANIFESTDEPENDENCY:type='win32' name='Microsoft.Windows.Common-Controls' version='6.0.0.0' processorArchitecture='*' publicKeyToken='6595b64144ccf1df' language='*'")
export CARGO_ENCODED_RUSTFLAGS
fi;"""

# install: runs before the tests, again only when a pull request touches one of `deps`.
# checks: what the project's own CI runs. chunk: pull requests per job.
# Maven Central often refuses GitHub's machines ("429 Too Many Requests"). Google runs an official mirror of it.
CENTRAL = "https://maven-central.storage-download.googleapis.com/maven2/"
MIRROR = f"""\
def central = {{ repos -> repos.all {{ r ->
    if (r instanceof MavenArtifactRepository && r.url.host == 'repo.maven.apache.org') r.url = '{CENTRAL}'
}} }}
beforeSettings {{ it.pluginManagement.repositories {{ maven {{ url = '{CENTRAL}' }}; gradlePluginPortal() }} }}
beforeProject {{ central(it.buildscript.repositories); central(it.repositories) }}
"""

PROJECTS: dict[str, dict] = {
    "aw-webui": {
        "on": [LINUX],
        "node": "20",
        "chunk": 6,
        "submodules": True,
        "install": "npm ci --no-audit --no-fund",
        "deps": r"package(-lock)?\.json$",
        "checks": {
            "tests": "npx jest --coverage=false",
            "locales": "npm run -s check:locales",
            "build": "mkdir -p static && cp -n media/logo/logo.* static/ 2>/dev/null; npx vite build",
        },
    },
    "aw-watcher-web": {
        "on": [LINUX],
        "node": "23",
        "chunk": 12,
        "submodules": True,
        "install": "npm ci --no-audit --no-fund",
        "deps": r"package(-lock)?\.json$",
        "checks": {
            "tests": "npm test",
            "types": "npx tsc --noEmit",
            "build": "VITE_TARGET_BROWSER=chrome npx vite build && VITE_TARGET_BROWSER=firefox npx vite build",
        },
    },
    "aw-server-rust": {
        "mac": True,
        "on": BOTH,
        "chunk": 4,
        "submodules": False,
        "install": "mkdir -p aw-webui/dist",
        "checks": {
            "tests": "cargo test --workspace --no-fail-fast",
            "sync-v2": "cargo test -p aw-sync --features sync-v2 v2",
        },
    },
    "aw-tauri": {
        "mac": True,
        "on": BOTH,
        "node": "22",
        "chunk": 5,
        "submodules": True,
        "apt": "libgtk-3-dev libwebkit2gtk-4.1-dev libayatana-appindicator3-dev librsvg2-dev libjavascriptcoregtk-4.1-dev libsoup-3.0-dev libxdo-dev",
        "install": "npm ci --no-audit --no-fund && make prebuild",
        "deps": r"^(package(-lock)?\.json|Makefile|aw-webui)$",
        "checks": {"tests": f"{TAURI_WINDOWS} cd src-tauri && cargo test --lib"},
    },
    "aw-android": {
        "on": [LINUX],
        "chunk": 5,
        "submodules": True,
        "ndk": True,
        "install": "true",
        "checks": {"tests": "./gradlew --console=plain testStandardDebugUnitTest --continue"},
    },
    "aw-core": {"mac": True, "on": BOTH, "chunk": 9, "install": POETRY, "checks": {"tests": f"{PYTEST} tests"}},
    "aw-client": {
        "mac": True,
        "on": BOTH,
        "chunk": 10,
        "install": POETRY,
        "checks": {
            "tests": f"{PYTEST} tests --ignore=tests/test_client.py --ignore=tests/test_failqueue.py --ignore=tests/test_auth.py"
        },
    },
    "aw-server": {
        "mac": True,
        "on": BOTH,
        "chunk": 9,
        "install": f"{POETRY} && mkdir -p aw_server/static",
        "checks": {"tests": f"{PYTEST} tests --ignore=tests/test_client.py --ignore=tests/test_version.py"},
    },
    "aw-qt": {
        "mac": True,
        "on": BOTH,
        "chunk": 7,
        "apt": "libegl1 libgl1 libxkbcommon0 libdbus-1-3 libfontconfig1",
        "install": POETRY,
        "checks": {"tests": f"{PYTEST} tests --ignore=tests/integration_tests.py"},
        "env": {"QT_QPA_PLATFORM": "offscreen"},
    },
    "aw-watcher-afk": {
        "mac": True,
        "on": BOTH,
        "chunk": 9,
        "install": POETRY,
        "checks": {"tests": f"{PYTEST} tests --ignore=tests/test_continuous_events.py"},
    },
    "aw-watcher-window": {"mac": True, "on": BOTH, "chunk": 8, "install": POETRY, "checks": {"tests": f"{PYTEST} tests"}},
    "aw-watcher-window-wayland": {
        "on": [LINUX],
        "chunk": 6,
        "apt": "libdbus-1-dev pkg-config",
        "install": "true",
        "checks": {"tests": "cargo test", "build": "cargo build"},
    },
    "aw-notify-rs": {
        "mac": True,
        "on": BOTH,
        "chunk": 6,
        "apt": "pkg-config libssl-dev libdbus-1-dev",
        "install": "true",
        "checks": {"tests": "cargo test"},
    },
    "aw-client-js": {
        "on": [LINUX],
        "node": "18",
        "chunk": 6,
        "install": "npm ci --no-audit --no-fund",
        "deps": r"package(-lock)?\.json$",
        "checks": {"build": "make build", "lint": "make lint"},
    },
    "aw-watcher-vscode": {
        "on": [LINUX],
        "node": "18",
        "chunk": 7,
        "submodules": True,
        "install": "npm ci --no-audit --no-fund",
        "deps": r"package(-lock)?\.json$",
        "checks": {"build": "npm run -s compile"},
    },
    "activitywatch": {
        "on": [LINUX, WINDOWS],
        "chunk": 16,
        "install": "python -m pip install -q pytest pyyaml requests 'semver>=3,<4'",
        "checks": {
            "tests": "python -m pytest -q -p no:cacheprovider scripts/tests"
            " --ignore=scripts/tests/query_parity --continue-on-collection-errors"
        },
    },
    "docs": {
        "on": [LINUX],
        "chunk": 16,
        "submodules": True,
        "python": "3.13",
        "install": POETRY,
        "checks": {"build": "poetry run make html"},
    },
}
NAMES = {"ubuntu": "Linux", "windows": "Windows", "macos": "macOS"}
FAILED = [
    r"^(?:FAILED|ERROR) (\S+)",  # pytest
    r"^test (\S+) \.\.\. FAILED",  # cargo
    r"^\s*● (.+ › .+?)\s*$",  # jest
    r"^\s*(?:not ok \d+ - |✖ )(?!failing tests)(.+?)(?: \([\d.]+ms\))?$",  # node --test
    r"^(\S+ > .+) FAILED$",  # gradle
    r"^(error(?:\[E\d+\])?: .+)$",  # rustc
    r"^(e: file\S+ .+)$",  # kotlinc
    r"^((?:src|test)\S+\(\d+,\d+\): error .+)$",  # tsc
]
COUNT = re.compile(
    r"(\d+) passed.*in [\d.]+s|^test result: \w+\. (\d+) passed|^Tests:.*?(\d+) passed|^. pass (\d+)",
    re.M,
)


def sh(cmd: str, cwd: str | None = None, env: dict | None = None, timeout: int = 1500) -> tuple[int, str]:
    try:
        r = subprocess.run(
            [BASH, "-c", cmd],
            cwd=cwd,
            env={**os.environ, **(env or {})},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        return r.returncode, r.stdout
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return 124, out + f"\nstopped after {timeout} s"


ID = {"GIT_AUTHOR_NAME": "check", "GIT_AUTHOR_EMAIL": "check@localhost"}
ID |= {"GIT_COMMITTER_NAME": "check", "GIT_COMMITTER_EMAIL": "check@localhost"}


def git(where: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", where, *args], capture_output=True, text=True, errors="replace", env={**os.environ, **ID})


def merged(where: str, base: str, n: int) -> tuple[str | None, list[str]]:
    """The commit that merging pull request n would give, or the files in conflict."""
    r = git(where, "merge-tree", "--write-tree", "--name-only", "--no-messages", base, f"refs/pr/{n}")
    tree, *files = r.stdout.split("\n")
    if r.returncode:
        return None, [f for f in files if f]
    return git(where, "commit-tree", tree, "-p", base, "-p", f"refs/pr/{n}", "-m", "merge").stdout.strip(), []


REPAIRED: dict[int, str] = {}  # pull request -> owner:branch of a repaired copy in somebody's fork


def read_numbers(text: str) -> list[int]:
    """12,13@owner:branch stands for pull request 12 as it is and 13 as it is on that branch of owner's fork."""
    out = []
    for part in text.split(","):
        n, _, copy = part.partition("@")
        out.append(int(n))
        if copy:
            REPAIRED[int(n)] = copy
    return out


def fetch(repo: str, where: str, numbers: list[int], bare: bool = False) -> str:
    if not Path(where).exists():
        subprocess.run(
            ["git", "clone", "-q", *(["--bare"] if bare else []), f"https://github.com/{ORG}/{repo}.git", where],
            check=True,
        )
    for i in range(0, len(numbers), 40):
        refs = [f"+refs/pull/{n}/head:refs/pr/{n}" for n in numbers[i : i + 40]]
        r = git(where, "fetch", "-q", "origin", "+HEAD:refs/base", *refs)
        if r.returncode:
            raise RuntimeError(r.stderr[-400:])
    for n in filter(REPAIRED.get, numbers):
        owner, _, branch = REPAIRED[n].partition(":")
        r = git(where, "fetch", "-q", f"https://github.com/{owner}/{repo}.git", f"+refs/heads/{branch}:refs/pr/{n}")
        if r.returncode:
            raise RuntimeError(r.stderr[-400:])
    return git(where, "rev-parse", "refs/base").stdout.strip()


def api(path: str) -> list | dict:
    head = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GH_TOKEN"):
        head["Authorization"] = "Bearer " + os.environ["GH_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request("https://api.github.com/" + path, headers=head)) as r:
        return json.load(r)


def pages(path: str) -> list[dict]:
    out: list[dict] = []
    for i in range(1, 20):
        got = api(f"{path}{'&' if '?' in path else '?'}per_page=100&page={i}")
        assert isinstance(got, list)
        out += got
        if len(got) < 100:
            break
    return out


def plan(only: set[str]) -> None:
    repos = sorted(r["name"] for r in pages(f"orgs/{ORG}/repos") if not r["archived"] and r["open_issues_count"])
    if only:
        repos = [r for r in repos if r in only]

    def one(repo: str) -> list[dict]:
        prs = [p for p in pages(f"repos/{ORG}/{repo}/pulls?state=open") if p["base"]["ref"] in ("master", "main")]
        if not prs:
            return []
        where = f"clones/{repo}.git"
        base = fetch(repo, where, [p["number"] for p in prs], bare=True)
        out = []
        for p in prs:
            n = p["number"]
            commit, files = merged(where, base, n)
            same = bool(commit) and not git(where, "diff", "--name-only", base, commit or "").stdout.strip()
            behind = git(where, "rev-list", "--count", f"refs/pr/{n}..{base}").stdout.strip()
            out.append(
                {
                    "repo": repo,
                    "n": n,
                    "title": p["title"],
                    "author": (p["user"] or {}).get("login", "ghost"),
                    "opened": p["created_at"][:10],
                    "draft": p["draft"],
                    "head": p["head"]["sha"],
                    "master": base,
                    "behind": int(behind or 0),
                    "state": "conflict" if not commit else "nothing left" if same else "fits",
                    "conflicts": files,
                }
            )
        out.sort(key=lambda x: x["n"])
        # Which can go in one after another, smallest first?
        size = {p["number"]: len(git(where, "diff", f"refs/base...refs/pr/{p['number']}").stdout) for p in prs}
        tip, place = base, 0
        for x in sorted((x for x in out if x["state"] == "fits" and not x["draft"]), key=lambda x: size[x["n"]]):
            commit, _ = merged(where, tip, x["n"])
            if commit:
                tip, place = commit, place + 1
                x["order"] = place
        return out

    with ThreadPoolExecutor(6) as ex:
        prs = [x for group in ex.map(one, repos) for x in group]
    Path("plan.json").write_text(json.dumps({"when": now(), "repos": repos, "prs": prs}, indent=1))
    jobs = []
    for repo, p in PROJECTS.items():
        ns = [x["n"] for x in prs if x["repo"] == repo and x["state"] == "fits"]
        count = -(-len(ns) // p["chunk"])
        jobs += [job(repo, "run", o, ns[i::count], i + 1) for o in p["on"] for i in range(count)]
        ns = [x["n"] for x in sorted((x for x in prs if x["repo"] == repo and "order" in x), key=lambda x: x["order"])]
        if len(ns) > 1:
            jobs += [job(repo, "stack", o, ns, "stack") for o in ([LINUX, MAC] if p.get("mac") else [LINUX])]
    tell(jobs)
    print(f"{len(prs)} open, {sum(x['state'] == 'fits' for x in prs)} fit today's master, {len(jobs)} jobs")


def job(repo: str, what: str, osname: str, numbers: list, part: int | str) -> dict:
    p = PROJECTS[repo]
    return {
        "repo": repo,
        "what": what,
        "os": osname,
        "prs": ",".join(map(str, numbers)),
        "part": part,
        "apt": p.get("apt", "") if osname == LINUX else "",
        "python": p.get("python", "3.9"),
        "poetry": "poetry" in p["install"],
        "node": p.get("node", ""),
        "java": bool(p.get("ndk")),
    }


def tell(jobs: list[dict]) -> None:
    if out := os.environ.get("GITHUB_OUTPUT"):
        with open(out, "a") as f:
            f.write("jobs=" + json.dumps(jobs) + "\n")


def batch(spec: str) -> None:
    jobs = []
    for part in filter(None, re.split(r"[;\s]+", spec)):
        repo, _, ns = part.partition("=")
        if repo not in PROJECTS:
            print(f"::warning::{repo} has no tests this can run, left out")
            continue
        p = PROJECTS[repo]
        on = p["on"] + ([MAC] if p.get("mac") else [])
        jobs += [job(repo, "stack", o, ns.split(","), "batch") for o in on]
    tell(jobs)
    print(len(jobs), "jobs")


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes")


def uncoloured(out: str) -> str:
    return re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", out)


def failures(out: str) -> list[str]:
    plain = uncoloured(out)
    found = {m.strip() for p in FAILED for m in re.findall(p, plain, re.M)}
    return sorted(x for x in found if not x.startswith(("error: test failed", "error: 1 target", "error: could not")))


BUSY = re.compile(
    r"status code (?:429|50[0234])|Too Many Requests|Temporary failure in name resolution|Connection (?:reset|timed out)"
)


def passed(out: str) -> int:
    plain = uncoloured(out)
    return sum(int(next(g for g in m.groups() if g)) for m in COUNT.finditer(plain))


def stack(repo, osname, where, base, numbers, test, master) -> None:
    """Merge them all, in this order. Where something breaks, find the one it starts with and go on without it."""
    tip, kept, out, rest = base, [], [], list(numbers)
    count = lambda res: {name: c.get("passed", 0) for name, c in res["checks"].items()}  # noqa: E731
    ran: dict = {"master": count(master)}

    def save() -> None:
        unfit = [n for n in numbers if n not in kept and n not in rest and n not in [o["n"] for o in out]]
        got = {"repo": repo, "os": osname, "n": "stack", "kept": kept, "out": out, "unfit": unfit, "tests": ran}
        Path("result.json").write_text(json.dumps([got]))

    def pile(ns: list[int]) -> tuple[str, list[int]]:
        at, inn = tip, []
        for n in ns:
            commit, _ = merged(where, at, n)
            if commit:
                at, inn = commit, [*inn, n]
        return at, inn

    def broken(ns: list[int]) -> list[str]:
        at, _ = pile(ns)
        changed = git(where, "diff", "--name-only", base, at).stdout.split("\n")
        res = test(f"stack-{len(kept) + len(ns)}-{ns[-1]}", at, changed)
        bad = breaks(master, res)
        if not bad:
            ran["all"] = count(res)
        print(f"{len(kept)} + {len(ns)} up to {ns[-1]}:", "ok" if not bad else "BREAKS " + "; ".join(bad)[:500],
              "| tests passed:", count(res), "| on master:", ran["master"], flush=True)
        return bad

    while rest:
        why = broken(rest)
        if not why:
            kept += pile(rest)[1]
            rest = []
            break
        good, bad = 0, len(rest)
        while bad - good > 1:
            half = (good + bad) // 2
            if found := broken(rest[:half]):
                bad, why = half, found
            else:
                good = half
        out.append({"n": rest[bad - 1], "breaks": why})
        if good:
            tip, inn = pile(rest[:good])
            kept += inn
        rest = rest[bad:]
        save()
    save()


def run(repo: str, osname: str, numbers: list[int], together: bool = False) -> None:
    p, where = PROJECTS[repo], "work"
    if repo == "aw-android":
        init = Path.home() / ".gradle/init.d/mirror.gradle"
        init.parent.mkdir(parents=True, exist_ok=True)
        init.write_text(MIRROR)
    base = fetch(repo, where, numbers)
    env, installed = p.get("env", {}), None
    results: list[dict] = []
    Path("logs").mkdir(exist_ok=True)

    def test(label: str, commit: str, changed: list[str]) -> dict:
        nonlocal installed
        t = time.time()
        git(where, "checkout", "-q", "-f", commit)
        if p.get("submodules"):
            sh("git submodule sync -q --recursive; git submodule update -q --init --recursive --force", where)
        want = tuple(sorted(f for f in changed if re.search(p.get("deps", r"(poetry\.lock|pyproject\.toml)$"), f)))
        res: dict = {"repo": repo, "os": osname, "n": label, "checks": {}}
        if installed is None or installed != want:
            rc, out = sh(p["install"], where, env)
            Path(f"logs/{label}-install.log").write_text(out, encoding="utf-8")
            installed = want
            if rc:
                res["checks"]["install"] = {"ok": False, "failed": out.strip().split("\n")[-3:]}
        for name, cmd in p["checks"].items():
            rc, out = sh(cmd, where, env)
            for wait in (45, 120):  # a package server that is busy says nothing about the pull request
                if not (rc and BUSY.search(out)):
                    break
                time.sleep(wait)
                rc, out = sh(cmd, where, env)
            # not after a hang (124): once more would cost another 25 minutes
            if rc not in (0, 124) and label != "master" and set(failures(out)) - set(master["checks"][name]["failed"]):
                rc2, out2 = sh(cmd, where, env)  # once more: some tests depend on luck
                if rc2 == 0 or len(failures(out2)) < len(failures(out)):
                    rc, out = rc2, out2
                    res["flaky"] = True
            Path(f"logs/{label}-{name}.log").write_text(out[-400_000:], encoding="utf-8")
            res["checks"][name] = {"ok": rc == 0, "passed": passed(out), "failed": failures(out)[:40]}
            if rc and not res["checks"][name]["failed"]:
                res["checks"][name]["tail"] = [x.strip() for x in uncoloured(out).strip().split("\n") if x.strip()][-6:]
        res["seconds"] = round(time.time() - t)
        return res

    master = test("master", base, [])
    if not works(master):
        # Nothing to compare with. Better no answer than "passes" for something that never ran.
        print(json.dumps(master["checks"], indent=1))
        sys.exit(f"{repo} on {osname}: the tests don't run on master itself")
    if together:
        stack(repo, osname, where, base, numbers, test, master)
        return
    results.append(master)
    print("master", json.dumps(master["checks"])[:900], flush=True)
    for n in numbers:
        commit, files = merged(where, base, n)
        if not commit:
            results.append({"repo": repo, "os": osname, "n": n, "conflicts": files})
            continue
        changed = git(where, "diff", "--name-only", base, commit).stdout.split("\n")
        res = test(str(n), commit, changed)
        res["n"] = n
        res["breaks"] = breaks(master, res)
        results.append(res)
        print(n, "ok" if not res["breaks"] else "BREAKS " + "; ".join(res["breaks"])[:600], f"{res['seconds']} s", flush=True)
        Path("result.json").write_text(json.dumps(results, indent=1))
    Path("result.json").write_text(json.dumps(results, indent=1))


def works(master: dict) -> bool:
    checks = master["checks"]
    return "install" not in checks and all(c["ok"] or c["passed"] or c["failed"] for c in checks.values())


def breaks(master: dict, res: dict) -> list[str]:
    """What fails with the pull request and not without it."""
    out = []
    for name, c in res["checks"].items():
        m = master["checks"].get(name, {"ok": True, "failed": []})
        new = [f for f in c["failed"] if f not in m["failed"]]
        if new:
            out += [f"{name}: {f}" for f in new]
        elif not c["ok"] and m["ok"]:
            out.append(f"{name}: " + " | ".join(c.get("tail", ["fails"]))[-300:])
    return out


def report_batch(folder: str) -> None:
    out = ["| Repo | On | Go in together | Fall out |", "|---|---|---|---|"]
    for f in sorted(Path(folder).glob("**/result.json")):
        for r in json.loads(f.read_text()):
            fell = "; ".join(
                [f"{o['n']} ({', '.join(o['breaks'][:2])[:200]})" for o in r["out"]]
                + [f"{n} (conflicts with master or one before it)" for n in r.get("unfit", [])]
            )
            fell = fell or "none"
            out.append(
                f"| {r['repo']} | {NAMES[r['os'].split('-')[0]]} | {len(r['kept'])}: {', '.join(map(str, r['kept']))} | {fell} |"
            )
    print("\n".join(out))


def report(folder: str) -> None:
    plan_ = json.loads(Path("plan.json").read_text())
    got: dict[tuple[str, int], list[dict]] = defaultdict(list)
    master_red: dict[tuple[str, str], list[str]] = {}
    stacks: dict[str, list[dict]] = defaultdict(list)
    for f in sorted(Path(folder).glob("**/result.json")):
        for r in json.loads(f.read_text()):
            if r["n"] == "master":
                bad = [f"{k}: {', '.join(c['failed'][:3]) or 'fails'}" for k, c in r["checks"].items() if not c["ok"]]
                if bad:
                    master_red[(r["repo"], r["os"])] = bad
            elif r["n"] == "stack":
                stacks[r["repo"]].append(r)
            else:
                got[(r["repo"], r["n"])].append(r)
    for x in plan_["prs"]:
        rs = got.get((x["repo"], x["n"]), [])
        x["tested_on"] = sorted({r["os"].split("-")[0] for r in rs if "checks" in r})
        x["breaks"] = {r["os"].split("-")[0]: r["breaks"] for r in rs if r.get("breaks")}
        x["passed"] = max((c.get("passed", 0) for r in rs for c in r.get("checks", {}).values()), default=0)
        x["when"] = plan_["when"]
        x["not_with_others"] = {}
        for st in sorted(stacks.get(x["repo"], []), key=lambda st: st["os"] == LINUX):
            # On macOS a pull request only runs in the pile: what falls out there may also fail alone.
            if why := next((o["breaks"] for o in st["out"] if o["n"] == x["n"]), None):
                x["not_with_others"][st["os"].split("-")[0]] = why
            if st["os"] == LINUX:  # the order that was really tested together
                x["order"] = st["kept"].index(x["n"]) + 1 if x["n"] in st["kept"] else None
    plan_["master_red"] = {f"{a} on {b}": v for (a, b), v in master_red.items()}
    if Path("results.json").exists():  # a check of a few repos keeps the results of the others
        old = json.loads(Path("results.json").read_text())
        plan_["prs"] += [x for x in old["prs"] if x["repo"] not in plan_["repos"]]
        plan_["prs"].sort(key=lambda x: (x["repo"], x["n"]))
        keep = {k: v for k, v in old["master_red"].items() if k.split(" on ")[0] not in plan_["repos"]}
        plan_["master_red"] = {**keep, **plan_["master_red"]}
    Path("results.json").write_text(json.dumps(plan_, indent=1))
    Path("RESULTS.md").write_text(table(plan_))


def table(d: dict) -> str:
    prs = d["prs"]
    names = NAMES
    ok = [x for x in prs if x["state"] == "fits" and x["tested_on"] and not x["breaks"]]
    bad = [x for x in prs if x["breaks"]]
    con = [x for x in prs if x["state"] == "conflict"]
    link = lambda x: f"[{x['repo']} {x['n']}](https://github.com/{ORG}/{x['repo']}/pull/{x['n']})"  # noqa: E731
    clean = lambda s: s.replace("|", "\\|").replace("@", "").replace("\n", " ")  # noqa: E731
    out = [
        "# ActivityWatch: which open pull requests work on today's master?\n",
        f"Checked {d['when'][:16].replace('T', ' ')} UTC. {len(prs)} open: **{len(ok)} fit and pass**, "
        f"**{len(bad)} break something**, {len(con)} conflict, "
        f"{len(prs) - len(ok) - len(bad) - len(con)} not tested.\n",
        "\"Pass\" means: merged into master, the project's own tests fail nowhere they don't fail on master too. "
        "It says nothing about whether the change is wanted.\n",
    ]
    if d["master_red"]:
        out.append(
            "Master itself fails: " + "; ".join(f"{k} ({clean(', '.join(v))[:160]})" for k, v in d["master_red"].items()) + "\n"
        )
    out += ["## Break something\n", "| Pull request | Title | Where | What fails |", "|---|---|---|---|"]
    for x in bad:
        what = sorted({b for v in x["breaks"].values() for b in v})
        more = f" and {len(what) - 2} more" if len(what) > 2 else ""
        out.append(
            f"| {link(x)} | {clean(x['title'])[:80]} | {', '.join(names[o] for o in x['breaks'])} | {clean('; '.join(what[:2]))[:260]}{more} |"
        )
    odd = [x for x in ok if x.get("not_with_others")]
    if odd:
        out += [
            "\n## Pass alone, but break together with others that pass\n",
            "These need a change once the ones listed for the same repo further down are in.\n",
            "| Pull request | Title | Where | What fails |",
            "|---|---|---|---|",
        ]
        for x in odd:
            what = sorted({b for v in x["not_with_others"].values() for b in v})
            out.append(
                f"| {link(x)} | {clean(x['title'])[:80]} | {', '.join(names[o] for o in x['not_with_others'])} "
                f"| {clean('; '.join(what[:2]))[:300]} |"
            )
    out += [
        "\n## Fit and pass\n",
        "In an order in which they go in one after another: the numbered ones were also tested together. "
        "A dash means that it collides with one of them, so it needs an update once that one is in.\n",
        "| Order | Pull request | Title | Behind | Tested on |",
        "|---:|---|---|---:|---|",
    ]
    for x in sorted(ok, key=lambda x: (x["repo"], x.get("order") or 999, x["n"])):
        out.append(
            f"| {x.get('order') or '–'} | {link(x)} | {clean(x['title'])[:90]}{' (draft)' if x['draft'] else ''} | {x['behind']} | {', '.join(names[o] for o in x['tested_on'])} |"
        )
    out += ["\n## Conflict with master\n", "| Pull request | Title | Files |", "|---|---|---|"]
    out += [f"| {link(x)} | {clean(x['title'])[:90]} | {clean(', '.join(x['conflicts'][:4]))[:160]} |" for x in con]
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    what, *rest = sys.argv[1:] or [""]
    if what == "plan":
        plan({r for a in rest for r in a.split(",") if r})
    elif what == "batch" and len(rest) == 1:
        batch(rest[0])
    elif what in ("run", "stack") and len(rest) == 3:
        run(rest[0], rest[1], read_numbers(rest[2]), what == "stack")
    elif what == "report" and len(rest) == 1:
        report(rest[0]) if Path("plan.json").exists() else report_batch(rest[0])
    else:
        sys.exit(__doc__)
