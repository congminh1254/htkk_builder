# Collected native output retention

Every native case of a release uses the same token against the private web repository, and that token has a primary
limit of 5,000 REST requests per hour. A release is budgeted at 3,000 (`scripts/test_release_api_budget.py`). Before
this change, every case made about 15 requests: one pending status at dispatch, two for the fetch, eight to retain its
output (private check, tree, commit, main check, tag read and create, branch read and write) and four for its status
callback, which read every combined-status page. The callback cost grew with the number of cases.

## What changed

The 13 release-gating cases (`releaseGate: true`) keep the direct path unchanged. The gate, Pages, scoped evidence and
the web repository's `evidence:collect` still read their per-case statuses, run logs and `published` records.

Candidate cases (`releaseGate: false`) are dispatched with `output_retention: collected`:

| Step | Direct (gating case) | Collected (candidate) |
| --- | --- | --- |
| Dispatch | pending status `htkk-native/<case>` | no per-case status; one aggregate pending status `htkk-native/candidates` for the cohort |
| Fetch | commit and commit archive (2) | the same (2) |
| Retention in the job | every privacy, provenance, input-digest and comparison check; private check, tree, commit, main check, tag, branch (8) | the same checks; private check, tree, commit (3); prints a `committed` record (with `treeSha` and `inputCommit`) |
| Callback | guard reads and status POST (3 to 7) | none (`report-native-case.py` returns before any request; `report_failure` is skipped) |
| Refs | written by the job | written by `native-collect.yml` (one branch update per case) |

`native-collect.yml` runs `scripts/collect-native-outputs.py`, which the release dispatches once after its native
cases. It never runs private source or supplier code and does not use Actions artifacts. It:

1. checks that the request is a `build.yml` release run on main at this builder commit, and that the input cohort is
   the one the release anchored (`htkk-case-input/<source>/cohort/<input>` points at it);
2. lists the probe runs of this builder commit dispatched since the release dispatched (builder token), and matches each
   collected case by its exact run title. If two releases' runs of one case appear, only the run whose record names
   this release's input cohort counts. If none does, the case is recorded as ambiguous;
3. gives a failed first attempt the same single classified pre-tax retry the gate gives (`native_preflight_retry`, with
   no per-case status);
4. reads the `committed` record from the run's own readiness log: exactly one, of the case's publisher format, for this
   case, source commit and input cohort. A `published` record (a direct run) is treated as another release's;
5. writes a round for at most 49 cases. A round is written when 49 outputs are waiting, when the oldest has waited 30
   minutes, or when every case is final. Each round runs in this order: private check, an index tree, one index commit,
   main == source (`STALE_SOURCE` ends collection, and nothing more is written), the append-only tag, each case's output
   branch, the index branch, and the aggregate status. The index commit's parents are the previous index commit and this
   round's output commits.

The collector waits up to 340 minutes. Any case still unfinished after that is recorded as `not-collected`.

## Layout in the web repository

Agents keep copying fixtures by branch name. Nothing they read changed:

- per-case output branches keep their names (`gtgt-web-native-<case>-output`, `declaration-web-native-<case>-output`,
  `gtgt-web-native-khbs-<case>-output`, each with `-htkk58x` for a non-default oracle);
- each branch points at a parentless commit whose tree is the same flat set of files as before (`manifest.json`, the
  native XML, and `01GTGT-initial.xml` for D1), written by the native job.

What is new, for collected cases only:

- **No per-case output tag.** `htkk-case-output/<source>/<case>/<commit>` is replaced by one append-only tag per round,
  `htkk-case-output/<source>/cohort/<index commit>`. Through its parents it keeps every collected output commit
  reachable.
- **Index branch** `htkk-native-output-cohort`. It points at the latest index commit, whose only file is `index.json`
  (`htkk-native-output-cohort-v1`): source, request, input cohort, builder, collector run, round, previous index
  commit, and per case `caseId`, `runId`, `runAttempt`, `conclusion` (the run's conclusion, or `ambiguous`,
  `foreign`, `rejected` for a record that failed its checks, `not-collected`), `retained`, and for a retained case `outputCommit`, `outputTree`, `nativeOutputSha256`,
  `branch`.
- **One aggregate status** `htkk-native/candidates` ("kept/total kept, failed, pending; cohort <index>") replaces the
  per-case candidate statuses. Its target is the collector run. Per-case results are in the index.

The release-gating cases still get per-case output tags and statuses.

## Why no Actions artifacts

Actions artifacts of a public repository are public: any signed-in user can download them, and their names and sizes
are listed for everyone. A plain artifact can never hold private web content.

An encrypted artifact (key from a repository secret) would be safe in principle, because the public cannot read
secrets of `workflow_dispatch`-on-main jobs. We did not use one, for four reasons:

- Python's standard library has no authenticated cipher. Encryption would need a hand-built construction, a new
  dependency, or PowerShell/.NET AES-GCM on two runner types.
- Ciphertext of private content would sit in public storage for the retention period. If the secret ever leaked, all
  of it could be decrypted, whereas access to the web repository can be revoked.
- The probe workflow's contract forbids public artifacts, and `test_annex12_native_cases` asserts that the workflow has
  no `upload-artifact`.
- An artifact would save only about two requests per case over the design here.

So no private data reaches an artifact. The job writes its own content-addressed objects, and only refs move to the
collector. Logs carry only fixed case names, commit and tree ids, and hashes, as `published` records already did.

## Request budget (web token)

