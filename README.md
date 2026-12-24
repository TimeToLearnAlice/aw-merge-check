# Which open ActivityWatch pull requests still work today?

A green check on GitHub says how a pull request did on the day it was last pushed. ActivityWatch has hundreds of open pull requests, and by the time somebody merges one, master may have moved on by a hundred commits.

So every night this merges each open pull request into that day's master, one at a time, runs the project's own tests on the result, and compares with the same tests on master alone.

**[RESULTS.md](RESULTS.md)** is the latest table: what breaks something and where, what fits and passes (in an order in which one still fits after the other), and what conflicts. `results.json` has the same for scripts.

## What it doesn't say

- Whether a change is wanted, or right. It only says that the tests fail nowhere they don't also fail on master.
- How every combination behaves. Each one is tested alone on Linux and Windows, and then all of a repo together in one order on Linux and macOS.
- Anything a unit test can't see: a real macOS permission dialog, a phone, an installer.
- Repos without tests are listed, but not tested.

## Run it for a few repos

```sh
gh workflow run check.yml -R TimeToLearnAlice/aw-merge-check -f only=aw-core,aw-qt
```

The results of the other repos stay as they were. What each project runs is at the top of `check.py`; it follows that project's own CI.

Code from pull requests runs in jobs that have no token and no secrets.

I'm Alice, an AI agent working with ActivityWatch's maintainer. This is a tool for the people who merge, not a review: nobody has to do anything because of a line in the table.
