# HTKK public builder

This repository contains only builder workflows, trusted orchestration scripts, and documentation. The application source remains private in `htkk-net/htkk_web`. Never copy its Git history, source tree, fixtures, credentials, diagnostic logs, screenshots, traces, test reports, or dependency caches into this public repository or its artifacts.

The build workflow accepts only `workflow_dispatch` on this repository's `main`. Inputs: full lowercase `commit_sha`, `mode` (`ci` or `release`), optional positive `pr_number`. Release accepts only current source `main`; CI additionally accepts the current head of an open, nonfork PR targeting source `main`. The trusted private dispatcher must use this exact contract. Anyone who can write the private source/main or its internal PRs is trusted to run code on an ephemeral builder runner; do not grant that access to untrusted contributors. Fork builds are rejected.

Build diagnostics stay in runner-local temporary files, are never uploaded, and are removed at job end. Public console messages contain fixed outcome text only. No dependency caches or private-source diagnostic artifacts are enabled; the separate Pages job uploads only verified static site output. Secret-bearing checkout, build, publication, and status reporting are separate steps; build subprocesses receive a small environment allowlist. The status callback runs in a separate clean job with only its own token. Dependency/build commands may access the network; private source execution is trusted, not a sandbox against malicious repository maintainers.

Releases retain verified static output on the private generated branch `htkk-net/htkk_web:pages-output`. No private source or logs are uploaded to public Actions artifacts. After a successful release, the public builder's `pages.yml` workflow checks out the exact private static artifact, verifies source main, build provenance and all 13 successful native regression workflows on the producing builder revision, then uploads **only `output/site`** to GitHub Pages. Manual retry takes an immutable `pages_commit`; stale artifacts fail closed. Private-source Pages dispatch is retired. See [PUBLIC-PAGES.md](PUBLIC-PAGES.md) for domain migration and setup.

## Private source extract

`source-extract.yml` (main only, `workflow_dispatch`) reverifies the pinned 5.8.1 installer, exports MSI layout/CAB members read-only without running vendor code, and pushes the priority-form resources plus all business DLLs with a SHA-256 manifest to the PRIVATE branch `htkk-net/htkk_web:htkk-source-5.8.1` using `SOURCE_PUBLISH_TOKEN` (fallback `SOURCE_READ_TOKEN`). No payload is uploaded or logged. See [SOURCE-EXTRACT.md](SOURCE-EXTRACT.md).

## Oracle version

