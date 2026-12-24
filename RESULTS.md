# ActivityWatch: which open pull requests work on today's master?

Checked 2026-12-24 10:13 UTC. 448 open: **273 fit and pass**, **18 break something**, 73 conflict, 84 not tested.

"Pass" means: merged into master, the project's own tests fail nowhere they don't fail on master too. It says nothing about whether the change is wanted.

Master itself fails: activitywatch on ubuntu-24.04 (tests: scripts/tests/test_configure_tauri_release.py::test_endpoint_drift_fails_closed, scripts/tests/test_configure_tauri_release.py::test_malformed_public_key); activitywatch on windows-latest (tests: scripts/tests/test_abi_gate.py::test_archive_without_elfs_fails, scripts/tests/test_abi_gate.py::test_broken_file_tool_fails, scripts/tests/test_abi_gate); aw-qt on windows-latest (tests: tests/test_autostart.py::TestLinuxBackend::test_disable_writes_hidden_override_when_system_entry_exists, tests/test_autostart.py::TestLinuxBackend::test_)

## Break something

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [activitywatch 1633](https://github.com/ActivityWatch/activitywatch/pull/1633) | fix(changelog): start stable research notes from the last stable research releas | Windows | tests: scripts/tests/test_build_changelog.py::test_research_prerelease_starts_from_the_nearest_research_tag; tests: scripts/tests/test_build_changelog.py::test_research_stable_promoted_from_a_beta_commit_skips_that_beta and 2 more |
| [activitywatch 1657](https://github.com/ActivityWatch/activitywatch/pull/1657) | fix(package): find every Mach-O file when signing the Tauri app | Windows | tests: scripts/tests/test_build_app_tauri_list_macho.py::test_list_macho_fails_when_find_fails; tests: scripts/tests/test_build_app_tauri_list_macho.py::test_lists_macho_paths_including_quotes_and_spaces |
| [aw-client-js 54](https://github.com/ActivityWatch/aw-client-js/pull/54) | feat(client): add opt-in heartbeat pre-merging buffer | Linux | lint: 7 problems (0 errors, 7 warnings) |
| [aw-qt 153](https://github.com/ActivityWatch/aw-qt/pull/153) | fix(manager): refuse to adopt a server that serves another user's datastore | Linux, Windows | tests: tests/test_foreign_server.py::test_identity_read_is_bounded[False-False] |
| [aw-server 241](https://github.com/ActivityWatch/aw-server/pull/241) | build(deps): bump flask from 2.3.3 to 3.0.3 | Linux, Windows | tests:  from .custom_static import get_custom_static_blueprint \| aw_server/custom_static.py:24: in <module> \|     from flask import ( \| E   ImportError: cannot import name 'escape' from 'flask' (/home/runner/.cache/pypoetry/virtualenvs/aw-server-tlVigUtl-py |
| [aw-server-rust 786](https://github.com/ActivityWatch/aw-server-rust/pull/786) | feat(datastore): add device_id column, v6→v7 migration (UNIQUE(device_id, name)) | Linux, Windows | tests: error[E0063]: missing field `device_id` in initializer of `Bucket` |
| [aw-server-rust 842](https://github.com/ActivityWatch/aw-server-rust/pull/842) | build(deps): bump sha2 from 0.10.9 to 0.11.1 | Linux, Windows | sync-v2: error[E0277]: the trait bound `Array<u8, UInt<UInt<UInt<UInt<_, B0>, B0>, B0>, B0>>: LowerHex` is not satisfied |
| [aw-watcher-afk 81](https://github.com/ActivityWatch/aw-watcher-afk/pull/81) | feat: add HTTP Basic Auth support for nginx reverse proxy | Linux, Windows | tests: tests/test_afk_startup.py::OfflineStartupTests::test_records_offline_then_creates_bucket_before_replaying; tests: tests/test_afk_startup.py::OfflineStartupTests::test_shutdown_offline_preserves_queued_heartbeats |
| [aw-watcher-web 252](https://github.com/ActivityWatch/aw-watcher-web/pull/252) | feat: opt-in setting to pause heartbeats while browser is unfocused | Linux | tests: a failed hostname lookup still lets heartbeats through; tests: startup missed gain reserves a resume boundary before sending and 1 more |
| [aw-watcher-web 255](https://github.com/ActivityWatch/aw-watcher-web/pull/255) | feat(media): capture opt-in background audible tab sets | Linux | tests: 22m[33m1 skipped[39m[90m (4)[39m \| [2m      Tests [22m [1m[32m20 passed[39m[22m[2m \| [22m[33m1 skipped[39m[90m (21)[39m \| [2m   Start at [22m 10:14:10 \| [2m   Duration [22m 621ms[2m (tests 66%, transform 21%, import 11%, worker  |
| [aw-watcher-web 272](https://github.com/ActivityWatch/aw-watcher-web/pull/272) | feat(popup): add inapp-first-week nudge for new heavy users | Linux | tests: an earlier support-nudge dismissal also hides the first-week nudge; tests: clamps the query window to the install date and 4 more |
| [aw-watcher-web 273](https://github.com/ActivityWatch/aw-watcher-web/pull/273) | feat(settings): add option to strip URL path from events | Linux | tests: tests/heartbeat-backlog.test.mjs |
| [aw-watcher-web 280](https://github.com/ActivityWatch/aw-watcher-web/pull/280) | feat: optionally include the page referrer in events | Linux | tests: tests/heartbeat-backlog.test.mjs; tests: tests/referrer.test.mjs |
| [aw-webui 1160](https://github.com/ActivityWatch/aw-webui/pull/1160) | feat(timespiral): rewrite as a zoomable log-spiral of categorized activity | Linux | locales:   uk      889/923   96.3% \|   ur      878/923   95.1% \|   zh-CN   895/923   97.0% \|   zh-TW   903/923   97.8% \|  \| Locale check FAILED. |
| [aw-webui 1253](https://github.com/ActivityWatch/aw-webui/pull/1253) | build(deps): bump fullcalendar/timegrid from 5.11.5 to 6.1.22 | Linux | tests: categorized calendar (#200) › defaults to merged category intervals, coloured from the nearest coloured parent; tests: categorized calendar (#200) › falls back to raw bucket events when no categorized stream is available and 2 more |
| [aw-webui 1360](https://github.com/ActivityWatch/aw-webui/pull/1360) | feat(buckets): one export dialog with the Timeline's range and optional CSV time | Linux | locales:   uk      890/924   96.3% \|   ur      890/924   96.3% \|   zh-CN   896/924   97.0% \|   zh-TW   908/924   98.3% \|  \| Locale check FAILED.; tests: i18n › Traditional Chinese messages keep every interpolation placeholder from English |
| [aw-webui 1438](https://github.com/ActivityWatch/aw-webui/pull/1438) | fix(categories): keep untouched implicit parents out of persisted sets | Linux | tests: implicit category parent identity across save and reload (#1430) › renamed implicit parents stay implicit across saves and reload; tests: implicit category parent identity across save and reload (#1430) › renaming onto an untouched generated parent rema |
| [aw-webui 1450](https://github.com/ActivityWatch/aw-webui/pull/1450) | build(deps): bump vue-i18n from 8.28.2 to 11.4.22 | Linux | install: npm error /home/runner/.npm/_logs/2026-12-24T10_18_23_404Z-eresolve-report.txt; install: npm error A complete log of this run can be found in: /home/runner/.npm/_logs/2026-12-24T10_18_23_404Z-debug-0.log and 1 more |

## Pass alone, but break together with others that pass

These need a change once the ones listed for the same repo further down are in.

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [aw-qt 164](https://github.com/ActivityWatch/aw-qt/pull/164) | fix(tray): report unavailable server ports instead of restart loops | macOS | tests: tests/test_supporter_menu.py::test_notify_item_waits_for_a_server_that_starts_late; tests: tests/test_supporter_menu.py::test_notify_malformed_response_keeps_last_value[\xff] |
| [aw-server-rust 775](https://github.com/ActivityWatch/aw-server-rust/pull/775) | feat(transform): and/or logical rules for categorization (carry of #486) | Linux | tests: query_tests::test_logical_rules |
| [aw-server-rust 897](https://github.com/ActivityWatch/aw-server-rust/pull/897) | fix(aw-sync): status no longer calls the daemon's own 2-level staging db orphane | Linux | sync-v2: error[E0061]: this function takes 6 arguments but 5 arguments were supplied; tests: error[E0061]: this function takes 6 arguments but 5 arguments were supplied |
| [aw-webui 1368](https://github.com/ActivityWatch/aw-webui/pull/1368) | feat(i18n): add Korean (ko) locale | Linux | locales:   uk      886/931   95.2% \|   ur      886/931   95.2% \|   zh-CN   920/931   98.8% \|   zh-TW   912/931   98.0% \|  \| Locale check FAILED. |

## Fit and pass

In an order in which they go in one after another: the numbered ones were also tested together. A dash means that it collides with one of them, so it needs an update once that one is in.

| Order | Pull request | Title | Behind | Tested on |
|---:|---|---|---:|---|
| 1 | [activitywatch 1664](https://github.com/ActivityWatch/activitywatch/pull/1664) | build(deps): bump aw-tauri to 412be95 (restart modules that exit 0) | 1 | Linux, Windows |
| 2 | [activitywatch 1591](https://github.com/ActivityWatch/activitywatch/pull/1591) | build(deps): bump softprops/action-gh-release from 3.0.0 to 3.0.4 | 42 | Linux, Windows |
| 3 | [activitywatch 1333](https://github.com/ActivityWatch/activitywatch/pull/1333) | build(deps): bump ridedott/merge-me-action from e45e8ab1dd3d3dc1d27b8c0a3f465e40e8c9fb8e t | 184 | Linux, Windows |
| 4 | [activitywatch 1595](https://github.com/ActivityWatch/activitywatch/pull/1595) | chore: fix typo in comments | 42 | Linux, Windows |
| 5 | [activitywatch 1612](https://github.com/ActivityWatch/activitywatch/pull/1612) | docs: show nightly release status in README badge | 32 | Linux, Windows |
| 6 | [activitywatch 1647](https://github.com/ActivityWatch/activitywatch/pull/1647) | ci(greetings): greet first-time fork contributors instead of failing | 6 | Linux, Windows |
| 7 | [activitywatch 1622](https://github.com/ActivityWatch/activitywatch/pull/1622) | ci(e2e): upload Linux watcher logs, and don't fail the job when the upload fails | 6 | Linux, Windows |
| 8 | [activitywatch 1588](https://github.com/ActivityWatch/activitywatch/pull/1588) | build(deps): bump dtolnay/rust-toolchain from 3c5f7ea28cd621ae0bf5283f0e981fb97b8a7af9 to  | 42 | Linux, Windows |
| 9 | [activitywatch 1662](https://github.com/ActivityWatch/activitywatch/pull/1662) | fix(e2e): refuse to unpack into a non-empty directory | 3 | Linux, Windows |
| 10 | [activitywatch 1624](https://github.com/ActivityWatch/activitywatch/pull/1624) | fix(e2e): measure AFK phase coverage as a union so duplicate events don't count twice | 15 | Linux, Windows |
| 11 | [activitywatch 1645](https://github.com/ActivityWatch/activitywatch/pull/1645) | fix(windows): leave autostart to aw-tauri instead of adding a startup shortcut | 6 | Linux, Windows |
| 12 | [activitywatch 1491](https://github.com/ActivityWatch/activitywatch/pull/1491) | docs: expand contributor onboarding | 102 | Linux, Windows |
| 13 | [activitywatch 1655](https://github.com/ActivityWatch/activitywatch/pull/1655) | fix(packaging): write numeric CFBundleVersion in Tauri macOS bundle | 6 | Linux, Windows |
| 14 | [activitywatch 1354](https://github.com/ActivityWatch/activitywatch/pull/1354) | Feature/browser activity classifier | 228 | Linux, Windows |
| 15 | [activitywatch 1665](https://github.com/ActivityWatch/activitywatch/pull/1665) | feat(release): put a summary for users on top of the release page | 1 | Linux, Windows |
| 16 | [activitywatch 1576](https://github.com/ActivityWatch/activitywatch/pull/1576) | fix(windows): remove aw-tauri's login Run value on uninstall | 37 | Linux, Windows |
| 17 | [activitywatch 1625](https://github.com/ActivityWatch/activitywatch/pull/1625) | fix(e2e): report a corrupt DEFLATE ZIP member as a setup error | 5 | Linux, Windows |
| 18 | [activitywatch 1623](https://github.com/ActivityWatch/activitywatch/pull/1623) | fix(e2e): keep the install log tail when an installer times out | 15 | Linux, Windows |
| 19 | [activitywatch 1618](https://github.com/ActivityWatch/activitywatch/pull/1618) | fix(deb): order nightly dev builds by commit time, not git hash | 24 | Linux, Windows |
| 22 | [activitywatch 1653](https://github.com/ActivityWatch/activitywatch/pull/1653) | fix(release): staple the macOS app before packing it into the DMG | 6 | Linux, Windows |
| 23 | [activitywatch 1619](https://github.com/ActivityWatch/activitywatch/pull/1619) | fix(e2e): fail when the entry point ignores SIGTERM | 0 | Linux, Windows |
| 24 | [activitywatch 1617](https://github.com/ActivityWatch/activitywatch/pull/1617) | ci(e2e): run Linux Qt bundles with a system tray | 5 | Linux, Windows |
| 25 | [activitywatch 1646](https://github.com/ActivityWatch/activitywatch/pull/1646) | fix(packaging): harden package-appimage.sh with set -euo pipefail and pinned SHA-256 tools | 6 | Linux, Windows |
| 26 | [activitywatch 1620](https://github.com/ActivityWatch/activitywatch/pull/1620) | feat(updater): republish standard latest.json to the beta feed | 15 | Linux, Windows |
| 27 | [activitywatch 1634](https://github.com/ActivityWatch/activitywatch/pull/1634) | fix(research): ship the export sanitizer in Tauri builds, filter aw-awatcher titles | 5 | Linux, Windows |
| – | [activitywatch 1627](https://github.com/ActivityWatch/activitywatch/pull/1627) | ci(release): gate macOS legs by path, add concurrency/paths-ignore, share webui, fix rust- | 12 | Linux, Windows |
| – | [activitywatch 1638](https://github.com/ActivityWatch/activitywatch/pull/1638) | feat(e2e): add --switch-to distribution-switch leg to bundle_e2e.py | 5 | Linux, Windows |
| – | [activitywatch 1648](https://github.com/ActivityWatch/activitywatch/pull/1648) | feat(windows): installer privacy page with update-check opt-out | 6 | Linux, Windows |
| 1 | [aw-client 67](https://github.com/ActivityWatch/aw-client/pull/67) | Add matrix clients to Comms::IM list | 3 | Linux, Windows |
| 2 | [aw-client 108](https://github.com/ActivityWatch/aw-client/pull/108) | fix: use n parameter in print_top and remove unused limit in get_eventcount | 42 | Linux, Windows |
| 3 | [aw-client 183](https://github.com/ActivityWatch/aw-client/pull/183) | build(deps): allow aw-core 0.6.x | 2 | Linux, Windows |
| 4 | [aw-client 138](https://github.com/ActivityWatch/aw-client/pull/138) | fix(cli): default query --start/--stop to the system time zone | 3 | Linux, Windows |
| 5 | [aw-client 181](https://github.com/ActivityWatch/aw-client/pull/181) | fix(client): tolerate concurrent queue directory creation | 2 | Linux, Windows |
| 6 | [aw-client 182](https://github.com/ActivityWatch/aw-client/pull/182) | fix(classes): keep an explicitly saved empty category tree empty | 2 | Linux, Windows |
| 7 | [aw-client 141](https://github.com/ActivityWatch/aw-client/pull/141) | fix(client): persist observed heartbeat tails on disconnect | 22 | Linux, Windows |
| – | [aw-client 127](https://github.com/ActivityWatch/aw-client/pull/127) | feat(queue): merge queued heartbeats per bucket before dispatch | 2 | Linux, Windows |
| – | [aw-client 140](https://github.com/ActivityWatch/aw-client/pull/140) | fix(client): bound startup and queued HTTP inactivity waits | 0 | Linux, Windows |
| – | [aw-client 171](https://github.com/ActivityWatch/aw-client/pull/171) | fix(client): keep registered buckets across disconnect/connect | 0 | Linux, Windows |
| 1 | [aw-client-js 76](https://github.com/ActivityWatch/aw-client-js/pull/76) | build(deps-dev): bump flatted from 3.3.3 to 3.6.1 | 0 | Linux |
| 2 | [aw-client-js 77](https://github.com/ActivityWatch/aw-client-js/pull/77) | build(deps-dev): bump js-yaml from 4.1.0 to 4.3.3 | 0 | Linux |
| 3 | [aw-client-js 74](https://github.com/ActivityWatch/aw-client-js/pull/74) | build(deps-dev): bump brace-expansion from 1.1.11 to 1.1.22 | 0 | Linux |
| – | [aw-client-js 75](https://github.com/ActivityWatch/aw-client-js/pull/75) | build(deps): bump serialize-javascript and mocha | 0 | Linux |
| 1 | [aw-core 237](https://github.com/ActivityWatch/aw-core/pull/237) | fix(models): make Event.__ne__ consistent with __eq__ | 0 | Linux, Windows |
| 2 | [aw-core 235](https://github.com/ActivityWatch/aw-core/pull/235) | fix(transform): leave events without the key alone in simplify_string | 0 | Linux, Windows |
| 3 | [aw-core 227](https://github.com/ActivityWatch/aw-core/pull/227) | ci: enable pip cache, bump actions, and add job timeouts | 2 | Linux, Windows |
| 4 | [aw-core 236](https://github.com/ActivityWatch/aw-core/pull/236) | fix(query): reject category names that aren't lists of strings | 0 | Linux, Windows |
| 5 | [aw-core 239](https://github.com/ActivityWatch/aw-core/pull/239) | fix(query): report extreme literals as parse errors | 0 | Linux, Windows |
| 6 | [aw-core 240](https://github.com/ActivityWatch/aw-core/pull/240) | fix(dirs): reject unsafe AW_PROFILE names | 0 | Linux, Windows |
| 7 | [aw-core 225](https://github.com/ActivityWatch/aw-core/pull/225) | fix(datastore): don't treat a locked database as malformed | 2 | Linux, Windows |
| 8 | [aw-core 221](https://github.com/ActivityWatch/aw-core/pull/221) | fix(peewee): store events sent with an id that does not exist | 4 | Linux, Windows |
| 9 | [aw-core 243](https://github.com/ActivityWatch/aw-core/pull/243) | fix(transform): don't log a warning for every overlap in flood() | 0 | Linux, Windows |
| 10 | [aw-core 206](https://github.com/ActivityWatch/aw-core/pull/206) | feat(classify): per-field patterns on the existing regex rule | 10 | Linux, Windows |
| 11 | [aw-core 238](https://github.com/ActivityWatch/aw-core/pull/238) | fix(transform): preserve outer event tail after nested differing-data event | 0 | Linux, Windows |
| 12 | [aw-core 242](https://github.com/ActivityWatch/aw-core/pull/242) | fix(sqlite): make SqliteStorage work under aw-server's request threads | 0 | Linux, Windows |
| – | [aw-core 177](https://github.com/ActivityWatch/aw-core/pull/177) | feat(datastore): add device_id column, v1→v2 migration (UNIQUE(device_id, id)) | 10 | Linux, Windows |
| – | [aw-core 197](https://github.com/ActivityWatch/aw-core/pull/197) | fix(peewee): retain accepted long events in overlap queries | 5 | Linux, Windows |
| – | [aw-core 220](https://github.com/ActivityWatch/aw-core/pull/220) | fix(datastore): keep every readable event when recovering a malformed database | 4 | Linux, Windows |
| – | [aw-core 226](https://github.com/ActivityWatch/aw-core/pull/226) | perf(peewee,transform): stream SQL get_events, short-circuit date math, and optimize trans | 2 | Linux, Windows |
| – | [aw-core 244](https://github.com/ActivityWatch/aw-core/pull/244) | fix(transform): don't let one slow category regex freeze the server | 0 | Linux, Windows |
| 1 | [aw-notify-rs 52](https://github.com/ActivityWatch/aw-notify-rs/pull/52) | fix: use the server's startOfDay setting instead of a fixed 04:00 day start | 0 | Linux, Windows |
| 2 | [aw-notify-rs 50](https://github.com/ActivityWatch/aw-notify-rs/pull/50) | fix: bump aw-client-rust and test check-in against Python aw-server | 0 | Linux, Windows |
| – | [aw-notify-rs 34](https://github.com/ActivityWatch/aw-notify-rs/pull/34) | feat:distraction alerts (draft) | 2 | Linux, Windows |
| 1 | [aw-qt 181](https://github.com/ActivityWatch/aw-qt/pull/181) | build(deps): allow aw-core 0.6.x | 0 | Linux, Windows |
| 2 | [aw-qt 176](https://github.com/ActivityWatch/aw-qt/pull/176) | fix(tray): stop the modules when aw-qt exits for lack of a system tray | 3 | Linux, Windows |
| 3 | [aw-qt 107](https://github.com/ActivityWatch/aw-qt/pull/107) | feat: set aw-server-rust in default config | 19 | Linux, Windows |
| 4 | [aw-qt 155](https://github.com/ActivityWatch/aw-qt/pull/155) | fix(tray): strip bundled Qt plugin paths from opener env in frozen Linux builds | 12 | Linux, Windows |
| 5 | [aw-qt 180](https://github.com/ActivityWatch/aw-qt/pull/180) | fix(manager): kill a module that doesn't exit after terminate() | 0 | Linux, Windows |
| 6 | [aw-qt 178](https://github.com/ActivityWatch/aw-qt/pull/178) | feat(startup): notify user when aw-server-rust holds data for the profile | 0 | Linux, Windows |
| 7 | [aw-qt 175](https://github.com/ActivityWatch/aw-qt/pull/175) | fix(tray): wait for aw-server before offering the notifications toggle | 3 | Linux, Windows |
| 8 | [aw-qt 164](https://github.com/ActivityWatch/aw-qt/pull/164) | fix(tray): report unavailable server ports instead of restart loops | 6 | Linux, Windows |
| – | [aw-qt 135](https://github.com/ActivityWatch/aw-qt/pull/135) | fix: handle disconnected launcher output | 11 | Linux, Windows |
| – | [aw-qt 161](https://github.com/ActivityWatch/aw-qt/pull/161) | fix(tray): one failing module no longer stops crash recovery for the rest | 6 | Linux, Windows |
| – | [aw-qt 165](https://github.com/ActivityWatch/aw-qt/pull/165) | fix(deps): bundle Qt 6.12 on macOS to stop the macOS 27 tray-click crash | 5 | Linux, Windows |
| – | [aw-qt 171](https://github.com/ActivityWatch/aw-qt/pull/171) | fix(main): stop modules on SIGTERM/SIGINT during startup, before the tray installs its han | 3 | Linux, Windows |
| 1 | [aw-server 185](https://github.com/ActivityWatch/aw-server/pull/185) | ci: bump codeql and checkout actions version | 57 | Linux, Windows |
| 2 | [aw-server 191](https://github.com/ActivityWatch/aw-server/pull/191) | build(deps): bump flask-cors from 4.0.0 to 5.0.0 | 19 | Linux, Windows |
| 3 | [aw-server 216](https://github.com/ActivityWatch/aw-server/pull/216) | fix(custom_static): import escape from markupsafe for Flask 3 compatibility | 33 | Linux, Windows |
| 4 | [aw-server 261](https://github.com/ActivityWatch/aw-server/pull/261) | fix(csv_export): replace lone surrogates so UTF-8 streaming never truncates | 6 | Linux, Windows |
| 5 | [aw-server 258](https://github.com/ActivityWatch/aw-server/pull/258) | fix(rest): read all uploaded files in /api/0/import | 6 | Linux, Windows |
| 7 | [aw-server 260](https://github.com/ActivityWatch/aw-server/pull/260) | fix(rest): accept partial JSON object in PUT /0/buckets/<id> | 6 | Linux, Windows |
| 8 | [aw-server 259](https://github.com/ActivityWatch/aw-server/pull/259) | fix(api): handle missing/non-JSON log file and double-tuple return in get_log | 6 | Linux, Windows |
| 9 | [aw-server 253](https://github.com/ActivityWatch/aw-server/pull/253) | fix(csv): preserve large integers and run new server regressions | 4 | Linux, Windows |
| 10 | [aw-server 255](https://github.com/ActivityWatch/aw-server/pull/255) | fix(api): drop the ?force=1 requirement on DELETE /api/0/buckets/<id> | 8 | Linux, Windows |
| 11 | [aw-server 256](https://github.com/ActivityWatch/aw-server/pull/256) | fix(api): reject non-finite numbers in event data | 5 | Linux, Windows |
| 12 | [aw-server 249](https://github.com/ActivityWatch/aw-server/pull/249) | fix: move unreadable settings.json aside instead of failing to start … | 10 | Linux, Windows |
| 13 | [aw-server 267](https://github.com/ActivityWatch/aw-server/pull/267) | fix(profile): honor AW_PROFILE when no profile flag is given | 5 | Linux, Windows |
| 14 | [aw-server 272](https://github.com/ActivityWatch/aw-server/pull/272) | fix(surrogates): skip repair slow path for valid surrogate pairs | 4 | Linux, Windows |
| 15 | [aw-server 278](https://github.com/ActivityWatch/aw-server/pull/278) | fix(export): skip buckets deleted while an export is streaming | 2 | Linux, Windows |
| 16 | [aw-server 284](https://github.com/ActivityWatch/aw-server/pull/284) | fix(api): repair bucket metadata and reject colliding keys before writing | 1 | Linux, Windows |
| 17 | [aw-server 282](https://github.com/ActivityWatch/aw-server/pull/282) | fix(query): key the query cache on name and period offset | 2 | Linux, Windows |
| 18 | [aw-server 248](https://github.com/ActivityWatch/aw-server/pull/248) | fix(config): match configured CORS origin patterns in full, warn on non-string api_key | 10 | Linux, Windows |
| – | [aw-server 209](https://github.com/ActivityWatch/aw-server/pull/209) | fix(api): return 400 for invalid event writes (timestamps and storage rejections) | 2 | Linux, Windows |
| – | [aw-server 239](https://github.com/ActivityWatch/aw-server/pull/239) | Update Flask and Werkzeug to patched 3.1 releases | 11 | Linux, Windows |
| – | [aw-server 268](https://github.com/ActivityWatch/aw-server/pull/268) | feat(settings): apply the category triple as one atomic revision | 5 | Linux, Windows |
| – | [aw-server 277](https://github.com/ActivityWatch/aw-server/pull/277) | build(deps): repin aw-core to 0e54ea8 to pick up ActivityWatch/aw-core#212 | 2 | Linux, Windows |
| – | [aw-server 279](https://github.com/ActivityWatch/aw-server/pull/279) | fix(api): publish device_id with os.link so first callers share one id | 2 | Linux, Windows |
| – | [aw-server 280](https://github.com/ActivityWatch/aw-server/pull/280) | fix(query): stop a query when its client has disconnected | 2 | Linux, Windows |
| – | [aw-server 281](https://github.com/ActivityWatch/aw-server/pull/281) | fix(rest): return 400 on overflowing duration, timestamp, or pulsetime | 2 | Linux, Windows |
| – | [aw-server 283](https://github.com/ActivityWatch/aw-server/pull/283) | fix(rest): return 400 when surrogate repair exceeds the recursion limit | 1 | Linux, Windows |
| 1 | [aw-server-rust 947](https://github.com/ActivityWatch/aw-server-rust/pull/947) | ci: gate debug binary artifact uploads to branch pushes and bound retention | 11 | Linux, Windows |
| 2 | [aw-server-rust 979](https://github.com/ActivityWatch/aw-server-rust/pull/979) | test(classify): make the not-cached regex test hold on 32-bit targets | 0 | Linux, Windows |
| 3 | [aw-server-rust 945](https://github.com/ActivityWatch/aw-server-rust/pull/945) | test(api): pin that bucket DELETE needs no ?force=1 outside testing mode | 12 | Linux, Windows |
| 4 | [aw-server-rust 971](https://github.com/ActivityWatch/aw-server-rust/pull/971) | fix(sync): refuse out-of-range event durations in v2 segments | 2 | Linux, Windows |
| 5 | [aw-server-rust 830](https://github.com/ActivityWatch/aw-server-rust/pull/830) | fix(datastore): resync worker caches after a failed commit | 69 | Linux, Windows |
| 6 | [aw-server-rust 879](https://github.com/ActivityWatch/aw-server-rust/pull/879) | fix(aw-sync): don't flag events clipped by a dedupe page cut as duplicates | 40 | Linux, Windows |
| 7 | [aw-server-rust 970](https://github.com/ActivityWatch/aw-server-rust/pull/970) | build(deps): bump fs4 from 0.13 to 1.1.1 | 2 | Linux, Windows |
| 8 | [aw-server-rust 976](https://github.com/ActivityWatch/aw-server-rust/pull/976) | fix(transform): don't log a warning for every overlap in flood() | 0 | Linux, Windows |
| 9 | [aw-server-rust 975](https://github.com/ActivityWatch/aw-server-rust/pull/975) | fix(aw-sync): let status run while the daemon does | 2 | Linux, Windows |
| 10 | [aw-server-rust 911](https://github.com/ActivityWatch/aw-server-rust/pull/911) | fix(datastore): return settings SQL errors without killing worker | 25 | Linux, Windows |
| 11 | [aw-server-rust 933](https://github.com/ActivityWatch/aw-server-rust/pull/933) | fix(aw-sync): status no longer warns 'may not be publishing' on healthy devices | 19 | Linux, Windows |
| 12 | [aw-server-rust 877](https://github.com/ActivityWatch/aw-server-rust/pull/877) | fix(aw-sync): one unknown-hostname bucket no longer blocks the whole peer pull | 40 | Linux, Windows |
| 13 | [aw-server-rust 924](https://github.com/ActivityWatch/aw-server-rust/pull/924) | feat(android): report whether the embedded server owns its port | 19 | Linux, Windows |
| 14 | [aw-server-rust 978](https://github.com/ActivityWatch/aw-server-rust/pull/978) | perf(transform): fast-path explicit-scheme URLs and cache parsed URLs in split_url_events | 0 | Linux, Windows |
| 15 | [aw-server-rust 968](https://github.com/ActivityWatch/aw-server-rust/pull/968) | fix(import): reject negative-duration events on import and bucket creation | 3 | Linux, Windows |
| 16 | [aw-server-rust 891](https://github.com/ActivityWatch/aw-server-rust/pull/891) | fix(aw-sync): a reconcile pass that removes a stale row is not a failure | 40 | Linux, Windows |
| 17 | [aw-server-rust 931](https://github.com/ActivityWatch/aw-server-rust/pull/931) | fix(aw-sync): list unreadable sync-folder directories instead of aborting status | 19 | Linux, Windows |
| 18 | [aw-server-rust 854](https://github.com/ActivityWatch/aw-server-rust/pull/854) | feat(aw-sync): allow configuring sync dir from config.toml | 24 | Linux, Windows |
| 19 | [aw-server-rust 899](https://github.com/ActivityWatch/aw-server-rust/pull/899) | fix(query): reject deeply nested programs instead of overflowing the stack | 26 | Linux, Windows |
| 20 | [aw-server-rust 950](https://github.com/ActivityWatch/aw-server-rust/pull/950) | feat(settings): apply the category triple in one datastore transaction | 10 | Linux, Windows |
| 21 | [aw-server-rust 665](https://github.com/ActivityWatch/aw-server-rust/pull/665) | feat(privacy-filter): capture-group replacement in redact | 24 | Linux, Windows |
| 22 | [aw-server-rust 948](https://github.com/ActivityWatch/aw-server-rust/pull/948) | fix(http): reject DNS-name Host headers and scope chrome-extension origins | 11 | Linux, Windows |
| 23 | [aw-server-rust 900](https://github.com/ActivityWatch/aw-server-rust/pull/900) | fix(query): bound the size of values built by +, list and dict literals | 36 | Linux, Windows |
| 24 | [aw-server-rust 980](https://github.com/ActivityWatch/aw-server-rust/pull/980) | fix(datastore): rebuild damaged indexes instead of failing on every start | 0 | Linux, Windows |
| 25 | [aw-server-rust 961](https://github.com/ActivityWatch/aw-server-rust/pull/961) | fix(aw-sync): prevent SegmentWriter from overwriting sealed segments on missing/stale mani | 10 | Linux, Windows |
| 26 | [aw-server-rust 884](https://github.com/ActivityWatch/aw-server-rust/pull/884) | fix(sync): push own data even when every peer fails to pull | 28 | Linux, Windows |
| 27 | [aw-server-rust 868](https://github.com/ActivityWatch/aw-server-rust/pull/868) | feat(aw-sync): add read-only sync v2 SegmentReader behind sync-v2 feature | 40 | Linux, Windows |
| – | [aw-server-rust 576](https://github.com/ActivityWatch/aw-server-rust/pull/576) | fix(android): fix invalid single-instance path (draft) | 70 | Linux, Windows |
| – | [aw-server-rust 775](https://github.com/ActivityWatch/aw-server-rust/pull/775) | feat(transform): and/or logical rules for categorization (carry of #486) | 3 | Linux, Windows |
| – | [aw-server-rust 789](https://github.com/ActivityWatch/aw-server-rust/pull/789) | fix(aw-sync): replace destination-as-marker cursor with per-source rowid cursor | 40 | Linux, Windows |
| – | [aw-server-rust 855](https://github.com/ActivityWatch/aw-server-rust/pull/855) | fix(aw-sync): reconcile owner-originated event deletions | 0 | Linux, Windows |
| – | [aw-server-rust 866](https://github.com/ActivityWatch/aw-server-rust/pull/866) | feat(classify): per-field patterns on the existing regex rule | 3 | Linux, Windows |
| – | [aw-server-rust 878](https://github.com/ActivityWatch/aw-server-rust/pull/878) | fix(aw-sync): refuse a symlinked own staging db, sidecar or device dir | 40 | Linux, Windows |
| – | [aw-server-rust 890](https://github.com/ActivityWatch/aw-server-rust/pull/890) | fix(aw-sync): don't truncate an edited event straddling the reconcile lookback | 40 | Linux, Windows |
| – | [aw-server-rust 895](https://github.com/ActivityWatch/aw-server-rust/pull/895) | fix(query): stop categorize/tag/filter_keyvals_regex at the query deadline | 3 | Linux, Windows |
| – | [aw-server-rust 897](https://github.com/ActivityWatch/aw-server-rust/pull/897) | fix(aw-sync): status no longer calls the daemon's own 2-level staging db orphaned | 36 | Linux, Windows |
| – | [aw-server-rust 938](https://github.com/ActivityWatch/aw-server-rust/pull/938) | fix(aw-sync): preserve submillisecond source cohorts through Python flooring | 0 | Linux, Windows |
| – | [aw-server-rust 964](https://github.com/ActivityWatch/aw-server-rust/pull/964) | feat(datastore): stream legacy import in batches with progress callback and resume marker | 4 | Linux, Windows |
| – | [aw-server-rust 972](https://github.com/ActivityWatch/aw-server-rust/pull/972) | fix(sync): move an undecodable v2 open-tail segment aside instead of failing | 2 | Linux, Windows |
| 1 | [aw-tauri 367](https://github.com/ActivityWatch/aw-tauri/pull/367) | build(deps): bump actions/download-artifact from 7 to 8 | 7 | Linux |
| 2 | [aw-tauri 380](https://github.com/ActivityWatch/aw-tauri/pull/380) | chore(ci): remove inert gptme-bot workflow | 7 | Linux |
| 3 | [aw-tauri 396](https://github.com/ActivityWatch/aw-tauri/pull/396) | fix(tray): log config folder opener errors instead of panicking | 3 | Linux |
| 4 | [aw-tauri 385](https://github.com/ActivityWatch/aw-tauri/pull/385) | fix(config): keep `]` out of the previous entry's comment when removing the last module | 7 | Linux |
| 5 | [aw-tauri 330](https://github.com/ActivityWatch/aw-tauri/pull/330) | build(deps): bump dirs from 5.0.1 to 7.0.0 in /src-tauri | 4 | Linux |
| 6 | [aw-tauri 401](https://github.com/ActivityWatch/aw-tauri/pull/401) | build(deps): bump notify from 8.2.0 to 9.0.1 in /src-tauri | 0 | Linux |
| 7 | [aw-tauri 349](https://github.com/ActivityWatch/aw-tauri/pull/349) | fix(logging): only prune rotated logs with the rotation timestamp name | 15 | Linux |
| 8 | [aw-tauri 398](https://github.com/ActivityWatch/aw-tauri/pull/398) | fix(dirs): ignore empty or relative XDG_RUNTIME_DIR and XDG_DATA_HOME | 3 | Linux |
| 9 | [aw-tauri 354](https://github.com/ActivityWatch/aw-tauri/pull/354) | fix(manager): pass the server port to modules that have custom args | 12 | Linux |
| 10 | [aw-tauri 381](https://github.com/ActivityWatch/aw-tauri/pull/381) | fix(config): create the config temp file with the original's mode | 7 | Linux |
| 11 | [aw-tauri 317](https://github.com/ActivityWatch/aw-tauri/pull/317) | build(deps): bump notify-rust from 4.18.0 to 4.19.0 in /src-tauri | 10 | Linux |
| 12 | [aw-tauri 384](https://github.com/ActivityWatch/aw-tauri/pull/384) | fix(autostart): report a Hidden=true Linux entry as not registered | 7 | Linux |
| 13 | [aw-tauri 400](https://github.com/ActivityWatch/aw-tauri/pull/400) | build(deps): bump clap from 4.6.6 to 4.6.10 in /src-tauri | 0 | Linux |
| 14 | [aw-tauri 395](https://github.com/ActivityWatch/aw-tauri/pull/395) | fix(tray): don't hold the menu cache lock across Tauri menu calls | 3 | Linux |
| 15 | [aw-tauri 383](https://github.com/ActivityWatch/aw-tauri/pull/383) | fix(autostart): read unquoted Windows executable paths with spaces whole | 7 | Linux |
| 16 | [aw-tauri 382](https://github.com/ActivityWatch/aw-tauri/pull/382) | fix(autostart): ignore an APPIMAGE inherited from another application | 7 | Linux |
| 17 | [aw-tauri 362](https://github.com/ActivityWatch/aw-tauri/pull/362) | fix(logging): write the embedded aw-server-rust log to aw-server-rust.log | 12 | Linux |
| 18 | [aw-tauri 393](https://github.com/ActivityWatch/aw-tauri/pull/393) | feat(updates): honor installer disable-update-check marker | 3 | Linux |
| 19 | [aw-tauri 366](https://github.com/ActivityWatch/aw-tauri/pull/366) | feat(updater): opt-in beta update channel | 1 | Linux |
| 20 | [aw-tauri 359](https://github.com/ActivityWatch/aw-tauri/pull/359) | fix(manager): preserve module discovery priority and break Windows dir cycles | 14 | Linux |
| 21 | [aw-tauri 328](https://github.com/ActivityWatch/aw-tauri/pull/328) | fix(dirs): root Windows discovery paths at the profile folder, not USERNAME | 22 | Linux |
| 22 | [aw-tauri 334](https://github.com/ActivityWatch/aw-tauri/pull/334) | fix(startup): explain ActivityWatch port conflicts before exiting | 1 | Linux |
| – | [aw-tauri 321](https://github.com/ActivityWatch/aw-tauri/pull/321) | fix(manager): duplicate autostart spawn, lost stop-while-starting, stale exits, Unix disco | 0 | Linux |
| – | [aw-tauri 331](https://github.com/ActivityWatch/aw-tauri/pull/331) | fix(security): backstop main-window navigation and scope the dashboard capability to its p | 7 | Linux |
| – | [aw-tauri 352](https://github.com/ActivityWatch/aw-tauri/pull/352) | feat(startup): fall back to a fixed port when the OS refuses the configured one | 1 | Linux |
| – | [aw-tauri 360](https://github.com/ActivityWatch/aw-tauri/pull/360) | perf(dirs,logging): avoid redundant create_dir_all syscalls and log cleanup stats | 14 | Linux |
| 1 | [aw-watcher-afk 109](https://github.com/ActivityWatch/aw-watcher-afk/pull/109) | fix(windows): don't turn active time into AFK when the last-input time goes back | 0 | Linux, Windows |
| 2 | [aw-watcher-afk 101](https://github.com/ActivityWatch/aw-watcher-afk/pull/101) | fix(macos): don't stay AFK forever when the CoreGraphics idle counter is stuck | 1 | Linux, Windows |
| 3 | [aw-watcher-afk 88](https://github.com/ActivityWatch/aw-watcher-afk/pull/88) | feat(linux): treat a locked logind session as AFK | 10 | Linux, Windows |
| 4 | [aw-watcher-afk 103](https://github.com/ActivityWatch/aw-watcher-afk/pull/103) | fix(x11): accept Mutter Xwayland Xauthority records when starting pynput | 1 | Linux, Windows |
| – | [aw-watcher-afk 89](https://github.com/ActivityWatch/aw-watcher-afk/pull/89) | feat(linux): treat an active microphone as not-AFK (opt-in) | 2 | Linux, Windows |
| – | [aw-watcher-afk 97](https://github.com/ActivityWatch/aw-watcher-afk/pull/97) | fix(unix): measure idle time on an elapsed clock; keep it when only the gamepad restarts | 3 | Linux, Windows |
| – | [aw-watcher-afk 106](https://github.com/ActivityWatch/aw-watcher-afk/pull/106) | fix(windows): detect screen lock from the input desktop | 1 | Linux, Windows |
| – | [aw-watcher-afk 107](https://github.com/ActivityWatch/aw-watcher-afk/pull/107) | feat(macos): opt-in --detect-media keeps not-afk while the frontmost app holds a display a | 0 | Linux, Windows |
| 1 | [aw-watcher-vscode 40](https://github.com/ActivityWatch/aw-watcher-vscode/pull/40) | Support untrusted workspaces | 0 | Linux |
| 2 | [aw-watcher-vscode 39](https://github.com/ActivityWatch/aw-watcher-vscode/pull/39) | Add editor label to data | 0 | Linux |
| 3 | [aw-watcher-vscode 36](https://github.com/ActivityWatch/aw-watcher-vscode/pull/36) | feat: send workspace name | 0 | Linux |
| 4 | [aw-watcher-vscode 37](https://github.com/ActivityWatch/aw-watcher-vscode/pull/37) | Updated README.md to clarify WSL port forwarding | 0 | Linux |
| 5 | [aw-watcher-vscode 28](https://github.com/ActivityWatch/aw-watcher-vscode/pull/28) | Bump follow-redirects from 1.13.1 to 1.14.8 | 1 | Linux |
| 6 | [aw-watcher-vscode 50](https://github.com/ActivityWatch/aw-watcher-vscode/pull/50) | Use distinct buckets for VS Code-compatible editors | 0 | Linux |
| 7 | [aw-watcher-vscode 51](https://github.com/ActivityWatch/aw-watcher-vscode/pull/51) | feat: add HTTP Basic Auth support for nginx reverse proxy | 0 | Linux |
| 8 | [aw-watcher-vscode 32](https://github.com/ActivityWatch/aw-watcher-vscode/pull/32) | Bump ansi-regex from 3.0.0 to 3.0.1 | 1 | Linux |
| – | [aw-watcher-vscode 33](https://github.com/ActivityWatch/aw-watcher-vscode/pull/33) | Bump axios from 0.21.1 to 0.21.2 | 1 | Linux |
| – | [aw-watcher-vscode 34](https://github.com/ActivityWatch/aw-watcher-vscode/pull/34) | Bump nanoid and mocha | 1 | Linux |
| – | [aw-watcher-vscode 44](https://github.com/ActivityWatch/aw-watcher-vscode/pull/44) | feat: add terminal tracking support | 0 | Linux |
| – | [aw-watcher-vscode 48](https://github.com/ActivityWatch/aw-watcher-vscode/pull/48) | feat: rich terminal context, editor enrichment, and multi-window fix | 0 | Linux |
| – | [aw-watcher-vscode 56](https://github.com/ActivityWatch/aw-watcher-vscode/pull/56) | feat: track non-editor tabs and keep time while the window has focus | 0 | Linux |
| – | [aw-watcher-vscode 59](https://github.com/ActivityWatch/aw-watcher-vscode/pull/59) | feat: upstream ComfyChloe's maintained v0.7.1 line (roll-up of pending PRs) | 0 | Linux |
| 1 | [aw-watcher-web 318](https://github.com/ActivityWatch/aw-watcher-web/pull/318) | fix(heartbeat): don't reject when an activated tab closes immediately | 1 | Linux |
| 2 | [aw-watcher-web 320](https://github.com/ActivityWatch/aw-watcher-web/pull/320) | fix(heartbeat): check active tab and tab count at event time in tabUpdatedListener | 1 | Linux |
| 3 | [aw-watcher-web 321](https://github.com/ActivityWatch/aw-watcher-web/pull/321) | fix(client): await setSyncStatus so back-to-back heartbeats don't repeat notifications | 1 | Linux |
| 4 | [aw-watcher-web 293](https://github.com/ActivityWatch/aw-watcher-web/pull/293) | fix(settings): prefill the detected browser when none is stored yet | 12 | Linux |
| 5 | [aw-watcher-web 292](https://github.com/ActivityWatch/aw-watcher-web/pull/292) | fix(consent): pause collection while Firefox consent is required | 7 | Linux |
| 6 | [aw-watcher-web 254](https://github.com/ActivityWatch/aw-watcher-web/pull/254) | feat(firefox): support Android | 0 | Linux |
| 7 | [aw-watcher-web 311](https://github.com/ActivityWatch/aw-watcher-web/pull/311) | feat(heartbeat): record the video-call tabs that are open in a separate bucket | 1 | Linux |
| – | [aw-watcher-web 263](https://github.com/ActivityWatch/aw-watcher-web/pull/263) | feat(popup): show opt-in time today on current hostname | 15 | Linux |
| – | [aw-watcher-web 267](https://github.com/ActivityWatch/aw-watcher-web/pull/267) | feat: exclude configured hostnames and URL prefixes before capture | 10 | Linux |
| – | [aw-watcher-web 271](https://github.com/ActivityWatch/aw-watcher-web/pull/271) | feat: optionally show the page URL in the window title (carry of #248) | 7 | Linux |
| – | [aw-watcher-web 277](https://github.com/ActivityWatch/aw-watcher-web/pull/277) | feat(settings): configurable local server port | 7 | Linux |
| – | [aw-watcher-web 281](https://github.com/ActivityWatch/aw-watcher-web/pull/281) | fix(background): retry hostname detection on every start, before the first heartbeat | 7 | Linux |
| – | [aw-watcher-web 305](https://github.com/ActivityWatch/aw-watcher-web/pull/305) | fix(heartbeat): throttle title-only tab updates to one per heartbeat interval | 8 | Linux |
| – | [aw-watcher-web 317](https://github.com/ActivityWatch/aw-watcher-web/pull/317) | fix(heartbeat): report audio changes on the active tab | 1 | Linux |
| – | [aw-watcher-web 319](https://github.com/ActivityWatch/aw-watcher-web/pull/319) | fix(heartbeat): skip the second send when the closing send fails | 1 | Linux |
| – | [aw-watcher-web 322](https://github.com/ActivityWatch/aw-watcher-web/pull/322) | fix(heartbeat): give each named browser profile its own bucket (draft) | 0 | Linux |
| – | [aw-watcher-web 323](https://github.com/ActivityWatch/aw-watcher-web/pull/323) | feat(popup): say so when two profiles record to the same bucket | 0 | Linux |
| 1 | [aw-watcher-window 148](https://github.com/ActivityWatch/aw-watcher-window/pull/148) | fix(macos): prompt for accessibility access only once per launch | 23 | Linux, Windows |
| 2 | [aw-watcher-window 176](https://github.com/ActivityWatch/aw-watcher-window/pull/176) | fix(linux): don't stop the watcher when its terminal has gone away | 0 | Linux, Windows |
| 3 | [aw-watcher-window 181](https://github.com/ActivityWatch/aw-watcher-window/pull/181) | fix(xauth): let python-xlib's localhost retry find an exact record before fallbacks | 1 | Linux, Windows |
| 4 | [aw-watcher-window 170](https://github.com/ActivityWatch/aw-watcher-window/pull/170) | feat(macos): carry WhatsApp chat titles onto guarded JXA path | 9 | Linux, Windows |
| 5 | [aw-watcher-window 186](https://github.com/ActivityWatch/aw-watcher-window/pull/186) | fix(main): exit with an error status after a fatal error | 0 | Linux, Windows |
| 6 | [aw-watcher-window 184](https://github.com/ActivityWatch/aw-watcher-window/pull/184) | fix(macos): re-read the focused window shortly after a focus event | 0 | Linux, Windows |
| 7 | [aw-watcher-window 175](https://github.com/ActivityWatch/aw-watcher-window/pull/175) | feat(privacy_filter): add rewrite action and optional app scope | 3 | Linux, Windows |
| 8 | [aw-watcher-window 171](https://github.com/ActivityWatch/aw-watcher-window/pull/171) | feat: add HTTP Basic Auth for nginx reverse proxies | 3 | Linux, Windows |
| – | [aw-watcher-window 182](https://github.com/ActivityWatch/aw-watcher-window/pull/182) | fix: handle missing window titles in the Python watcher (draft) | 1 | Linux, Windows |
| 1 | [aw-watcher-window-wayland 57](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/57) | ci: run the unit tests | 2 | Linux |
| 2 | [aw-watcher-window-wayland 50](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/50) | fix: exit when the Wayland compositor connection hangs up | 2 | Linux |
| 3 | [aw-watcher-window-wayland 54](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/54) | fix: retry rejected heartbeats without blocking healthy buckets | 2 | Linux |
| – | [aw-watcher-window-wayland 43](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/43) | add systemd service file and Makefile | 6 | Linux |
| 1 | [aw-webui 1078](https://github.com/ActivityWatch/aw-webui/pull/1078) | build(deps-dev): bump compression from 1.8.1 to 1.8.2 | 262 | Linux |
| 2 | [aw-webui 1492](https://github.com/ActivityWatch/aw-webui/pull/1492) | build(deps): bump papaparse from 5.5.3 to 5.7.1 | 0 | Linux |
| 3 | [aw-webui 791](https://github.com/ActivityWatch/aw-webui/pull/791) | feat: add Safari browser support | 14 | Linux |
| 4 | [aw-webui 1500](https://github.com/ActivityWatch/aw-webui/pull/1500) | build(deps): bump axios from 1.20.0 to 1.23.0 | 0 | Linux |
| 5 | [aw-webui 1479](https://github.com/ActivityWatch/aw-webui/pull/1479) | fix(views): don't delete the last view when removeView gets an unknown id | 0 | Linux |
| 6 | [aw-webui 1477](https://github.com/ActivityWatch/aw-webui/pull/1477) | fix(color): ignore inherited properties in getColorFromString | 0 | Linux |
| 7 | [aw-webui 1377](https://github.com/ActivityWatch/aw-webui/pull/1377) | build(deps): bump http-proxy-middleware | 51 | Linux |
| 8 | [aw-webui 1467](https://github.com/ActivityWatch/aw-webui/pull/1467) | fix(settings): show the saved always-active pattern on direct load | 2 | Linux |
| 9 | [aw-webui 1481](https://github.com/ActivityWatch/aw-webui/pull/1481) | fix(activity): keep the period date when the day start has seconds | 0 | Linux |
| 10 | [aw-webui 1348](https://github.com/ActivityWatch/aw-webui/pull/1348) | fix(timeline): don't show DST warning when no date is selected | 83 | Linux |
| 11 | [aw-webui 1259](https://github.com/ActivityWatch/aw-webui/pull/1259) | fix(user-poll): keep route when clicking "Don't show again" | 38 | Linux |
| 12 | [aw-webui 1473](https://github.com/ActivityWatch/aw-webui/pull/1473) | fix(alerts): reject blank goal durations | 0 | Linux |
| 13 | [aw-webui 1495](https://github.com/ActivityWatch/aw-webui/pull/1495) | build(deps-dev): bump postcss-selector-parser from 7.1.7 to 7.2.1 | 0 | Linux |
| 14 | [aw-webui 1494](https://github.com/ActivityWatch/aw-webui/pull/1494) | fix(i18n): complete missing zh-CN translations | 0 | Linux |
| 17 | [aw-webui 1480](https://github.com/ActivityWatch/aw-webui/pull/1480) | fix(activity): find All time's first day by wall clock, not elapsed hours | 0 | Linux |
| 18 | [aw-webui 1466](https://github.com/ActivityWatch/aw-webui/pull/1466) | fix(report): count each event under its real category | 2 | Linux |
| 19 | [aw-webui 1497](https://github.com/ActivityWatch/aw-webui/pull/1497) | fix(queries): show browsing for browsers named in the extension settings | 0 | Linux |
| 20 | [aw-webui 1489](https://github.com/ActivityWatch/aw-webui/pull/1489) | feat(categories): show the default priority in the editor placeholder | 0 | Linux |
| 21 | [aw-webui 1484](https://github.com/ActivityWatch/aw-webui/pull/1484) | fix(categories): send an uncompilable regex rule as none so one bad rule cannot fail every | 0 | Linux |
| 22 | [aw-webui 1478](https://github.com/ActivityWatch/aw-webui/pull/1478) | fix(visualizers): support Windows-style editor paths | 0 | Linux |
| 23 | [aw-webui 1498](https://github.com/ActivityWatch/aw-webui/pull/1498) | fix(categories): match the default vim and aw- rules as whole words | 0 | Linux |
| 24 | [aw-webui 1275](https://github.com/ActivityWatch/aw-webui/pull/1275) | feat(timeline): open on an exact range given in the URL | 12 | Linux |
| 25 | [aw-webui 1496](https://github.com/ActivityWatch/aw-webui/pull/1496) | fix(timeline): make text readable on dark category colors | 0 | Linux |
| 26 | [aw-webui 1499](https://github.com/ActivityWatch/aw-webui/pull/1499) | fix(settings): say that the always-active pattern is case-sensitive | 0 | Linux |
| 27 | [aw-webui 1472](https://github.com/ActivityWatch/aw-webui/pull/1472) | feat(notifications): expose desktop switches and HTTP port in settings | 0 | Linux |
| 28 | [aw-webui 1461](https://github.com/ActivityWatch/aw-webui/pull/1461) | fix(timeline): refit window when dataset range changes without queriedInterval | 2 | Linux |
| 29 | [aw-webui 1485](https://github.com/ActivityWatch/aw-webui/pull/1485) | fix(categories): remove descendants when deleting a parent | 0 | Linux |
| 30 | [aw-webui 1490](https://github.com/ActivityWatch/aw-webui/pull/1490) | feat(visualizations): select Top Bucket Data by prefix across devices | 0 | Linux |
| 31 | [aw-webui 1305](https://github.com/ActivityWatch/aw-webui/pull/1305) | feat(stopwatch): compact tag input with clickable recent tags | 0 | Linux |
| 32 | [aw-webui 1455](https://github.com/ActivityWatch/aw-webui/pull/1455) | fix(settings): show an error when the remaining auto-save settings fail to save | 3 | Linux |
| 33 | [aw-webui 1153](https://github.com/ActivityWatch/aw-webui/pull/1153) | feat(queries): enrich window events with browser url/$domain via merge_subwatcher_fields | 24 | Linux |
| 34 | [aw-webui 1331](https://github.com/ActivityWatch/aw-webui/pull/1331) | fix(timeline): show an error with Retry when the event fetch fails | 43 | Linux |
| 35 | [aw-webui 1448](https://github.com/ActivityWatch/aw-webui/pull/1448) | feat(queries): categorize Android browser time by url | 24 | Linux |
| 36 | [aw-webui 1279](https://github.com/ActivityWatch/aw-webui/pull/1279) | feat(annotations): add a notes/tags view for time-ranged annotations | 0 | Linux |
| 37 | [aw-webui 1273](https://github.com/ActivityWatch/aw-webui/pull/1273) | feat(search): edit stored events from Search via a source selector | 0 | Linux |
| – | [aw-webui 1278](https://github.com/ActivityWatch/aw-webui/pull/1278) | feat(notifications): show aw-notify liveness from its heartbeat bucket | 0 | Linux |
| – | [aw-webui 1290](https://github.com/ActivityWatch/aw-webui/pull/1290) | feat(activity): choose each visualization's width in custom views | 0 | Linux |
| – | [aw-webui 1304](https://github.com/ActivityWatch/aw-webui/pull/1304) | feat(notices): turn the satisfaction poll into a routing prompt in the notice host | 11 | Linux |
| – | [aw-webui 1316](https://github.com/ActivityWatch/aw-webui/pull/1316) | fix(queries): escape the always-active pattern, multidevice bucket ids and filter names | 14 | Linux |
| – | [aw-webui 1345](https://github.com/ActivityWatch/aw-webui/pull/1345) | feat(categories): multi-line editor for regex category rules (carry #868) | 11 | Linux |
| – | [aw-webui 1368](https://github.com/ActivityWatch/aw-webui/pull/1368) | feat(i18n): add Korean (ko) locale | 11 | Linux |
| – | [aw-webui 1396](https://github.com/ActivityWatch/aw-webui/pull/1396) | feat(activity): opt in to category-coloured period usage bars | 24 | Linux |
| – | [aw-webui 1452](https://github.com/ActivityWatch/aw-webui/pull/1452) | feat(timeline): option to hide the Categorized row and skip its query | 11 | Linux |
| – | [aw-webui 1491](https://github.com/ActivityWatch/aw-webui/pull/1491) | feat(categories): say where category scores are shown | 0 | Linux |
| – | [aw-webui 1493](https://github.com/ActivityWatch/aw-webui/pull/1493) | Use a charcoal clock face in the dark WebUI header (draft) | 0 | Linux |
| – | [aw-webui 1501](https://github.com/ActivityWatch/aw-webui/pull/1501) | fix(queries): include every bucket of a browser in the Browser view | 0 | Linux |
| 1 | [docs 212](https://github.com/ActivityWatch/docs/pull/212) | `custom.css`: make inline literals less alarming (and higher contrast) | 26 | Linux |
| 2 | [docs 156](https://github.com/ActivityWatch/docs/pull/156) | Add tip for absolute Exec path in documentation | 66 | Linux |
| 3 | [docs 135](https://github.com/ActivityWatch/docs/pull/135) | Update installing-from-source.rst | 83 | Linux |
| 4 | [docs 145](https://github.com/ActivityWatch/docs/pull/145) | Path for aw-server-rust executable doesn't match the docs | 73 | Linux |
| 5 | [docs 237](https://github.com/ActivityWatch/docs/pull/237) | docs(watchers): remove duplicate aw-watcher-network-rs | 7 | Linux |
| 6 | [docs 103](https://github.com/ActivityWatch/docs/pull/103) | Add CodeQL workflow for GitHub code scanning | 125 | Linux |
| 7 | [docs 238](https://github.com/ActivityWatch/docs/pull/238) | docs(watchers): list aw-claude-tab-title (Claude desktop Chat/Code) | 2 | Linux |
| 8 | [docs 141](https://github.com/ActivityWatch/docs/pull/141) | fix GNOME desktop entry instructions | 7 | Linux |
| 9 | [docs 233](https://github.com/ActivityWatch/docs/pull/233) | docs(security): restrict port 5600 to one Linux user with nftables | 7 | Linux |
| 10 | [docs 189](https://github.com/ActivityWatch/docs/pull/189) | docs(linux): add systemd user-service autostart guide | 18 | Linux |
| 11 | [docs 239](https://github.com/ActivityWatch/docs/pull/239) | docs(research): state the build and match the pages to v0.14.4-research | 2 | Linux |

## Conflict with master

| Pull request | Title | Files |
|---|---|---|
| [activitywatch 1092](https://github.com/ActivityWatch/activitywatch/pull/1092) | add CI process for Windows code-signing | .github/workflows/build.yml |
| [activitywatch 1119](https://github.com/ActivityWatch/activitywatch/pull/1119) | updated | aw-client, aw-core, aw-notify, aw-qt |
| [activitywatch 1320](https://github.com/ActivityWatch/activitywatch/pull/1320) | refactor(ci): extract shared build setup into a composite action | .github/workflows/release.yml |
| [activitywatch.github.io 56](https://github.com/ActivityWatch/activitywatch.github.io/pull/56) | style: redesign navbar, hero section, and fix dropdown | _includes/header.pug, downloads.pug, index.pug |
| [aw-android 144](https://github.com/ActivityWatch/aw-android/pull/144) | feat(android): add configurable network access setting | aw-server-rust, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt, mobile/src/main/java/net/activitywatch/android/MainActivity.kt, mobile/src/main |
| [aw-android 154](https://github.com/ActivityWatch/aw-android/pull/154) | feat: add real-time monitoring, remote forwarding, and Basic Auth | README.md, mobile/build.gradle, mobile/src/main/AndroidManifest.xml, mobile/src/main/java/net/activitywatch/android/AWPreferences.kt |
| [aw-android 299](https://github.com/ActivityWatch/aw-android/pull/299) | feat(web-watcher): set audible on browser events from media sessions | mobile/src/main/java/net/activitywatch/android/watcher/WebWatcher.kt, mobile/src/test/java/net/activitywatch/android/watcher/BrowserSessionTrackerTest.kt |
| [aw-android 470](https://github.com/ActivityWatch/aw-android/pull/470) | feat(web-watcher): track Firefox Beta and Nightly | mobile/src/androidTest/java/net/activitywatch/android/watcher/WebWatcherTest.kt |
| [aw-client 113](https://github.com/ActivityWatch/aw-client/pull/113) | Catch OSError when persisting heartbeat to queue | aw_client/client.py, tests/test_requestqueue.py |
| [aw-client 114](https://github.com/ActivityWatch/aw-client/pull/114) | Fix issue 24 | aw_client/client.py, tests/test_requestqueue.py |
| [aw-client 116](https://github.com/ActivityWatch/aw-client/pull/116) | feat(cli): add privacy-safe activity summaries | aw_client/classes.py, aw_client/cli.py |
| [aw-client 122](https://github.com/ActivityWatch/aw-client/pull/122) | Add example: export events for external workflow-mining tools | README.md |
| [aw-client 133](https://github.com/ActivityWatch/aw-client/pull/133) | fix(summary): attribute browser buckets with the shared hostname ladder | aw_client/classes.py, aw_client/cli.py |
| [aw-client-js 51](https://github.com/ActivityWatch/aw-client-js/pull/51) | feat: opt-in persistent query cache | src/aw-client.ts |
| [aw-core 100](https://github.com/ActivityWatch/aw-core/pull/100) | Only filter by app & title keys by default | aw_transform/classify.py |
| [aw-core 106](https://github.com/ActivityWatch/aw-core/pull/106) | feat: added basic settings sync to server | aw_core/models.py, aw_datastore/storages/memory.py, aw_datastore/storages/mongodb.py, aw_datastore/storages/peewee.py |
| [aw-core 137](https://github.com/ActivityWatch/aw-core/pull/137) | fix: variable shadowing in log CLI, rename find_oldest_log to find_latest_log | aw_cli/__main__.py, aw_cli/log.py |
| [aw-research 13](https://github.com/ActivityWatch/aw-research/pull/13) | Various Fixes in the defaults for classify | aw_research/classify.py |
| [aw-server 84](https://github.com/ActivityWatch/aw-server/pull/84) | feat: add basic sync settings to server | aw_server/__about__.py, aw_server/api.py, aw_server/rest.py |
| [aw-server 93](https://github.com/ActivityWatch/aw-server/pull/93) | WIP: add jira + tempo integration | aw_server/rest.py |
| [aw-server 161](https://github.com/ActivityWatch/aw-server/pull/161) | Sumnic/update aw webui task tracker | aw-webui |
| [aw-server 165](https://github.com/ActivityWatch/aw-server/pull/165) | fix(import): return descriptive error messages and success response | aw_server/api.py, aw_server/rest.py |
| [aw-server-rust 122](https://github.com/ActivityWatch/aw-server-rust/pull/122) | WIP: Query2 test make variables get consumed | Makefile, aw-query/benches/benchmark.rs, aw-query/src/interpret.rs, aw-webui |
| [aw-server-rust 183](https://github.com/ActivityWatch/aw-server-rust/pull/183) | aw-query: Add preprocessing and refcounting | aw-query/src/functions.rs, aw-query/src/interpret.rs, aw-query/src/lib.rs |
| [aw-server-rust 331](https://github.com/ActivityWatch/aw-server-rust/pull/331) | fix(aw-client-rust): make create_bucket_simple useful | aw-client-rust/src/lib.rs |
| [aw-server-rust 618](https://github.com/ActivityWatch/aw-server-rust/pull/618) | feat: zstd compression | aw-datastore/src/export.rs |
| [aw-server-rust 635](https://github.com/ActivityWatch/aw-server-rust/pull/635) | build(deps): bump quinn-proto from 0.11.14 to 0.11.16 | Cargo.lock |
| [aw-server-rust 857](https://github.com/ActivityWatch/aw-server-rust/pull/857) | feat(export): date range for the JSON exports | aw-datastore/src/export.rs |
| [aw-server-rust 889](https://github.com/ActivityWatch/aw-server-rust/pull/889) | fix(aw-sync): replace, not duplicate, a latest event the source replaced | aw-sync/src/sync.rs |
| [aw-server-rust 906](https://github.com/ActivityWatch/aw-server-rust/pull/906) | build(deps): bump aw-webui for readable dark-mode device menus | aw-webui |
| [aw-server-rust 943](https://github.com/ActivityWatch/aw-server-rust/pull/943) | perf(aw-sync): eliminate no-op event-count scans, eager boundary fetches, and unchanged pe | aw-sync/src/sync.rs |
| [aw-server-rust 944](https://github.com/ActivityWatch/aw-server-rust/pull/944) | perf(transform,query): add RegexSet classify fast path, cross-query memo, and zero-rewrap  | aw-transform/src/classify.rs |
| [aw-tauri 198](https://github.com/ActivityWatch/aw-tauri/pull/198) | feat: settings webui | src-tauri/src/lib.rs |
| [aw-tauri 268](https://github.com/ActivityWatch/aw-tauri/pull/268) | build(deps): bump winreg from 0.55.0 to 0.56.0 in /src-tauri | src-tauri/Cargo.lock |
| [aw-watcher-afk 71](https://github.com/ActivityWatch/aw-watcher-afk/pull/71) | Add Wayland support by providing evdev and libinput backends | aw_watcher_afk/listeners.py, aw_watcher_afk/unix.py, poetry.lock, pyproject.toml |
| [aw-watcher-afk 72](https://github.com/ActivityWatch/aw-watcher-afk/pull/72) | build(deps): pynput needs python 3.13 | poetry.lock |
| [aw-watcher-input 19](https://github.com/ActivityWatch/aw-watcher-input/pull/19) | Less verbose operation | src/aw_watcher_input/main.py |
| [aw-watcher-input 33](https://github.com/ActivityWatch/aw-watcher-input/pull/33) | feat: add toml config and arg parsing for poll time | src/aw_watcher_input/main.py |
| [aw-watcher-input 36](https://github.com/ActivityWatch/aw-watcher-input/pull/36) | feat:accept --port argument for custom ports | src/aw_watcher_input/main.py |
| [aw-watcher-input 39](https://github.com/ActivityWatch/aw-watcher-input/pull/39) | Add dark mode and live theme sync for custom visualization | visualization/src/index.pug |
| [aw-watcher-web 141](https://github.com/ActivityWatch/aw-watcher-web/pull/141) | add tags field in extension | src/client.js, static/popup.html, static/popup.js |
| [aw-watcher-web 189](https://github.com/ActivityWatch/aw-watcher-web/pull/189) | Add profile name functionality to heartbeat and settings | src/background/heartbeat.ts, src/background/main.ts, src/popup/main.ts, src/settings/index.html |
| [aw-watcher-web 190](https://github.com/ActivityWatch/aw-watcher-web/pull/190) | Feature/43689 Domain Access Blocking | .github/workflows/build.yml, .github/workflows/codeql.yml, .github/workflows/lint.yml, src/background/main.ts |
| [aw-watcher-web 218](https://github.com/ActivityWatch/aw-watcher-web/pull/218) | Implement Gmail activity tracking with optional metadata extraction | src/background/heartbeat.ts, src/background/main.ts, src/popup/main.ts, src/storage.ts |
| [aw-watcher-web 219](https://github.com/ActivityWatch/aw-watcher-web/pull/219) | fix: limit retries when calling ensureBucket | src/background/client.ts |
| [aw-watcher-web 260](https://github.com/ActivityWatch/aw-watcher-web/pull/260) | feat: add option to only track when browser is focused | src/background/heartbeat.ts |
| [aw-watcher-web 296](https://github.com/ActivityWatch/aw-watcher-web/pull/296) | feat(background): find aw-tauri on its fallback port when the default does not answer | src/background/main.ts |
| [aw-watcher-window 46](https://github.com/ActivityWatch/aw-watcher-window/pull/46) | RFC: add gnome-shell compatibility | aw_watcher_window/lib.py |
| [aw-watcher-window 88](https://github.com/ActivityWatch/aw-watcher-window/pull/88) | fix: ignore loginwindow events | aw_watcher_window/macos.swift |
| [aw-watcher-window 112](https://github.com/ActivityWatch/aw-watcher-window/pull/112) | Feat: add regex-based title cleaning rules configuration and implementation | aw_watcher_window/config.py, aw_watcher_window/main.py |
| [aw-watcher-window 122](https://github.com/ActivityWatch/aw-watcher-window/pull/122) | feat: add WhatsApp chat name tracking for macOS | aw_watcher_window/printAppStatus.jxa |
| [aw-watcher-window 150](https://github.com/ActivityWatch/aw-watcher-window/pull/150) | fix(macos): give Swift helper a bundle identity so its permission entry is created automat | .github/workflows/build.yml, Makefile |
| [aw-watcher-window 159](https://github.com/ActivityWatch/aw-watcher-window/pull/159) | feat(macos): opt-in Claude, Joplin, and Electron ChatGPT titles | README.md, aw_watcher_window/config.py, aw_watcher_window/macos.swift, aw_watcher_window/macos_cli.py |
| [aw-watcher-window 178](https://github.com/ActivityWatch/aw-watcher-window/pull/178) | feat(macos): record Zoom meeting title from the meeting window | aw_watcher_window/macos_state.swift, tests/macos_state_tests.swift, tests/test_macos_heartbeat_wiring.py |
| [aw-watcher-window-wayland 32](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/32) | migrate wayland-rs to 0.31 | Cargo.lock, src/build.rs, src/current_window.rs, src/idle.rs |
| [aw-watcher-window-wayland 42](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/42) | Add Nix build | src/main.rs |
| [aw-watcher-window-wayland 46](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/46) | fix: stop extending window events during AFK periods | src/main.rs |
| [aw-webui 796](https://github.com/ActivityWatch/aw-webui/pull/796) | feat: add support for Gmail tracking fields | src/components/EventEditor.vue, src/util/tooltip.js, src/visualizations/EventList.vue |
| [aw-webui 868](https://github.com/ActivityWatch/aw-webui/pull/868) | feat: Multi-line editable regex patterns for categories (frontend-only, no backend changes | src/components/CategoryEditModal.vue, src/components/CategoryEditTree.vue |
| [aw-webui 873](https://github.com/ActivityWatch/aw-webui/pull/873) | Feature/pcd activity sync | src/App.vue, src/components/EventEditor.vue, src/components/Header.vue, src/style/style.scss |
| [aw-webui 990](https://github.com/ActivityWatch/aw-webui/pull/990) | Feature/timeline filters optimization | src/i18n/index.ts, src/i18n/locales/de.ts, src/i18n/locales/en.ts, src/i18n/locales/ru.ts |
| [aw-webui 1011](https://github.com/ActivityWatch/aw-webui/pull/1011) | build: fix npm install deprecation warnings | package.json |
| [aw-webui 1012](https://github.com/ActivityWatch/aw-webui/pull/1012) | feat: migrate to Vue 3 (rebase vue3 onto master and fix rendering) | jest.config.cjs, package-lock.json, package.json, src/App.vue |
| [aw-webui 1171](https://github.com/ActivityWatch/aw-webui/pull/1171) | feat(categories): offer url and $domain as rule match fields | src/App.vue, src/components/CategoryEditModal.vue, src/queries.ts, test/unit/CategoryEditModal.test.js |
| [aw-webui 1262](https://github.com/ActivityWatch/aw-webui/pull/1262) | feat(timeline): add a 12-hour clock option for the timeline | src/visualizations/VisTimeline.vue |
| [aw-webui 1281](https://github.com/ActivityWatch/aw-webui/pull/1281) | build(deps-dev): bump babel/preset-env from 7.29.0 to 8.0.7 | package-lock.json |
| [aw-webui 1380](https://github.com/ActivityWatch/aw-webui/pull/1380) | feat(categories): expand the pattern field with Shift+Enter | test/unit/CategoryEditModal.test.ts |
| [docs 74](https://github.com/ActivityWatch/docs/pull/74) | Documentation for Monitoring Employees | src/installing-from-source.rst |
| [docs 146](https://github.com/ActivityWatch/docs/pull/146) | Document modules for supporting Wayland more clearly | .github/workflows/build.yml, src/watchers.rst |
| [docs 149](https://github.com/ActivityWatch/docs/pull/149) | Deprecated the Obsidian watcher in favor of the AW plugin for Obsidian | src/watchers.rst |
| [docs 151](https://github.com/ActivityWatch/docs/pull/151) | Add link in query docs to code showing all available query functions | src/examples/querying-data.rst |
| [docs 209](https://github.com/ActivityWatch/docs/pull/209) | build: add aw-qt so the CLI reference renders its section | poetry.lock |
| [docs 229](https://github.com/ActivityWatch/docs/pull/229) | docs: document Windows reserved ports in the FAQ | src/faq.rst |
