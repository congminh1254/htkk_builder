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
