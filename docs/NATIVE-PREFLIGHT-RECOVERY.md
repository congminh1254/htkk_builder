# Bounded recovery before tax execution

The immutable native cohort still requires all case workflows, raw publications,
source/input/request bindings and stopped supplier processes. Statuses only discover
proof; a retry never grants success or qualification.

`native_preflight_retry.py` permits exactly one failed-job rerun (attempt 1 → 2)
for three narrow cases on the exact trusted main builder/workflow:

- Framework UIA readiness timed out after phase `complete`, process stopped, and
  the supplier probe step was skipped. The source test loads fixed assembly identities
  and fixed public cmdlet data; it never starts HTKK.
- The original supplier is still starting, synthetic login is hidden but the next
  profile window has not been identified, GUI declaration automation has not started,
  and no tax data/roundtrip ran. A mandatory explicit permit boundary attests a
  unique initially-absent path, no authorization attempt and continued absence after
  supplier/helper shutdown, checked before owned-file deletion. Missing attestation
  disables startup retry; a null collected GUI result alone never proves no progress.
  The helper cannot mutate/save the profile or navigate to tax without this permit.
  Source/signature/isolation and complete supplier/helper
  shutdown must be attested. Only the registered web-import driver is eligible.

- The issued GUI permit let the helper save only the synthetic profile header: original
  Save returned success 0002, all 8 saved-header checks matched with mask 0, and the
  single original `Đóng` request was made, but the retained `frmWinToKhai` owner was
  still visible when the fixed 60-second `gtgt-web-import-inspect` budget expired
  (GUI status `timed-out`, stage `waiting-profile-close`, failure category `none`).
  The permit attestation must show a unique initially-absent path, an attempted
  authorization and the permit still present when checked before owned-file deletion.
  Every other GUI field (main menu, D1 click, period, sheet, web input, case edits,
  money counts/masks, export, import, re-export, comparison) must still hold its
  unprogressed default; any unknown progressed field, terminal or later stage,
  `failed`/`root-exited` status, header mismatch, or a retention result other than the
  single `FILES` rejection refuses retry. Supplier/helper shutdown and source/signature/
  isolation attestations are the same as for the startup case.

Observed: run42148832165 (run 1069, case `01GTGT-sale5-half-M10-2026`, release
42148147981) stopped at `waiting-profile-close` after 60s; the other 12 cases of that
cohort passed, and inspected passing web-import runs (1035–1039) finished GUI
automation in 20–36s. The retry does not change any wait or comparison, and the case
must still pass in full on attempt 2. Since then the driver itself repeats an unanswered
close request (see "Windows flakes, November 2026" below).

Unknown errors, a GUI/tax comparison report, changed sources, missing cleanup,
failed callbacks, or a failed second attempt are rejected. The 20-minute batch
ceiling remains. The action token and existing source-status secret are read only
from workflow environment variables; no credential or raw API response is logged.

The controller posts `pending` only after GitHub accepts the rerun. It remembers
submitted run IDs to avoid duplicate reruns during API propagation. An Actions or
status API error aborts the release. The next successful status must still undergo
whole-workflow/attempt/raw-retention reauthentication; failed evidence cannot publish.

Observed examples (both public, before tax): run41349444880 attempt1 hit the old
15-second Framework process-exit budget; attempt2 passed. Run41350681273 attempt1
could not recognize the synthetic post-login profile; attempt2 passed unchanged.
Their parent releases remained failed and were not represented as deployed.
The separate Framework preflight now retains a hard30-second limit plus all exit,
identity, type and result checks; runs41349972027/41349972032 passed on Windows.

Offline tests exercise known/unknown classifications, wrong workflow/builder/input,
cleanup/type/callback failures, attempt2 refusal, eventual consistency, status-post
failure and the unchanged final cohort gate. Fabricated API fixtures do not qualify
an original Windows execution.


Discovery first scans all statuses (including failures behind pending cases), then
waits for every workflow to finish before downloading any logs or artifacts. This
avoids repeatedly fetching already-completed proofs on every 15-second poll when a
later case is still queued, retrying or cleaning up. A failure callback posted before
workflow cleanup finishes waits for terminal job evidence without queuing another
rerun. All full proof checks and final pinned revalidation remain unchanged; no
status or metadata-only result grants qualification.


