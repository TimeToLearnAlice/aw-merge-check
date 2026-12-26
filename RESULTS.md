# ActivityWatch: which open pull requests work on today's master?

Checked 2026-12-26 10:15 UTC. 474 open: **354 fit and pass**, **12 break something**, 66 conflict, 42 not tested.

"Pass" means: merged into master, the project's own tests fail nowhere they don't fail on master too. It says nothing about whether the change is wanted.

Master itself fails: activitywatch on ubuntu-24.04 (tests: scripts/tests/test_configure_tauri_release.py::test_endpoint_drift_fails_closed, scripts/tests/test_configure_tauri_release.py::test_malformed_public_key); activitywatch on windows-latest (tests: scripts/tests/test_abi_gate.py::test_archive_without_elfs_fails, scripts/tests/test_abi_gate.py::test_broken_file_tool_fails, scripts/tests/test_abi_gate); aw-android on ubuntu-24.04 (tests: AuthSettingsRegenerateTest > classMethod, BrowserProbeRetryTest > classMethod, ConfigureNativeTempDirsTest > classMethod); aw-qt on windows-latest (tests: tests/test_autostart.py::TestLinuxBackend::test_disable_writes_hidden_override_when_system_entry_exists, tests/test_autostart.py::TestLinuxBackend::test_)