| Stage | Before, 163 cases | Before, 400 | After, 163 | After, 400 |
| --- | --- | --- | --- | --- |
| Input publication | 30 | 32 | 30 | 32 |
| Dispatch statuses | 163 | 400 | 14 | 14 |
| Native jobs, gating (13) | 13 × 14 | 13 × 17 | 13 × 13 = 169 | 169 |
| Native jobs, candidates | 150 × 14 | 387 × 17 | 150 × 5 = 750 | 387 × 5 = 1,935 |
| Release gate (21 polls, verify) | 21 × 3 + 14 = 77 | 21 × 6 + 14 = 140 | 21 × 2 + 14 = 56 | 56 |
| Collector (worst-case rounds × 8, 1 per case, 3) | — | — | 17 × 8 + 150 + 3 = 289 | 21 × 8 + 387 + 3 = 558 |
| **Total** | **2,552** | **about 7,370** | **1,308** | **2,764** |

The "before, 400" column extrapolates the old code. Callbacks and gate polls read 5 combined-status pages at 400
contexts. A collected case costs 6 requests: fetch 2, private check, tree, commit, and its branch update. The worst-case
collector round count assumes every 30-minute round fires until the deadline. A typical release writes about 9 to 12
rounds.

The builder's own `GITHUB_TOKEN` is limited to 1,000 requests per hour per repository. It carries the workflow dispatches
(one per case and one collector), the collector's run listings (one page per 100 runs every 3 minutes), and two reads
(jobs and log) per finished case. At 400 cases that is about 400 in the dispatch burst and under 400 per hour afterwards.

A further cut is still open: the release could pass the cohort tree id to the jobs, so the fetch drops its commit read
(1 per case, about 390 at 400 cases). It needs a new publication format and workflow input.

## Failures, retries and reruns

Collector runs 46468302871 (attempt 1, before any round) and 46481623758 (after rounds 1 and 2) failed with only
`{"status":"rejected","code":"HTTP"}` and both passed on rerun. Each failure came 2 to 50 seconds into a poll that
started 180 seconds after the previous one ended. Every web write already had two quick 5xx retries in the shared
transport, but the builder reads (run listing, jobs, log) had none. The most likely failing request is the run
listing (`actions/workflows/probe-htkk-windows.yml/runs`), which is the first request of a poll, or a readiness log
read right after it.

- **Diagnostics.** A failure record now also carries `httpStatus`, `stage` (`release`, `input-anchor`, `resume`,
  `poll`, `read`, `round`, `final-round`, `final-check`, `status`), `round`, and `request`, a fixed request kind
  (`run-list`, `run-jobs`, `job-log`, `rerun`, `tree`, `commit`, `main-check`, `tag-read`, `tag-create`,
  `branch-update`, ...). It never includes a path, body, value or token.
- **Bounded retries.** Builder reads, and web requests whose repetition converges (reads, content-addressed objects,
  forced ref updates to one exact sha, ref creates), are retried after 5, 15 and 40 seconds on a 5xx or network
  error. A log read that returns 404 right after its job completed is retried the same way. A rerun request
  (`rerun-failed-jobs`) is never repeated. The status delivery keeps its own bounded retry. Rate-limit waits
  (429, or 403 with `Retry-After` or `X-RateLimit-Remaining: 0`) use the shared bounded budget, which is reset each
  poll instead of once per process. A secondary rate limit can also answer a bare 403. The publish token's
  content-creating requests (each candidate job's tree and commit, plus the collector's rounds) can come close to
  GitHub's 80 per minute and 500 per hour. So a bare 403 on a repeatable request waits once for 60 seconds, and a
  second 403 fails as `AUTH`.
- **Rerun after a partial write.** A rerun of the same collector run (`GITHUB_RUN_ATTEMPT` > 1) first reads the index
  branch. It resumes from that index commit only if all of these hold: the commit message names this source and
  request, `index.json` is the commit's whole tree (checked by git ids) and names exactly this cohort (collector run
  included), the latest commit's parents are the previous index commit and retained outputs, and the round's
  append-only tag points at the commit. Otherwise it starts afresh, which rewrites the same branches to the same
  commits. The first attempt makes no extra request.
- **409/422 on refs.** If a branch update or create is refused, a fresh read follows. The write is accepted only
  when the branch already points at exactly the intended commit. A missing branch is still created only after an
  explicit GET 404, and a branch at any other commit still fails (`API_SHAPE`, or the 409 itself). The same applies
  to append-only tags (`immutable_case_refs.retain`): a create that meets an existing tag is accepted only if the tag
  points at exactly the same commit. A tag is never moved. `STALE_SOURCE`, the private check and the main check before
  any ref write are unchanged.

- **Unreadable output commits (collector run 46803584084, release 46798391310).** Both attempts failed with
  `httpStatus 404` at round 1, request `commit`. All 131 `committed` records of the release named output commits
  that existed, with the recorded tree. But 14 of those trees (13 KHBS amendment cases and `05KK-PBT-two-provinces-Q3-2026`)
  could not be read: `GET /git/trees/<sha>` returned 404 every time, and `?recursive=1` switched between 200 and 422.
  GitHub refused every index commit with one of them as a parent. Now, when the index commit is refused with 404/422, the collector
  checks each output of the round before writing any ref. The output must be the parentless commit of the recorded
  tree, and that tree must be readable. An output that fails is recorded in the index as `not-collected`, and its branch
  is not moved. The round is written once more without it, and the aggregate status reports a failure. If every output is
  readable, or the second write is refused, the collector stops as before. Any error other than 404/422 while checking
  also stops it.

## Rollback

Set the builder repository variable `NATIVE_CANDIDATE_RETENTION` to `direct`. Candidates are then dispatched exactly as
before this change: per-case statuses, refs written by each job, and no collector. A manual dispatch of the probe
defaults to `output_retention: direct`.