## Windows flakes, November 2026

We classified 288 failed readiness jobs (probe step, Framework step, compiler self-test, fetch) from probe runs
between 2026-11-26 and 2026-11-30. 162 came from one release whose driver did not compile (CS1001/CS1022/CS1518,
now caught by `test_csharp_parse.py`). 73 are terminal comparison stages (`declaration-import-tick-not-matched`,
`declaration-export-not-matched`, and similar), which are real mismatches and stay as they are. The rest:

| Class | Runs | Example | Cause | Fix |
| --- | --- | --- | --- | --- |
| Profile close unanswered: `timed-out` at `waiting-profile-close` (declaration web import), or `profile-wait-timeout` after a successful profile save (KHBS modes, whose 400 s and 120 s helper limits expire before the probe's) | 15 + 11 | 46419416519, 46419615429, 46419445540, 46468206210 | Save 0002 succeeded and one `Đóng` click was made. The helper kept writing every tick (`lastWriteAgeSeconds` 0), yet the clean owner stayed open to the limit. A passing run finishes all automation in about 21 s. WinForms drops `PerformClick` while the button cannot be selected or the active control's validation is pending. | `HtkkNativeProfileLifecycle.RepeatCloseIfDue`: the same click is repeated at most twice, 8 s apart, only on the same bound owner that is still visible, enabled, clean, with its `cmdExit` "Đóng" button, and with no original `frmMessage` visible. Nothing else changed; every match condition is the same. |
| Tax-id oracle `compile-timeout` / `oracle-timeout` (`TAX_ID_ORACLE_NOT_VERIFIED`) | 10 + 2 | 46309268358, 46297227390 | The first cold csc (CLR2) start, or the first CLR2 load of the pinned Business DLL, took longer than the 30 s bound | `Invoke-HtkkBoundedCompiler -RetryVerifiedTimeoutOnce` (tax-id, profile-alias and common-header oracles, x86 reference host): one timed-out compile whose Job cleanup was verified runs once more with the same bound. The tax-id oracle process gets the same single rerun after its result file is removed. The vectors and the 30/30 verdict are unchanged. |
| Compiler self-test `Actual compiler diagnostic capture failed` (`windows-selftest-fixture-failed`) | 2 | 46309196490, 46419682027 | The same cold csc start: the one-line fixture took 31 s | The self-test uses the same production `-RetryVerifiedTimeoutOnce`. Its assertions (exit, CS1525, verified diagnostics and cleanup, no path) are unchanged. |
| Framework UIA `process-timeout` in phase `cmdlets` / `modules-loading` | 4 | 46419790321 | Slow clean WinPS start | Unchanged. The hard 30 s limit is a deliberate decision (UIA-FRAMEWORK-ASSEMBLY-LOAD.md), and the gate's classified retry already covers it. |
| Fetch or retention `AUTH` (HTTP 403) in two bursts on 2026-11-27 (4 fetch, 30 retention) | 34 | 46053356409 | Likely a secondary rate limit across about 170 concurrent jobs on one token. The 403 carried no rate-limit header, so it is classified as an authorization failure. | Not changed in the jobs, where a bare 403 still never retries. The collector waits once on a bare 403 (see NATIVE-OUTPUT-COLLECTOR.md). |
| Singletons: `root-exited`, `gtgt-export-original-writing`, `gtgt-period-confirm-invoking`, KHBS post-save timeout, synthetic login next window | 6 | 46112620593 | Unknown | Not changed. |


## Release 46906118817 (2 December 2026): the gate timed out, it did not reject a case

258 cases (13 gating) were dispatched between 15:19 and 15:26 UTC; that is why every run, failed or not, was created in
that window. 17 runs failed on attempt 1, all of them collected candidates, which never gate the cohort
(`01GTGT-TT89-no-activity-M11-2026` is a candidate, not a gating case). The cohort was rejected by `NATIVE_TIMEOUT`:

| Time (UTC) | Gating case `01GTGT-sale5-half-M10-2026`, run 46913177383 |
| --- | --- |
| 15:29:24 | attempt 1 readiness fails (`timed-out` at `gtgt-export-file-dialog-waiting`) and posts its own failure status |
| 15:29:24 to 15:49:55 | the Linux `report_failure` job waits for a runner behind the cohort backlog; the run cannot be re-run until it completes |
| 15:50:56 | the gate classifies `gui-pre-export-timeout` and queues the one retry |
| 16:03:37 | attempt 2 readiness starts, when the backlog has drained |
| 16:07:07 | the gate's 2400 s deadline (from 15:26:28) has passed: `Native cohort rejected` |
| 16:10:43 | attempt 2 passes |

The readiness probe logs `failureCategory: none` because a timeout is not a terminal category, and
`applicationEvents.providerQueryFailureCount: 1` appears in every passing run too: neither is the cause. What fails is
the GUI result: `status: timed-out` with the stage it was waiting at.

Changes:

- The readiness job's case-status step sets the job output `failure_reported` once it has itself posted this run's
  failure; `report_failure` is then skipped, so a failed run completes at once instead of waiting for a Linux runner.
  The classification accepts a skipped `report_failure` only for a collected case (the workflow never runs it there) or
  when that case-status step succeeded after the probe step failed.
- Collected candidates never got their classified retry: the classification required `report_failure` to have
  succeeded, and that job never runs for a collected case. The collector's recover passes `report=False`, which now
  means exactly that skip.
- While a gating case waits for its classified retry, the gate waits longer than `DEADLINE` (see release 46961102253
  below for how that wait is now measured).
- `synthetic-profile-close-not-observed` now also covers `declaration-web-import-inspect` (runs 46913831482,
  46914303257, 46914567640; earlier 46813760037 and 46895737716): Save 0002 and all 8 header checks matched, the web input
  file was checked (`webInputVerified`, both hashes), the original close was requested (and repeated by
  `RepeatCloseIfDue`), and the owner was still open at the 120 s limit. Every other GUI field must be unprogressed, the
  permit attestation must show an attempted authorization, the declaration retain step must report `not-staged`, and no
  private evidence or dialog cue may exist.

Not retried, as before: the KHBS `declaration-export-not-matched` / `declaration-import-tick-not-matched` stages (11 runs,
the same cases fail in other releases: real mismatches), and in this release a KHBS-mode startup window, a tax-id oracle
timeout in `gtgt-amendment-khbs-inspect` (no category exists for those modes) and the 04NTNN compiler self-test (now
retried for a collected case through `windows-selftest-fixture-failed`).

Release 46948893744 (gating run 46956889663, `01GTGT-noactivity-uncheck-sale10-M10-2026`) was rejected 2 minutes
after the gate started. Readiness had `timed-out` at `gtgt-export-filename-keyboard-selected`, but that was the
**re-export** Save dialog (the re-export reuses the export filename stages). The first export file existed (bytes,
hash, one scoped XML), the original import round trip had succeeded and the re-export command had been invoked.
Tax output therefore existed, so the run is not a pre-tax failure. The classifier refuses this shape with or without
`report_failure`, and it refused it before `failure_reported` too. The skip only changed when the gate saw the refusal:
about two minutes after the failure instead of after `report_failure` had waited for a runner. Regression tests
cover a real pre-export timeout with a skipped callback: it still gets its one retry.

Decision after that release: this shape gets its own narrow category, `gtgt-reexport-dialog-timeout`
(`gtgt-web-import-inspect` only). All of the following are required:
- a GUI `timed-out` with failure category `none`, at a re-export filename stage or `gtgt-export-file-dialog-waiting`;
- the first export matched: file at the expected path, original success, pinned schema, XML root, synthetic identity, one
  scoped XML, bytes and hash, 27 case money values with mismatch mask 0;
- the original import round trip matched: path, sheet, 27 money values, ct42, and ct21 when the case checks it;
- the re-export command was invoked, which the driver only does after the imported-sheet check passed;
- the re-export dialog was never submitted, and no re-export, comparison, private evidence or dialog cue exists;
- the retention step reports only the `FILES` rejection.

Any mismatch mask, rejected message, failure mask, unknown field or later stage refuses the retry. Annex web cases, whose
import sets `annex12Web*` fields, are not covered. There is one retry, and attempt 2 must pass in full.

Release 46961102253 (builder 511aa61, 270 cases) was rejected 916 s after the gate started, before either deadline.
Two gating attempt-1 runs were correctly classified and re-run at 20:57, one minute after they failed, because their
`report_failure` was skipped:
- `01GTGT-sale5-half-M10-2026`: `synthetic-login-not-ready`;
- `01GTGT-noactivity-zero-M10-2026`: a tax-id oracle timeout, `gui-pre-export-timeout`.

Their pending retry statuses were current, and the web main ref had not moved. There was no rate-limit wait in the log,
so one cohort poll raised another error. The gate's message hides which one: an HTTP 5xx, a 403 without rate-limit
headers (GitHub's secondary rate limit, with about 270 jobs reading the web repository), or a dropped connection.

Also, the longer wait only applied on the one poll where `retry()` returned true; once the pending retry status was
posted, the next poll saw no retry in flight.

Changes in `native_batch.py`:
- A gating retry stays in flight while its status is the pending retry status for a run this gate re-ran. The gate then
  waits until `RETRY_WINDOW` (4500 s) after the latest such retry was first seen. That limit is never less than
  `DEADLINE` and never more than `RETRY_CEILING` (6600 s) from the gate's start. The release job timeout is 180 min. Release 47034352482 showed a gating retry waiting 42 minutes for a runner behind the candidate backlog, so the window was widened from 2700 s.
- A transient GitHub error during a poll skips that poll, at most `TRANSIENT_POLLS` (5) in a row. A transient error is an
  HTTP 5xx or 429, a 403 with rate-limit headers, a timeout or a dropped connection. A bare 403 is skipped at most
  `BARE_FORBIDDEN_POLLS` (2) in a row. Check failures, `NATIVE_FAILED`, auth/404/422 errors, a moved main ref and the
  final pinned re-verification still reject at once.
- A rejection now logs a value-free class: a gate code, or the exception type and HTTP status.

GitHub has no job priority. Gating cases are already dispatched first, but a re-run joins the back of the queue. Letting
gating attempt 2 overtake would mean dispatching candidates in waves, or after gating attempt 1. That is a dispatch
change, not made here.


## Release 47118461226 (3 December 2026): infrastructure failures in the KHBS families

Collector 47131334217 saw 13 failed attempt-1 runs out of 282 (probe runs created after 14:30 UTC). Four are real
mismatches and stay final (`declaration-export-not-matched` three times, `declaration-import-tick-not-matched` once).
Nine failed before any tax value was compared, and none of them had a category: the KHBS modes had no branch at all, and
the gating startup shape differed from the one known before. Each shape below now gets one retry; the record shapes are
the ones the readiness logs printed. `test_infrastructure_flake_retry.py` holds synthetic copies and their negatives.

| Run (case) | Record | Category |
| --- | --- | --- |
| 47130316724, 47130307422, 47130276145 (`01GTGT-khbs-annex12-lan1-add-plant`, `-lan2-round`, `-lan2-ct10`) | GUI `failed`, stage `profile-wait-timeout`, failure category `none`, mode `gtgt-amendment-khbs-inspect`; permit issued; KHBS retain step `not-staged` | `gtgt-khbs-helper-limit-timeout` (new) |
| 47130392837 (`01NTNN-NCCNN-khbs-part1`) | `SYNTHETIC_LOGIN_NOT_VERIFIED`, login `next-window-not-yet-identified` (helper at `profile-controls-not-yet-unique`), no permit, no GUI result | `synthetic-profile-startup-not-observed` (now also KHBS modes) |
| 47130933841, 47130427451 (`01GTGT-TT89-khbs-nq204`, `01NTNN-NCCNN-khbs-part1-future-contract`) | `TAX_ID_ORACLE_NOT_VERIFIED`: tax-id `oracle-timeout`; tax-id and profile-alias `compile-timeout`. No case ran, cleanup verified | `gui-pre-export-timeout` oracle branch (now also KHBS modes) |
| 47130572065 (`01GTGT-TT89-sale10`, gating, declaration family) | `STARTUP_WINDOW_NOT_OBSERVED` with startup context `no-app-windows-on-current-desktop`: no root window and no hidden window in the 90 s wait | `startup-window-not-observed` (second context) |
| 47131172334 (`03NTNN-khbs-add-row`) | `SOURCE_DOWNLOAD_CONNECT`: pinned download `failed`/`connect`, partial file removed, supplier `not-launched` | `source-download-connect` (new) |

Not retried: run 47130270673 (`01GTGT-khbs-annex12-lan2-two-places`) was not a profile wait. Its builder unittest step
(`Test complete builder contracts without network`) failed because one PowerShell fixture subprocess hit its 90 s
timeout. The classifier only sees the JSON records of a log, and that step prints none that tell a timeout apart from a
real contract failure, so it stays unretried.

Why each one is safe:

- **`gtgt-khbs-helper-limit-timeout`.** `HtkkGuiReferenceAutomation.Poll` sets `profile-wait-timeout` only when its own
  limit expires (120 s in this mode). An exception sets a failure category, and a rejected message, the post-save timeout or
  the comparison set their own stage. The three runs stopped at the round-1 KHBS import, at the restored 01-2 annex, and at
  the round-2 export Save dialog. The rule requires:
  - the profile saved (0002, 8 header checks, mask 0) and closed; the GTGT navigation checks and the web input verified;
  - a prior file saved by HTKK only with all of its checks matched;
  - `khbsExportSucceeded`, `khbsTreeMatched`, `khbsLeafCount`, `khbsMismatchMask`, `khbsFirstDifferenceOrdinal`,
    `khbsExportBytes`/`Sha256`, every original-message id, `khbsPostSaveWaitMask`, the export file fields, the web
    comparison and every re-export field at their defaults;
  - export flags in order (command, selector, button, dialog), set only together with the pinned KHBS export command;
  - `annex12WebHeadAuthorityFailureMask` holding only its progress bits (row ordinal, 2048). Bits 512, 1024 and 0-5 are
    set just before an exception and refuse;
  - every key known to the registry and active in the mode; no other hex value; any mismatch mask, failure mask or cue
    at its default;
  - the permit issued and still present, the profile login recognised, a clean supplier boundary, no private evidence or
    dialog cue, the KHBS retain step succeeded with exactly `not-staged`, and every other retain/publish step skipped.
- **KHBS pre-login shapes.** Both KHBS modes now share the pre-login categories of the other families (oracle timeout,
  `startup-window-not-observed`, `synthetic-login-not-ready`, `synthetic-profile-startup-not-observed`), under the same rules: no permit used, no GUI result, every other
  oracle matched, a clean supplier boundary, and the mode's own retain step reporting exactly its own `not-staged` record.
  A login that failed after the helper went past `profile-controls-not-yet-unique` refuses.
- **No startup window at all.** The probe picks `no-app-windows-on-current-desktop` only when other windows are visible on
  the desktop and neither the root nor a child has a hidden window. The rule checks exactly that (`appHiddenWindowCount` 0,
  `childHiddenWindowCount` 0, `allVisibleWindowCount` at least 1). Everything else is the existing pre-login check: no
  permit, login or GUI result, all oracles matched, no events, crash process or dialog, clean supplier.
- **`source-download-connect`.** Nothing was installed or launched: supplier boundary `not-launched` with cleanup
  verified, no reference host, oracle, login, permit or GUI result, the partial file removed, and every attempt of the last
  download in category `connect` (earlier downloads verified). Every retain/publish step was skipped and no publication
  record exists. A DNS, TLS, HTTP, timeout or hash failure keeps its own handling and is not retried here.

As before there is one retry, attempt 2 must pass in full, and a failed attempt 2 is final.
