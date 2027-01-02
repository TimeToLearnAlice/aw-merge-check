# ActivityWatch: which open pull requests work on today's master?

Checked 2027-01-02 10:34 UTC. 258 open: **168 fit and pass**, **8 break something**, 55 conflict, 27 not tested.

"Pass" means: merged into master, the project's own tests fail nowhere they don't fail on master too. It says nothing about whether the change is wanted.

Master itself fails: activitywatch on ubuntu-24.04 (tests: scripts/tests/test_configure_tauri_release.py::test_endpoint_drift_fails_closed, scripts/tests/test_configure_tauri_release.py::test_malformed_public_key); activitywatch on windows-latest (tests: scripts/tests/test_abi_gate.py::test_archive_without_elfs_fails, scripts/tests/test_abi_gate.py::test_broken_file_tool_fails, scripts/tests/test_abi_gate)

## Break something

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [activitywatch 1704](https://github.com/ActivityWatch/activitywatch/pull/1704) | test(e2e): measure the bundle's memory and speed on nightlies and tags | Linux | tests: scripts/tests/test_bundle_cost.py::test_a_whole_period_that_takes_too_long_is_not_measured; tests: scripts/tests/test_bundle_cost.py::test_whole_period_timeout_checks_current_memory[1-50-2-qt] and 7 more |
| [aw-server 313](https://github.com/ActivityWatch/aw-server/pull/313) | perf(api): delete events in one bulk call | Linux, Windows | tests: tests/test_import.py::test_import_failure_leaves_existing_bucket_as_it_was[storage]; tests: tests/test_query_cache.py::test_bulk_delete_invalidates_overlapping and 3 more |
| [aw-server-rust 1080](https://github.com/ActivityWatch/aw-server-rust/pull/1080) | build(deps): bump rusqlite from 0.37.0 to 0.44.0 | Linux, Windows | sync-v2: error[E0596]: cannot borrow `*conn` as mutable, as it is behind a `&` reference; tests: error[E0277]: the trait bound `u64: FromSql` is not satisfied and 1 more |
| [aw-server-rust 1090](https://github.com/ActivityWatch/aw-server-rust/pull/1090) | fix(classes): use the dashboard's current default categories | Linux, Windows | tests: classes::tests::default_classes_match_the_webui |
| [aw-tauri 444](https://github.com/ActivityWatch/aw-tauri/pull/444) | build(deps): bump auto-launch from 0.5.0 to 0.6.1 in /src-tauri | Windows | tests: error[E0061]: this function takes 4 arguments but 3 arguments were supplied |
| [aw-tauri 445](https://github.com/ActivityWatch/aw-tauri/pull/445) | build(deps): bump reqwest from 0.12.28 to 0.13.5 in /src-tauri | Linux | tests: server_error::tests::identifies_activitywatch_and_explains_login_conflict; tests: server_error::tests::oversized_responses_stay_generic and 2 more |
| [aw-webui 1160](https://github.com/ActivityWatch/aw-webui/pull/1160) | feat(timespiral): rewrite as a zoomable log-spiral of categorized activity | Linux | locales: sw      909/974   93.3% \| uk      920/974   94.5% \| ur      909/974   93.3% \| zh-CN   971/974   99.7% \| zh-TW   936/974   96.1% \| Locale check FAILED. |
| [aw-webui 1592](https://github.com/ActivityWatch/aw-webui/pull/1592) | build(deps): bump luxon from 1.28.1 to 3.7.2 | Linux | install: npm error /home/runner/.npm/_logs/2027-01-02T10_39_37_768Z-eresolve-report.txt; install: npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2027-01-02T10_39_37_768Z-debug-0.log and 1 more |

## Fit and pass

In an order in which they go in one after another: the numbered ones were also tested together. A dash means that it collides with one of them, so it needs an update once that one is in.

| Order | Pull request | Title | Behind | Tested on |
|---:|---|---|---:|---|
| 1 | [activitywatch 1719](https://github.com/ActivityWatch/activitywatch/pull/1719) | build(deps): bump softprops/action-gh-release from 3.0.4 to 3.1.1 | 0 | Linux, Windows |
| 2 | [activitywatch 1720](https://github.com/ActivityWatch/activitywatch/pull/1720) | fix(linux): keep window and AFK samples the server refused | 0 | Linux, Windows |
| 3 | [activitywatch 1718](https://github.com/ActivityWatch/activitywatch/pull/1718) | build(deps): bump dtolnay/rust-toolchain from df2a88e9fe4098bad09cb42c3dec7187f15861fc to  | 0 | Linux, Windows |
| 4 | [activitywatch 1721](https://github.com/ActivityWatch/activitywatch/pull/1721) | test: aw-client has the web UI's default categories, and bump aw-client to match | 0 | Linux, Windows |
| 5 | [activitywatch 1713](https://github.com/ActivityWatch/activitywatch/pull/1713) | fix(changelog): link submodule changes to the repo they come from | 3 | Linux, Windows |
| 6 | [activitywatch 1722](https://github.com/ActivityWatch/activitywatch/pull/1722) | feat(windows): let the Tauri app update itself | 0 | Linux, Windows |
| 7 | [activitywatch 1716](https://github.com/ActivityWatch/activitywatch/pull/1716) | fix(linux): run the Qt AppImage from a copy on disk, so the computer can suspend | 0 | Linux, Windows |
| – | [activitywatch 1686](https://github.com/ActivityWatch/activitywatch/pull/1686) | docs(release): summary for the prerelease v0.14.7b1 (draft) | 23 | Linux, Windows |
| – | [activitywatch 1696](https://github.com/ActivityWatch/activitywatch/pull/1696) | docs(windows): the Tauri installer's update box covers the web interface's check too (draft) | 21 | Linux, Windows |
| 1 | [aw-android 553](https://github.com/ActivityWatch/aw-android/pull/553) | fix(service): return to the open dashboard from the permanent notification | 1 | Linux |
| 2 | [aw-android 557](https://github.com/ActivityWatch/aw-android/pull/557) | fix(onboarding): say that backups and sync keep a copy of browsing data elsewhere | 0 | Linux |
| 3 | [aw-android 545](https://github.com/ActivityWatch/aw-android/pull/545) | fix(backup): keep the sync folder out of Android backups | 1 | Linux |
| 4 | [aw-android 523](https://github.com/ActivityWatch/aw-android/pull/523) | perf(watcher): bound AlarmReceiver goAsync() wait with broadcast timeout budget | 16 | Linux |
| 5 | [aw-android 552](https://github.com/ActivityWatch/aw-android/pull/552) | fix(web-watcher): don't record Firefox page titles and search words as the address | 0 | Linux |
| 6 | [aw-android 522](https://github.com/ActivityWatch/aw-android/pull/522) | perf(theme): filter head MutationObserver to stylesheet links and deduplicate theme report | 16 | Linux |
| 7 | [aw-android 521](https://github.com/ActivityWatch/aw-android/pull/521) | perf(widget): stop waking CPU during Doze/screen-off and use one-shot inexact fallback | 16 | Linux |
| 8 | [aw-android 526](https://github.com/ActivityWatch/aw-android/pull/526) | perf(workers): reuse RustInterface across worker ingests and avoid redundant getBuckets()  | 16 | Linux |
| 9 | [aw-android 540](https://github.com/ActivityWatch/aw-android/pull/540) | feat(dashboard): say when the Network permission is missing instead of staying blank | 2 | Linux |
| 10 | [aw-android 529](https://github.com/ActivityWatch/aw-android/pull/529) | perf(sync): resolve SAF directory name off main thread and drop duplicate launch refresh | 14 | Linux |
| 11 | [aw-android 554](https://github.com/ActivityWatch/aw-android/pull/554) | fix(widget): show when usage was last read, not the current time | 1 | Linux |
| 12 | [aw-android 519](https://github.com/ActivityWatch/aw-android/pull/519) | perf(sync): cancel 15m wakeup alarm when sync is disabled and run SyncWorker on IO | 16 | Linux |
| 13 | [aw-android 520](https://github.com/ActivityWatch/aw-android/pull/520) | perf(webui): destroy WebView on teardown, pause in background, and reuse SPA across drawer | 16 | Linux |
| 14 | [aw-android 531](https://github.com/ActivityWatch/aw-android/pull/531) | perf(native): initialize process env vars and JNI metadata once | 14 | Linux |
| 15 | [aw-android 530](https://github.com/ActivityWatch/aw-android/pull/530) | perf(sync): batch SAF child metadata queries and use 64 KiB copy buffer | 14 | Linux |
| – | [aw-android 511](https://github.com/ActivityWatch/aw-android/pull/511) | Add opt-in direct HTTPS sync for Android app usage with aw-server-rust | 17 | Linux |
| – | [aw-android 525](https://github.com/ActivityWatch/aw-android/pull/525) | perf(watcher): drop dead PackageManager IPC, cache legacy app labels, and avoid Activity c | 16 | Linux |
| – | [aw-android 555](https://github.com/ActivityWatch/aw-android/pull/555) | fix(usage): keep counting the app that stays open after a split screen | 1 | Linux |
| – | [aw-android 556](https://github.com/ActivityWatch/aw-android/pull/556) | fix(webui): keep an export when you leave its page, and let .json files be picked | 1 | Linux |
| 1 | [aw-client 204](https://github.com/ActivityWatch/aw-client/pull/204) | fix(tests): keep pytest-flask's app fixture out of the default categories test | 0 | Linux, Windows |
| 2 | [aw-client 187](https://github.com/ActivityWatch/aw-client/pull/187) | fix(queries): filter browser events by AFK | 23 | Linux, Windows |
| 3 | [aw-client 200](https://github.com/ActivityWatch/aw-client/pull/200) | fix(cli): totals count browser sound and always-active apps, like the Activity page | 2 | Linux, Windows |
| 4 | [aw-client 191](https://github.com/ActivityWatch/aw-client/pull/191) | feat(client): send an API key from aw-client.toml to a server on another machine | 9 | Linux, Windows |
| 5 | [aw-client 205](https://github.com/ActivityWatch/aw-client/pull/205) | feat(examples): remove all recorded titles and keep the app times | 0 | Linux, Windows |
| 6 | [aw-client 198](https://github.com/ActivityWatch/aw-client/pull/198) | fix(cli): say what is wrong instead of printing a traceback | 3 | Linux, Windows |
| 7 | [aw-client 202](https://github.com/ActivityWatch/aw-client/pull/202) | feat(examples): send the hours of a category or website to Beeminder | 1 | Linux, Windows |
| 8 | [aw-client 206](https://github.com/ActivityWatch/aw-client/pull/206) | fix(queries): count sound and websites in every browser the Activity page knows | 0 | Linux, Windows |
| 1 | [aw-client-js 75](https://github.com/ActivityWatch/aw-client-js/pull/75) | build(deps): bump serialize-javascript and mocha | 0 | Linux |
| 1 | [aw-core 268](https://github.com/ActivityWatch/aw-core/pull/268) | fix(query): accept decimal numbers, as aw-server-rust does | 0 | Linux, Windows |
| 2 | [aw-core 264](https://github.com/ActivityWatch/aw-core/pull/264) | fix(transform): count the text in memo keys toward the memory limit | 0 | Linux, Windows |
| 3 | [aw-core 265](https://github.com/ActivityWatch/aw-core/pull/265) | perf(transform): avoid deepcopy in union_no_overlap | 0 | Linux, Windows |
| 4 | [aw-core 266](https://github.com/ActivityWatch/aw-core/pull/266) | perf(datastore): delete many events in one transaction | 0 | Linux, Windows |
| 5 | [aw-core 257](https://github.com/ActivityWatch/aw-core/pull/257) | fix(datastore): don't repair a database another server is using | 8 | Linux, Windows |
| 6 | [aw-core 254](https://github.com/ActivityWatch/aw-core/pull/254) | fix(datastore): recover a damaged database with little memory, and keep one untouched orig | 8 | Linux, Windows |
| – | [aw-core 253](https://github.com/ActivityWatch/aw-core/pull/253) | fix(datastore): one unreadable event no longer fails every read of its bucket | 8 | Linux, Windows |
| 1 | [aw-notify-rs 58](https://github.com/ActivityWatch/aw-notify-rs/pull/58) | feat(monitor): tell the user when the server cannot save new activity | 6 | Linux, Windows |
| 2 | [aw-notify-rs 57](https://github.com/ActivityWatch/aw-notify-rs/pull/57) | feat: remind of a break after a stretch of use without one | 6 | Linux, Windows |
| 1 | [aw-qt 216](https://github.com/ActivityWatch/aw-qt/pull/216) | ci: rerun macOS jobs that never got a runner | 0 | Linux, Windows |
| 2 | [aw-qt 198](https://github.com/ActivityWatch/aw-qt/pull/198) | fix(tray): keep no-tray controls available and show server failures | 3 | Linux, Windows |
| 3 | [aw-qt 175](https://github.com/ActivityWatch/aw-qt/pull/175) | fix(tray): wait for aw-server before offering the notifications toggle | 14 | Linux, Windows |
| 4 | [aw-qt 200](https://github.com/ActivityWatch/aw-qt/pull/200) | fix(autostart): honor a systemd-managed start at login on Linux | 10 | Linux, Windows |
| 5 | [aw-qt 209](https://github.com/ActivityWatch/aw-qt/pull/209) | feat(tray): open the dashboard with a one-time code instead of the API key | 6 | Linux, Windows |
| 6 | [aw-qt 210](https://github.com/ActivityWatch/aw-qt/pull/210) | fix(manager): open config folder for adopted server's actual implementation | 5 | Linux, Windows |
| 7 | [aw-qt 204](https://github.com/ActivityWatch/aw-qt/pull/204) | fix(modules): try a watcher that kept crashing again every 10 minutes | 3 | Linux, Windows |
| – | [aw-qt 201](https://github.com/ActivityWatch/aw-qt/pull/201) | fix(autostart): switch off the Tauri app's login entry when this app gets one | 4 | Linux, Windows |
| – | [aw-qt 202](https://github.com/ActivityWatch/aw-qt/pull/202) | feat(tray): open the dashboard on the first start and when started again | 6 | Linux, Windows |
| – | [aw-qt 217](https://github.com/ActivityWatch/aw-qt/pull/217) | feat(tray): start and stop the stopwatch from the menu | 0 | Linux, Windows |
| 1 | [aw-server 309](https://github.com/ActivityWatch/aw-server/pull/309) | fix(rest): reject negative event ids on write | 2 | Linux, Windows |
| 2 | [aw-server 298](https://github.com/ActivityWatch/aw-server/pull/298) | build(deps): bump importlib-metadata from 8.5.0 to 8.7.1 | 17 | Linux, Windows |
| 3 | [aw-server 311](https://github.com/ActivityWatch/aw-server/pull/311) | fix: allow Safari extension origins | 1 | Linux, Windows |
| 4 | [aw-server 295](https://github.com/ActivityWatch/aw-server/pull/295) | fix(api): read stored events whose field names clash after surrogate repair | 17 | Linux, Windows |
| 1 | [aw-server-rust 1067](https://github.com/ActivityWatch/aw-server-rust/pull/1067) | fix(service): restart aw-server after a crash | 11 | Linux, Windows |
| 2 | [aw-server-rust 1076](https://github.com/ActivityWatch/aw-server-rust/pull/1076) | build(deps): bump jni from 0.20.0 to 0.21.1 | 8 | Linux, Windows |
| 3 | [aw-server-rust 1071](https://github.com/ActivityWatch/aw-server-rust/pull/1071) | perf(datastore): seek bucket bounds instead of scanning after a delete | 9 | Linux, Windows |
| 4 | [aw-server-rust 1021](https://github.com/ActivityWatch/aw-server-rust/pull/1021) | fix(server): let a browser extension read the 401 for a wrong API key | 33 | Linux, Windows |
| 5 | [aw-server-rust 1081](https://github.com/ActivityWatch/aw-server-rust/pull/1081) | ci: rerun macOS jobs that never got a runner | 1 | Linux, Windows |
| 6 | [aw-server-rust 1091](https://github.com/ActivityWatch/aw-server-rust/pull/1091) | fix(aw-client): keep the other categories when one cannot be read | 1 | Linux, Windows |
| 7 | [aw-server-rust 1049](https://github.com/ActivityWatch/aw-server-rust/pull/1049) | fix(server): keep the API key out of verbose logs | 23 | Linux, Windows |
| 8 | [aw-server-rust 1053](https://github.com/ActivityWatch/aw-server-rust/pull/1053) | perf(datastore,aw-sync): skip background quick_check on staging sync.db opens | 23 | Linux, Windows |
| 9 | [aw-server-rust 1029](https://github.com/ActivityWatch/aw-server-rust/pull/1029) | fix(aw-client-rust): keep queries valid when a category regex ends in a backslash | 30 | Linux, Windows |
| 10 | [aw-server-rust 1068](https://github.com/ActivityWatch/aw-server-rust/pull/1068) | fix: allow Safari extension origins | 10 | Linux, Windows |
| 11 | [aw-server-rust 1055](https://github.com/ActivityWatch/aw-server-rust/pull/1055) | fix(datastore): report events whose bucket was lost in a recovery | 22 | Linux, Windows |
| 12 | [aw-server-rust 1063](https://github.com/ActivityWatch/aw-server-rust/pull/1063) | fix(datastore): save answered writes on close after a failed commit | 14 | Linux, Windows |
| 13 | [aw-server-rust 1050](https://github.com/ActivityWatch/aw-server-rust/pull/1050) | perf(android): enable WAL query reader and omit unused events in androidQuery | 23 | Linux, Windows |
| 14 | [aw-server-rust 1033](https://github.com/ActivityWatch/aw-server-rust/pull/1033) | fix(server): start even if config.toml has an unusable address or cors entry | 33 | Linux, Windows |
| 15 | [aw-server-rust 1044](https://github.com/ActivityWatch/aw-server-rust/pull/1044) | perf(query): hold one copy of the events and of the answer in long queries | 25 | Linux, Windows |
| 16 | [aw-server-rust 1088](https://github.com/ActivityWatch/aw-server-rust/pull/1088) | fix(query): add simplify_window_titles, and fill in events without a duration, as aw-serve | 1 | Linux, Windows |
| 17 | [aw-server-rust 1051](https://github.com/ActivityWatch/aw-server-rust/pull/1051) | perf(aw-client-rust): reuse Tokio runtime across blocking AwClient calls | 23 | Linux, Windows |
| 18 | [aw-server-rust 1018](https://github.com/ActivityWatch/aw-server-rust/pull/1018) | fix(aw-sync): keep status reads safe and count distinct peer folders | 33 | Linux, Windows |
| 19 | [aw-server-rust 1052](https://github.com/ActivityWatch/aw-server-rust/pull/1052) | perf(aw-sync): skip own staging database in pull_all | 23 | Linux, Windows |
| 20 | [aw-server-rust 1024](https://github.com/ActivityWatch/aw-server-rust/pull/1024) | fix(aw-sync): sync events that were added after newer ones | 33 | Linux, Windows |
| 21 | [aw-server-rust 1000](https://github.com/ActivityWatch/aw-server-rust/pull/1000) | fix(aw-client-rust): keep heartbeats in memory while the queue file can't be written | 94 | Linux, Windows |
| 22 | [aw-server-rust 1022](https://github.com/ActivityWatch/aw-server-rust/pull/1022) | test(aw-sync): sync random histories with fixed seeds, and cover the checkpoint version | 33 | Linux, Windows |
| 23 | [aw-server-rust 775](https://github.com/ActivityWatch/aw-server-rust/pull/775) | feat(transform): all/any logical rules for categorization (carry of #486) | 13 | Linux, Windows |
| 24 | [aw-server-rust 961](https://github.com/ActivityWatch/aw-server-rust/pull/961) | fix(aw-sync): keep sealed v2 segments when the manifest is lost, and move a corrupt open t | 33 | Linux, Windows |
| – | [aw-server-rust 1017](https://github.com/ActivityWatch/aw-server-rust/pull/1017) | fix(server): let the server's own web UI write when opened by IP address or listed name (draft) | 33 | Linux, Windows |
| – | [aw-server-rust 1020](https://github.com/ActivityWatch/aw-server-rust/pull/1020) | fix(aw-sync): write this device's own sync file anew when it is damaged | 33 | Linux, Windows |
| – | [aw-server-rust 1038](https://github.com/ActivityWatch/aw-server-rust/pull/1038) | fix(datastore): save the readable events of a database that no longer opens | 23 | Linux, Windows |
| – | [aw-server-rust 1041](https://github.com/ActivityWatch/aw-server-rust/pull/1041) | perf(query): compress cached results within a 32 MiB budget | 27 | Linux, Windows |
| – | [aw-server-rust 1048](https://github.com/ActivityWatch/aw-server-rust/pull/1048) | perf(aw-sync): open one device's database at a time, so the daemon keeps 10 MB instead of  | 23 | Linux, Windows |
| – | [aw-server-rust 1058](https://github.com/ActivityWatch/aw-server-rust/pull/1058) | feat(aw-sync): leave buckets out with --exclude-buckets, and allow prefixes | 18 | Linux, Windows |
| – | [aw-server-rust 1089](https://github.com/ActivityWatch/aw-server-rust/pull/1089) | fix(aw-client): preserve category match fields and priority | 1 | Linux, Windows |
| 1 | [aw-tauri 459](https://github.com/ActivityWatch/aw-tauri/pull/459) | feat(windows): install updates without the setup wizard | 1 | Linux |
| 2 | [aw-tauri 457](https://github.com/ActivityWatch/aw-tauri/pull/457) | build(deps): bump rustls to 0.23.46 and cookie to 0.18.3 | 1 | Linux, Windows |
| 3 | [aw-tauri 438](https://github.com/ActivityWatch/aw-tauri/pull/438) | test(shutdown): avoid starving the executor in the busy-request test | 20 | Linux, Windows |
| 4 | [aw-tauri 427](https://github.com/ActivityWatch/aw-tauri/pull/427) | ci(release): drop the .deb's libc6 floor, it locks out systems the app runs on | 26 | Linux, Windows |
| 5 | [aw-tauri 458](https://github.com/ActivityWatch/aw-tauri/pull/458) | ci: rerun macOS jobs that never got a runner | 1 | Linux, Windows |
| 7 | [aw-tauri 432](https://github.com/ActivityWatch/aw-tauri/pull/432) | fix(updates): the installer's update box also stops the web UI's daily check | 18 | Linux, Windows |
| 8 | [aw-tauri 416](https://github.com/ActivityWatch/aw-tauri/pull/416) | fix(window): keep other websites out of the main window | 2 | Linux, Windows |
| 9 | [aw-tauri 359](https://github.com/ActivityWatch/aw-tauri/pull/359) | fix(manager): preserve module discovery priority and break Windows dir cycles | 70 | Linux, Windows |
| 10 | [aw-tauri 456](https://github.com/ActivityWatch/aw-tauri/pull/456) | fix(export): remove files after a reported native export failure | 1 | Linux, Windows |
| 11 | [aw-tauri 435](https://github.com/ActivityWatch/aw-tauri/pull/435) | feat(mini): open each dashboard with a fresh one-time code | 9 | Linux, Windows |
| 12 | [aw-tauri 410](https://github.com/ActivityWatch/aw-tauri/pull/410) | feat(startup): show the import of the python database in the tray | 13 | Linux, Windows |
| 13 | [aw-tauri 428](https://github.com/ActivityWatch/aw-tauri/pull/428) | fix(autostart): switch off the classic app's login entry when this app gets one | 21 | Linux, Windows |
| 14 | [aw-tauri 417](https://github.com/ActivityWatch/aw-tauri/pull/417) | fix(module-alert): say when a module was given up, and offer to start it | 0 | Linux, Windows |
| – | [aw-tauri 352](https://github.com/ActivityWatch/aw-tauri/pull/352) | feat(startup): fall back to a fixed port when the OS refuses the configured one | 27 | Linux, Windows |
| – | [aw-tauri 418](https://github.com/ActivityWatch/aw-tauri/pull/418) | feat(updates): tray toggle for beta updates, and an About dialog with the channel | 27 | Linux, Windows |
| – | [aw-tauri 429](https://github.com/ActivityWatch/aw-tauri/pull/429) | fix(window): keep the dashboard zoom after a restart | 21 | Linux, Windows |
| – | [aw-tauri 434](https://github.com/ActivityWatch/aw-tauri/pull/434) | feat(window): build the dashboard when it is opened, destroy it when it is closed | 16 | Linux, Windows |
| 1 | [aw-watcher-afk 88](https://github.com/ActivityWatch/aw-watcher-afk/pull/88) | feat(linux): treat a locked logind session as AFK | 1 | Linux, Windows |
| 2 | [aw-watcher-afk 89](https://github.com/ActivityWatch/aw-watcher-afk/pull/89) | feat(linux): treat an active microphone as not-AFK (opt-in) | 10 | Linux, Windows |
| 1 | [aw-watcher-vscode 63](https://github.com/ActivityWatch/aw-watcher-vscode/pull/63) | feat(auth): send an API key to the server (aw-watcher-vscode.apiKey) | 1 | Linux |
| 2 | [aw-watcher-vscode 61](https://github.com/ActivityWatch/aw-watcher-vscode/pull/61) | ci: publish one tested VSIX to Marketplace and Open VSX | 1 | Linux |
| 1 | [aw-watcher-web 338](https://github.com/ActivityWatch/aw-watcher-web/pull/338) | chore: set the version to 0.7.0 | 12 | Linux |
| 2 | [aw-watcher-web 354](https://github.com/ActivityWatch/aw-watcher-web/pull/354) | build(deps-dev): bump node-forge from 1.4.4 to 1.5.0 | 12 | Linux |
| 3 | [aw-watcher-web 349](https://github.com/ActivityWatch/aw-watcher-web/pull/349) | fix(exclusions): reject leading dots and empty hostname labels | 12 | Linux |
| 4 | [aw-watcher-web 327](https://github.com/ActivityWatch/aw-watcher-web/pull/327) | feat(heartbeat): record tab groups in Firefox | 47 | Linux |
| 5 | [aw-watcher-web 362](https://github.com/ActivityWatch/aw-watcher-web/pull/362) | fix(url-in-title): don't add the URL again when a page restores a saved title | 5 | Linux |
| 6 | [aw-watcher-web 339](https://github.com/ActivityWatch/aw-watcher-web/pull/339) | fix(url-in-title): keep the added URL out of recorded titles when a page clears its title | 4 | Linux |
| – | [aw-watcher-web 322](https://github.com/ActivityWatch/aw-watcher-web/pull/322) | fix(heartbeat): give each named browser profile its own bucket (draft) | 0 | Linux |
| – | [aw-watcher-web 353](https://github.com/ActivityWatch/aw-watcher-web/pull/353) | feat: only record while the browser is focused, so two open profiles both count | 0 | Linux |
| – | [aw-watcher-web 356](https://github.com/ActivityWatch/aw-watcher-web/pull/356) | feat(settings): let Chrome users turn on tab groups (draft) | 12 | Linux |
| – | [aw-watcher-web 366](https://github.com/ActivityWatch/aw-watcher-web/pull/366) | feat(heartbeat): record whether the browser is focused | 2 | Linux |
| 1 | [aw-watcher-window 210](https://github.com/ActivityWatch/aw-watcher-window/pull/210) | fix(privacy): skip rules with non-string action instead of crashing | 3 | Linux, Windows |
| 2 | [aw-watcher-window 206](https://github.com/ActivityWatch/aw-watcher-window/pull/206) | build(deps): raise pywin32 to 311, so it builds with Python 3.13 on Windows | 3 | Linux, Windows |
| 3 | [aw-watcher-window 208](https://github.com/ActivityWatch/aw-watcher-window/pull/208) | feat(macos): detect browsers that can be scripted like Chrome | 1 | Linux, Windows |
| 4 | [aw-watcher-window 211](https://github.com/ActivityWatch/aw-watcher-window/pull/211) | fix(macos): don't record private Safari windows | 1 | Linux, Windows |
| 5 | [aw-watcher-window 204](https://github.com/ActivityWatch/aw-watcher-window/pull/204) | feat(linux): opt-in timeline of the named X11 workspace in view, with a report | 4 | Linux, Windows |
| – | [aw-watcher-window 213](https://github.com/ActivityWatch/aw-watcher-window/pull/213) | fix: one event for a title that only differs in a spinner frame (draft) | 1 | Linux, Windows |
| – | [aw-watcher-window 214](https://github.com/ActivityWatch/aw-watcher-window/pull/214) | fix: hold back titles that keep changing, so a live counter can't flood the database (draft) | 0 | Linux, Windows |
| 1 | [aw-watcher-window-wayland 58](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/58) | feat: --pause-when-afk records no windows while you are away | 0 | Linux |
| 2 | [aw-webui 1643](https://github.com/ActivityWatch/aw-webui/pull/1643) | fix(categories): count Brave Origin as a browser | 1 | Linux |
| 3 | [aw-webui 1616](https://github.com/ActivityWatch/aw-webui/pull/1616) | build(deps-dev): bump webpack-merge from 5.10.0 to 6.0.1 | 31 | Linux |
| 4 | [aw-webui 1645](https://github.com/ActivityWatch/aw-webui/pull/1645) | feat(categories): say once that the second column is the rule, not on every row | 1 | Linux |
| 5 | [aw-webui 1628](https://github.com/ActivityWatch/aw-webui/pull/1628) | fix(export): keep the last range after closing Export all buckets | 10 | Linux |
| 6 | [aw-webui 1617](https://github.com/ActivityWatch/aw-webui/pull/1617) | build(deps): bump pinia/testing from 0.0.16 to 2.0.3 | 31 | Linux |
| 7 | [aw-webui 1640](https://github.com/ActivityWatch/aw-webui/pull/1640) | fix(buckets): delete, open and export the right bucket if its name has a # or ? | 1 | Linux |
| 8 | [aw-webui 1644](https://github.com/ActivityWatch/aw-webui/pull/1644) | fix(updates): show the update notice even when releases come often | 1 | Linux |
| 9 | [aw-webui 1579](https://github.com/ActivityWatch/aw-webui/pull/1579) | fix(categories): discard synced edits before switching sets | 50 | Linux |
| 10 | [aw-webui 1647](https://github.com/ActivityWatch/aw-webui/pull/1647) | fix(timeline): make the Timeline readable on a phone | 1 | Linux |
| 11 | [aw-webui 1561](https://github.com/ActivityWatch/aw-webui/pull/1561) | feat(ai-summary): summarize today or yesterday | 53 | Linux |
| 12 | [aw-webui 1595](https://github.com/ActivityWatch/aw-webui/pull/1595) | feat(top-bucket-data): follow the Activity page's device selection | 41 | Linux |
| 13 | [aw-webui 1559](https://github.com/ActivityWatch/aw-webui/pull/1559) | fix(events): saving an edit keeps the times and data nobody edited | 53 | Linux |
| 14 | [aw-webui 1560](https://github.com/ActivityWatch/aw-webui/pull/1560) | fix(top-bucket-data): follow the chosen bucket's fields | 53 | Linux |
| 15 | [aw-webui 1570](https://github.com/ActivityWatch/aw-webui/pull/1570) | feat(search): show each result in the Timeline | 53 | Linux |
| 16 | [aw-webui 1580](https://github.com/ActivityWatch/aw-webui/pull/1580) | fix(notify): keep form edits across category renames and tray toggles | 17 | Linux |
| 17 | [aw-webui 1586](https://github.com/ActivityWatch/aw-webui/pull/1586) | feat(activity): say when windows were recorded for only part of the active time | 20 | Linux |
| 18 | [aw-webui 1636](https://github.com/ActivityWatch/aw-webui/pull/1636) | fix(categories): reject saves from stale category editors | 0 | Linux |
| 19 | [aw-webui 1642](https://github.com/ActivityWatch/aw-webui/pull/1642) | fix(reports): count stopwatch time in Work Report and Billing | 1 | Linux |
| 20 | [aw-webui 1572](https://github.com/ActivityWatch/aw-webui/pull/1572) | feat(time-of-day): show when you were active, by day and device | 53 | Linux |
| 21 | [aw-webui 1279](https://github.com/ActivityWatch/aw-webui/pull/1279) | feat(annotations): add a notes/tags view for time-ranged annotations | 37 | Linux |
| – | [aw-webui 990](https://github.com/ActivityWatch/aw-webui/pull/990) | Feature/timeline filters optimization | 33 | Linux |
| – | [aw-webui 1529](https://github.com/ActivityWatch/aw-webui/pull/1529) | build(deps): bump the fullcalendar group across 1 directory with 2 updates (draft) | 31 | Linux |
| – | [aw-webui 1563](https://github.com/ActivityWatch/aw-webui/pull/1563) | fix(timeline): drop deleted events at once and keep the view when data changes | 22 | Linux |
| – | [aw-webui 1587](https://github.com/ActivityWatch/aw-webui/pull/1587) | feat(categories): match web addresses in every view, not only in Activity | 1 | Linux |
| – | [aw-webui 1601](https://github.com/ActivityWatch/aw-webui/pull/1601) | feat(summary): summarize with a local model through Ollama | 37 | Linux |
| – | [aw-webui 1609](https://github.com/ActivityWatch/aw-webui/pull/1609) | feat(categories): say which category matches everything | 22 | Linux |
| – | [aw-webui 1610](https://github.com/ActivityWatch/aw-webui/pull/1610) | feat(events): add selection and deletion to result lists | 3 | Linux |
| – | [aw-webui 1625](https://github.com/ActivityWatch/aw-webui/pull/1625) | feat(navigation): give phones the draft B side menu | 17 | Linux |
| – | [aw-webui 1641](https://github.com/ActivityWatch/aw-webui/pull/1641) | feat(activity): count browser events the extension marks as focused (draft) | 1 | Linux |
| 1 | [docs 279](https://github.com/ActivityWatch/docs/pull/279) | docs(watchers): list Safari Watcher for macOS | 1 | Linux |
| 2 | [docs 103](https://github.com/ActivityWatch/docs/pull/103) | Add CodeQL workflow for GitHub code scanning | 167 | Linux |
| 3 | [docs 256](https://github.com/ActivityWatch/docs/pull/256) | docs(security): what to do so that watchers still record with an API key | 8 | Linux |
| 4 | [docs 258](https://github.com/ActivityWatch/docs/pull/258) | docs(privacy): name what the browser extension records | 19 | Linux |
| 5 | [docs 269](https://github.com/ActivityWatch/docs/pull/269) | docs(recovery): explain placeholder identities and backup limits | 6 | Linux |
| 6 | [docs 278](https://github.com/ActivityWatch/docs/pull/278) | docs(privacy): how to remove all recorded titles and keep the app times | 1 | Linux |
| 7 | [docs 275](https://github.com/ActivityWatch/docs/pull/275) | docs: add llms.txt, a page list for AI assistants | 3 | Linux |
| 8 | [docs 270](https://github.com/ActivityWatch/docs/pull/270) | docs(migrating): restore missing settings without replacing current choices | 6 | Linux |
| 9 | [docs 255](https://github.com/ActivityWatch/docs/pull/255) | docs: how to choose and turn on notifications | 12 | Linux |

## Conflict with master

| Pull request | Title | Files |
|---|---|---|
| [activitywatch 1320](https://github.com/ActivityWatch/activitywatch/pull/1320) | refactor(ci): extract shared build setup into a composite action | .github/workflows/release.yml |
| [activitywatch.github.io 56](https://github.com/ActivityWatch/activitywatch.github.io/pull/56) | style: redesign navbar, hero section, and fix dropdown | _includes/header.pug, downloads.pug, index.pug |
| [aw-android 144](https://github.com/ActivityWatch/aw-android/pull/144) | feat(android): add configurable network access setting | aw-server-rust, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main |
| [aw-android 387](https://github.com/ActivityWatch/aw-android/pull/387) | fix(usage): exclude paused intervals from app-usage history import | README.md, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main/java |
| [aw-android 394](https://github.com/ActivityWatch/aw-android/pull/394) | feat(watcher): record phone calls in their own bucket | mobile/src/main/java/net/activitywatch/android/watcher/MediaWatcher.kt |
| [aw-android 457](https://github.com/ActivityWatch/aw-android/pull/457) | fix(usage): reconcile NTP/NITZ wall-clock shifts across session and unlock resumes | mobile/src/main/java/net/activitywatch/android/watcher/SessionEventWatcher.kt |
| [aw-android 468](https://github.com/ActivityWatch/aw-android/pull/468) | perf(web-watcher): cut redundant accessibility Binder IPCs | mobile/src/main/java/net/activitywatch/android/watcher/WebWatcher.kt |
| [aw-android 515](https://github.com/ActivityWatch/aw-android/pull/515) | fix(notify): retry when the category query returns an error object | mobile/src/test/java/net/activitywatch/android/workers/NotifyWorkerExecutionTest.kt |
| [aw-android 518](https://github.com/ActivityWatch/aw-android/pull/518) | perf(media-watcher): stop idle 15s polling, skip paused metadata IPCs, and cache app label | mobile/src/main/java/net/activitywatch/android/watcher/MediaPlaybackSegments.kt, mobile/src/main/java/net/activitywatch/android/watcher/MediaWatcher.kt |
| [aw-android 524](https://github.com/ActivityWatch/aw-android/pull/524) | perf(watcher): bound empty-unlock and screen-state UsageEvents cursors and share single qu | mobile/src/main/java/net/activitywatch/android/parser/SessionParser.kt, mobile/src/main/java/net/activitywatch/android/watcher/SessionEventWatcher.kt |
| [aw-android 527](https://github.com/ActivityWatch/aw-android/pull/527) | feat(i18n): add Simplified Chinese (zh-CN) strings and extract layout/menu text | mobile/src/main/res/layout/activity_auth_settings.xml |
| [aw-android 532](https://github.com/ActivityWatch/aw-android/pull/532) | feat(i18n): extract dynamic Kotlin UI strings and add zh-CN translations | mobile/src/main/java/net/activitywatch/android/AuthSettingsActivity.kt, mobile/src/main/res/layout/activity_auth_settings.xml |
| [aw-client-js 51](https://github.com/ActivityWatch/aw-client-js/pull/51) | feat: opt-in persistent query cache | src/aw-client.ts |
| [aw-import-ical 3](https://github.com/ActivityWatch/aw-import-ical/pull/3) | build(deps): bump urllib3 from 1.26.4 to 1.26.5 | poetry.lock |
| [aw-import-ical 4](https://github.com/ActivityWatch/aw-import-ical/pull/4) | build(deps): bump protobuf from 3.16.0 to 3.18.3 | poetry.lock |
| [aw-import-ical 6](https://github.com/ActivityWatch/aw-import-ical/pull/6) | build(deps): bump certifi from 2020.12.5 to 2022.12.7 | poetry.lock |
| [aw-notify-rs 34](https://github.com/ActivityWatch/aw-notify-rs/pull/34) | feat:distraction alerts | src/main.rs |
| [aw-qt 107](https://github.com/ActivityWatch/aw-qt/pull/107) | feat: set aw-server-rust in default config | tests/test_persist_toggles.py |
| [aw-research 13](https://github.com/ActivityWatch/aw-research/pull/13) | Various Fixes in the defaults for classify | aw_research/classify.py |
| [aw-server-rust 122](https://github.com/ActivityWatch/aw-server-rust/pull/122) | WIP: Query2 test make variables get consumed | Makefile, aw-query/benches/benchmark.rs, aw-query/src/ast.rs, aw-query/src/interpret.rs |
| [aw-server-rust 183](https://github.com/ActivityWatch/aw-server-rust/pull/183) | aw-query: Add preprocessing and refcounting | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-query/src/lib.rs |
| [aw-server-rust 635](https://github.com/ActivityWatch/aw-server-rust/pull/635) | build(deps): bump quinn-proto from 0.11.14 to 0.11.16 | Cargo.lock |
| [aw-server-rust 786](https://github.com/ActivityWatch/aw-server-rust/pull/786) | feat(datastore): add device_id column, v6→v7 migration (UNIQUE(device_id, name)) | aw-datastore/src/datastore.rs, aw-datastore/src/legacy_import.rs |
| [aw-server-rust 789](https://github.com/ActivityWatch/aw-server-rust/pull/789) | fix(aw-sync): replace destination-as-marker cursor with per-source rowid cursor | aw-sync/README.md, aw-sync/src/accessmethod.rs, aw-sync/src/sync.rs |
| [aw-server-rust 943](https://github.com/ActivityWatch/aw-server-rust/pull/943) | perf(aw-sync): eliminate no-op event-count scans, eager boundary fetches, and unchanged pe | aw-sync/src/accessmethod.rs, aw-sync/src/sync.rs |
| [aw-server-rust 944](https://github.com/ActivityWatch/aw-server-rust/pull/944) | perf(transform,query): add RegexSet classify fast path, cross-query memo, and zero-rewrap  | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-transform/Cargo.toml, aw-transform/src/classify.rs |
| [aw-tauri 198](https://github.com/ActivityWatch/aw-tauri/pull/198) | feat: settings webui | src-tauri/src/autostart.rs, src-tauri/src/lib.rs |
| [aw-tauri 268](https://github.com/ActivityWatch/aw-tauri/pull/268) | build(deps): bump winreg from 0.55.0 to 0.56.0 in /src-tauri | src-tauri/Cargo.lock |
| [aw-tauri 360](https://github.com/ActivityWatch/aw-tauri/pull/360) | perf(dirs,logging): avoid redundant create_dir_all syscalls and log cleanup stats | src-tauri/src/logging.rs |
| [aw-watcher-afk 71](https://github.com/ActivityWatch/aw-watcher-afk/pull/71) | Add Wayland support by providing evdev and libinput backends | aw_watcher_afk/listeners.py, aw_watcher_afk/unix.py, poetry.lock, pyproject.toml |
| [aw-watcher-afk 107](https://github.com/ActivityWatch/aw-watcher-afk/pull/107) | feat(macos): opt-in --detect-media keeps not-afk while the frontmost app holds a display a | aw_watcher_afk/macos.py |
| [aw-watcher-afk 111](https://github.com/ActivityWatch/aw-watcher-afk/pull/111) | feat: count video and calls as activity on Windows, macOS and Linux (opt-in) | aw_watcher_afk/windows.py, tests/test_afk_windows_lock.py |
| [aw-watcher-vscode 56](https://github.com/ActivityWatch/aw-watcher-vscode/pull/56) | feat: track non-editor tabs and keep time while the window has focus | src/extension.ts |
| [aw-watcher-web 190](https://github.com/ActivityWatch/aw-watcher-web/pull/190) | Feature/43689 Domain Access Blocking | .github/workflows/build.yml, .github/workflows/codeql.yml, .github/workflows/lint.yml, src/background/helpers.ts |
| [aw-watcher-web 260](https://github.com/ActivityWatch/aw-watcher-web/pull/260) | feat: add option to only track when browser is focused | src/background/heartbeat.ts, src/background/main.ts, src/settings/main.ts, src/storage.ts |
| [aw-watcher-web 296](https://github.com/ActivityWatch/aw-watcher-web/pull/296) | feat(background): find aw-tauri on its fallback port when the default does not answer | src/background/client.ts, src/background/main.ts, src/background/serverUrl.ts, tests/server-url.test.ts |
| [aw-watcher-web 311](https://github.com/ActivityWatch/aw-watcher-web/pull/311) | feat(heartbeat): record the video-call tabs that are open in a separate bucket | src/background/client.ts |
| [aw-watcher-web 359](https://github.com/ActivityWatch/aw-watcher-web/pull/359) | feat(i18n): add WebExtension i18n and Simplified Chinese (zh_CN) translations | tests/shared-bucket.test.mjs |
| [aw-watcher-window 122](https://github.com/ActivityWatch/aw-watcher-window/pull/122) | feat: add WhatsApp chat name tracking for macOS | aw_watcher_window/printAppStatus.jxa |
| [aw-watcher-window 150](https://github.com/ActivityWatch/aw-watcher-window/pull/150) | fix(macos): give Swift helper a bundle identity so its permission entry is created automat | .github/workflows/build.yml, Makefile, aw_watcher_window/macos.swift, aw_watcher_window/macos_permissions.py |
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
| [aw-webui 1556](https://github.com/ActivityWatch/aw-webui/pull/1556) | categories: keep same-named categories within one set | src/App.vue, src/components/SelectableVisualization.vue, src/components/UncategorizedNotification.vue, src/queries.ts |
| [aw-webui 1608](https://github.com/ActivityWatch/aw-webui/pull/1608) | fix(queries): match serializeCategories escaping in category filter/hide lists | src/util/timelineCategories.ts, src/util/workReport.ts |
| [aw-webui 1620](https://github.com/ActivityWatch/aw-webui/pull/1620) | fix(i18n): fill 25 missing Traditional Chinese translations | src/i18n/locales/zh-TW.ts |
| [aw-webui 1622](https://github.com/ActivityWatch/aw-webui/pull/1622) | feat: move the web interface to Vue 3 | package-lock.json, src/App.vue, src/components/Header.vue, src/views/activity/Activity.vue |