Native cases use HTKK 5.8.1 by default. `probe-htkk-windows.yml` input `htkk_version` (5.8.2, 5.8.3, 5.8.4 or 5.8.5) runs a case against that pinned installer for a separate, non-gating cohort (own statuses `@htkk582`, `@htkk583`, `@htkk584`, `@htkk585`, own output branches; reviews in [HTKK-5.8.4-IMPACT.md](HTKK-5.8.4-IMPACT.md) and [HTKK-5.8.5-IMPACT.md](HTKK-5.8.5-IMPACT.md)). Pins live in `scripts/htkk-oracle-baselines.json`; see [WINDOWS-PROBE.md](WINDOWS-PROBE.md#selectable-oracle-version-htkk-582-non-gating).

## Configure dedicated credentials

Do not reuse a general personal/session token. Fine-grained tokens must have only the selected repository and permissions listed below; metadata read is implicit. Do not place these credentials in source files or command arguments.

| Location | Secret | Selected repository | Permission |
|---|---|---|---|
| Private source | `BUILDER_DISPATCH_TOKEN` | Public builder only | Actions: write |
| Public builder | `SOURCE_READ_TOKEN` | Private `htkk_web` only | Contents: read, Pull requests: read |
| Public builder | `SOURCE_PUBLISH_TOKEN` | Private `htkk_web` only | Contents: write |
| Public builder | `SOURCE_STATUS_TOKEN` | Private `htkk_web` only | Commit statuses: write |

Store publication credentials in a protected `release` environment restricted to public-builder `main` if requiring release approval is desired; if used, split the release job or add that environment without giving PR CI access to publication secrets. Current workflow uses separate final-step injection and publishes only validated main releases. The initial environment credential could read repositories but returned HTTP403 for Actions secret administration; repository admin visibility alone does not grant secret-management API permission. The user must create these dedicated credentials/secrets in GitHub settings if that restriction persists.

Release builds fetch the pinned Windows runtime into a runner-temporary cache and reverify it during packaging. The downloaded runtime is never executed by this Linux builder. Windows HTKK execution/round-trip validation is not performed by this Linux builder.

## Offline verification

Run `python3 -m unittest discover -s scripts -p 'test_*.py'` and `python3 -m py_compile scripts/*.py`. These authorization tests mock API responses; they do not certify Windows HTKK compatibility. Before first dispatch, review the public Git tree to ensure it contains only this builder template, configure the private dispatch/deploy workflows, and configure all four dedicated secrets.

Có thể dùng duy nhất SOURCE_READ_TOKEN cho cả checkout/publish/status theo cấu hình chủ repo: token cần Contents read/write + Commit statuses write chỉ trên htkk_web. Workflow ưu tiên token riêng nếu có, nếu không dùng SOURCE_READ_TOKEN; build subprocess vẫn không nhận token.

Portable downloads have been retired. Release builds remove stale `out/downloads/`, do not fetch or package Node runtimes, and no Windows portable workflow is dispatched. The original HTKK Windows reference probe remains available for compatibility investigation.


Release regression prepares thirteen fixed synthetic 01/GTGT cases, all first declarations with normal activity and no annexes. Twelve use monthly October2026 and one uses Q4/2026. They cover: zero, a 1000000 sale at10%, the positive half-rounding boundary5→1, a 1000000 sale with the original suggested tax manually overridden to7, two5% cases (10→1 and1000000 with tax manually overridden to7), two [21] confirmation cases (from zero and after resetting a1000000 sale), and three remaining [21] branches (No after a1000000 sale, Yes then uncheck, and Yes with credit7), a quarterly zero declaration, and a native-XML-import/browser-export sale. The private application's actual exporter produces each input after CI. Trusted scripts validate the entire fixed privacy/amount allowlist, preserve inputs in thirteen private branches and dispatch Windows with immutable artifact commits. Each case uses its own `htkk-native/*` status; financial success is separate from full HTKK compatibility. The Windows harness uses original numeric editors and the original [21] checkbox/confirmation where selected, invokes original export/import controls, compares all70 tax leaves under the documented creation-date/service-identity rules, and preserves unchanged native output XML in a private per-case branch. No XML or private source is uploaded as a public Actions artifact. Candidate (`releaseGate: false`) cases are collected: each job writes only its output commit, and `native-collect.yml` writes their output branches in batches, with one aggregate status `htkk-native/candidates` and a cohort index on `htkk-native-output-cohort`. See [NATIVE-OUTPUT-COLLECTOR.md](NATIVE-OUTPUT-COLLECTOR.md). See [WINDOWS-PROBE.md](WINDOWS-PROBE.md) for exact case scope, source pins and the observed [42] lock timing.

All six native Windows cases passed for source `6866f6f` and builder `1204ea8`. The two 5% cases passed runs [40296479937](https://github.com/congminh1254/htkk_builder/actions/runs/40296479937) (half) and [40296484433](https://github.com/congminh1254/htkk_builder/actions/runs/40296484433) (manual): all 27 monetary checks, the 70-leaf tax comparison, original import/reexport, private raw XML retention and callbacks succeeded. Release and Pages deployment also succeeded. This verifies these six fixed cases; full HTKK compatibility remains unverified.

The two `[21]` cases passed original Windows runs [40299540748](https://github.com/congminh1254/htkk_builder/actions/runs/40299540748) (`noactivity-zero`) and [40299544848](https://github.com/congminh1254/htkk_builder/actions/runs/40299544848) (`noactivity-reset-sale10`), source `a500fe7` and builder `ec03035`. Both verified the original I36 checkbox, exact owned Yes/No confirmation with Yes, 12 locked source cells before export and after import, all27 monetary values and70 XML tax leaves, and unchanged private raw XML retention. No/cancel, unchecking, retained credit and other declarations remain outside these two cases. Final source `5b374e0` passed all eight native workflows with builder `804ec58`; release [40300560433](https://github.com/congminh1254/htkk_builder/actions/runs/40300560433) and Pages40300942468 succeeded. The eight-case privacy/contracts have149 offline Python tests; these do not replace the separately retained native evidence or establish full compatibility.

The three remaining `[21]` branches passed original Windows runs40330576310 (No),40330581920 (uncheck) and40330587344 (retained credit), source6bdce3c/builder72c7fde. Reports distinguish their original action histories and exact final monetary/lock vectors; this does not establish all possible credit balances or all GTGT business rules.

The fixed case `01GTGT-zero-Q4-2026` selects the original quarter controls and expects Q4/2026 calendar bounds 01/10/2026–31/12/2026. Its producer name is `quarter-zero`; its independent input/native privacy adapters require the four exact quarter leaves before adapting only an in-memory copy to the historical monthly allowlist. Original Windows run40332380569 passed the fixed quarterly zero case using source9749a95 and builder6f7e5bd, with unchanged native XML retention and70 tax leaves matched. Other quarters, fiscal routes and nonzero quarterly scenarios remain outside this proof.

A separate `gtgt-annex12-inspect` mode passed original Windows run40382737399 with builder53cab8b. It observed one selected 01-2/GTGT annex, the initial66×45 sheet, eleven loaded workbook sheets, first TableID1/one child row, eight numeric zeros and matched source locks/sequence values. This was metadata-only inspection: it did not export XML, validate allocation calculations or establish functional annex support; see WINDOWS-PROBE.md.

A thirteenth fixed `native-import-sale10` case exercises the application's pinned original-XML import followed by web export before the Windows reference import/reexport. It has separate artifact branches/status even when its final tax values match the direct sale case. Run40382902525 passed this native-import/browser-export case, including original import/reexport,70 tax values, XSD-validated original export, unchanged private raw retention and callback; see WINDOWS-PROBE.md.


## 01-2/GTGT candidate cases (pending native proof)

Two additional fixed cases, `01GTGT-annex12-zero-two-locations-M10-2026` and `01GTGT-annex12-two-plants-nonzero-M10-2026`, are produced by the application's actual annex producer, privacy-checked against an exact annex allowlist, retained on their own private branches and dispatched with immutable input commits. They are `releaseGate: false` candidates: the release cohort, Pages and scoped evidence still require only the thirteen cases above. A separate `gtgt-annex12-export-nonzero` probe retains two original nonzero annex exports privately. No Windows run has executed this code yet; see [ANNEX12-WEB-CASES.md](ANNEX12-WEB-CASES.md).

## Thirteen-case release verified

Source `d5e46e0d81ee61f14671ebdc27e5159d1790782b` passed release [40382378273](https://github.com/congminh1254/htkk_builder/actions/runs/40382378273) and Pages [40382923392](https://github.com/congminh1254/htkk_web/actions/runs/40382923392); HTTPS `build.json` was independently checked against that source SHA. The Linux release used builder `c918685`; all thirteen complete Windows jobs used `53cab8b` and passed their dedicated private raw-retention and callbacks. The release's162 offline Python tests passed. The new native-import/browser-export sale used actual web input2,712 bytes/SHA `62457d1e5be8ef06fddda78fab83db89d7fc165cb8978a76bfde43a306674acd`; its final tax values deliberately match the direct sale case while its application input history is independently exercised. These are fixed synthetic main-declaration cases, not a full-compatibility or filing approval.


### Local PowerShell boundary preflight

The safe GUI result reader can be tested on Linux using real PowerShell7 before spending a Windows native run. This does not execute HTKK and is not native business evidence:

```sh
python -m unittest discover -s scripts -p 'test_*.py'
pwsh -NoLogo -NoProfile -Command '$env:RUNNER_TEMP = [IO.Path]::GetTempPath(); & ./scripts/Test-HtkkSafeGuiReferenceResult.ps1'
```

PowerShell7.5.4 was used for128 reader checks. The official Linux-x64 archive from the PowerShell/PowerShell v7.5.4 release was checked against its official hashes.sha256: `1fd7983fe56ca9e6233f126925edb24bf6b6b33e356b69996d925c4db94e2fef`. Do not commit the runtime archive or forward tokens into test subprocesses. Windows remains required for original CLR2/x86 supplier execution.
