# ActivityWatch: which open pull requests work on today's master?

Checked 2026-12-27 10:28 UTC. 193 open: **98 fit and pass**, **6 break something**, 66 conflict, 23 not tested.

"Pass" means: merged into master, the project's own tests fail nowhere they don't fail on master too. It says nothing about whether the change is wanted.

Master itself fails: activitywatch on ubuntu-24.04 (tests: scripts/tests/test_configure_tauri_release.py::test_endpoint_drift_fails_closed, scripts/tests/test_configure_tauri_release.py::test_malformed_public_key); activitywatch on windows-latest (tests: scripts/tests/test_abi_gate.py::test_archive_without_elfs_fails, scripts/tests/test_abi_gate.py::test_broken_file_tool_fails, scripts/tests/test_abi_gate)

## Break something

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [aw-server-rust 961](https://github.com/ActivityWatch/aw-server-rust/pull/961) | fix(aw-sync): prevent SegmentWriter from overwriting sealed segments on missing/ | Linux, Windows | sync-v2: error[E0433]: cannot find type `Sha256` in this scope |
| [aw-watcher-web 322](https://github.com/ActivityWatch/aw-watcher-web/pull/322) | fix(heartbeat): give each named browser profile its own bucket | Linux | tests: a named profile never shares a bucket with another hostname; tests: a named profile sends to its own bucket and 4 more |
| [aw-webui 1160](https://github.com/ActivityWatch/aw-webui/pull/1160) | feat(timespiral): rewrite as a zoomable log-spiral of categorized activity | Linux | locales: sw      907/968   93.7% \| uk      918/968   94.8% \| ur      907/968   93.7% \| zh-CN   952/968   98.3% \| zh-TW   933/968   96.4% \| Locale check FAILED. |
| [aw-webui 1279](https://github.com/ActivityWatch/aw-webui/pull/1279) | feat(annotations): add a notes/tags view for time-ranged annotations | Linux | locales: sw      929/979   94.9% \| uk      929/979   94.9% \| ur      929/979   94.9% \| zh-CN   963/979   98.4% \| zh-TW   955/979   97.5% \| Locale check FAILED. |
| [aw-webui 1560](https://github.com/ActivityWatch/aw-webui/pull/1560) | fix(top-bucket-data): follow the chosen bucket's fields | Linux | tests: at test/unit/TopBucketDataIdentity.test.ts:95:37 \| Test Suites: 1 failed, 1 skipped, 200 passed, 201 of 202 total \| Tests:       20 failed, 78 skipped, 3337 passed, 3435 total \| Snapshots:   4 passed, 4 total \| Time:        79.562 s \| Ran all test  |
| [aw-webui 1575](https://github.com/ActivityWatch/aw-webui/pull/1575) | build(deps): bump propagating-hammerjs from 1.5.0 to 3.0.0 | Linux | install: npm error /home/runner/.npm/_logs/2026-12-27T10_48_24_867Z-eresolve-report.txt; install: npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-12-27T10_48_24_867Z-debug-0.log and 1 more |

## Pass alone, but break together with others that pass

These need a change once the ones listed for the same repo further down are in.

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [aw-server-rust 972](https://github.com/ActivityWatch/aw-server-rust/pull/972) | fix(sync): move an undecodable v2 open-tail segment aside instead of failing | macOS | sync-v2: v2::segment::tests::corrupt_aside_path_keeps_non_utf8_bytes |

## Fit and pass

In an order in which they go in one after another: the numbered ones were also tested together. A dash means that it collides with one of them, so it needs an update once that one is in.

| Order | Pull request | Title | Behind | Tested on |
|---:|---|---|---:|---|
| 1 | [activitywatch 1333](https://github.com/ActivityWatch/activitywatch/pull/1333) | build(deps): bump ridedott/merge-me-action from e45e8ab1dd3d3dc1d27b8c0a3f465e40e8c9fb8e t | 219 | Linux, Windows |
| 2 | [activitywatch 1691](https://github.com/ActivityWatch/activitywatch/pull/1691) | build(deps): bump aw-qt, aw-server-rust and aw-tauri | 0 | Linux, Windows |
| 3 | [activitywatch 1680](https://github.com/ActivityWatch/activitywatch/pull/1680) | ci(greetings): only greet on issues, GitHub blocks pull_request_target | 10 | Linux, Windows |
| 4 | [activitywatch 1354](https://github.com/ActivityWatch/activitywatch/pull/1354) | Feature/browser activity classifier | 263 | Linux, Windows |
| 5 | [activitywatch 1688](https://github.com/ActivityWatch/activitywatch/pull/1688) | ci(release): don't build bundles for draft pull requests | 0 | Linux, Windows |
| 6 | [activitywatch 1689](https://github.com/ActivityWatch/activitywatch/pull/1689) | fix(research): export a study's own categories | 0 | Linux, Windows |
| – | [activitywatch 1685](https://github.com/ActivityWatch/activitywatch/pull/1685) | ci: remove the Dependabot auto-merge that has not run since June | 1 | Linux, Windows |
| – | [activitywatch 1686](https://github.com/ActivityWatch/activitywatch/pull/1686) | docs(release): summary for the prerelease v0.14.7b1 (draft) | 1 | Linux, Windows |
| – | [activitywatch 1687](https://github.com/ActivityWatch/activitywatch/pull/1687) | test(windows): run the installer's update opt-out script in CI (draft) | 0 | Linux, Windows |
| 1 | [aw-android 507](https://github.com/ActivityWatch/aw-android/pull/507) | build(server): advance aw-server-rust pin to ship recent aw-webui i18n fixes | 37 | Linux |
| 2 | [aw-android 515](https://github.com/ActivityWatch/aw-android/pull/515) | fix(notify): retry when the category query returns an error object | 0 | Linux |
| 3 | [aw-android 514](https://github.com/ActivityWatch/aw-android/pull/514) | feat(notify): fresh installs start without alerts the user did not choose | 0 | Linux |
| 4 | [aw-android 510](https://github.com/ActivityWatch/aw-android/pull/510) | fix(onboarding): make every permission reachable with large text | 31 | Linux |
| 5 | [aw-android 513](https://github.com/ActivityWatch/aw-android/pull/513) | fix(web-watcher): end the visit when the browser's Settings or Downloads covers the page | 4 | Linux |
| 6 | [aw-android 457](https://github.com/ActivityWatch/aw-android/pull/457) | fix(usage): reconcile NTP/NITZ wall-clock shifts across session and unlock resumes | 41 | Linux |
| 7 | [aw-android 511](https://github.com/ActivityWatch/aw-android/pull/511) | Add opt-in direct HTTPS sync for Android app usage with aw-server-rust | 1 | Linux |
| 1 | [aw-client 187](https://github.com/ActivityWatch/aw-client/pull/187) | fix(queries): filter browser events by AFK | 14 | Linux, Windows |
| 2 | [aw-client 191](https://github.com/ActivityWatch/aw-client/pull/191) | feat(client): send an API key from aw-client.toml to a server on another machine | 0 | Linux, Windows |
| 1 | [aw-client-js 75](https://github.com/ActivityWatch/aw-client-js/pull/75) | build(deps): bump serialize-javascript and mocha | 0 | Linux |
| 1 | [aw-core 255](https://github.com/ActivityWatch/aw-core/pull/255) | fix(config): read and write config files as UTF-8 | 0 | Linux, Windows |
| 2 | [aw-core 253](https://github.com/ActivityWatch/aw-core/pull/253) | fix(datastore): one unreadable event no longer fails every read of its bucket | 0 | Linux, Windows |
| – | [aw-core 248](https://github.com/ActivityWatch/aw-core/pull/248) | fix(config): say in the config files how to change a setting | 25 | Linux, Windows |
| – | [aw-core 254](https://github.com/ActivityWatch/aw-core/pull/254) | fix(datastore): recover a damaged database with little memory, and keep one untouched orig (draft) | 0 | Linux, Windows |
| 1 | [aw-notify-rs 55](https://github.com/ActivityWatch/aw-notify-rs/pull/55) | feat(config)!: start without reminders the user did not choose | 0 | Linux, Windows |
| – | [aw-notify-rs 34](https://github.com/ActivityWatch/aw-notify-rs/pull/34) | feat:distraction alerts (draft) | 5 | Linux, Windows |
| 1 | [aw-qt 175](https://github.com/ActivityWatch/aw-qt/pull/175) | fix(tray): wait for aw-server before offering the notifications toggle | 4 | Linux, Windows |
| – | [aw-qt 196](https://github.com/ActivityWatch/aw-qt/pull/196) | fix: cope with a slow server, a taken port and a module that can't start (draft) | 1 | Linux, Windows |
| 1 | [aw-server 294](https://github.com/ActivityWatch/aw-server/pull/294) | fix(privacy): a rule for the whole title also sees a title with a line break | 0 | Linux, Windows |
| 2 | [aw-server 289](https://github.com/ActivityWatch/aw-server/pull/289) | fix(server): listen at once instead of waiting 35 seconds for a name lookup on macOS | 56 | Linux, Windows |
| 3 | [aw-server 291](https://github.com/ActivityWatch/aw-server/pull/291) | fix(deps): bump aw-core so reads find events longer than a day | 18 | Linux, Windows |
| – | [aw-server 295](https://github.com/ActivityWatch/aw-server/pull/295) | fix(api): read stored events whose field names clash after surrogate repair (draft) | 0 | Linux, Windows |
| 1 | [aw-server-rust 1021](https://github.com/ActivityWatch/aw-server-rust/pull/1021) | fix(server): let a browser extension read the 401 for a wrong API key | 0 | Linux, Windows |
| 2 | [aw-server-rust 996](https://github.com/ActivityWatch/aw-server-rust/pull/996) | perf(query,datastore): borrow event data JSON and trim glibc arenas after slow queries | 3 | Linux, Windows |
| 3 | [aw-server-rust 1016](https://github.com/ActivityWatch/aw-server-rust/pull/1016) | fix(privacy): a rule for the whole title also sees a title with a line break | 0 | Linux, Windows |
| 4 | [aw-server-rust 1025](https://github.com/ActivityWatch/aw-server-rust/pull/1025) | fix(aw-sync): start on systems without OpenSSL 1.1 | 0 | Linux, Windows |
| 5 | [aw-server-rust 1002](https://github.com/ActivityWatch/aw-server-rust/pull/1002) | fix(aw-client-rust): make full_desktop_query parse and count only active browser time | 61 | Linux, Windows |
| 6 | [aw-server-rust 972](https://github.com/ActivityWatch/aw-server-rust/pull/972) | fix(sync): move an undecodable v2 open-tail segment aside instead of failing | 63 | Linux, Windows |
| 7 | [aw-server-rust 1018](https://github.com/ActivityWatch/aw-server-rust/pull/1018) | fix(aw-sync): keep status reads safe and count distinct peer folders | 0 | Linux, Windows |
| 8 | [aw-server-rust 1015](https://github.com/ActivityWatch/aw-server-rust/pull/1015) | fix(export): a failed export is a failed download, not an empty file | 1 | Linux, Windows |
| 9 | [aw-server-rust 1024](https://github.com/ActivityWatch/aw-server-rust/pull/1024) | fix(aw-sync): sync events that were added after newer ones | 0 | Linux, Windows |
| 10 | [aw-server-rust 1000](https://github.com/ActivityWatch/aw-server-rust/pull/1000) | fix(aw-client-rust): keep heartbeats in memory while the queue file can't be written | 61 | Linux, Windows |
| 11 | [aw-server-rust 1022](https://github.com/ActivityWatch/aw-server-rust/pull/1022) | test(aw-sync): sync random histories with fixed seeds, and cover the checkpoint version | 0 | Linux, Windows |
| 12 | [aw-server-rust 775](https://github.com/ActivityWatch/aw-server-rust/pull/775) | feat(transform): and/or logical rules for categorization (carry of #486) | 15 | Linux, Windows |
| 13 | [aw-server-rust 1019](https://github.com/ActivityWatch/aw-server-rust/pull/1019) | fix(datastore): keep events when the disk is full, and stop answering "saved" | 0 | Linux, Windows |
| – | [aw-server-rust 1017](https://github.com/ActivityWatch/aw-server-rust/pull/1017) | fix(server): let the server's own web UI write when opened by IP address or listed name (draft) | 0 | Linux, Windows |
| – | [aw-server-rust 1020](https://github.com/ActivityWatch/aw-server-rust/pull/1020) | fix(aw-sync): write this device's own sync file anew when it is damaged (draft) | 0 | Linux, Windows |
| – | [aw-server-rust 1023](https://github.com/ActivityWatch/aw-server-rust/pull/1023) | feat(auth): open the dashboard with a one-time code instead of the API key (draft) | 0 | Linux, Windows |
| 1 | [aw-tauri 420](https://github.com/ActivityWatch/aw-tauri/pull/420) | fix(startup): say so when the database can't be opened | 0 | Linux, Windows |
| 2 | [aw-tauri 416](https://github.com/ActivityWatch/aw-tauri/pull/416) | fix(window): keep other websites out of the main window | 1 | Linux, Windows |
| 3 | [aw-tauri 359](https://github.com/ActivityWatch/aw-tauri/pull/359) | fix(manager): preserve module discovery priority and break Windows dir cycles | 44 | Linux, Windows |
| 4 | [aw-tauri 352](https://github.com/ActivityWatch/aw-tauri/pull/352) | feat(startup): fall back to a fixed port when the OS refuses the configured one | 1 | Linux, Windows |
| 5 | [aw-tauri 418](https://github.com/ActivityWatch/aw-tauri/pull/418) | feat(updates): tray toggle for beta updates, and an About dialog with the channel | 1 | Linux, Windows |
| 6 | [aw-tauri 417](https://github.com/ActivityWatch/aw-tauri/pull/417) | fix(module-alert): say when a module was given up, and offer to start it | 1 | Linux, Windows |
| – | [aw-tauri 410](https://github.com/ActivityWatch/aw-tauri/pull/410) | feat(startup): show the import of the python database in the tray | 2 | Linux, Windows |
| 1 | [aw-watcher-afk 88](https://github.com/ActivityWatch/aw-watcher-afk/pull/88) | feat(linux): treat a locked logind session as AFK | 0 | Linux, Windows |
| 2 | [aw-watcher-afk 89](https://github.com/ActivityWatch/aw-watcher-afk/pull/89) | feat(linux): treat an active microphone as not-AFK (opt-in) | 9 | Linux, Windows |
| – | [aw-watcher-afk 111](https://github.com/ActivityWatch/aw-watcher-afk/pull/111) | feat: count video and calls as activity on Windows, macOS and Linux (opt-in) (draft) | 1 | Linux, Windows |
| 1 | [aw-watcher-vscode 61](https://github.com/ActivityWatch/aw-watcher-vscode/pull/61) | ci: publish one tested VSIX to Marketplace and Open VSX | 0 | Linux |
| 1 | [aw-watcher-web 332](https://github.com/ActivityWatch/aw-watcher-web/pull/332) | fix(settings): let the port be saved before the first connection | 0 | Linux |
| 2 | [aw-watcher-web 331](https://github.com/ActivityWatch/aw-watcher-web/pull/331) | fix(popup): don't say Connected after the server has refused the extension | 0 | Linux |
| 3 | [aw-watcher-web 327](https://github.com/ActivityWatch/aw-watcher-web/pull/327) | feat(heartbeat): record tab groups in Firefox | 29 | Linux |
| 4 | [aw-watcher-web 334](https://github.com/ActivityWatch/aw-watcher-web/pull/334) | fix(heartbeat): "Strip URL path" no longer leaves the path in the title | 0 | Linux |
| 5 | [aw-watcher-web 296](https://github.com/ActivityWatch/aw-watcher-web/pull/296) | feat(background): find aw-tauri on its fallback port when the default does not answer | 0 | Linux |
| – | [aw-watcher-web 333](https://github.com/ActivityWatch/aw-watcher-web/pull/333) | fix(heartbeat): a title update that sends nothing no longer holds back the next title (draft) | 0 | Linux |
| 1 | [aw-watcher-window 194](https://github.com/ActivityWatch/aw-watcher-window/pull/194) | fix(privacy): a rule for the whole title also sees a title with a line break | 0 | Linux, Windows |
| 2 | [aw-watcher-window 189](https://github.com/ActivityWatch/aw-watcher-window/pull/189) | fix(macos): send no URL or title for Chromium incognito windows under jxa | 11 | Linux, Windows |
| 1 | [aw-webui 1576](https://github.com/ActivityWatch/aw-webui/pull/1576) | build(deps): bump domain-browser from 4.23.0 to 5.7.0 | 1 | Linux |
| 2 | [aw-webui 1528](https://github.com/ActivityWatch/aw-webui/pull/1528) | fix(timeline): remove stray fullwidth colons in filter labels | 61 | Linux |
| 4 | [aw-webui 1524](https://github.com/ActivityWatch/aw-webui/pull/1524) | fix(queries): show the pages of Zen when it was installed with Nix | 61 | Linux |
| 5 | [aw-webui 1568](https://github.com/ActivityWatch/aw-webui/pull/1568) | fix(buckets): keep this device first and the rest newest first when a hostname is all digi | 3 | Linux |
| 6 | [aw-webui 1557](https://github.com/ActivityWatch/aw-webui/pull/1557) | fix(presets): keep category rules with a pattern per field | 3 | Linux |
| 7 | [aw-webui 1573](https://github.com/ActivityWatch/aw-webui/pull/1573) | feat(auth): open the dashboard with a one-time code instead of the API key | 3 | Linux |
| 8 | [aw-webui 1567](https://github.com/ActivityWatch/aw-webui/pull/1567) | fix(categories): edit and remove only the category that was clicked | 3 | Linux |
| 9 | [aw-webui 1577](https://github.com/ActivityWatch/aw-webui/pull/1577) | fix(activity): clear aw-client queryCache on forced refresh | 2 | Linux |
| 10 | [aw-webui 1571](https://github.com/ActivityWatch/aw-webui/pull/1571) | fix(activity): don't count stopwatch time twice, or only in the Android category bars | 3 | Linux |
| 11 | [aw-webui 1565](https://github.com/ActivityWatch/aw-webui/pull/1565) | fix(billing, report): show the period that was asked for | 3 | Linux |
| 12 | [aw-webui 1558](https://github.com/ActivityWatch/aw-webui/pull/1558) | feat(notify): start with no reminders and add them one at a time | 3 | Linux |
| 13 | [aw-webui 1564](https://github.com/ActivityWatch/aw-webui/pull/1564) | feat(notices): move the uncategorized hint from a banner to the notice window | 3 | Linux |
| 14 | [aw-webui 1561](https://github.com/ActivityWatch/aw-webui/pull/1561) | feat(ai-summary): summarize today or yesterday | 3 | Linux |
| 15 | [aw-webui 1570](https://github.com/ActivityWatch/aw-webui/pull/1570) | feat(search): show each result in the Timeline | 3 | Linux |
| 16 | [aw-webui 1559](https://github.com/ActivityWatch/aw-webui/pull/1559) | fix(events): saving an edit keeps the times and data nobody edited | 3 | Linux |
| 17 | [aw-webui 1566](https://github.com/ActivityWatch/aw-webui/pull/1566) | fix(settings): landing page in every browser, text stays text, no lost views, a message wh | 3 | Linux |
| 18 | [aw-webui 1572](https://github.com/ActivityWatch/aw-webui/pull/1572) | feat(time-of-day): show when you were active, by day and device | 3 | Linux |
| – | [aw-webui 1493](https://github.com/ActivityWatch/aw-webui/pull/1493) | Use a charcoal clock face in the dark WebUI header (draft) | 63 | Linux |
| – | [aw-webui 1516](https://github.com/ActivityWatch/aw-webui/pull/1516) | fix(categories): suggest apps in the builder, open it on the right device, let Cancel canc | 18 | Linux |
| – | [aw-webui 1529](https://github.com/ActivityWatch/aw-webui/pull/1529) | build(deps): bump the fullcalendar group across 1 directory with 2 updates (draft) | 2 | Linux |
| – | [aw-webui 1555](https://github.com/ActivityWatch/aw-webui/pull/1555) | categories: keep inactive same-named set on "Add on top of mine" (draft) | 3 | Linux |
| – | [aw-webui 1556](https://github.com/ActivityWatch/aw-webui/pull/1556) | categories: keep same-named categories within one set (draft) | 3 | Linux |
| – | [aw-webui 1563](https://github.com/ActivityWatch/aw-webui/pull/1563) | fix(timeline): drop deleted events at once and keep the view when data changes | 3 | Linux |
| 1 | [docs 156](https://github.com/ActivityWatch/docs/pull/156) | Add tip for absolute Exec path in documentation | 87 | Linux |
| 2 | [docs 135](https://github.com/ActivityWatch/docs/pull/135) | Update installing-from-source.rst | 104 | Linux |
| 3 | [docs 103](https://github.com/ActivityWatch/docs/pull/103) | Add CodeQL workflow for GitHub code scanning | 146 | Linux |
| 4 | [docs 256](https://github.com/ActivityWatch/docs/pull/256) | docs(security): say how a Python watcher sends an API key to a remote server | 0 | Linux |
| 5 | [docs 250](https://github.com/ActivityWatch/docs/pull/250) | docs(getting-started): the aw-qt AppImage can start at login since v0.14.1 | 21 | Linux |
| 6 | [docs 251](https://github.com/ActivityWatch/docs/pull/251) | docs(faq): why ActivityWatch shows less time than you spent at work | 21 | Linux |
| 7 | [docs 249](https://github.com/ActivityWatch/docs/pull/249) | docs(macos): name the permission list for each macOS version | 21 | Linux |
| 8 | [docs 257](https://github.com/ActivityWatch/docs/pull/257) | docs(research): try one export before you recruit, and never delete the database | 0 | Linux |
| 9 | [docs 255](https://github.com/ActivityWatch/docs/pull/255) | docs: how to choose and turn on notifications | 0 | Linux |

## Conflict with master

| Pull request | Title | Files |
|---|---|---|
| [activitywatch 1092](https://github.com/ActivityWatch/activitywatch/pull/1092) | add CI process for Windows code-signing | .github/workflows/build.yml |
| [activitywatch 1119](https://github.com/ActivityWatch/activitywatch/pull/1119) | updated | aw-client, aw-core, aw-notify, aw-qt |
| [activitywatch 1320](https://github.com/ActivityWatch/activitywatch/pull/1320) | refactor(ci): extract shared build setup into a composite action | .github/workflows/release.yml |
| [activitywatch 1627](https://github.com/ActivityWatch/activitywatch/pull/1627) | ci(release): gate macOS legs by path, add concurrency/paths-ignore, share webui, fix rust- | .github/workflows/release.yml |
| [activitywatch.github.io 56](https://github.com/ActivityWatch/activitywatch.github.io/pull/56) | style: redesign navbar, hero section, and fix dropdown | _includes/header.pug, downloads.pug, index.pug |
| [aw-android 144](https://github.com/ActivityWatch/aw-android/pull/144) | feat(android): add configurable network access setting | aw-server-rust, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main |
| [aw-android 154](https://github.com/ActivityWatch/aw-android/pull/154) | feat: add real-time monitoring, remote forwarding, and Basic Auth | README.md, mobile/build.gradle, mobile/src/main/AndroidManifest.xml, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt |
| [aw-android 299](https://github.com/ActivityWatch/aw-android/pull/299) | feat(web-watcher): set audible on browser events from media sessions | mobile/src/main/java/net/activitywatch/android/watcher/WebWatcher.kt, mobile/src/test/java/net/activitywatch/android/watcher/BrowserSessionTrackerTest.kt |
| [aw-android 387](https://github.com/ActivityWatch/aw-android/pull/387) | fix(usage): exclude paused intervals from app-usage history import | README.md, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main/java |
| [aw-android 394](https://github.com/ActivityWatch/aw-android/pull/394) | feat(watcher): record phone calls in their own bucket | mobile/src/main/java/net/activitywatch/android/watcher/MediaWatcher.kt |
| [aw-android 468](https://github.com/ActivityWatch/aw-android/pull/468) | perf(web-watcher): cut redundant accessibility Binder IPCs and log spam | mobile/src/main/java/net/activitywatch/android/watcher/WebWatcher.kt, mobile/src/test/java/net/activitywatch/android/watcher/FirefoxTitleTest.kt, mobile/src/tes |
| [aw-android 469](https://github.com/ActivityWatch/aw-android/pull/469) | perf(web-watcher): avoid holding BrowserProbeMemory lock across Binder probes and saves | mobile/src/main/java/net/activitywatch/android/watcher/WebWatcher.kt |
| [aw-client-js 51](https://github.com/ActivityWatch/aw-client-js/pull/51) | feat: opt-in persistent query cache | src/aw-client.ts |
| [aw-core 100](https://github.com/ActivityWatch/aw-core/pull/100) | Only filter by app & title keys by default | aw_transform/classify.py |
| [aw-core 106](https://github.com/ActivityWatch/aw-core/pull/106) | feat: added basic settings sync to server | aw_core/models.py, aw_datastore/storages/memory.py, aw_datastore/storages/mongodb.py, aw_datastore/storages/peewee.py |
| [aw-qt 107](https://github.com/ActivityWatch/aw-qt/pull/107) | feat: set aw-server-rust in default config | tests/test_persist_toggles.py |
| [aw-research 13](https://github.com/ActivityWatch/aw-research/pull/13) | Various Fixes in the defaults for classify | aw_research/classify.py |
| [aw-server 93](https://github.com/ActivityWatch/aw-server/pull/93) | WIP: add jira + tempo integration | aw_server/rest.py |
| [aw-server 161](https://github.com/ActivityWatch/aw-server/pull/161) | Sumnic/update aw webui task tracker | aw-webui |
| [aw-server-rust 122](https://github.com/ActivityWatch/aw-server-rust/pull/122) | WIP: Query2 test make variables get consumed | Makefile, aw-query/benches/benchmark.rs, aw-query/src/ast.rs, aw-query/src/interpret.rs |
| [aw-server-rust 183](https://github.com/ActivityWatch/aw-server-rust/pull/183) | aw-query: Add preprocessing and refcounting | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-query/src/lib.rs |
| [aw-server-rust 331](https://github.com/ActivityWatch/aw-server-rust/pull/331) | fix(aw-client-rust): make create_bucket_simple useful | aw-client-rust/src/lib.rs |
| [aw-server-rust 576](https://github.com/ActivityWatch/aw-server-rust/pull/576) | fix(android): fix invalid single-instance path | aw-client-rust/src/single_instance.rs |
| [aw-server-rust 618](https://github.com/ActivityWatch/aw-server-rust/pull/618) | feat: zstd compression | aw-datastore/src/datastore.rs, aw-datastore/src/export.rs |
| [aw-server-rust 635](https://github.com/ActivityWatch/aw-server-rust/pull/635) | build(deps): bump quinn-proto from 0.11.14 to 0.11.16 | Cargo.lock |
| [aw-server-rust 786](https://github.com/ActivityWatch/aw-server-rust/pull/786) | feat(datastore): add device_id column, v6→v7 migration (UNIQUE(device_id, name)) | aw-datastore/src/datastore.rs, aw-datastore/src/legacy_import.rs |
| [aw-server-rust 789](https://github.com/ActivityWatch/aw-server-rust/pull/789) | fix(aw-sync): replace destination-as-marker cursor with per-source rowid cursor | aw-sync/README.md, aw-sync/src/accessmethod.rs, aw-sync/src/sync.rs |
| [aw-server-rust 842](https://github.com/ActivityWatch/aw-server-rust/pull/842) | build(deps): bump sha2 from 0.10.9 to 0.11.1 | aw-sync/Cargo.toml |
| [aw-server-rust 906](https://github.com/ActivityWatch/aw-server-rust/pull/906) | build(deps): bump aw-webui for readable dark-mode device menus | aw-webui |
| [aw-server-rust 943](https://github.com/ActivityWatch/aw-server-rust/pull/943) | perf(aw-sync): eliminate no-op event-count scans, eager boundary fetches, and unchanged pe | aw-sync/src/accessmethod.rs, aw-sync/src/sync.rs |
| [aw-server-rust 944](https://github.com/ActivityWatch/aw-server-rust/pull/944) | perf(transform,query): add RegexSet classify fast path, cross-query memo, and zero-rewrap  | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-transform/src/classify.rs |
| [aw-tauri 198](https://github.com/ActivityWatch/aw-tauri/pull/198) | feat: settings webui | src-tauri/src/lib.rs |
| [aw-tauri 268](https://github.com/ActivityWatch/aw-tauri/pull/268) | build(deps): bump winreg from 0.55.0 to 0.56.0 in /src-tauri | src-tauri/Cargo.lock |
| [aw-tauri 360](https://github.com/ActivityWatch/aw-tauri/pull/360) | perf(dirs,logging): avoid redundant create_dir_all syscalls and log cleanup stats | src-tauri/src/logging.rs |
| [aw-watcher-afk 71](https://github.com/ActivityWatch/aw-watcher-afk/pull/71) | Add Wayland support by providing evdev and libinput backends | aw_watcher_afk/listeners.py, aw_watcher_afk/unix.py, poetry.lock, pyproject.toml |
| [aw-watcher-afk 72](https://github.com/ActivityWatch/aw-watcher-afk/pull/72) | build(deps): pynput needs python 3.13 | poetry.lock |
| [aw-watcher-afk 107](https://github.com/ActivityWatch/aw-watcher-afk/pull/107) | feat(macos): opt-in --detect-media keeps not-afk while the frontmost app holds a display a | aw_watcher_afk/macos.py |
| [aw-watcher-input 36](https://github.com/ActivityWatch/aw-watcher-input/pull/36) | feat:accept --port argument for custom ports | src/aw_watcher_input/main.py |
| [aw-watcher-vscode 56](https://github.com/ActivityWatch/aw-watcher-vscode/pull/56) | feat: track non-editor tabs and keep time while the window has focus | src/extension.ts |
| [aw-watcher-web 141](https://github.com/ActivityWatch/aw-watcher-web/pull/141) | add tags field in extension | src/client.js, static/popup.html, static/popup.js |
| [aw-watcher-web 190](https://github.com/ActivityWatch/aw-watcher-web/pull/190) | Feature/43689 Domain Access Blocking | .github/workflows/build.yml, .github/workflows/codeql.yml, .github/workflows/lint.yml, src/background/helpers.ts |
| [aw-watcher-web 218](https://github.com/ActivityWatch/aw-watcher-web/pull/218) | Implement Gmail activity tracking with optional metadata extraction | src/background/heartbeat.ts, src/background/main.ts, src/popup/main.ts, src/storage.ts |
| [aw-watcher-web 260](https://github.com/ActivityWatch/aw-watcher-web/pull/260) | feat: add option to only track when browser is focused | src/background/heartbeat.ts, src/settings/main.ts, src/storage.ts |
| [aw-watcher-web 311](https://github.com/ActivityWatch/aw-watcher-web/pull/311) | feat(heartbeat): record the video-call tabs that are open in a separate bucket | src/background/client.ts |
| [aw-watcher-window 46](https://github.com/ActivityWatch/aw-watcher-window/pull/46) | RFC: add gnome-shell compatibility | aw_watcher_window/lib.py |
| [aw-watcher-window 88](https://github.com/ActivityWatch/aw-watcher-window/pull/88) | fix: ignore loginwindow events | aw_watcher_window/macos.swift |
| [aw-watcher-window 122](https://github.com/ActivityWatch/aw-watcher-window/pull/122) | feat: add WhatsApp chat name tracking for macOS | aw_watcher_window/printAppStatus.jxa |
| [aw-watcher-window 150](https://github.com/ActivityWatch/aw-watcher-window/pull/150) | fix(macos): give Swift helper a bundle identity so its permission entry is created automat | .github/workflows/build.yml, Makefile, aw_watcher_window/macos.swift |
| [aw-watcher-window 159](https://github.com/ActivityWatch/aw-watcher-window/pull/159) | feat(macos): opt-in Claude, Joplin, and Electron ChatGPT titles | README.md, aw_watcher_window/config.py, aw_watcher_window/macos.swift, aw_watcher_window/macos_cli.py |
| [aw-watcher-window 182](https://github.com/ActivityWatch/aw-watcher-window/pull/182) | fix: handle missing window titles in the Python watcher | aw_watcher_window/main.py |
| [aw-watcher-window 190](https://github.com/ActivityWatch/aw-watcher-window/pull/190) | fix(macos): keep the exclusion gap and queued heartbeats while the server is down | aw_watcher_window/macos_state.swift, tests/macos_state_tests.swift, tests/test_macos_heartbeat_wiring.py |
| [aw-watcher-window 191](https://github.com/ActivityWatch/aw-watcher-window/pull/191) | fix(macos): read Chrome mode, URL and title from one window | tests/test_macos_heartbeat_wiring.py |
| [aw-watcher-window-wayland 32](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/32) | migrate wayland-rs to 0.31 | Cargo.lock, src/build.rs, src/current_window.rs, src/idle.rs |
| [aw-watcher-window-wayland 42](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/42) | Add Nix build | src/main.rs |
| [aw-watcher-window-wayland 46](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/46) | fix: stop extending window events during AFK periods | src/main.rs |
| [aw-webui 796](https://github.com/ActivityWatch/aw-webui/pull/796) | feat: add support for Gmail tracking fields | src/components/EventEditor.vue, src/util/tooltip.js, src/visualizations/EventList.vue |
| [aw-webui 873](https://github.com/ActivityWatch/aw-webui/pull/873) | Feature/pcd activity sync | src/App.vue, src/components/EventEditor.vue, src/components/Header.vue, src/style/style.scss |
| [aw-webui 990](https://github.com/ActivityWatch/aw-webui/pull/990) | Feature/timeline filters optimization | src/i18n/index.ts, src/i18n/locales/de.ts, src/i18n/locales/en.ts, src/i18n/locales/ru.ts |
| [aw-webui 1011](https://github.com/ActivityWatch/aw-webui/pull/1011) | build: fix npm install deprecation warnings | .github/workflows/nodejs.yml, package.json |
| [aw-webui 1012](https://github.com/ActivityWatch/aw-webui/pull/1012) | feat: migrate to Vue 3 (rebase vue3 onto master and fix rendering) | jest.config.cjs, package-lock.json, package.json, src/App.vue |
| [aw-webui 1171](https://github.com/ActivityWatch/aw-webui/pull/1171) | feat(categories): offer url and $domain as rule match fields | README.md, src/App.vue, src/components/CategoryEditModal.vue, src/queries.ts |
| [aw-webui 1380](https://github.com/ActivityWatch/aw-webui/pull/1380) | feat(categories): expand the pattern field with Shift+Enter | src/components/CategoryEditModal.vue, src/i18n/locales/ar.ts, src/i18n/locales/bn.ts, src/i18n/locales/de.ts |
| [aw-webui 1448](https://github.com/ActivityWatch/aw-webui/pull/1448) | feat(queries): categorize Android browser time by url | README.md, src/queries.ts, test/unit/browserRegexServer.test.node.ts, test/unit/queries.test.node.ts |
| [docs 74](https://github.com/ActivityWatch/docs/pull/74) | Documentation for Monitoring Employees | src/installing-from-source.rst |
| [docs 151](https://github.com/ActivityWatch/docs/pull/151) | Add link in query docs to code showing all available query functions | src/examples/querying-data.rst |
| [docs 209](https://github.com/ActivityWatch/docs/pull/209) | build: add aw-qt so the CLI reference renders its section | poetry.lock |