## Break something

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [activitywatch 1633](https://github.com/ActivityWatch/activitywatch/pull/1633) | fix(changelog): start stable research notes from the last stable research releas | Windows | tests: scripts/tests/test_build_changelog.py::test_research_prerelease_starts_from_the_nearest_research_tag; tests: scripts/tests/test_build_changelog.py::test_research_stable_promoted_from_a_beta_commit_skips_that_beta and 2 more |
| [aw-android 510](https://github.com/ActivityWatch/aw-android/pull/510) | fix(onboarding): make every permission reachable with large text | Linux | tests: OnboardingPagesTest > classMethod |
| [aw-server 241](https://github.com/ActivityWatch/aw-server/pull/241) | build(deps): bump flask from 2.3.3 to 3.0.3 | Linux, Windows | tests: custom_static import get_custom_static_blueprint \| aw_server\custom_static.py:24: in <module> \| from flask import ( \| E   ImportError: cannot import name 'escape' from 'flask' (C:\Users\runneradmin\AppData\Local\pypoetry\Cache\virtualenvs\aw-server-u |
| [aw-server-rust 786](https://github.com/ActivityWatch/aw-server-rust/pull/786) | feat(datastore): add device_id column, v6→v7 migration (UNIQUE(device_id, name)) | Linux, Windows | tests: error[E0063]: missing field `device_id` in initializer of `Bucket` |
| [aw-server-rust 842](https://github.com/ActivityWatch/aw-server-rust/pull/842) | build(deps): bump sha2 from 0.10.9 to 0.11.1 | Linux, Windows | sync-v2: error[E0277]: the trait bound `Array<u8, UInt<UInt<UInt<UInt<_, B0>, B0>, B0>, B0>>: LowerHex` is not satisfied |
| [aw-watcher-web 255](https://github.com/ActivityWatch/aw-watcher-web/pull/255) | feat(media): capture opt-in background audible tab sets | Linux | tests: ⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯⎯[1/1]⎯ \| Test Files  1 failed \| 2 passed \| 1 skipped (4) \| Tests  20 passed \| 1 skipped (21) \| Start at  10:16:21 \| Duration  623ms (tests 66%, transform 22%, import 10%, worker 2%) \| make: *** [Makefile:16: test] Error 1 |
| [aw-watcher-web 271](https://github.com/ActivityWatch/aw-watcher-web/pull/271) | feat: optionally show the page URL in the window title (carry of #248) | Linux | tests: Chrome gets no permission that turns the extension off on update |
| [aw-watcher-web 273](https://github.com/ActivityWatch/aw-watcher-web/pull/273) | feat(settings): add option to strip URL path from events | Linux | tests: tests/heartbeat-backlog.test.mjs |
| [aw-watcher-web 280](https://github.com/ActivityWatch/aw-watcher-web/pull/280) | feat: optionally include the page referrer in events | Linux | tests: tests/heartbeat-backlog.test.mjs; tests: tests/referrer.test.mjs |
| [aw-webui 1160](https://github.com/ActivityWatch/aw-webui/pull/1160) | feat(timespiral): rewrite as a zoomable log-spiral of categorized activity | Linux | locales: sw      878/923   95.1% \| uk      889/923   96.3% \| ur      878/923   95.1% \| zh-CN   895/923   97.0% \| zh-TW   903/923   97.8% \| Locale check FAILED. |
| [aw-webui 1253](https://github.com/ActivityWatch/aw-webui/pull/1253) | build(deps): bump fullcalendar/timegrid from 5.11.5 to 6.1.22 | Linux | tests: categorized calendar (#200) › defaults to merged category intervals, coloured from the nearest coloured parent; tests: categorized calendar (#200) › falls back to raw bucket events when no categorized stream is available and 2 more |
| [aw-webui 1360](https://github.com/ActivityWatch/aw-webui/pull/1360) | feat(buckets): one export dialog with the Timeline's range and optional CSV time | Linux | locales: sw      890/924   96.3% \| uk      890/924   96.3% \| ur      890/924   96.3% \| zh-CN   896/924   97.0% \| zh-TW   908/924   98.3% \| Locale check FAILED.; tests: i18n › Traditional Chinese messages keep every interpolation placeholder from English |

## Pass alone, but break together with others that pass

These need a change once the ones listed for the same repo further down are in.

| Pull request | Title | Where | What fails |
|---|---|---|---|
| [aw-server-rust 897](https://github.com/ActivityWatch/aw-server-rust/pull/897) | fix(aw-sync): status no longer calls the daemon's own 2-level staging db orphane | Linux | sync-v2: error[E0061]: this function takes 6 arguments but 5 arguments were supplied; tests: error[E0061]: this function takes 6 arguments but 5 arguments were supplied |
| [aw-webui 791](https://github.com/ActivityWatch/aw-webui/pull/791) | feat: add Safari browser support | Linux | tests: categorized calendar (#200) › defaults to merged category intervals, coloured from the nearest coloured parent; tests: categorized calendar (#200) › falls back to raw bucket events when no categorized stream is available |
| [aw-webui 1368](https://github.com/ActivityWatch/aw-webui/pull/1368) | feat(i18n): add Korean (ko) locale | Linux | locales: sw      891/938   95.0% \| uk      891/938   95.0% \| ur      891/938   95.0% \| zh-CN   925/938   98.6% \| zh-TW   916/938   97.7% \| Locale check FAILED. |

## Fit and pass

In an order in which they go in one after another: the numbered ones were also tested together. A dash means that it collides with one of them, so it needs an update once that one is in.

| Order | Pull request | Title | Behind | Tested on |
|---:|---|---|---:|---|
| 1 | [activitywatch 1664](https://github.com/ActivityWatch/activitywatch/pull/1664) | build(deps): bump aw-tauri to 412be95 (restart modules that exit 0) | 2 | Linux, Windows |
| 2 | [activitywatch 1591](https://github.com/ActivityWatch/activitywatch/pull/1591) | build(deps): bump softprops/action-gh-release from 3.0.0 to 3.0.4 | 43 | Linux, Windows |
| 3 | [activitywatch 1333](https://github.com/ActivityWatch/activitywatch/pull/1333) | build(deps): bump ridedott/merge-me-action from e45e8ab1dd3d3dc1d27b8c0a3f465e40e8c9fb8e t | 185 | Linux, Windows |
| 4 | [activitywatch 1595](https://github.com/ActivityWatch/activitywatch/pull/1595) | chore: fix typo in comments | 43 | Linux, Windows |
| 5 | [activitywatch 1612](https://github.com/ActivityWatch/activitywatch/pull/1612) | docs: show nightly release status in README badge | 33 | Linux, Windows |
| 6 | [activitywatch 1647](https://github.com/ActivityWatch/activitywatch/pull/1647) | ci(greetings): greet first-time fork contributors instead of failing | 7 | Linux, Windows |
| 7 | [activitywatch 1668](https://github.com/ActivityWatch/activitywatch/pull/1668) | fix(linux): bundle libxcb-cursor, without it aw-qt can't start on Mint and Ubuntu | 1 | Linux, Windows |
| 8 | [activitywatch 1674](https://github.com/ActivityWatch/activitywatch/pull/1674) | fix(deb): keep the user's changes to the autostart entry | 0 | Linux, Windows |
| 9 | [activitywatch 1622](https://github.com/ActivityWatch/activitywatch/pull/1622) | ci(e2e): upload Linux watcher logs, and don't fail the job when the upload fails | 7 | Linux, Windows |
| 10 | [activitywatch 1588](https://github.com/ActivityWatch/activitywatch/pull/1588) | build(deps): bump dtolnay/rust-toolchain from 3c5f7ea28cd621ae0bf5283f0e981fb97b8a7af9 to  | 43 | Linux, Windows |
| 11 | [activitywatch 1673](https://github.com/ActivityWatch/activitywatch/pull/1673) | fix(deb): declare the system libraries the bundle needs | 0 | Linux, Windows |
| 12 | [activitywatch 1662](https://github.com/ActivityWatch/activitywatch/pull/1662) | fix(e2e): refuse to unpack into a non-empty directory | 4 | Linux, Windows |
| 13 | [activitywatch 1645](https://github.com/ActivityWatch/activitywatch/pull/1645) | fix(windows): leave autostart to aw-tauri instead of adding a startup shortcut | 7 | Linux, Windows |
| 14 | [activitywatch 1354](https://github.com/ActivityWatch/activitywatch/pull/1354) | Feature/browser activity classifier | 229 | Linux, Windows |
| 15 | [activitywatch 1669](https://github.com/ActivityWatch/activitywatch/pull/1669) | fix(package): install the activitywatch icon in the classic .deb | 0 | Linux, Windows |
| 16 | [activitywatch 1671](https://github.com/ActivityWatch/activitywatch/pull/1671) | fix(research): keep the profile patcher working after aw-server#267 | 0 | Linux, Windows |
| 17 | [activitywatch 1672](https://github.com/ActivityWatch/activitywatch/pull/1672) | fix(research): let the export patcher handle aw-server-rust with and without a date range | 0 | Linux, Windows |
| 18 | [activitywatch 1576](https://github.com/ActivityWatch/activitywatch/pull/1576) | fix(windows): remove aw-tauri's login Run value on uninstall | 38 | Linux, Windows |
| 19 | [activitywatch 1665](https://github.com/ActivityWatch/activitywatch/pull/1665) | feat(release): put a summary for users on top of the release page | 2 | Linux, Windows |
| 21 | [activitywatch 1653](https://github.com/ActivityWatch/activitywatch/pull/1653) | fix(release): staple the macOS app before packing it into the DMG | 7 | Linux, Windows |
| 22 | [activitywatch 1619](https://github.com/ActivityWatch/activitywatch/pull/1619) | fix(e2e): fail when the entry point ignores SIGTERM | 1 | Linux, Windows |
| 23 | [activitywatch 1670](https://github.com/ActivityWatch/activitywatch/pull/1670) | fix(release): build the Apple Silicon app with Python 3.12, so it can get the Qt that work | 0 | Linux, Windows |
| 24 | [activitywatch 1646](https://github.com/ActivityWatch/activitywatch/pull/1646) | fix(packaging): harden package-appimage.sh with set -euo pipefail and pinned SHA-256 tools | 7 | Linux, Windows |
| 25 | [activitywatch 1620](https://github.com/ActivityWatch/activitywatch/pull/1620) | feat(updater): republish standard latest.json to the beta feed | 16 | Linux, Windows |
| 26 | [activitywatch 1634](https://github.com/ActivityWatch/activitywatch/pull/1634) | fix(research): ship the export sanitizer in Tauri builds, filter aw-awatcher titles | 6 | Linux, Windows |
| – | [activitywatch 1617](https://github.com/ActivityWatch/activitywatch/pull/1617) | ci(e2e): run Linux Qt bundles with a system tray | 6 | Linux, Windows |
| – | [activitywatch 1627](https://github.com/ActivityWatch/activitywatch/pull/1627) | ci(release): gate macOS legs by path, add concurrency/paths-ignore, share webui, fix rust- | 13 | Linux, Windows |
| – | [activitywatch 1638](https://github.com/ActivityWatch/activitywatch/pull/1638) | feat(e2e): add --switch-to distribution-switch leg to bundle_e2e.py | 6 | Linux, Windows |
| – | [activitywatch 1648](https://github.com/ActivityWatch/activitywatch/pull/1648) | feat(windows): installer privacy page with update-check opt-out | 7 | Linux, Windows |
| 1 | [aw-android 507](https://github.com/ActivityWatch/aw-android/pull/507) | build(server): advance aw-server-rust pin to ship recent aw-webui i18n fixes | 6 | Linux |
| 2 | [aw-android 477](https://github.com/ActivityWatch/aw-android/pull/477) | ci: key the Robolectric cache on build.gradle, not test sources | 8 | Linux |
| 3 | [aw-android 463](https://github.com/ActivityWatch/aw-android/pull/463) | fix(service): re-check serviceDestroyed after sync-folder migration | 10 | Linux |
| 4 | [aw-android 445](https://github.com/ActivityWatch/aw-android/pull/445) | fix(watcher): check descendInto on traversal root | 11 | Linux |
| 5 | [aw-android 451](https://github.com/ActivityWatch/aw-android/pull/451) | fix(rust): default RustInterface.getEventsJSON limit to -1 | 11 | Linux |
| 6 | [aw-android 458](https://github.com/ActivityWatch/aw-android/pull/458) | fix(watcher): match exact package name in isAccessibilityAllowed | 10 | Linux |
| 7 | [aw-android 466](https://github.com/ActivityWatch/aw-android/pull/466) | fix(manifest): exclude device_id from backup and unexport internal components | 10 | Linux |
| 8 | [aw-android 444](https://github.com/ActivityWatch/aw-android/pull/444) | fix(notify): include canonical alerts array in opt-in migration | 11 | Linux |
| 9 | [aw-android 496](https://github.com/ActivityWatch/aw-android/pull/496) | fix(web-watcher): keep visit when a Chrome dialog has no url bar | 7 | Linux |
| 10 | [aw-android 446](https://github.com/ActivityWatch/aw-android/pull/446) | fix(usage): discard unclosed session on DEVICE_STARTUP and guard null queryEvents | 11 | Linux |
| 11 | [aw-android 450](https://github.com/ActivityWatch/aw-android/pull/450) | fix(export): guard export picker on STARTED and check isAdded before save toast | 11 | Linux |
| 12 | [aw-android 509](https://github.com/ActivityWatch/aw-android/pull/509) | fix(watcher): keep the names of used apps out of the system log | 0 | Linux |
| 13 | [aw-android 467](https://github.com/ActivityWatch/aw-android/pull/467) | perf(watcher): prune depth-limit children before getChild() Binder IPCs | 10 | Linux |
| 14 | [aw-android 460](https://github.com/ActivityWatch/aw-android/pull/460) | fix(sync): require read-write SAF grants and catch missing folder picker | 10 | Linux |
| 15 | [aw-android 464](https://github.com/ActivityWatch/aw-android/pull/464) | fix(theme): wrap Storage.prototype.setItem instead of localStorage.setItem | 10 | Linux |
| 16 | [aw-android 449](https://github.com/ActivityWatch/aw-android/pull/449) | fix(sync): reject renamed SAF mirror files and verify dir contents before deleting | 11 | Linux |
| 17 | [aw-android 469](https://github.com/ActivityWatch/aw-android/pull/469) | perf(web-watcher): avoid holding BrowserProbeMemory lock across Binder probes and saves | 10 | Linux |
| 19 | [aw-android 448](https://github.com/ActivityWatch/aw-android/pull/448) | fix(sync): catch native load errors in SyncWorker and close syncInFlight/cancel gaps | 11 | Linux |
| 20 | [aw-android 456](https://github.com/ActivityWatch/aw-android/pull/456) | fix(web-watcher): end lockscreen visits on TYPE_WINDOWS_CHANGED and read titles on detecte | 10 | Linux |
| 21 | [aw-android 461](https://github.com/ActivityWatch/aw-android/pull/461) | fix(sync): re-arm fallback sync alarm on BOOT_COMPLETED and avoid API 31 catch class | 10 | Linux |
| 22 | [aw-android 499](https://github.com/ActivityWatch/aw-android/pull/499) | fix(watcher): emit screen state spans when no keyguard events occur | 7 | Linux |
| 23 | [aw-android 500](https://github.com/ActivityWatch/aw-android/pull/500) | fix(web-watcher): end open browser visit on ACTION_SCREEN_OFF | 6 | Linux |
| 24 | [aw-android 465](https://github.com/ActivityWatch/aw-android/pull/465) | fix(widget): don't reschedule periodic wakeup alarm after all widgets are removed | 10 | Linux |
| 25 | [aw-android 505](https://github.com/ActivityWatch/aw-android/pull/505) | fix(sync): give non-primary Android users their own sync hostname | 6 | Linux |
| 26 | [aw-android 459](https://github.com/ActivityWatch/aw-android/pull/459) | fix(sync): serialize SyncScheduler start/stop against async native init | 10 | Linux |
| 27 | [aw-android 452](https://github.com/ActivityWatch/aw-android/pull/452) | fix(media-watcher): keep polling and bucket setup alive across reconnects | 11 | Linux |
| 28 | [aw-android 457](https://github.com/ActivityWatch/aw-android/pull/457) | fix(usage): reconcile NTP/NITZ wall-clock shifts across session and unlock resumes | 10 | Linux |
| 29 | [aw-android 447](https://github.com/ActivityWatch/aw-android/pull/447) | fix(auth): serialize auth config writes and share TOML parser | 11 | Linux |
| 30 | [aw-android 317](https://github.com/ActivityWatch/aw-android/pull/317) | feat(export): opt-in scheduled export of all buckets to a folder | 26 | Linux |
| – | [aw-android 386](https://github.com/ActivityWatch/aw-android/pull/386) | feat: pause live web and media logging | 26 | Linux |
| – | [aw-android 387](https://github.com/ActivityWatch/aw-android/pull/387) | fix(usage): exclude paused intervals from app-usage history import | 17 | Linux |
| – | [aw-android 394](https://github.com/ActivityWatch/aw-android/pull/394) | feat(watcher): record phone calls in their own bucket | 44 | Linux |
| – | [aw-android 462](https://github.com/ActivityWatch/aw-android/pull/462) | fix(sync): track destination state across legacy dirs and use atomic rmdir | 10 | Linux |
| – | [aw-android 474](https://github.com/ActivityWatch/aw-android/pull/474) | feat(notify): allow alerts on subcategories | 8 | Linux |
| – | [aw-android 476](https://github.com/ActivityWatch/aw-android/pull/476) | fix(usage): close work-profile sessions when UsageEvents omit PAUSE | 6 | Linux |
| – | [aw-android 511](https://github.com/ActivityWatch/aw-android/pull/511) | Add opt-in direct HTTPS sync for Android app usage with aw-server-rust (draft) | 0 | Linux |
| 1 | [aw-client 67](https://github.com/ActivityWatch/aw-client/pull/67) | Add matrix clients to Comms::IM list | 3 | Linux, Windows |
| 2 | [aw-client 108](https://github.com/ActivityWatch/aw-client/pull/108) | fix: use n parameter in print_top and remove unused limit in get_eventcount | 42 | Linux, Windows |
| 3 | [aw-client 183](https://github.com/ActivityWatch/aw-client/pull/183) | build(deps): allow aw-core 0.6.x | 2 | Linux, Windows |
| 4 | [aw-client 187](https://github.com/ActivityWatch/aw-client/pull/187) | fix(queries): filter browser events by AFK | 0 | Linux, Windows |
| 5 | [aw-client 138](https://github.com/ActivityWatch/aw-client/pull/138) | fix(cli): default query --start/--stop to the system time zone | 3 | Linux, Windows |
| 6 | [aw-client 186](https://github.com/ActivityWatch/aw-client/pull/186) | fix(config): find the API key of aw-server too | 0 | Linux, Windows |
| 7 | [aw-client 181](https://github.com/ActivityWatch/aw-client/pull/181) | fix(client): tolerate concurrent queue directory creation | 2 | Linux, Windows |
| 8 | [aw-client 150](https://github.com/ActivityWatch/aw-client/pull/150) | fix(examples): make redact_sensitive --wet insert-first and preserve regex semantics | 6 | Linux, Windows |
| 9 | [aw-client 127](https://github.com/ActivityWatch/aw-client/pull/127) | fix(queue): commit every minute while the server is away | 2 | Linux, Windows |
| 10 | [aw-client 185](https://github.com/ActivityWatch/aw-client/pull/185) | feat(client): send a login from aw-client.toml for servers behind a password | 0 | Linux, Windows |
| – | [aw-client 140](https://github.com/ActivityWatch/aw-client/pull/140) | fix(client): don't let a watcher hang on a server that never answers | 0 | Linux, Windows |
| – | [aw-client 141](https://github.com/ActivityWatch/aw-client/pull/141) | fix(client): persist observed heartbeat tails on disconnect | 22 | Linux, Windows |
| – | [aw-client 182](https://github.com/ActivityWatch/aw-client/pull/182) | fix(classes): keep an explicitly saved empty category tree empty | 2 | Linux, Windows |
| 1 | [aw-client-js 76](https://github.com/ActivityWatch/aw-client-js/pull/76) | build(deps-dev): bump flatted from 3.3.3 to 3.6.1 | 0 | Linux |
| 2 | [aw-client-js 77](https://github.com/ActivityWatch/aw-client-js/pull/77) | build(deps-dev): bump js-yaml from 4.1.0 to 4.3.3 | 0 | Linux |
| 3 | [aw-client-js 74](https://github.com/ActivityWatch/aw-client-js/pull/74) | build(deps-dev): bump brace-expansion from 1.1.11 to 1.1.22 | 0 | Linux |
| – | [aw-client-js 75](https://github.com/ActivityWatch/aw-client-js/pull/75) | build(deps): bump serialize-javascript and mocha | 0 | Linux |
| 1 | [aw-core 237](https://github.com/ActivityWatch/aw-core/pull/237) | fix(models): make Event.__ne__ consistent with __eq__ | 0 | Linux, Windows |
| 2 | [aw-core 235](https://github.com/ActivityWatch/aw-core/pull/235) | fix(transform): leave events without the key alone in simplify_string | 0 | Linux, Windows |
| 3 | [aw-core 227](https://github.com/ActivityWatch/aw-core/pull/227) | ci: enable pip cache, bump actions, and add job timeouts | 2 | Linux, Windows |
| 4 | [aw-core 236](https://github.com/ActivityWatch/aw-core/pull/236) | fix(query): reject category names that aren't lists of strings | 0 | Linux, Windows |
| 5 | [aw-core 225](https://github.com/ActivityWatch/aw-core/pull/225) | fix(datastore): don't treat a locked database as malformed | 2 | Linux, Windows |
| 6 | [aw-core 221](https://github.com/ActivityWatch/aw-core/pull/221) | fix(peewee): store events sent with an id that does not exist | 4 | Linux, Windows |
| 7 | [aw-core 246](https://github.com/ActivityWatch/aw-core/pull/246) | perf(transform): keep the categorize memo from thrashing on year views | 0 | Linux, Windows |
| 8 | [aw-core 243](https://github.com/ActivityWatch/aw-core/pull/243) | fix(transform): don't log a warning for every overlap in flood() | 0 | Linux, Windows |
| 9 | [aw-core 245](https://github.com/ActivityWatch/aw-core/pull/245) | perf(transform): split each URL once per call in split_url_events | 0 | Linux, Windows |
| 10 | [aw-core 248](https://github.com/ActivityWatch/aw-core/pull/248) | fix(config): say in the config files how to change a setting | 0 | Linux, Windows |
| 11 | [aw-core 206](https://github.com/ActivityWatch/aw-core/pull/206) | feat(classify): per-field patterns on the existing regex rule | 10 | Linux, Windows |
| 12 | [aw-core 238](https://github.com/ActivityWatch/aw-core/pull/238) | fix(transform): preserve outer event tail after nested differing-data event | 0 | Linux, Windows |
| – | [aw-core 197](https://github.com/ActivityWatch/aw-core/pull/197) | fix(peewee): retain accepted long events in overlap queries | 5 | Linux, Windows |
| – | [aw-core 220](https://github.com/ActivityWatch/aw-core/pull/220) | fix(datastore): keep every readable event when recovering a malformed database | 4 | Linux, Windows |
| – | [aw-core 226](https://github.com/ActivityWatch/aw-core/pull/226) | perf(peewee,transform): stream SQL get_events, short-circuit date math, and optimize trans | 2 | Linux, Windows |
| – | [aw-core 244](https://github.com/ActivityWatch/aw-core/pull/244) | fix(transform): don't let one slow category regex freeze the server | 0 | Linux, Windows |
| – | [aw-core 247](https://github.com/ActivityWatch/aw-core/pull/247) | perf(transform): unpack Event fields once in flood() | 0 | Linux, Windows |
| 1 | [aw-notify-rs 52](https://github.com/ActivityWatch/aw-notify-rs/pull/52) | fix: use the startOfDay setting and count audible browser tabs as active | 0 | Linux, Windows |
| 2 | [aw-notify-rs 50](https://github.com/ActivityWatch/aw-notify-rs/pull/50) | fix: bump aw-client-rust and test check-in against Python aw-server | 0 | Linux, Windows |
| – | [aw-notify-rs 34](https://github.com/ActivityWatch/aw-notify-rs/pull/34) | feat:distraction alerts (draft) | 2 | Linux, Windows |
| 1 | [aw-qt 181](https://github.com/ActivityWatch/aw-qt/pull/181) | build(deps): allow aw-core 0.6.x | 1 | Linux, Windows |
| 2 | [aw-qt 182](https://github.com/ActivityWatch/aw-qt/pull/182) | fix(tray): let Quit and Open Dashboard work after the terminal was closed | 1 | Linux, Windows |
| 3 | [aw-qt 107](https://github.com/ActivityWatch/aw-qt/pull/107) | feat: set aw-server-rust in default config | 20 | Linux, Windows |
| 4 | [aw-qt 183](https://github.com/ActivityWatch/aw-qt/pull/183) | fix(tray): stop the modules when the X server goes away or Qt can't start | 1 | Linux, Windows |
| 5 | [aw-qt 180](https://github.com/ActivityWatch/aw-qt/pull/180) | fix(manager): kill a module that doesn't exit after terminate() | 1 | Linux, Windows |
| 6 | [aw-qt 190](https://github.com/ActivityWatch/aw-qt/pull/190) | fix(manager): let modules reach the local server when a proxy is set | 0 | Linux, Windows |
| 7 | [aw-qt 185](https://github.com/ActivityWatch/aw-qt/pull/185) | fix(main): restart crashed modules with --no-gui, and log it | 0 | Linux, Windows |
| 8 | [aw-qt 184](https://github.com/ActivityWatch/aw-qt/pull/184) | feat(tray): say so when GNOME needs an extension to record windows | 1 | Linux, Windows |
| 9 | [aw-qt 171](https://github.com/ActivityWatch/aw-qt/pull/171) | fix(main): stop modules on SIGTERM/SIGINT during startup, before the tray installs its han | 4 | Linux, Windows |
| 10 | [aw-qt 161](https://github.com/ActivityWatch/aw-qt/pull/161) | fix(tray): one failing module no longer stops crash recovery for the rest | 7 | Linux, Windows |
| – | [aw-qt 135](https://github.com/ActivityWatch/aw-qt/pull/135) | fix: handle disconnected launcher output | 12 | Linux, Windows |
| – | [aw-qt 153](https://github.com/ActivityWatch/aw-qt/pull/153) | fix(manager): refuse to adopt a server that serves another user's datastore | 1 | Linux, Windows |
| – | [aw-qt 164](https://github.com/ActivityWatch/aw-qt/pull/164) | fix(tray): report unavailable server ports instead of restart loops | 7 | Linux, Windows |
| – | [aw-qt 165](https://github.com/ActivityWatch/aw-qt/pull/165) | fix(deps): bundle Qt 6.12 on macOS to stop the macOS 27 tray-click crash | 6 | Linux, Windows |
| – | [aw-qt 175](https://github.com/ActivityWatch/aw-qt/pull/175) | fix(tray): wait for aw-server before offering the notifications toggle | 0 | Linux, Windows |
| – | [aw-qt 176](https://github.com/ActivityWatch/aw-qt/pull/176) | fix(tray): go on recording without a system tray, and say so | 4 | Linux, Windows |
| – | [aw-qt 178](https://github.com/ActivityWatch/aw-qt/pull/178) | feat(startup): notify user when aw-server-rust holds data for the profile | 1 | Linux, Windows |
| – | [aw-qt 186](https://github.com/ActivityWatch/aw-qt/pull/186) | fix(tray): read settings on macOS again, and run tests/ from make test | 0 | Linux, Windows |
| 1 | [aw-server 185](https://github.com/ActivityWatch/aw-server/pull/185) | ci: bump codeql and checkout actions version | 59 | Linux, Windows |
| 2 | [aw-server 191](https://github.com/ActivityWatch/aw-server/pull/191) | build(deps): bump flask-cors from 4.0.0 to 5.0.0 | 21 | Linux, Windows |
| 3 | [aw-server 216](https://github.com/ActivityWatch/aw-server/pull/216) | fix(custom_static): import escape from markupsafe for Flask 3 compatibility | 35 | Linux, Windows |
| 4 | [aw-server 261](https://github.com/ActivityWatch/aw-server/pull/261) | fix(csv_export): replace lone surrogates so UTF-8 streaming never truncates | 8 | Linux, Windows |
| 5 | [aw-server 258](https://github.com/ActivityWatch/aw-server/pull/258) | fix(rest): read all uploaded files in /api/0/import | 8 | Linux, Windows |
| 7 | [aw-server 260](https://github.com/ActivityWatch/aw-server/pull/260) | fix(rest): accept partial JSON object in PUT /0/buckets/<id> | 8 | Linux, Windows |
| 8 | [aw-server 259](https://github.com/ActivityWatch/aw-server/pull/259) | fix(api): handle missing/non-JSON log file and double-tuple return in get_log | 8 | Linux, Windows |
| 9 | [aw-server 253](https://github.com/ActivityWatch/aw-server/pull/253) | fix(csv): preserve large integers and run new server regressions | 6 | Linux, Windows |
| 10 | [aw-server 255](https://github.com/ActivityWatch/aw-server/pull/255) | fix(api): drop the ?force=1 requirement on DELETE /api/0/buckets/<id> | 10 | Linux, Windows |
| 11 | [aw-server 249](https://github.com/ActivityWatch/aw-server/pull/249) | fix: move unreadable settings.json aside instead of failing to start … | 12 | Linux, Windows |
| 12 | [aw-server 289](https://github.com/ActivityWatch/aw-server/pull/289) | fix(server): listen at once instead of waiting 35 seconds for a name lookup on macOS | 0 | Linux, Windows |
| 13 | [aw-server 272](https://github.com/ActivityWatch/aw-server/pull/272) | fix(surrogates): skip repair slow path for valid surrogate pairs | 6 | Linux, Windows |
| 14 | [aw-server 282](https://github.com/ActivityWatch/aw-server/pull/282) | fix(query): key the query cache on name and period offset | 4 | Linux, Windows |
| 15 | [aw-server 288](https://github.com/ActivityWatch/aw-server/pull/288) | feat(config)!: remove the broken storage option "sqlite" | 0 | Linux, Windows |
| 16 | [aw-server 286](https://github.com/ActivityWatch/aw-server/pull/286) | fix(api): serve stored NaN and Infinity as null | 0 | Linux, Windows |
| 17 | [aw-server 285](https://github.com/ActivityWatch/aw-server/pull/285) | feat(export): date range for the JSON exports | 2 | Linux, Windows |
| – | [aw-server 209](https://github.com/ActivityWatch/aw-server/pull/209) | fix(api): return 400 for invalid event writes (timestamps and storage rejections) | 4 | Linux, Windows |
| – | [aw-server 239](https://github.com/ActivityWatch/aw-server/pull/239) | Update Flask and Werkzeug to patched 3.1 releases | 13 | Linux, Windows |
| – | [aw-server 248](https://github.com/ActivityWatch/aw-server/pull/248) | fix(config): warn when api_key is not a string, so auth is not silently off | 0 | Linux, Windows |
| – | [aw-server 280](https://github.com/ActivityWatch/aw-server/pull/280) | fix(query): stop a query when its client has disconnected | 4 | Linux, Windows |
| – | [aw-server 287](https://github.com/ActivityWatch/aw-server/pull/287) | fix(api): apply the privacy filters from the settings page | 0 | Linux, Windows |
| 1 | [aw-server-rust 947](https://github.com/ActivityWatch/aw-server-rust/pull/947) | ci: gate debug binary artifact uploads to branch pushes and bound retention | 11 | Linux, Windows |
| 2 | [aw-server-rust 979](https://github.com/ActivityWatch/aw-server-rust/pull/979) | test(classify): make the not-cached regex test hold on 32-bit targets | 0 | Linux, Windows |
| 3 | [aw-server-rust 985](https://github.com/ActivityWatch/aw-server-rust/pull/985) | fix(aw-sync): sync devices with a non-ASCII hostname | 0 | Linux, Windows |
| 4 | [aw-server-rust 830](https://github.com/ActivityWatch/aw-server-rust/pull/830) | fix(datastore): resync worker caches after a failed commit | 69 | Linux, Windows |
| 5 | [aw-server-rust 879](https://github.com/ActivityWatch/aw-server-rust/pull/879) | fix(aw-sync): don't flag events clipped by a dedupe page cut as duplicates | 40 | Linux, Windows |
| 6 | [aw-server-rust 970](https://github.com/ActivityWatch/aw-server-rust/pull/970) | build(deps): bump fs4 from 0.13 to 1.1.1 | 2 | Linux, Windows |
| 7 | [aw-server-rust 976](https://github.com/ActivityWatch/aw-server-rust/pull/976) | fix(transform): don't log a warning for every overlap in flood() | 0 | Linux, Windows |
| 8 | [aw-server-rust 975](https://github.com/ActivityWatch/aw-server-rust/pull/975) | fix(aw-sync): let status run while the daemon does | 2 | Linux, Windows |
| 9 | [aw-server-rust 911](https://github.com/ActivityWatch/aw-server-rust/pull/911) | fix(datastore): return settings SQL errors without killing worker | 25 | Linux, Windows |
| 10 | [aw-server-rust 1005](https://github.com/ActivityWatch/aw-server-rust/pull/1005) | fix(client): reach a local server directly when a proxy is set | 0 | Linux, Windows |
| 11 | [aw-server-rust 933](https://github.com/ActivityWatch/aw-server-rust/pull/933) | fix(aw-sync): status no longer warns 'may not be publishing' on healthy devices | 19 | Linux, Windows |
| 12 | [aw-server-rust 993](https://github.com/ActivityWatch/aw-server-rust/pull/993) | fix(import): refuse a truncated export instead of looping forever | 0 | Linux, Windows |
| 13 | [aw-server-rust 982](https://github.com/ActivityWatch/aw-server-rust/pull/982) | perf(transform): move single-match events in filter_period_intersect instead of cloning | 0 | Linux, Windows |
| 14 | [aw-server-rust 986](https://github.com/ActivityWatch/aw-server-rust/pull/986) | fix(aw-sync): report a failed bucket instead of showing the peer as cleanly imported | 0 | Linux, Windows |
| 15 | [aw-server-rust 1002](https://github.com/ActivityWatch/aw-server-rust/pull/1002) | fix(aw-client-rust): make full_desktop_query parse and count only active browser time | 0 | Linux, Windows |
| 16 | [aw-server-rust 983](https://github.com/ActivityWatch/aw-server-rust/pull/983) | perf(datastore): stop walking whole buckets on bucket load and aw-sync tail reads | 0 | Linux, Windows |
| 17 | [aw-server-rust 990](https://github.com/ActivityWatch/aw-server-rust/pull/990) | fix(aw-sync): don't lose events when a write to the sync folder fails | 0 | Linux, Windows |
| 18 | [aw-server-rust 998](https://github.com/ActivityWatch/aw-server-rust/pull/998) | fix(privacy): refuse invalid privacy filters and keep the valid ones at startup | 0 | Linux, Windows |
| 19 | [aw-server-rust 992](https://github.com/ActivityWatch/aw-server-rust/pull/992) | fix(server): stop with an error when the database cannot be opened | 0 | Linux, Windows |
| 20 | [aw-server-rust 972](https://github.com/ActivityWatch/aw-server-rust/pull/972) | fix(sync): move an undecodable v2 open-tail segment aside instead of failing | 2 | Linux, Windows |
| 21 | [aw-server-rust 999](https://github.com/ActivityWatch/aw-server-rust/pull/999) | fix(transform): count the rest of a long event after a nested one | 0 | Linux, Windows |
| 22 | [aw-server-rust 891](https://github.com/ActivityWatch/aw-server-rust/pull/891) | fix(aw-sync): a reconcile pass that removes a stale row is not a failure | 40 | Linux, Windows |
| 23 | [aw-server-rust 987](https://github.com/ActivityWatch/aw-server-rust/pull/987) | fix(aw-sync): keep devices whose names sanitize alike in separate buckets | 0 | Linux, Windows |
| 24 | [aw-server-rust 978](https://github.com/ActivityWatch/aw-server-rust/pull/978) | perf(transform): fast-path explicit-scheme URLs and cache parsed URLs in split_url_events | 0 | Linux, Windows |
| 25 | [aw-server-rust 989](https://github.com/ActivityWatch/aw-server-rust/pull/989) | fix(aw-sync): make status harmless and honest, and prefer sync.db over conflict copies | 0 | Linux, Windows |
| 26 | [aw-server-rust 968](https://github.com/ActivityWatch/aw-server-rust/pull/968) | fix(import): reject negative-duration events on import and bucket creation | 3 | Linux, Windows |
| 27 | [aw-server-rust 931](https://github.com/ActivityWatch/aw-server-rust/pull/931) | fix(aw-sync): list unreadable sync-folder directories instead of aborting status | 19 | Linux, Windows |
| 28 | [aw-server-rust 854](https://github.com/ActivityWatch/aw-server-rust/pull/854) | feat(aw-sync): allow configuring sync dir from config.toml | 24 | Linux, Windows |
| 29 | [aw-server-rust 991](https://github.com/ActivityWatch/aw-server-rust/pull/991) | fix(aw-sync): warn when another computer syncs under this computer's device ID | 0 | Linux, Windows |
| 30 | [aw-server-rust 665](https://github.com/ActivityWatch/aw-server-rust/pull/665) | feat(privacy-filter): capture-group replacement in redact | 24 | Linux, Windows |
| 31 | [aw-server-rust 1000](https://github.com/ActivityWatch/aw-server-rust/pull/1000) | fix(aw-client-rust): keep heartbeats in memory while the queue file can't be written | 0 | Linux, Windows |
| 32 | [aw-server-rust 775](https://github.com/ActivityWatch/aw-server-rust/pull/775) | feat(transform): and/or logical rules for categorization (carry of #486) | 3 | Linux, Windows |
| 33 | [aw-server-rust 948](https://github.com/ActivityWatch/aw-server-rust/pull/948) | fix(http): reject DNS-name Host headers and scope chrome-extension origins | 11 | Linux, Windows |
| 34 | [aw-server-rust 984](https://github.com/ActivityWatch/aw-server-rust/pull/984) | perf(query): move variables on their last use, and let merge_events_by_keys borrow | 0 | Linux, Windows |
| 35 | [aw-server-rust 868](https://github.com/ActivityWatch/aw-server-rust/pull/868) | feat(aw-sync): add read-only sync v2 SegmentReader behind sync-v2 feature | 40 | Linux, Windows |
| – | [aw-server-rust 576](https://github.com/ActivityWatch/aw-server-rust/pull/576) | fix(android): fix invalid single-instance path (draft) | 70 | Linux, Windows |
| – | [aw-server-rust 789](https://github.com/ActivityWatch/aw-server-rust/pull/789) | fix(aw-sync): replace destination-as-marker cursor with per-source rowid cursor | 40 | Linux, Windows |
| – | [aw-server-rust 866](https://github.com/ActivityWatch/aw-server-rust/pull/866) | feat(classify): per-field patterns on the existing regex rule | 3 | Linux, Windows |
| – | [aw-server-rust 884](https://github.com/ActivityWatch/aw-server-rust/pull/884) | fix(sync): push own data even when every peer fails to pull | 28 | Linux, Windows |
| – | [aw-server-rust 890](https://github.com/ActivityWatch/aw-server-rust/pull/890) | fix(aw-sync): don't truncate an edited event straddling the reconcile lookback | 40 | Linux, Windows |
| – | [aw-server-rust 897](https://github.com/ActivityWatch/aw-server-rust/pull/897) | fix(aw-sync): status no longer calls the daemon's own 2-level staging db orphaned | 36 | Linux, Windows |
| – | [aw-server-rust 938](https://github.com/ActivityWatch/aw-server-rust/pull/938) | fix(aw-sync): preserve submillisecond source cohorts through Python flooring | 0 | Linux, Windows |
| – | [aw-server-rust 961](https://github.com/ActivityWatch/aw-server-rust/pull/961) | fix(aw-sync): prevent SegmentWriter from overwriting sealed segments on missing/stale mani | 10 | Linux, Windows |
| – | [aw-server-rust 964](https://github.com/ActivityWatch/aw-server-rust/pull/964) | feat(datastore): stream legacy import in batches with progress callback and resume marker | 4 | Linux, Windows |
| – | [aw-server-rust 980](https://github.com/ActivityWatch/aw-server-rust/pull/980) | fix(datastore): rebuild damaged indexes instead of failing on every start | 0 | Linux, Windows |
| – | [aw-server-rust 981](https://github.com/ActivityWatch/aw-server-rust/pull/981) | perf(aw-datastore): bound historical interval reads by the bucket's longest event | 0 | Linux, Windows |
| – | [aw-server-rust 988](https://github.com/ActivityWatch/aw-server-rust/pull/988) | fix(datastore): bring the Python server's settings over in the legacy import | 0 | Linux, Windows |
| – | [aw-server-rust 995](https://github.com/ActivityWatch/aw-server-rust/pull/995) | perf(import): avoid cloning imported events when creating a bucket | 0 | Linux, Windows |
| – | [aw-server-rust 996](https://github.com/ActivityWatch/aw-server-rust/pull/996) | perf(query,datastore): borrow event data JSON and trim glibc arenas after slow queries (draft) | 0 | Linux, Windows |
| – | [aw-server-rust 997](https://github.com/ActivityWatch/aw-server-rust/pull/997) | fix(datastore): one unreadable event no longer loses the rest of a legacy import | 4 | Linux, Windows |
| 1 | [aw-tauri 367](https://github.com/ActivityWatch/aw-tauri/pull/367) | build(deps): bump actions/download-artifact from 7 to 8 | 7 | Linux, Windows |
| 2 | [aw-tauri 380](https://github.com/ActivityWatch/aw-tauri/pull/380) | chore(ci): remove inert gptme-bot workflow | 7 | Linux, Windows |
| 3 | [aw-tauri 396](https://github.com/ActivityWatch/aw-tauri/pull/396) | fix(tray): log config folder opener errors instead of panicking | 3 | Linux, Windows |
| 4 | [aw-tauri 385](https://github.com/ActivityWatch/aw-tauri/pull/385) | fix(config): keep `]` out of the previous entry's comment when removing the last module | 7 | Linux, Windows |
| 5 | [aw-tauri 402](https://github.com/ActivityWatch/aw-tauri/pull/402) | fix(autostart): refresh the login entry of our own AppImages | 0 | Linux, Windows |
| 6 | [aw-tauri 330](https://github.com/ActivityWatch/aw-tauri/pull/330) | build(deps): bump dirs from 5.0.1 to 7.0.0 in /src-tauri | 4 | Linux, Windows |
| 7 | [aw-tauri 328](https://github.com/ActivityWatch/aw-tauri/pull/328) | fix(dirs): root Windows discovery paths at the profile folder, not USERNAME | 0 | Linux, Windows |
| 8 | [aw-tauri 404](https://github.com/ActivityWatch/aw-tauri/pull/404) | fix(import): finish an interrupted import of the old history at the next start | 0 | Linux, Windows |
| 9 | [aw-tauri 403](https://github.com/ActivityWatch/aw-tauri/pull/403) | fix(bundle): .deb declares the glibc it was built with; menu entry says ActivityWatch with | 0 | Linux, Windows |
| 10 | [aw-tauri 401](https://github.com/ActivityWatch/aw-tauri/pull/401) | build(deps): bump notify from 8.2.0 to 9.0.1 in /src-tauri | 0 | Linux, Windows |
| 11 | [aw-tauri 349](https://github.com/ActivityWatch/aw-tauri/pull/349) | fix(logging): only prune rotated logs with the rotation timestamp name | 15 | Linux, Windows |
| 12 | [aw-tauri 354](https://github.com/ActivityWatch/aw-tauri/pull/354) | fix(manager): pass the server port to modules that have custom args | 12 | Linux, Windows |
| 13 | [aw-tauri 406](https://github.com/ActivityWatch/aw-tauri/pull/406) | fix(proxy): let the window and the modules reach the local server when a proxy is set | 0 | Linux, Windows |
| 14 | [aw-tauri 317](https://github.com/ActivityWatch/aw-tauri/pull/317) | build(deps): bump notify-rust from 4.18.0 to 4.19.0 in /src-tauri | 10 | Linux, Windows |
| 15 | [aw-tauri 384](https://github.com/ActivityWatch/aw-tauri/pull/384) | fix(autostart): report a Hidden=true Linux entry as not registered | 7 | Linux, Windows |
| 16 | [aw-tauri 400](https://github.com/ActivityWatch/aw-tauri/pull/400) | build(deps): bump clap from 4.6.6 to 4.6.10 in /src-tauri | 0 | Linux, Windows |
| 17 | [aw-tauri 395](https://github.com/ActivityWatch/aw-tauri/pull/395) | fix(tray): don't hold the menu cache lock across Tauri menu calls | 3 | Linux, Windows |
| 18 | [aw-tauri 382](https://github.com/ActivityWatch/aw-tauri/pull/382) | fix(autostart): ignore an APPIMAGE inherited from another application | 7 | Linux, Windows |
| 19 | [aw-tauri 362](https://github.com/ActivityWatch/aw-tauri/pull/362) | fix(logging): write the embedded aw-server-rust log to aw-server-rust.log | 12 | Linux, Windows |
| 20 | [aw-tauri 393](https://github.com/ActivityWatch/aw-tauri/pull/393) | feat(updates): honor installer disable-update-check marker | 3 | Linux, Windows |
| 21 | [aw-tauri 366](https://github.com/ActivityWatch/aw-tauri/pull/366) | feat(updater): opt-in beta update channel | 1 | Linux, Windows |
| 22 | [aw-tauri 359](https://github.com/ActivityWatch/aw-tauri/pull/359) | fix(manager): preserve module discovery priority and break Windows dir cycles | 14 | Linux, Windows |
| – | [aw-tauri 334](https://github.com/ActivityWatch/aw-tauri/pull/334) | fix(startup): explain ActivityWatch port conflicts before exiting | 1 | Linux, Windows |
| – | [aw-tauri 352](https://github.com/ActivityWatch/aw-tauri/pull/352) | feat(startup): fall back to a fixed port when the OS refuses the configured one | 1 | Linux, Windows |
| – | [aw-tauri 360](https://github.com/ActivityWatch/aw-tauri/pull/360) | perf(dirs,logging): avoid redundant create_dir_all syscalls and log cleanup stats | 14 | Linux, Windows |
| – | [aw-tauri 405](https://github.com/ActivityWatch/aw-tauri/pull/405) | fix(autostart): register for login only after a start that worked | 0 | Linux, Windows |
| 1 | [aw-watcher-afk 110](https://github.com/ActivityWatch/aw-watcher-afk/pull/110) | test: accept an aw-client that saves the last heartbeat at shutdown | 0 | Linux, Windows |
| 2 | [aw-watcher-afk 109](https://github.com/ActivityWatch/aw-watcher-afk/pull/109) | fix(windows): don't turn active time into AFK when the last-input time goes back | 0 | Linux, Windows |
| 3 | [aw-watcher-afk 101](https://github.com/ActivityWatch/aw-watcher-afk/pull/101) | fix(macos): don't stay AFK forever when the CoreGraphics idle counter is stuck | 1 | Linux, Windows |
| 4 | [aw-watcher-afk 103](https://github.com/ActivityWatch/aw-watcher-afk/pull/103) | fix(x11): accept Mutter Xwayland Xauthority records when starting pynput | 1 | Linux, Windows |
| 5 | [aw-watcher-afk 97](https://github.com/ActivityWatch/aw-watcher-afk/pull/97) | fix(unix): measure idle time on an elapsed clock; keep it when only the gamepad restarts | 3 | Linux, Windows |
| 6 | [aw-watcher-afk 89](https://github.com/ActivityWatch/aw-watcher-afk/pull/89) | feat(linux): treat an active microphone as not-AFK (opt-in) | 2 | Linux, Windows |
| – | [aw-watcher-afk 88](https://github.com/ActivityWatch/aw-watcher-afk/pull/88) | feat(linux): treat a locked logind session as AFK | 10 | Linux, Windows |
| – | [aw-watcher-afk 106](https://github.com/ActivityWatch/aw-watcher-afk/pull/106) | fix(windows): detect screen lock from the input desktop | 1 | Linux, Windows |
| – | [aw-watcher-afk 107](https://github.com/ActivityWatch/aw-watcher-afk/pull/107) | feat(macos): opt-in --detect-media keeps not-afk while the frontmost app holds a display a | 0 | Linux, Windows |
| – | [aw-watcher-afk 111](https://github.com/ActivityWatch/aw-watcher-afk/pull/111) | feat: count video and calls as activity on Windows, macOS and Linux (opt-in) (draft) | 0 | Linux, Windows |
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
| 1 | [aw-watcher-web 320](https://github.com/ActivityWatch/aw-watcher-web/pull/320) | fix(heartbeat): check active tab and tab count at event time in tabUpdatedListener | 2 | Linux |
| 2 | [aw-watcher-web 327](https://github.com/ActivityWatch/aw-watcher-web/pull/327) | feat(heartbeat): record tab groups in Firefox | 0 | Linux |
| 3 | [aw-watcher-web 293](https://github.com/ActivityWatch/aw-watcher-web/pull/293) | fix(settings): prefill the detected browser when none is stored yet | 13 | Linux |
| 4 | [aw-watcher-web 324](https://github.com/ActivityWatch/aw-watcher-web/pull/324) | fix(popup): say why it is not connected, and which address it tries | 1 | Linux |
| 5 | [aw-watcher-web 292](https://github.com/ActivityWatch/aw-watcher-web/pull/292) | fix(consent): pause collection while Firefox consent is required | 8 | Linux |
| 6 | [aw-watcher-web 311](https://github.com/ActivityWatch/aw-watcher-web/pull/311) | feat(heartbeat): record the video-call tabs that are open in a separate bucket | 2 | Linux |
| – | [aw-watcher-web 254](https://github.com/ActivityWatch/aw-watcher-web/pull/254) | feat(firefox): support Android | 1 | Linux |
| – | [aw-watcher-web 263](https://github.com/ActivityWatch/aw-watcher-web/pull/263) | feat(popup): show opt-in time today on current hostname | 16 | Linux |
| – | [aw-watcher-web 267](https://github.com/ActivityWatch/aw-watcher-web/pull/267) | feat: exclude configured hostnames and URL prefixes before capture | 11 | Linux |
| – | [aw-watcher-web 277](https://github.com/ActivityWatch/aw-watcher-web/pull/277) | feat(settings): configurable local server port | 8 | Linux |
| – | [aw-watcher-web 281](https://github.com/ActivityWatch/aw-watcher-web/pull/281) | fix(background): retry hostname detection on every start, before the first heartbeat | 8 | Linux |
| – | [aw-watcher-web 296](https://github.com/ActivityWatch/aw-watcher-web/pull/296) | feat(background): find aw-tauri on its fallback port when the default does not answer | 1 | Linux |
| – | [aw-watcher-web 305](https://github.com/ActivityWatch/aw-watcher-web/pull/305) | fix(heartbeat): throttle title-only tab updates to one per heartbeat interval | 9 | Linux |
| – | [aw-watcher-web 317](https://github.com/ActivityWatch/aw-watcher-web/pull/317) | fix(heartbeat): report audio changes on the active tab | 2 | Linux |
| – | [aw-watcher-web 322](https://github.com/ActivityWatch/aw-watcher-web/pull/322) | fix(heartbeat): give each named browser profile its own bucket (draft) | 1 | Linux |
| – | [aw-watcher-web 323](https://github.com/ActivityWatch/aw-watcher-web/pull/323) | feat(popup): say so when two profiles record to the same bucket | 1 | Linux |
| 1 | [aw-watcher-window 187](https://github.com/ActivityWatch/aw-watcher-window/pull/187) | test: accept an aw-client that saves the last heartbeat at shutdown | 0 | Linux, Windows |
| 2 | [aw-watcher-window 148](https://github.com/ActivityWatch/aw-watcher-window/pull/148) | fix(macos): prompt for accessibility access only once per launch | 24 | Linux, Windows |
| 3 | [aw-watcher-window 191](https://github.com/ActivityWatch/aw-watcher-window/pull/191) | fix(macos): read Chrome mode, URL and title from one window | 0 | Linux, Windows |
| 4 | [aw-watcher-window 189](https://github.com/ActivityWatch/aw-watcher-window/pull/189) | fix(macos): send no URL or title for Chromium incognito windows under jxa | 0 | Linux, Windows |
| 5 | [aw-watcher-window 186](https://github.com/ActivityWatch/aw-watcher-window/pull/186) | fix(main): exit with an error status after a fatal error | 1 | Linux, Windows |
| 6 | [aw-watcher-window 175](https://github.com/ActivityWatch/aw-watcher-window/pull/175) | feat(privacy_filter): add rewrite action and optional app scope | 4 | Linux, Windows |
| – | [aw-watcher-window 182](https://github.com/ActivityWatch/aw-watcher-window/pull/182) | fix: handle missing window titles in the Python watcher (draft) | 2 | Linux, Windows |
| – | [aw-watcher-window 184](https://github.com/ActivityWatch/aw-watcher-window/pull/184) | fix(macos): re-read the focused window shortly after a focus event | 1 | Linux, Windows |
| – | [aw-watcher-window 188](https://github.com/ActivityWatch/aw-watcher-window/pull/188) | fix(macos): don't credit time asleep to the last window | 0 | Linux, Windows |
| – | [aw-watcher-window 190](https://github.com/ActivityWatch/aw-watcher-window/pull/190) | fix(macos): keep the exclusion gap and queued heartbeats while the server is down | 0 | Linux, Windows |
| 1 | [aw-watcher-window-wayland 57](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/57) | ci: run the unit tests | 2 | Linux |
| 2 | [aw-watcher-window-wayland 50](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/50) | fix: exit when the Wayland compositor connection hangs up | 2 | Linux |
| – | [aw-watcher-window-wayland 43](https://github.com/ActivityWatch/aw-watcher-window-wayland/pull/43) | add systemd service file and Makefile | 6 | Linux |
| 1 | [aw-webui 1078](https://github.com/ActivityWatch/aw-webui/pull/1078) | build(deps-dev): bump compression from 1.8.1 to 1.8.2 | 264 | Linux |
| 2 | [aw-webui 1492](https://github.com/ActivityWatch/aw-webui/pull/1492) | build(deps): bump papaparse from 5.5.3 to 5.7.1 | 2 | Linux |
| 3 | [aw-webui 1500](https://github.com/ActivityWatch/aw-webui/pull/1500) | build(deps): bump axios from 1.20.0 to 1.23.0 | 2 | Linux |
| 4 | [aw-webui 1477](https://github.com/ActivityWatch/aw-webui/pull/1477) | fix(color): ignore inherited properties in getColorFromString | 2 | Linux |
| 5 | [aw-webui 1377](https://github.com/ActivityWatch/aw-webui/pull/1377) | build(deps): bump http-proxy-middleware | 53 | Linux |
| 6 | [aw-webui 1524](https://github.com/ActivityWatch/aw-webui/pull/1524) | fix(queries): show the pages of Zen when it was installed with Nix | 0 | Linux |
| 7 | [aw-webui 1522](https://github.com/ActivityWatch/aw-webui/pull/1522) | fix(queries): match the Roar browser in the chrome bucket | 0 | Linux |
| 8 | [aw-webui 1481](https://github.com/ActivityWatch/aw-webui/pull/1481) | fix(activity): keep the period date when the day start has seconds | 2 | Linux |
| 9 | [aw-webui 1473](https://github.com/ActivityWatch/aw-webui/pull/1473) | fix(alerts): reject blank goal durations | 2 | Linux |
| 10 | [aw-webui 1495](https://github.com/ActivityWatch/aw-webui/pull/1495) | build(deps-dev): bump postcss-selector-parser from 7.1.7 to 7.2.1 | 2 | Linux |
| 11 | [aw-webui 1494](https://github.com/ActivityWatch/aw-webui/pull/1494) | fix(i18n): complete missing zh-CN translations | 2 | Linux |
| 12 | [aw-webui 1504](https://github.com/ActivityWatch/aw-webui/pull/1504) | fix(build): the page stays blank in browsers from before 2020 | 2 | Linux |
| 14 | [aw-webui 1466](https://github.com/ActivityWatch/aw-webui/pull/1466) | fix(report): count each event under its real category | 4 | Linux |
| 15 | [aw-webui 1489](https://github.com/ActivityWatch/aw-webui/pull/1489) | feat(categories): show the default priority in the editor placeholder | 2 | Linux |
| 16 | [aw-webui 1511](https://github.com/ActivityWatch/aw-webui/pull/1511) | fix(activity): keep the uncategorized notice on screen during a refresh | 0 | Linux |
| 17 | [aw-webui 1305](https://github.com/ActivityWatch/aw-webui/pull/1305) | feat(stopwatch): compact tag input with clickable recent tags | 2 | Linux |
| 18 | [aw-webui 1506](https://github.com/ActivityWatch/aw-webui/pull/1506) | perf(timeline): stop the page freezing when a busy week loads | 1 | Linux |
| 19 | [aw-webui 1497](https://github.com/ActivityWatch/aw-webui/pull/1497) | fix(queries): show browsing for browsers named in the extension settings | 2 | Linux |
| 20 | [aw-webui 1505](https://github.com/ActivityWatch/aw-webui/pull/1505) | ci: merge Dependabot updates through the merge queue | 2 | Linux |
| 21 | [aw-webui 1478](https://github.com/ActivityWatch/aw-webui/pull/1478) | fix(visualizers): support Windows-style editor paths | 2 | Linux |
| 22 | [aw-webui 1501](https://github.com/ActivityWatch/aw-webui/pull/1501) | fix(queries): include every bucket of a browser in the Browser view | 2 | Linux |
| 23 | [aw-webui 1509](https://github.com/ActivityWatch/aw-webui/pull/1509) | fix(alerts): name the counted device and let the user choose another | 0 | Linux |
| 24 | [aw-webui 1512](https://github.com/ActivityWatch/aw-webui/pull/1512) | fix(activity): say when two computers share a name and only one is shown | 0 | Linux |
| 25 | [aw-webui 1275](https://github.com/ActivityWatch/aw-webui/pull/1275) | feat(timeline): open on an exact range given in the URL | 14 | Linux |
| 26 | [aw-webui 1513](https://github.com/ActivityWatch/aw-webui/pull/1513) | fix(buckets): show computers with the same name as separate devices | 0 | Linux |
| 27 | [aw-webui 1496](https://github.com/ActivityWatch/aw-webui/pull/1496) | fix(timeline): make text readable on dark category colors | 2 | Linux |
| 28 | [aw-webui 1499](https://github.com/ActivityWatch/aw-webui/pull/1499) | fix(settings): say that the always-active pattern is case-sensitive | 2 | Linux |
| 29 | [aw-webui 1507](https://github.com/ActivityWatch/aw-webui/pull/1507) | fix(activity): keep the notice above the tabs on screen while refreshing | 0 | Linux |
| 30 | [aw-webui 1517](https://github.com/ActivityWatch/aw-webui/pull/1517) | feat(categories): add common office, design, terminal, and meeting apps to defaults | 0 | Linux |
| 31 | [aw-webui 1508](https://github.com/ActivityWatch/aw-webui/pull/1508) | perf(activity): merge long ranges one day at a time | 1 | Linux |
| 32 | [aw-webui 1472](https://github.com/ActivityWatch/aw-webui/pull/1472) | feat(notifications): expose desktop switches and HTTP port in settings | 2 | Linux |
| 33 | [aw-webui 1484](https://github.com/ActivityWatch/aw-webui/pull/1484) | fix(categories): send an uncompilable regex rule as none so one bad rule cannot fail every | 2 | Linux |
| 34 | [aw-webui 1510](https://github.com/ActivityWatch/aw-webui/pull/1510) | fix(categories): repair categories saved with null in the name | 0 | Linux |
| 35 | [aw-webui 1461](https://github.com/ActivityWatch/aw-webui/pull/1461) | fix(timeline): refit window when dataset range changes without queriedInterval | 4 | Linux |
| 36 | [aw-webui 1514](https://github.com/ActivityWatch/aw-webui/pull/1514) | fix(queries): leave out time away in the Editor view | 0 | Linux |
| 37 | [aw-webui 1515](https://github.com/ActivityWatch/aw-webui/pull/1515) | fix(buckets): say that the export leaves out categories and settings | 0 | Linux |
| 38 | [aw-webui 1490](https://github.com/ActivityWatch/aw-webui/pull/1490) | feat(visualizations): select Top Bucket Data by prefix across devices | 2 | Linux |
| 39 | [aw-webui 1455](https://github.com/ActivityWatch/aw-webui/pull/1455) | fix(settings): show an error when the remaining auto-save settings fail to save | 5 | Linux |
| 40 | [aw-webui 1153](https://github.com/ActivityWatch/aw-webui/pull/1153) | feat(queries): enrich window events with browser url/$domain via merge_subwatcher_fields | 26 | Linux |
| 41 | [aw-webui 1331](https://github.com/ActivityWatch/aw-webui/pull/1331) | fix(timeline): show an error with Retry when the event fetch fails | 45 | Linux |
| 42 | [aw-webui 1290](https://github.com/ActivityWatch/aw-webui/pull/1290) | feat(activity): choose each visualization's width in custom views | 2 | Linux |
| 43 | [aw-webui 1396](https://github.com/ActivityWatch/aw-webui/pull/1396) | feat(activity): color the period bars by category | 26 | Linux |
| 44 | [aw-webui 1279](https://github.com/ActivityWatch/aw-webui/pull/1279) | feat(annotations): add a notes/tags view for time-ranged annotations | 2 | Linux |
| 45 | [aw-webui 1273](https://github.com/ActivityWatch/aw-webui/pull/1273) | feat(search): edit stored events from Search via a source selector | 2 | Linux |
| – | [aw-webui 791](https://github.com/ActivityWatch/aw-webui/pull/791) | feat: add Safari browser support | 16 | Linux |
| – | [aw-webui 1278](https://github.com/ActivityWatch/aw-webui/pull/1278) | feat(notifications): show aw-notify liveness from its heartbeat bucket | 2 | Linux |
| – | [aw-webui 1304](https://github.com/ActivityWatch/aw-webui/pull/1304) | feat(notices): turn the satisfaction poll into a routing prompt in the notice host | 0 | Linux |
| – | [aw-webui 1345](https://github.com/ActivityWatch/aw-webui/pull/1345) | feat(categories): multi-line editor for regex category rules (carry #868) | 13 | Linux |
| – | [aw-webui 1368](https://github.com/ActivityWatch/aw-webui/pull/1368) | feat(i18n): add Korean (ko) locale | 13 | Linux |
| – | [aw-webui 1448](https://github.com/ActivityWatch/aw-webui/pull/1448) | feat(queries): categorize Android browser time by url | 26 | Linux |
| – | [aw-webui 1452](https://github.com/ActivityWatch/aw-webui/pull/1452) | feat(timeline): option to hide the Categorized row and skip its query | 13 | Linux |
| – | [aw-webui 1485](https://github.com/ActivityWatch/aw-webui/pull/1485) | fix(categories): remove descendants when deleting a parent | 2 | Linux |
| – | [aw-webui 1491](https://github.com/ActivityWatch/aw-webui/pull/1491) | feat(categories): say where category scores are shown | 2 | Linux |
| – | [aw-webui 1493](https://github.com/ActivityWatch/aw-webui/pull/1493) | Use a charcoal clock face in the dark WebUI header (draft) | 2 | Linux |
| – | [aw-webui 1498](https://github.com/ActivityWatch/aw-webui/pull/1498) | fix(categories): match the default vim and aw- rules as whole words | 2 | Linux |
| – | [aw-webui 1502](https://github.com/ActivityWatch/aw-webui/pull/1502) | perf(queries): return summed durations from activeDurationQuery and skip unused server wor | 2 | Linux |
| – | [aw-webui 1516](https://github.com/ActivityWatch/aw-webui/pull/1516) | fix(categories): suggest apps in the builder, open it on the right device, let Cancel canc | 0 | Linux |
| – | [aw-webui 1518](https://github.com/ActivityWatch/aw-webui/pull/1518) | fix(categories): keep goals and alerts when a category is renamed | 0 | Linux |
| – | [aw-webui 1519](https://github.com/ActivityWatch/aw-webui/pull/1519) | feat(nav): pause and resume web and media logging from the menu on Android | 0 | Linux |
| – | [aw-webui 1520](https://github.com/ActivityWatch/aw-webui/pull/1520) | feat(categories): edit rules with a pattern for each field | 0 | Linux |
| – | [aw-webui 1525](https://github.com/ActivityWatch/aw-webui/pull/1525) | fix(queries): a rule ending in a backslash no longer breaks every query | 0 | Linux |
| 1 | [docs 212](https://github.com/ActivityWatch/docs/pull/212) | `custom.css`: make inline literals less alarming (and higher contrast) | 26 | Linux |
| 2 | [docs 156](https://github.com/ActivityWatch/docs/pull/156) | Add tip for absolute Exec path in documentation | 66 | Linux |
| 3 | [docs 135](https://github.com/ActivityWatch/docs/pull/135) | Update installing-from-source.rst | 83 | Linux |
| 4 | [docs 145](https://github.com/ActivityWatch/docs/pull/145) | Path for aw-server-rust executable doesn't match the docs | 73 | Linux |
| 5 | [docs 237](https://github.com/ActivityWatch/docs/pull/237) | docs(watchers): remove duplicate aw-watcher-network-rs | 7 | Linux |
| 6 | [docs 252](https://github.com/ActivityWatch/docs/pull/252) | Remove duplicate entry in watchers.rst | 0 | Linux |
| 7 | [docs 103](https://github.com/ActivityWatch/docs/pull/103) | Add CodeQL workflow for GitHub code scanning | 125 | Linux |
| 8 | [docs 238](https://github.com/ActivityWatch/docs/pull/238) | docs(watchers): list aw-claude-tab-title (Claude desktop Chat/Code) | 2 | Linux |
| 9 | [docs 244](https://github.com/ActivityWatch/docs/pull/244) | docs(syncing): give every computer its own name | 0 | Linux |
| 10 | [docs 141](https://github.com/ActivityWatch/docs/pull/141) | fix GNOME desktop entry instructions | 7 | Linux |
| 11 | [docs 243](https://github.com/ActivityWatch/docs/pull/243) | docs: say that ActivityWatch isn't for monitoring others; link the Rust query functions | 0 | Linux |
| 12 | [docs 250](https://github.com/ActivityWatch/docs/pull/250) | docs(getting-started): the aw-qt AppImage can start at login since v0.14.1 | 0 | Linux |
| 13 | [docs 251](https://github.com/ActivityWatch/docs/pull/251) | docs(faq): why ActivityWatch shows less time than you spent at work | 0 | Linux |
| 14 | [docs 241](https://github.com/ActivityWatch/docs/pull/241) | docs(remote-server): stop recommending cors_origins = "*" | 0 | Linux |
| 15 | [docs 247](https://github.com/ActivityWatch/docs/pull/247) | docs(watchers): bring the list of editor watchers up to date | 0 | Linux |
| 16 | [docs 249](https://github.com/ActivityWatch/docs/pull/249) | docs(macos): name the permission list for each macOS version | 0 | Linux |
| 17 | [docs 248](https://github.com/ActivityWatch/docs/pull/248) | docs: how to move to a new computer | 0 | Linux |
| 18 | [docs 233](https://github.com/ActivityWatch/docs/pull/233) | docs(security): restrict port 5600 to one Linux user with nftables | 7 | Linux |
| 19 | [docs 239](https://github.com/ActivityWatch/docs/pull/239) | docs(research): state the build and match the pages to v0.14.4-research | 2 | Linux |
| 20 | [docs 189](https://github.com/ActivityWatch/docs/pull/189) | docs(linux): add systemd user-service autostart guide | 18 | Linux |
| 21 | [docs 246](https://github.com/ActivityWatch/docs/pull/246) | docs: match twelve pages to v0.14.5, explain filtering and the productivity score | 0 | Linux |
| – | [docs 242](https://github.com/ActivityWatch/docs/pull/242) | docs: match REST, GNOME, Linux requirements and migrating pages to v0.14.5 | 0 | Linux |
| – | [docs 245](https://github.com/ActivityWatch/docs/pull/245) | docs: drop the broken sqlite storage option, add how to keep its events | 0 | Linux |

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
| [aw-android 468](https://github.com/ActivityWatch/aw-android/pull/468) | perf(web-watcher): cut redundant accessibility Binder IPCs and log spam | mobile/src/main/java/net/activitywatch/android/watcher/WebWatcher.kt |
| [aw-android 470](https://github.com/ActivityWatch/aw-android/pull/470) | feat(web-watcher): track Firefox Beta and Nightly | mobile/src/androidTest/java/net/activitywatch/android/watcher/WebWatcherTest.kt |
| [aw-client 116](https://github.com/ActivityWatch/aw-client/pull/116) | feat(cli): add privacy-safe activity summaries | aw_client/classes.py, aw_client/cli.py |
| [aw-client 122](https://github.com/ActivityWatch/aw-client/pull/122) | Add example: export events for external workflow-mining tools | README.md |
| [aw-client 133](https://github.com/ActivityWatch/aw-client/pull/133) | fix(summary): attribute browser buckets with the shared hostname ladder | aw_client/classes.py, aw_client/cli.py |
| [aw-client-js 51](https://github.com/ActivityWatch/aw-client-js/pull/51) | feat: opt-in persistent query cache | src/aw-client.ts |
| [aw-core 100](https://github.com/ActivityWatch/aw-core/pull/100) | Only filter by app & title keys by default | aw_transform/classify.py |
| [aw-core 106](https://github.com/ActivityWatch/aw-core/pull/106) | feat: added basic settings sync to server | aw_core/models.py, aw_datastore/storages/memory.py, aw_datastore/storages/mongodb.py, aw_datastore/storages/peewee.py |
| [aw-core 137](https://github.com/ActivityWatch/aw-core/pull/137) | fix: variable shadowing in log CLI, rename find_oldest_log to find_latest_log | aw_cli/__main__.py, aw_cli/log.py |
| [aw-research 13](https://github.com/ActivityWatch/aw-research/pull/13) | Various Fixes in the defaults for classify | aw_research/classify.py |
| [aw-server 93](https://github.com/ActivityWatch/aw-server/pull/93) | WIP: add jira + tempo integration | aw_server/rest.py |
| [aw-server 161](https://github.com/ActivityWatch/aw-server/pull/161) | Sumnic/update aw webui task tracker | aw-webui |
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
| [aw-watcher-web 190](https://github.com/ActivityWatch/aw-watcher-web/pull/190) | Feature/43689 Domain Access Blocking | .github/workflows/build.yml, .github/workflows/codeql.yml, .github/workflows/lint.yml, src/background/main.ts |
| [aw-watcher-web 218](https://github.com/ActivityWatch/aw-watcher-web/pull/218) | Implement Gmail activity tracking with optional metadata extraction | src/background/heartbeat.ts, src/background/main.ts, src/popup/main.ts, src/storage.ts |
| [aw-watcher-web 260](https://github.com/ActivityWatch/aw-watcher-web/pull/260) | feat: add option to only track when browser is focused | src/background/heartbeat.ts |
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
| [aw-webui 1380](https://github.com/ActivityWatch/aw-webui/pull/1380) | feat(categories): expand the pattern field with Shift+Enter | test/unit/CategoryEditModal.test.ts |
| [docs 74](https://github.com/ActivityWatch/docs/pull/74) | Documentation for Monitoring Employees | src/installing-from-source.rst |
| [docs 146](https://github.com/ActivityWatch/docs/pull/146) | Document modules for supporting Wayland more clearly | .github/workflows/build.yml, src/watchers.rst |
| [docs 149](https://github.com/ActivityWatch/docs/pull/149) | Deprecated the Obsidian watcher in favor of the AW plugin for Obsidian | src/watchers.rst |
| [docs 151](https://github.com/ActivityWatch/docs/pull/151) | Add link in query docs to code showing all available query functions | src/examples/querying-data.rst |
| [docs 209](https://github.com/ActivityWatch/docs/pull/209) | build: add aw-qt so the CLI reference renders its section | poetry.lock |
| [docs 229](https://github.com/ActivityWatch/docs/pull/229) | docs: document Windows reserved ports in the FAQ | src/faq.rst |
