# ActivityWatch: which open pull requests work on today's master?

Checked 2026-12-30 10:54 UTC. 204 open: **125 fit and pass**, **9 break something**, 51 conflict, 19 not tested.

"Pass" means: merged into master, the project's own tests fail nowhere they don't fail on master too. It says nothing about whether the change is wanted.

Master itself fails: activitywatch on ubuntu-24.04 (tests: scripts/tests/test_configure_tauri_release.py::test_endpoint_drift_fails_closed, scripts/tests/test_configure_tauri_release.py::test_malformed_public_key); activitywatch on windows-latest (tests: scripts/tests/test_abi_gate.py::test_archive_without_elfs_fails, scripts/tests/test_abi_gate.py::test_broken_file_tool_fails, scripts/tests/test_abi_gate); aw-android on ubuntu-24.04 (tests: SafDirectoryIdentityTest > classMethod)

## Break something

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [activitywatch 1704](https://github.com/ActivityWatch/activitywatch/pull/1704) | test(e2e): measure the bundle's memory and speed on nightlies and tags | Linux | tests: scripts/tests/test_bundle_cost.py::test_a_whole_period_that_takes_too_long_is_not_measured |
| [aw-notify-rs 34](https://github.com/ActivityWatch/aw-notify-rs/pull/34) | feat:distraction alerts | Linux, Windows | tests: tests::test_missing_optional_fields_use_defaults |
| [aw-tauri 444](https://github.com/ActivityWatch/aw-tauri/pull/444) | build(deps): bump auto-launch from 0.5.0 to 0.6.1 in /src-tauri | Windows | tests: error[E0061]: this function takes 4 arguments but 3 arguments were supplied |
| [aw-tauri 445](https://github.com/ActivityWatch/aw-tauri/pull/445) | build(deps): bump reqwest from 0.12.28 to 0.13.5 in /src-tauri | Linux | tests: server_error::tests::identifies_activitywatch_and_explains_login_conflict; tests: server_error::tests::oversized_responses_stay_generic and 2 more |
| [aw-watcher-web 357](https://github.com/ActivityWatch/aw-watcher-web/pull/357) | perf(heartbeat): count the open tabs without copying all of them | Linux | tests: the background script follows the tabs from the start |
| [aw-webui 1160](https://github.com/ActivityWatch/aw-webui/pull/1160) | feat(timespiral): rewrite as a zoomable log-spiral of categorized activity | Linux | locales: sw      909/974   93.3% \| uk      920/974   94.5% \| ur      909/974   93.3% \| zh-CN   971/974   99.7% \| zh-TW   936/974   96.1% \| Locale check FAILED. |
| [aw-webui 1592](https://github.com/ActivityWatch/aw-webui/pull/1592) | build(deps): bump luxon from 1.28.1 to 3.7.2 | Linux | install: npm error /home/runner/.npm/_logs/2026-12-30T11_02_40_891Z-eresolve-report.txt; install: npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-12-30T11_02_40_891Z-debug-0.log and 1 more |
| [aw-webui 1608](https://github.com/ActivityWatch/aw-webui/pull/1608) | fix(queries): match serializeCategories escaping in category filter/hide lists | Linux | tests: Trends refresh ownership › query construction uses the explicit host, not the current selection; tests: activity store force refresh clears aw-client queryCache › force: true refetches ended periods instead of returning stale aw-client queryCache and 10 more |
| [aw-webui 1617](https://github.com/ActivityWatch/aw-webui/pull/1617) | build(deps): bump pinia/testing from 0.0.16 to 2.0.3 | Linux | install: npm error /home/runner/.npm/_logs/2026-12-30T11_06_08_750Z-eresolve-report.txt; install: npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-12-30T11_06_08_750Z-debug-0.log and 1 more |

## Pass alone, but break together with others that pass

These need a change once the ones listed for the same repo further down are in.

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [aw-tauri 416](https://github.com/ActivityWatch/aw-tauri/pull/416) | fix(window): keep other websites out of the main window | macOS | tests: error[E0061]: this function takes 1 argument but 2 arguments were supplied |

## Fit and pass

In an order in which they go in one after another: the numbered ones were also tested together. A dash means that it collides with one of them, so it needs an update once that one is in.

| Order | Pull request | Title | Behind | Tested on |
|---:|---|---|---:|---|
| – | [activitywatch 1686](https://github.com/ActivityWatch/activitywatch/pull/1686) | docs(release): summary for the prerelease v0.14.7b1 (draft) | 20 | Linux, Windows |
| – | [activitywatch 1696](https://github.com/ActivityWatch/activitywatch/pull/1696) | docs(windows): the Tauri installer's update box covers the web interface's check too (draft) | 18 | Linux, Windows |
| 1 | [aw-android 523](https://github.com/ActivityWatch/aw-android/pull/523) | perf(watcher): bound AlarmReceiver goAsync() wait with broadcast timeout budget | 6 | Linux |
| 2 | [aw-android 522](https://github.com/ActivityWatch/aw-android/pull/522) | perf(theme): filter head MutationObserver to stylesheet links and deduplicate theme report | 6 | Linux |
| 3 | [aw-android 521](https://github.com/ActivityWatch/aw-android/pull/521) | perf(widget): stop waking CPU during Doze/screen-off and use one-shot inexact fallback | 6 | Linux |
| 4 | [aw-android 526](https://github.com/ActivityWatch/aw-android/pull/526) | perf(workers): reuse RustInterface across worker ingests and avoid redundant getBuckets()  | 6 | Linux |
| 5 | [aw-android 529](https://github.com/ActivityWatch/aw-android/pull/529) | perf(sync): resolve SAF directory name off main thread and drop duplicate launch refresh | 4 | Linux |
| 6 | [aw-android 468](https://github.com/ActivityWatch/aw-android/pull/468) | perf(web-watcher): cut redundant accessibility Binder IPCs | 6 | Linux |
| 7 | [aw-android 519](https://github.com/ActivityWatch/aw-android/pull/519) | perf(sync): cancel 15m wakeup alarm when sync is disabled and run SyncWorker on IO | 6 | Linux |
| 8 | [aw-android 513](https://github.com/ActivityWatch/aw-android/pull/513) | fix(web-watcher): end the visit when the browser's Settings or Downloads covers the page | 2 | Linux |
| 9 | [aw-android 520](https://github.com/ActivityWatch/aw-android/pull/520) | perf(webui): destroy WebView on teardown, pause in background, and reuse SPA across drawer | 6 | Linux |
| 10 | [aw-android 457](https://github.com/ActivityWatch/aw-android/pull/457) | fix(usage): reconcile NTP/NITZ wall-clock shifts across session and unlock resumes | 47 | Linux |
| 11 | [aw-android 527](https://github.com/ActivityWatch/aw-android/pull/527) | feat(i18n): add Simplified Chinese (zh-CN) strings and extract layout/menu text | 6 | Linux |
| 12 | [aw-android 531](https://github.com/ActivityWatch/aw-android/pull/531) | perf(native): initialize process env vars and JNI metadata once | 4 | Linux |
| 13 | [aw-android 518](https://github.com/ActivityWatch/aw-android/pull/518) | perf(media-watcher): stop idle 15s polling, skip paused metadata IPCs, and cache app label | 6 | Linux |
| 14 | [aw-android 530](https://github.com/ActivityWatch/aw-android/pull/530) | perf(sync): batch SAF child metadata queries and use 64 KiB copy buffer | 4 | Linux |
| – | [aw-android 511](https://github.com/ActivityWatch/aw-android/pull/511) | Add opt-in direct HTTPS sync for Android app usage with aw-server-rust | 7 | Linux |
| – | [aw-android 516](https://github.com/ActivityWatch/aw-android/pull/516) | fix(auth): offer a restart that applies a new API key or auth setting | 6 | Linux |
| – | [aw-android 524](https://github.com/ActivityWatch/aw-android/pull/524) | perf(watcher): bound empty-unlock and screen-state UsageEvents cursors and share single qu | 6 | Linux |
| – | [aw-android 525](https://github.com/ActivityWatch/aw-android/pull/525) | perf(watcher): drop dead PackageManager IPC, cache legacy app labels, and avoid Activity c | 6 | Linux |
| – | [aw-android 532](https://github.com/ActivityWatch/aw-android/pull/532) | feat(i18n): extract dynamic Kotlin UI strings and add zh-CN translations (draft) | 6 | Linux |
| 1 | [aw-client 187](https://github.com/ActivityWatch/aw-client/pull/187) | fix(queries): filter browser events by AFK | 18 | Linux, Windows |
| 2 | [aw-client 197](https://github.com/ActivityWatch/aw-client/pull/197) | fix(config): find aw-server-rust's API key on Windows | 3 | Linux, Windows |
| 3 | [aw-client 191](https://github.com/ActivityWatch/aw-client/pull/191) | feat(client): send an API key from aw-client.toml to a server on another machine | 4 | Linux, Windows |
| 4 | [aw-client 196](https://github.com/ActivityWatch/aw-client/pull/196) | fix(examples): merge_buckets works while ActivityWatch is recording, and can be run again | 3 | Linux, Windows |
| 1 | [aw-client-js 75](https://github.com/ActivityWatch/aw-client-js/pull/75) | build(deps): bump serialize-javascript and mocha | 0 | Linux |
| 1 | [aw-core 260](https://github.com/ActivityWatch/aw-core/pull/260) | fix: match a category rule however the accents are stored | 4 | Linux, Windows |
| 2 | [aw-core 257](https://github.com/ActivityWatch/aw-core/pull/257) | fix(datastore): don't repair a database another server is using | 4 | Linux, Windows |
| 3 | [aw-core 253](https://github.com/ActivityWatch/aw-core/pull/253) | fix(datastore): one unreadable event no longer fails every read of its bucket | 4 | Linux, Windows |
| 4 | [aw-core 254](https://github.com/ActivityWatch/aw-core/pull/254) | fix(datastore): recover a damaged database with little memory, and keep one untouched orig | 4 | Linux, Windows |
| 1 | [aw-notify-rs 58](https://github.com/ActivityWatch/aw-notify-rs/pull/58) | feat(monitor): tell the user when the server cannot save new activity | 2 | Linux, Windows |
| 2 | [aw-notify-rs 57](https://github.com/ActivityWatch/aw-notify-rs/pull/57) | feat: remind of a break after a stretch of use without one | 2 | Linux, Windows |
| 1 | [aw-qt 198](https://github.com/ActivityWatch/aw-qt/pull/198) | fix(tray): keep Quit reachable without a tray, and close the message when one turns up | 4 | Linux, Windows |
| 2 | [aw-qt 175](https://github.com/ActivityWatch/aw-qt/pull/175) | fix(tray): wait for aw-server before offering the notifications toggle | 8 | Linux, Windows |
| 3 | [aw-qt 200](https://github.com/ActivityWatch/aw-qt/pull/200) | fix(autostart): honor a systemd-managed start at login on Linux | 4 | Linux, Windows |
| – | [aw-qt 201](https://github.com/ActivityWatch/aw-qt/pull/201) | fix(autostart): switch off the Tauri app's login entry when this app gets one | 4 | Linux, Windows |
| 1 | [aw-server 298](https://github.com/ActivityWatch/aw-server/pull/298) | build(deps): bump importlib-metadata from 8.5.0 to 8.7.1 | 10 | Linux, Windows |
| 2 | [aw-server 303](https://github.com/ActivityWatch/aw-server/pull/303) | fix(privacy): match a rule however the accents are stored | 6 | Linux, Windows |
| 3 | [aw-server 295](https://github.com/ActivityWatch/aw-server/pull/295) | fix(api): read stored events whose field names clash after surrogate repair | 10 | Linux, Windows |
| 4 | [aw-server 291](https://github.com/ActivityWatch/aw-server/pull/291) | fix(deps): bump aw-core for long events, damaged databases and slow category rules | 9 | Linux, Windows |
| 1 | [aw-server-rust 1021](https://github.com/ActivityWatch/aw-server-rust/pull/1021) | fix(server): let a browser extension read the 401 for a wrong API key | 13 | Linux, Windows |
| 2 | [aw-server-rust 1054](https://github.com/ActivityWatch/aw-server-rust/pull/1054) | fix(config): say in the config file how to change a setting | 2 | Linux, Windows |
| 3 | [aw-server-rust 1049](https://github.com/ActivityWatch/aw-server-rust/pull/1049) | fix(server): keep the API key out of verbose logs | 3 | Linux, Windows |
| 4 | [aw-server-rust 1053](https://github.com/ActivityWatch/aw-server-rust/pull/1053) | perf(datastore,aw-sync): skip background quick_check on staging sync.db opens | 3 | Linux, Windows |
| 5 | [aw-server-rust 1029](https://github.com/ActivityWatch/aw-server-rust/pull/1029) | fix(aw-client-rust): keep queries valid when a category regex ends in a backslash | 10 | Linux, Windows |
| 6 | [aw-server-rust 1055](https://github.com/ActivityWatch/aw-server-rust/pull/1055) | fix(datastore): report events whose bucket was lost in a recovery | 2 | Linux, Windows |
| 7 | [aw-server-rust 1050](https://github.com/ActivityWatch/aw-server-rust/pull/1050) | perf(android): enable WAL query reader and omit unused events in androidQuery | 3 | Linux, Windows |
| 8 | [aw-server-rust 1033](https://github.com/ActivityWatch/aw-server-rust/pull/1033) | fix(server): start even if config.toml has an unusable address or cors entry | 13 | Linux, Windows |
| 9 | [aw-server-rust 1044](https://github.com/ActivityWatch/aw-server-rust/pull/1044) | perf(query): hold one copy of the events and of the answer in long queries | 5 | Linux, Windows |
| 10 | [aw-server-rust 1036](https://github.com/ActivityWatch/aw-server-rust/pull/1036) | fix: match a category rule however the accents are stored | 13 | Linux, Windows |
| 11 | [aw-server-rust 1051](https://github.com/ActivityWatch/aw-server-rust/pull/1051) | perf(aw-client-rust): reuse Tokio runtime across blocking AwClient calls | 3 | Linux, Windows |
| 12 | [aw-server-rust 1018](https://github.com/ActivityWatch/aw-server-rust/pull/1018) | fix(aw-sync): keep status reads safe and count distinct peer folders | 13 | Linux, Windows |
| 13 | [aw-server-rust 1052](https://github.com/ActivityWatch/aw-server-rust/pull/1052) | perf(aw-sync): skip own staging database in pull_all | 3 | Linux, Windows |
| 14 | [aw-server-rust 1024](https://github.com/ActivityWatch/aw-server-rust/pull/1024) | fix(aw-sync): sync events that were added after newer ones | 13 | Linux, Windows |
| 15 | [aw-server-rust 1000](https://github.com/ActivityWatch/aw-server-rust/pull/1000) | fix(aw-client-rust): keep heartbeats in memory while the queue file can't be written | 74 | Linux, Windows |
| 16 | [aw-server-rust 1022](https://github.com/ActivityWatch/aw-server-rust/pull/1022) | test(aw-sync): sync random histories with fixed seeds, and cover the checkpoint version | 13 | Linux, Windows |
| 17 | [aw-server-rust 961](https://github.com/ActivityWatch/aw-server-rust/pull/961) | fix(aw-sync): keep sealed v2 segments when the manifest is lost, and move a corrupt open t | 13 | Linux, Windows |
| – | [aw-server-rust 775](https://github.com/ActivityWatch/aw-server-rust/pull/775) | feat(transform): all/any logical rules for categorization (carry of #486) | 8 | Linux, Windows |
| – | [aw-server-rust 1017](https://github.com/ActivityWatch/aw-server-rust/pull/1017) | fix(server): let the server's own web UI write when opened by IP address or listed name (draft) | 13 | Linux, Windows |
| – | [aw-server-rust 1020](https://github.com/ActivityWatch/aw-server-rust/pull/1020) | fix(aw-sync): write this device's own sync file anew when it is damaged | 13 | Linux, Windows |
| – | [aw-server-rust 1038](https://github.com/ActivityWatch/aw-server-rust/pull/1038) | fix(datastore): save the readable events of a database that no longer opens | 3 | Linux, Windows |
| – | [aw-server-rust 1041](https://github.com/ActivityWatch/aw-server-rust/pull/1041) | perf(query): compress cached results within a 32 MiB budget | 7 | Linux, Windows |
| – | [aw-server-rust 1048](https://github.com/ActivityWatch/aw-server-rust/pull/1048) | perf(aw-sync): open one device's database at a time, so the daemon keeps 10 MB instead of  | 3 | Linux, Windows |
| 1 | [aw-tauri 438](https://github.com/ActivityWatch/aw-tauri/pull/438) | test(shutdown): avoid starving the executor in the busy-request test | 6 | Linux, Windows |
| 2 | [aw-tauri 427](https://github.com/ActivityWatch/aw-tauri/pull/427) | ci(release): drop the .deb's libc6 floor, it locks out systems the app runs on | 12 | Linux, Windows |
| 4 | [aw-tauri 430](https://github.com/ActivityWatch/aw-tauri/pull/430) | feat(linux): say so when GNOME needs an extension to record windows | 12 | Windows |
| 5 | [aw-tauri 432](https://github.com/ActivityWatch/aw-tauri/pull/432) | fix(updates): the installer's update box also stops the web UI's daily check | 4 | Linux, Windows |
| 6 | [aw-tauri 416](https://github.com/ActivityWatch/aw-tauri/pull/416) | fix(window): keep other websites out of the main window | 2 | Linux, Windows |
| 7 | [aw-tauri 425](https://github.com/ActivityWatch/aw-tauri/pull/425) | fix(manager): try again when a watcher's program can't be started | 12 | Linux, Windows |
| 8 | [aw-tauri 359](https://github.com/ActivityWatch/aw-tauri/pull/359) | fix(manager): preserve module discovery priority and break Windows dir cycles | 56 | Linux, Windows |
| 9 | [aw-tauri 435](https://github.com/ActivityWatch/aw-tauri/pull/435) | feat(mini): open each dashboard with a fresh one-time code | 2 | Linux, Windows |
| 10 | [aw-tauri 428](https://github.com/ActivityWatch/aw-tauri/pull/428) | fix(autostart): switch off the classic app's login entry when this app gets one | 7 | Linux, Windows |
| 11 | [aw-tauri 418](https://github.com/ActivityWatch/aw-tauri/pull/418) | feat(updates): tray toggle for beta updates, and an About dialog with the channel | 13 | Linux, Windows |
| – | [aw-tauri 352](https://github.com/ActivityWatch/aw-tauri/pull/352) | feat(startup): fall back to a fixed port when the OS refuses the configured one | 13 | Linux, Windows |
| – | [aw-tauri 410](https://github.com/ActivityWatch/aw-tauri/pull/410) | feat(startup): show the import of the python database in the tray | 4 | Linux, Windows |
| – | [aw-tauri 417](https://github.com/ActivityWatch/aw-tauri/pull/417) | fix(module-alert): say when a module was given up, and offer to start it | 13 | Linux, Windows |
| – | [aw-tauri 429](https://github.com/ActivityWatch/aw-tauri/pull/429) | fix(window): keep the dashboard zoom after a restart | 7 | Linux, Windows |
| – | [aw-tauri 431](https://github.com/ActivityWatch/aw-tauri/pull/431) | fix(linux): start the user's own watchers and browser outside the AppImage | 12 | Linux, Windows |
| – | [aw-tauri 434](https://github.com/ActivityWatch/aw-tauri/pull/434) | feat(window): build the dashboard when it is opened, destroy it when it is closed | 2 | Linux, Windows |
| – | [aw-tauri 442](https://github.com/ActivityWatch/aw-tauri/pull/442) | build(deps): bump the aw-server-rust group in /src-tauri with 2 updates | 2 | Linux, Windows |
| – | [aw-tauri 443](https://github.com/ActivityWatch/aw-tauri/pull/443) | build(deps): bump aw-models from `c1f307a` to `4d3a108` in /src-tauri | 2 | Linux, Windows |
| 1 | [aw-watcher-afk 88](https://github.com/ActivityWatch/aw-watcher-afk/pull/88) | feat(linux): treat a locked logind session as AFK | 0 | Linux, Windows |
| 2 | [aw-watcher-afk 89](https://github.com/ActivityWatch/aw-watcher-afk/pull/89) | feat(linux): treat an active microphone as not-AFK (opt-in) | 9 | Linux, Windows |
| – | [aw-watcher-afk 111](https://github.com/ActivityWatch/aw-watcher-afk/pull/111) | feat: count video and calls as activity on Windows, macOS and Linux (opt-in) (draft) | 1 | Linux, Windows |
| 1 | [aw-watcher-vscode 63](https://github.com/ActivityWatch/aw-watcher-vscode/pull/63) | feat(auth): send an API key to the server (aw-watcher-vscode.apiKey) | 1 | Linux |
| 2 | [aw-watcher-vscode 61](https://github.com/ActivityWatch/aw-watcher-vscode/pull/61) | ci: publish one tested VSIX to Marketplace and Open VSX | 1 | Linux |
| 1 | [aw-watcher-web 338](https://github.com/ActivityWatch/aw-watcher-web/pull/338) | chore: set the version to 0.7.0 | 7 | Linux |
| 2 | [aw-watcher-web 354](https://github.com/ActivityWatch/aw-watcher-web/pull/354) | build(deps-dev): bump node-forge from 1.4.4 to 1.5.0 | 7 | Linux |
| 3 | [aw-watcher-web 349](https://github.com/ActivityWatch/aw-watcher-web/pull/349) | fix(exclusions): reject leading dots and empty hostname labels | 7 | Linux |
| 4 | [aw-watcher-web 335](https://github.com/ActivityWatch/aw-watcher-web/pull/335) | fix(heartbeat): record tab count at event time in tabUpdatedListener | 7 | Linux |
| 5 | [aw-watcher-web 327](https://github.com/ActivityWatch/aw-watcher-web/pull/327) | feat(heartbeat): record tab groups in Firefox | 42 | Linux |
| 6 | [aw-watcher-web 361](https://github.com/ActivityWatch/aw-watcher-web/pull/361) | fix(url-in-title): strip suffix fallback for navigated, closed, and credentialed tabs (#34 | 1 | Linux |
| – | [aw-watcher-web 296](https://github.com/ActivityWatch/aw-watcher-web/pull/296) | feat(background): find aw-tauri on its fallback port when the default does not answer | 1 | Linux |
| – | [aw-watcher-web 322](https://github.com/ActivityWatch/aw-watcher-web/pull/322) | fix(heartbeat): give each named browser profile its own bucket (draft) | 1 | Linux |
| – | [aw-watcher-web 339](https://github.com/ActivityWatch/aw-watcher-web/pull/339) | fix(url-in-title): keep the added URL out of recorded titles when a page clears its title | 2 | Linux |
| – | [aw-watcher-web 353](https://github.com/ActivityWatch/aw-watcher-web/pull/353) | feat: only record while the browser is focused, so two open profiles both count | 1 | Linux |
| – | [aw-watcher-web 356](https://github.com/ActivityWatch/aw-watcher-web/pull/356) | feat(settings): let Chrome users turn on tab groups (draft) | 7 | Linux |
| 1 | [aw-watcher-window-wayland 58](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/58) | feat: --pause-when-afk records no windows while you are away | 0 | Linux |
| 2 | [aw-webui 1621](https://github.com/ActivityWatch/aw-webui/pull/1621) | fix(auth): log only the exchange error message | 5 | Linux |
| 3 | [aw-webui 1524](https://github.com/ActivityWatch/aw-webui/pull/1524) | fix(queries): show the pages of Zen when it was installed with Nix | 96 | Linux |
| 4 | [aw-webui 1616](https://github.com/ActivityWatch/aw-webui/pull/1616) | build(deps-dev): bump webpack-merge from 5.10.0 to 6.0.1 | 16 | Linux |
| 6 | [aw-webui 1614](https://github.com/ActivityWatch/aw-webui/pull/1614) | fix: match a category rule however the accents are stored | 17 | Linux |
| 8 | [aw-webui 1579](https://github.com/ActivityWatch/aw-webui/pull/1579) | fix(categories): discard synced edits before switching sets | 35 | Linux |
| 9 | [aw-webui 1585](https://github.com/ActivityWatch/aw-webui/pull/1585) | fix(activity): say when a query failed instead of loading forever | 7 | Linux |
| 10 | [aw-webui 1561](https://github.com/ActivityWatch/aw-webui/pull/1561) | feat(ai-summary): summarize today or yesterday | 38 | Linux |
| 11 | [aw-webui 1595](https://github.com/ActivityWatch/aw-webui/pull/1595) | feat(top-bucket-data): follow the Activity page's device selection | 26 | Linux |
| 12 | [aw-webui 1559](https://github.com/ActivityWatch/aw-webui/pull/1559) | fix(events): saving an edit keeps the times and data nobody edited | 38 | Linux |
| 13 | [aw-webui 1516](https://github.com/ActivityWatch/aw-webui/pull/1516) | fix(categories): suggest apps in the builder, open it on the right device, let Cancel canc | 5 | Linux |
| 14 | [aw-webui 1560](https://github.com/ActivityWatch/aw-webui/pull/1560) | fix(top-bucket-data): follow the chosen bucket's fields | 38 | Linux |
| 15 | [aw-webui 1570](https://github.com/ActivityWatch/aw-webui/pull/1570) | feat(search): show each result in the Timeline | 38 | Linux |
| 16 | [aw-webui 1609](https://github.com/ActivityWatch/aw-webui/pull/1609) | feat(categories): say which category matches everything | 7 | Linux |
| 17 | [aw-webui 1580](https://github.com/ActivityWatch/aw-webui/pull/1580) | fix(notify): keep form edits across category renames and tray toggles | 2 | Linux |
| 18 | [aw-webui 1586](https://github.com/ActivityWatch/aw-webui/pull/1586) | feat(activity): say when windows were recorded for only part of the active time | 5 | Linux |
| 19 | [aw-webui 1572](https://github.com/ActivityWatch/aw-webui/pull/1572) | feat(time-of-day): show when you were active, by day and device | 38 | Linux |
| 20 | [aw-webui 1279](https://github.com/ActivityWatch/aw-webui/pull/1279) | feat(annotations): add a notes/tags view for time-ranged annotations | 22 | Linux |
| 21 | [aw-webui 990](https://github.com/ActivityWatch/aw-webui/pull/990) | Feature/timeline filters optimization | 18 | Linux |
| – | [aw-webui 1529](https://github.com/ActivityWatch/aw-webui/pull/1529) | build(deps): bump the fullcalendar group across 1 directory with 2 updates (draft) | 16 | Linux |
| – | [aw-webui 1563](https://github.com/ActivityWatch/aw-webui/pull/1563) | fix(timeline): drop deleted events at once and keep the view when data changes | 7 | Linux |
| – | [aw-webui 1587](https://github.com/ActivityWatch/aw-webui/pull/1587) | feat(categories): match web addresses in every view, not only in Activity | 1 | Linux |
| – | [aw-webui 1601](https://github.com/ActivityWatch/aw-webui/pull/1601) | feat(summary): summarize with a local model through Ollama | 22 | Linux |
| – | [aw-webui 1625](https://github.com/ActivityWatch/aw-webui/pull/1625) | feat(navigation): give phones the draft B side menu | 2 | Linux |
| 1 | [docs 103](https://github.com/ActivityWatch/docs/pull/103) | Add CodeQL workflow for GitHub code scanning | 159 | Linux |
| 2 | [docs 256](https://github.com/ActivityWatch/docs/pull/256) | docs(security): what to do so that watchers still record with an API key | 9 | Linux |
| 3 | [docs 258](https://github.com/ActivityWatch/docs/pull/258) | docs(privacy): name what the browser extension records | 11 | Linux |
| 4 | [docs 255](https://github.com/ActivityWatch/docs/pull/255) | docs: how to choose and turn on notifications | 4 | Linux |

## Conflict with master

| Pull request | Title | Files |
|---|---|---|
| [activitywatch 1320](https://github.com/ActivityWatch/activitywatch/pull/1320) | refactor(ci): extract shared build setup into a composite action | .github/workflows/release.yml |
| [activitywatch.github.io 56](https://github.com/ActivityWatch/activitywatch.github.io/pull/56) | style: redesign navbar, hero section, and fix dropdown | _includes/header.pug, downloads.pug, index.pug |
| [aw-android 144](https://github.com/ActivityWatch/aw-android/pull/144) | feat(android): add configurable network access setting | aw-server-rust, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main |
| [aw-android 387](https://github.com/ActivityWatch/aw-android/pull/387) | fix(usage): exclude paused intervals from app-usage history import | README.md, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main/java |
| [aw-android 394](https://github.com/ActivityWatch/aw-android/pull/394) | feat(watcher): record phone calls in their own bucket | mobile/src/main/java/net/activitywatch/android/watcher/MediaWatcher.kt |
| [aw-android 515](https://github.com/ActivityWatch/aw-android/pull/515) | fix(notify): retry when the category query returns an error object | mobile/src/test/java/net/activitywatch/android/workers/NotifyWorkerExecutionTest.kt |
| [aw-client-js 51](https://github.com/ActivityWatch/aw-client-js/pull/51) | feat: opt-in persistent query cache | src/aw-client.ts |
| [aw-import-ical 3](https://github.com/ActivityWatch/aw-import-ical/pull/3) | build(deps): bump urllib3 from 1.26.4 to 1.26.5 | poetry.lock |
| [aw-import-ical 4](https://github.com/ActivityWatch/aw-import-ical/pull/4) | build(deps): bump protobuf from 3.16.0 to 3.18.3 | poetry.lock |
| [aw-import-ical 6](https://github.com/ActivityWatch/aw-import-ical/pull/6) | build(deps): bump certifi from 2020.12.5 to 2022.12.7 | poetry.lock |
| [aw-notify-rs 56](https://github.com/ActivityWatch/aw-notify-rs/pull/56) | fix(http): only take JSON requests addressed to this machine | README.md |
| [aw-qt 107](https://github.com/ActivityWatch/aw-qt/pull/107) | feat: set aw-server-rust in default config | tests/test_persist_toggles.py |
| [aw-qt 196](https://github.com/ActivityWatch/aw-qt/pull/196) | fix: cope with a slow server, a taken port and a module that can't start | tests/test_start_lifecycle.py |
| [aw-qt 202](https://github.com/ActivityWatch/aw-qt/pull/202) | feat(tray): open the dashboard on the first start and when started again | aw_qt/trayicon.py |
| [aw-qt 204](https://github.com/ActivityWatch/aw-qt/pull/204) | fix(modules): try a watcher that kept crashing again every 10 minutes | aw_qt/manager.py |
| [aw-qt 209](https://github.com/ActivityWatch/aw-qt/pull/209) | feat(tray): open the dashboard with a one-time code instead of the API key | tests/test_dashboard_auth.py |
| [aw-research 13](https://github.com/ActivityWatch/aw-research/pull/13) | Various Fixes in the defaults for classify | aw_research/classify.py |
| [aw-server-rust 122](https://github.com/ActivityWatch/aw-server-rust/pull/122) | WIP: Query2 test make variables get consumed | Makefile, aw-query/benches/benchmark.rs, aw-query/src/ast.rs, aw-query/src/interpret.rs |
| [aw-server-rust 183](https://github.com/ActivityWatch/aw-server-rust/pull/183) | aw-query: Add preprocessing and refcounting | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-query/src/lib.rs |
| [aw-server-rust 635](https://github.com/ActivityWatch/aw-server-rust/pull/635) | build(deps): bump quinn-proto from 0.11.14 to 0.11.16 | Cargo.lock |
| [aw-server-rust 786](https://github.com/ActivityWatch/aw-server-rust/pull/786) | feat(datastore): add device_id column, v6→v7 migration (UNIQUE(device_id, name)) | aw-datastore/src/datastore.rs, aw-datastore/src/legacy_import.rs |
| [aw-server-rust 789](https://github.com/ActivityWatch/aw-server-rust/pull/789) | fix(aw-sync): replace destination-as-marker cursor with per-source rowid cursor | aw-sync/README.md, aw-sync/src/accessmethod.rs, aw-sync/src/sync.rs |
| [aw-server-rust 943](https://github.com/ActivityWatch/aw-server-rust/pull/943) | perf(aw-sync): eliminate no-op event-count scans, eager boundary fetches, and unchanged pe | aw-sync/src/accessmethod.rs, aw-sync/src/sync.rs |
| [aw-server-rust 944](https://github.com/ActivityWatch/aw-server-rust/pull/944) | perf(transform,query): add RegexSet classify fast path, cross-query memo, and zero-rewrap  | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-transform/src/classify.rs |
| [aw-server-rust 1037](https://github.com/ActivityWatch/aw-server-rust/pull/1037) | fix(privacy): match a rule however the accents are stored | aw-datastore/src/privacy_filter.rs |
| [aw-tauri 198](https://github.com/ActivityWatch/aw-tauri/pull/198) | feat: settings webui | src-tauri/src/autostart.rs, src-tauri/src/lib.rs |
| [aw-tauri 268](https://github.com/ActivityWatch/aw-tauri/pull/268) | build(deps): bump winreg from 0.55.0 to 0.56.0 in /src-tauri | src-tauri/Cargo.lock |
| [aw-tauri 360](https://github.com/ActivityWatch/aw-tauri/pull/360) | perf(dirs,logging): avoid redundant create_dir_all syscalls and log cleanup stats | src-tauri/src/logging.rs |
| [aw-watcher-afk 71](https://github.com/ActivityWatch/aw-watcher-afk/pull/71) | Add Wayland support by providing evdev and libinput backends | aw_watcher_afk/listeners.py, aw_watcher_afk/unix.py, poetry.lock, pyproject.toml |
| [aw-watcher-afk 107](https://github.com/ActivityWatch/aw-watcher-afk/pull/107) | feat(macos): opt-in --detect-media keeps not-afk while the frontmost app holds a display a | aw_watcher_afk/macos.py |
| [aw-watcher-vscode 56](https://github.com/ActivityWatch/aw-watcher-vscode/pull/56) | feat: track non-editor tabs and keep time while the window has focus | src/extension.ts |
| [aw-watcher-web 190](https://github.com/ActivityWatch/aw-watcher-web/pull/190) | Feature/43689 Domain Access Blocking | .github/workflows/build.yml, .github/workflows/codeql.yml, .github/workflows/lint.yml, src/background/helpers.ts |
| [aw-watcher-web 260](https://github.com/ActivityWatch/aw-watcher-web/pull/260) | feat: add option to only track when browser is focused | src/background/heartbeat.ts, src/background/main.ts, src/settings/main.ts, src/storage.ts |
| [aw-watcher-web 311](https://github.com/ActivityWatch/aw-watcher-web/pull/311) | feat(heartbeat): record the video-call tabs that are open in a separate bucket | src/background/client.ts |
| [aw-watcher-web 359](https://github.com/ActivityWatch/aw-watcher-web/pull/359) | feat(i18n): add WebExtension i18n and Simplified Chinese (zh_CN) translations | tests/shared-bucket.test.mjs |
| [aw-watcher-window 122](https://github.com/ActivityWatch/aw-watcher-window/pull/122) | feat: add WhatsApp chat name tracking for macOS | aw_watcher_window/printAppStatus.jxa |
| [aw-watcher-window 150](https://github.com/ActivityWatch/aw-watcher-window/pull/150) | fix(macos): give Swift helper a bundle identity so its permission entry is created automat | .github/workflows/build.yml, Makefile, aw_watcher_window/macos.swift |
| [aw-watcher-window 159](https://github.com/ActivityWatch/aw-watcher-window/pull/159) | feat(macos): opt-in Claude, Joplin, and Electron ChatGPT titles | README.md, aw_watcher_window/config.py, aw_watcher_window/macos.swift, aw_watcher_window/macos_cli.py |
| [aw-watcher-window 182](https://github.com/ActivityWatch/aw-watcher-window/pull/182) | fix: handle missing window titles in the Python watcher | aw_watcher_window/main.py |
| [aw-watcher-window 190](https://github.com/ActivityWatch/aw-watcher-window/pull/190) | fix(macos): keep the exclusion gap and queued heartbeats while the server is down | aw_watcher_window/macos_state.swift, tests/macos_state_tests.swift, tests/test_macos_heartbeat_wiring.py |
| [aw-watcher-window 191](https://github.com/ActivityWatch/aw-watcher-window/pull/191) | fix(macos): read Chrome mode, URL and title from one window | tests/test_macos_heartbeat_wiring.py |
| [aw-watcher-window-wayland 32](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/32) | migrate wayland-rs to 0.31 | Cargo.lock, src/build.rs, src/current_window.rs, src/idle.rs |
| [aw-watcher-window-wayland 46](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/46) | fix: stop extending window events during AFK periods | src/idle.rs, src/main.rs |
| [aw-webui 796](https://github.com/ActivityWatch/aw-webui/pull/796) | feat: add support for Gmail tracking fields | src/components/EventEditor.vue, src/util/tooltip.js, src/visualizations/EventList.vue |
| [aw-webui 1011](https://github.com/ActivityWatch/aw-webui/pull/1011) | build: fix npm install deprecation warnings | .github/workflows/nodejs.yml, package.json |
| [aw-webui 1012](https://github.com/ActivityWatch/aw-webui/pull/1012) | feat: migrate to Vue 3 (rebase vue3 onto master and fix rendering) | jest.config.cjs, package-lock.json, package.json, src/App.vue |
| [aw-webui 1171](https://github.com/ActivityWatch/aw-webui/pull/1171) | feat(categories): offer url and $domain as rule match fields | README.md, src/App.vue, src/components/CategoryEditModal.vue, src/queries.ts |
| [aw-webui 1448](https://github.com/ActivityWatch/aw-webui/pull/1448) | feat(queries): categorize Android browser time by url | README.md, src/App.vue, src/queries.ts, src/stores/activity.ts |
| [aw-webui 1610](https://github.com/ActivityWatch/aw-webui/pull/1610) | feat(events): add selection and deletion to result lists | test/unit/Report.test.ts, test/unit/awclient.test.ts |
| [aw-webui 1620](https://github.com/ActivityWatch/aw-webui/pull/1620) | fix(i18n): fill 25 missing Traditional Chinese translations | src/i18n/locales/zh-TW.ts |
| [aw-webui 1622](https://github.com/ActivityWatch/aw-webui/pull/1622) | feat: move the web interface to Vue 3 | src/components/Header.vue, src/views/settings/AwNotifySettings.vue, static/dark.css, test/unit/AppApiKeyCancel.test.ts |
