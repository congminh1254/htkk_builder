# Native case design: 01/GTGT kê khai bổ sung lần 1 (D1, KHBS)

Status (cases 12-13, quarterly, matched; cases 14-15, display rounding, differed and are ported; cases 16, 19, 20 matched, 18 ported, 17 to rerun; see below): case 1 `01GTGT-khbs-zero-to-sale10-M10-2026` **passed** on Windows (release run 43358377013:
khbsTreeMatched, mask 0, 270 leaves, message ids 0). Case 2 `01GTGT-khbs-sale5-to-sale10-M09-2026` is
**wired, non-gating, not yet run**. Both use adapter `01-gtgt-2.8.3-khbs`, driver mode
`gtgt-amendment-khbs-inspect`, oracle HTKK 5.8.2 (per-case `htkkVersion`, `releaseGate=false`). The case
status comes from the in-harness whole-tree comparison; since case 2 the raw ORIGINAL B1 export is also
**retained privately** (registry `privateArtifactPolicy: raw-khbs-reexport`, see "Raw native output
retention"), so a mismatch can be diagnosed from the bytes. The web side has the KHBS engine, the XML
serializer, the producer `scripts/generate-htkk-web-khbs-reference.mjs --case khbs-zero-to-sale10 |
khbs-sale5-to-sale10` and keeps the feature hidden (`KHBS_01GTGT_RELEASED=false`) until case 2 passes.

Everything below was read statically from the pinned 5.8.2 payload (archive `51baf5c8…d424`,
`HTKK.msi` `17c21f3c…fd73`, `Data1.cab` `5427c663…530c`, HTKK.exe `331ed84a…f98a`,
TAX.HTKK.Business.dll `c446db6f…686c`). Nothing was executed. Method tokens are 5.8.2 MethodDef
tokens; the web file `data/htkk-01-gtgt-khbs-rules.json` pins their IL body SHA-256.

## Case

- `01GTGT-khbs-zero-to-sale10-M10-2026`, adapter `01-gtgt-2.8.3-khbs` (new), D1 2.8.3, month
  10/2026, activity 00, no annex, `amendmentOrder` 1.
- Previous version (C0): the all-zero first declaration that `gtgt-amendment-inspect` already types
  and saves with the original **Ghi** (run 40421871768; file
  `01_GTGT_TT80_CQTQL10129_00_102026_283.xml`, 27 money cells 0).
- Amendment (B1): web XML with loaiTKhai B, soLan 1, [32] 1.000.000, [33] 100.000, [40] 100.000 and
  the two fragments PL01_KHBS / PL01_1_KHBS. Ngày lập KHBS **13/11/2026** (before the 20/11/2026
  deadline): ct3a_1 = 2026-11-13, ct3a_2 = 0, ct3b = 0; tongCong_7 = tongCong_ct10 = 100000.

## Driver flow (new mode `gtgt-amendment-khbs-inspect`)

1. Reuse `gtgt-amendment-inspect` up to `GtgtOriginalDeclarationSavedInspected` (C0 Ghi, message
   0002, dirty false, file hash fixed).
2. Reuse `gtgt-amendment-open-inspect`: original **Đóng** (`cmdExit`), reopen D1 10/2026 by the
   original menu, tick **OptBosung**, then — the only new GUI input — type `13/11/2026` into
   `mskNgayLapKHBS` instead of keeping today. `frmHTKKPeriod.CheckPeriodKhbs` (0x060004F6) refuses a
   date after today (0224) and after hạn nộp + 10 years (0507), and needs the C0 file (0107). Require
   `TTPeriodInfo.NgayLapKHBS` = 13/11/2026, LoaiToKhai B, SoLan 1 after **Đồng ý**.
3. **Nhập từ XML** (`cmdImportXML_Click` 0x060003AC) with the fetched web B1 file, same file-dialog
   handling as `gtgt-web-import-inspect`. With LoaiToKhai B it calls `FinishImportXML` then
   `RevertFromXml` (rebuilds 01-KHBS / 01-1-KHBS from the XML) and shows 0291 "Nhập dữ liệu từ XML
   thành công."; 0278 means the structure was refused (record the id, stop).
4. Original **Tổng hợp KHBS** (`btnTongHopKHBS_Click` 0x060003C1, KieuKHBS 3 branch:
   `TongHopKhbsMoi`, `TinhSoThuePhaiNopKhauTruHoan_01_KHBS`, `TinhSoNgayNopCham`,
   `TinhSoTienPhatNopCham`, `AnHienSoNgayVaSoTienNopCham_01_KHBS`), acknowledge 0222 "Tổng hợp dữ
   liệu lên KHBS thành công". This recomputes both KHBS sheets from the saved C0 file
   (`WinFnProcess.ReadSheet_LanTruoc`) and the imported main sheet, so any web engine error shows in
   the export of step 5.
5. Original **Kết xuất** XML (existing export inspection; schema is
   `InterfaceTemplates/Validate/KHBS_01_GTGT_TT80_283.xsd` `b0fcb966…af76f` for LoaiToKhai B), message
   "Kết xuất tờ khai xml thành công.".
6. Compare the native export tree with the web input: every leaf of TTinChung (except
   `ngayLapTKhai` and the four TTinDVu leaves), CTieuTKhaiChinh, PL01_KHBS and PL01_1_KHBS, element
   order, `id` attributes and `xsi:nil`. Report counts and booleans only, as the other web-import
   modes do; never XML text.

## Points the case decides (web hypotheses from static reading)

- ct04/ct05 of 01-1/KHBS are controltype 0 in the binding, so `GetValueExport` writes Cell.Text:
  web writes `1.000.000` (main-sheet NumberCellType, ShowSeparator, `.`); depends on the runner
  culture as for the main sheet.
- Default rows kept: Muc_2 BKePLuc/ChiTiet, Muc_II/Muc_III ChiTiet with ct3 0, Muc_B leaves 0/empty,
  Muc_B CTietTaiLieu, and `xsi:nil` on empty dates and empty mstDLyThue / ngayKyHDDLyThue.
- Header of both fragments from TTinChung (`xmlExportTTinChungKHBS` 0x0600004A), ma_DonViTien VND.
- PLuc order PL01_KHBS then PL01_1_KHBS; BKeHSo ma_HSo 0026, ten_HSo 01/GTGT.

## Bounded result fields

All active only in this mode (reader rejects them elsewhere): `khbsDateTyped`, `khbsPeriodMatched`,
`khbsImportInvoked/Succeeded/PathMatched`, `khbsSummaryInvoked/Acknowledged`, `khbsExportInvoked`,
`khbsExportSchemaPinnedVerified`, `khbsExportSucceeded`, `khbsIdentityMatched`, `khbsCreationDateValid`,
`khbsTreeMatched`, `khbsOriginalMoneyMatched`, `khbsSavedMoneyMatched` (case 2); message ids `khbsImportMessageId`, `khbsSummaryMessageId`, `khbsExportMessageId`
(pinned Message.xml id, 9999 = not catalogued); `khbsLeafCount` (expected 270 = 70 main + 200 KHBS
leaves; case 2: 296 = 70 + 226); `khbsOpenMainState` (0 not observed, 1 zero, 2 the C0 vector); `khbsMismatchMask` (1 structure, 2 attributes, 4 TTinChung, 8 CTieuTKhaiChinh, 16 PL01_KHBS,
32 PL01_1_KHBS, 64 other value, 128 output identity/date); `khbsFirstDifferenceOrdinal` (1-based leaf
ordinal in web order); `khbsExportBytes`, `khbsExportSha256`. Terminal failures:
`gtgt-amendment-khbs-import-rejected`, `-summary-rejected`, `-export-rejected`, `-not-matched`. No values,
paths or text are recorded. Input privacy: `htkk_khbs_web_cases.py` (exact PLuc subtree, B/1 header,
then the unchanged no-annex allowlist on an in-memory C/0 projection).

## Files the wiring touched

`scripts/htkk-native-cases.json` (adapter + case, `amendmentOrder` 1 allowed only for this adapter),
`scripts/htkk_native_cases.py` (trusted adapter, driver), a KHBS web-input validator next to
`htkk_annex10_web_cases.py` (case id, fixed values above, leaf allowlist of the two fragments),
`scripts/fetch-htkk-web-input.py`, a new partial `HtkkGtgtAmendmentKhbsInspection.cs`,
`htkk-native-automation-registry.json` + `generate-native-automation-registry.py` output
(`HtkkNativeAutomationEnums.cs`), the workflow mode lists in `probe-htkk-windows.yml`, the reader
allowlists in `Get-HtkkSafeGuiReferenceResult.ps1`, and contract tests like
`test_amendment_open_contract.py`. On the web side: `scripts/check-native-input-contract.mjs` (the producer). The web case plan
(`data/htkk-case-plan.json`) lists only release-gate cases, as `validate_plan` requires, so a candidate
case is not added there.

## Second case: non-zero C0, a decrease, positive late days

- `01GTGT-khbs-sale5-to-sale10-M09-2026`, month **09/2026** (GetHanNopToKhai D1: due 20/10/2026, a Tuesday),
  the same fixed ngày lập 13/11/2026: **24** late days, ct3b = 0,03% × 24 × 200.000 = **1.440**.
- C0, typed with two fixed original editor actions before Ghi (EditOriginalGtgtCase, the same keyboard path
  as the web-import cases): [30] (row 46, col 9) 2.000.000 → HTKK computes [31] 100.000; then [32] (row 47,
  col 9) 1.000.000 → [33] 100.000. The whole 27-cell vector ([27] 3.000.000, [28]/[35]/[36]/[40a]/[40]
  200.000, [34] 3.000.000) must be on the sheet (`khbsOriginalMoneyMatched`) and in the saved file
  `01_GTGT_TT80_CQTQL10129_00_092026_283.xml` (`khbsSavedMoneyMatched`; GetFileNameBySheet uses Thang,
  padded to two digits by GetPeriodInfo 0x0efc). The period dialog gets month `09` (mskMonth) and the
  TTPeriodInfo checks expect Thang `09` for this case only (`PeriodMonth()`); every other D1 driver keeps 10.
- B1 web XML: [30] 0, [31] 0, [32] 4.000.000, [33] 400.000, [40] 400.000. PL01_1_KHBS rows [27] [28]
  [30] [31] [32] [33] [34] [35] [36] [40a] [40], with **negative** chênh lệch on [30] (−2.000.000) and
  [31] (−100.000); tongCong_7 = tongCong_ct10 = 200.000. 296 compared leaves (70 main + 226 KHBS).
- B1 main sheet before the import: zero or the carried C0 vector, recorded as `khbsOpenMainState` 1/2
  (case 1 must be 1). Input privacy: the same exact PLuc allowlist, the M09 main header projected in
  memory onto the M10 baseline (`M09_PERIOD`), then the unchanged no-annex allowlist.

### Run 43367487266 (case 2): stopped after the non-zero Ghi

The C0 was typed and saved exactly (`khbsOriginalMoneyMatched`, `khbsSavedMoneyMatched`), then the run waited
at `gtgt-original-declaration-save-success` until the automation limit: `amendmentPriorDirtyCleared` false, so
the observer never reached the original Đóng. cmdSave_Click clears `isDataChanged` right after the 0002
message, and only Change/EditChange of the grid (or F5–F8 keys) set it again; the zero C0 of case 1 never hit
this. The driver now records `khbsPostSaveWaitMask` (1 owner hidden, 2 owner disabled, 4 grid hidden, 8 grid
disabled, 16 original message visible, 32 isDataChanged set) and stops after 30 s with
`gtgt-amendment-khbs-post-save-timeout`. For case 2 only, when the flag alone (mask 32) stays set for 2 s and
the sheet still holds the exact C0 vector, `khbsDirtyAfterSave` is recorded and the original Đóng is clicked:
cmdExit_Click shows 0013 "Có muốn ghi lại thông tin thay đổi không?" (style 6: btn_1 Có, btn_2 Không, btn_3 Hủy
bỏ) and the driver answers **Không** (cmd_No: close without saving again; `khbsDiscardPromptAnswered`). The
reopened B1 still re-hashes the C0 file and requires the same bytes as at the save.

### Run 43369672859 (case 2): the actual cause

Both case-2 runs ended within a minute with `failureCategory: operation-not-established` (an
InvalidOperationException from a guard), stage left at `gtgt-original-declaration-save-success`, so neither the
dirty flag nor the post-save wait was reached. The C0 sheet watcher (ConfigureOriginalGtgtPeriod) keeps ticking
while Ghi and its observer run; for case 2 its next tick re-entered `PrepareKhbsOriginal`, whose guard throws once
Ghi was invoked (case 1 went straight to `StartOriginalAmendmentPriorSave`, which just returns). The sheet watcher
now returns once `amendmentPriorSaveInvoked` is set, before any C0 step. The wait for the acknowledged 0002 message
is also bounded in KHBS mode (60 s, `khbsPostSaveWaitMask` bit 64, `gtgt-amendment-khbs-post-save-timeout`), and the
post-save wait above stays bounded (30 s). The 0013 path stays as a fallback.

## Case 3: bổ sung lần 2 (`01GTGT-khbs-lan2-sale10-M10-2026`, adapter `01-gtgt-2.8.3-khbs-lan2`, amendmentOrder 2)

Static reading of 5.8.2: Tổng hợp KHBS (TongHopKhbsMoi) compares the sheet with `WinFnProcess.ReadSheet_LanTruoc`, which
loads `GetFileNameLoadKhbs` of the previous version; CheckPeriodKhbs (0x060004F6) builds `bs<N-1>_<lần đầu file>` for
lần N and refuses lần N without it (Message 0296). So the lần trước of lần 2 is the SAVED bổ sung lần 1 main sheet.

- Inputs: the web B2 file (`01GTGT-web.xml`, soLan 2, [32] 1.500.000) and the previous version `01GTGT-prior.xml`
  (exactly the case-1 web file, soLan 1, [32] 1.000.000; manifest `priorCaseId`, `priorBytes`, `priorXmlSha256`). Both are
  validated, staged and published together (`fetch-htkk-web-input.py names()/validate_prior`); the host gets
  `.web-prior.xml` + `.web-prior.sha256`.
- Round 1 = case 1 up to Tổng hợp KHBS on B1, importing the prior file; then the original **Ghi** ("Đã ghi dữ liệu thành
  công!", `khbsPriorSaveAcknowledged`), the file `bs1_01_GTGT_TT80_CQTQL10129_00_102026_283.xml` (`khbsPriorFileSaved`, hash
  re-checked before round 2) and the original **Đóng** (0013 answered Không only if the dirty flag stays set).
- Round 2 (`khbsRound` 2, `khbsRound2Opened`): menu again, Bổ sung with `txtLan` 2 and the fixed ngày lập; TTPeriodInfo SoLan
  2; the B2 main sheet must be the B1 vector or zero (`khbsOpenMainState` 3/1); import of the B2 file, Tổng hợp, export,
  whole tree (270 leaves). Other failures: `gtgt-amendment-khbs-prior-save-rejected` (`khbsPriorSaveMessageId`) and the
  bounded post-save timeout. Up to 9 menu clicks.
- Web side: `KHBS_01GTGT_LATER_RELEASED=false` until this case passes (bổ sung XML refused as the base; soLan > 1 labelled
  as a draft).

Run 43402236959: the lần-2 HTKK part passed (round 2 opened, khbsOpenMainState 3, whole tree 270 leaves), but retention
was refused as PROVENANCE: the KHBS publisher accepted `harnessOpenMainState` 0..2 only. Each case now accepts exactly its
own states (`htkk_khbs_web_cases.OPEN_MAIN_STATES`: case 1 → 1, case 2 → 1/2, case 3 → 1/3); anything else stays refused.

## 01-2/GTGT and 01-10/GTGT annexes in KHBS (static reading, not yet a case)

TongHopKhbsMoi inserts one `BKeHSo` per sheet listed by `GetDMToKhaiPhuLucKHBS` (MapMCT D1 nodes with ToSheetIndex 01-1)
and fills it from MapMCT: 01-10 (SheetIndex 7) has five STATIC items ((3)/(4) mua vào, (3)/(6) bán ra, [09] ct9), the same
path as the main sheet (CollectionStatic01_1_KHBS); 01-2 (SheetIndex 1) has three DYNAMIC items [10] [11] [12] per row of
`PLuc_01_2_GTGT/TenNhaMay` (CollectionDynamicHeader01_1_KHBS + CollectionDynamic01_1_KHBS): rows are matched with the
lần trước table by the composite key of TCTPath `path_20###ten_xa###ct08_tinh_ten###ct09_cqt_ten` (internal grid cells,
not XML leaves), and UpdateCtForDoiTac (LoaiChiTieu 4) writes ct3_ma = MCT, ct3_ten = Caption without its "[nn] - "
prefix and ct3_2_ten = FormatKey2(prefix, key). The 01-2 node [12] with ToSheetIndex 01 (TenTinhPath ct08_tinh_ten) drives
Muc_I.2 phân bổ (CollectionDetailSoThuePhaiNopTungTinh_01_KHBS, ~1.000 IL lines with CheckTruongHopDacBietPhanBo). Porting
these from the decompiled IL alone is not reliable (the key cells and the phân bổ branches depend on the grid binding), so
the next step is an oracle-capture case: C0 with one 01-2 plant imported from the web and saved, B1 with a changed
allocation imported and summarised; the raw HTKK export (retained even on mismatch) then fixes the port.

## Case 4: ORACLE CAPTURE with phụ lục 01-2/GTGT (`01GTGT-khbs-annex12-capture-M10-2026`, adapter `01-gtgt-2.8.3-khbs-annex12`)

Not a port check: its purpose is HTKK's own output for the annex. C0 is case 1's zero declaration without annex (proven);
the B1 period dialog selects phụ lục 01-2/GTGT (the original selector, `SelectOriginalAnnex12`) next to Bổ sung; the
original import loads the web B1 file, whose PLuc is exactly the two-plant 01-2 annex of the proven web case
`01GTGT-annex12-two-plants-nonzero-M10-2026` (validated by its own contract) followed by case 1's two KHBS fragments
(at capture time: main-sheet group only). The imported annex is checked read-only
(`InspectOriginalImportedAnnex12`) and its child head CQT displays are restored through the original combos exactly as the
proven annex web case does (`RestoreImportedAnnex12HeadAuthorities`, export 0016 otherwise). Then Tổng hợp KHBS, export and
the whole-tree comparison; the raw export is retained either way. The
output publisher accepts, for this case only, the public MapMCT 01-2 catalogue texts (sheet name, captions with and without
their "[nn] - " prefix) and ' - '-joined row keys whose every piece is a value of the input or a bounded shape; anything
else is still refused with a bounded leaf ordinal.

**Captured and ported.** Run 43428877607 retained HTKK's export (private branch
`gtgt-web-native-khbs-annex12-capture-output-htkk582`, then a mismatch as expected: the web file had no annex group).
HTKK wrote a second 01-1/KHBS hồ sơ group (`002601` "01-2/GTGT": one row per changed DiaBanPhanBo cell, items [11] then
[12], keyed "plant - ward - province - CQT", [12] unrounded so `tongCong_7` adds the binary64 values) and Muc_I.2
(`BKePLuc` `002601`, one row per plant/location with its Σ[12]). The web producer now writes exactly that (htkk_web
`lib/htkk-gtgt01-khbs-annex12.ts`; the raw bytes are pinned byte-identical there and re-exported equal), so the contract
`ROWS_ANNEX12_CAPTURE` is the full ported fragment (397 rows, 345 fragment leaves) and the whole tree must now MATCH:
504 compared leaves (89 annex + 70 main + 345 KHBS), `gtgt-amendment-khbs-inspected`. Still non-gating: the web keeps
every bổ sung with an annex refused (`KHBS_01GTGT_ANNEX_RELEASED=false`) until a changed-allocation case exists.

Run 43437157891 confirmed the port (stage `gtgt-amendment-khbs-inspected`, `khbsTreeMatched`, mask 0, 504 leaves, published
with `allTaxValuesMatched` true, same native bytes) but the probe still refused it: its common period predicate required
`periodNoAnnexMatched` for every KHBS case, while this case's B1 dialog selects 01-2 (`periodAnnex12Matched`). The predicate
now takes `periodAnnex12Matched -and -not periodNoAnnexMatched` for this case only; the other KHBS cases are unchanged.
Replaying that run's own result through the predicate region gives not-matched before and matched after the change.

## Case 5: ORACLE CAPTURE of a changed allocation, bổ sung lần 2 (`01GTGT-khbs-annex12-lan2-changed-M10-2026`, adapter `01-gtgt-2.8.3-khbs-annex12-lan2`)

Not a port check. It combines the two proven flows: C0 is case 1's zero declaration without annex; round 1 is case 4's B1
(01-2 selected in the period dialog, the capture case's exact web file imported as the staged previous version, the annex
checked read-only, head CQTs restored, Tổng hợp KHBS) saved with Ghi and closed exactly as case 3 does
(`bs1_…_283.xml`); round 2 opens B2 with 01-2 selected again (if HTKK already keeps 01-2 selected from the saved B1 it is only
observed, never clicked: `annex12SelectionActionCount` 0), imports the web B2 file, checks its annex (plant 1 at
40,00/60,00, plant 2 unchanged), restores the head CQTs, summarises, exports and compares the whole tree (465 leaves:
89 annex + 70 main + 306 KHBS). The B2 main sheet opens on the saved B1 vector (`khbsOpenMainState` 3) and raises [32] to
1.500.000 as case 3. The changed annex is a contract **variant** (`htkk_annex12_web_cases.VARIANTS`), not a native annex
case. Automation limit 210 s.

**Captured and ported.** Run 43454661870 (round 2 opened, 01-2 selected with one click: HTKK does not keep it selected for
B2; head CQTs restored; export 23077 bytes) retained HTKK's output; it differed from the web's first static reading
(k-th row of a key against the k-th previous row). HTKK compares every changed DiaBanPhanBo row with the FIRST previous row
of the same key; all rows of a plant share the key here, so plant 1's 60,00 is against 33,33 and plant 2's two unchanged
25,00 rows against its 50,00 row (four [11] and four [12] rows), `tongCong_7` 50.001 and Muc_I.2 stays the empty template
because no plant's Σ[12] changes. The web producer now writes exactly that (htkk_web pins the raw bytes byte-identical and
re-exports them equal), so `ROWS_ANNEX12_LAN2` is the ported fragment (355 rows, 306 fragment leaves) and the tree must
match. `annex12InputPercentagesMatched` belongs to `gtgt-annex12-input-inspect` (typed 50/50/100 inputs) and is never set
in this mode; the KHBS annex check is `annex12WebImportSheetMatched` (40/60 in round 2), which held.

## Cases 6-9: ORACLE CAPTURES of the wider 01-2 scope, bổ sung lần 2 (adapter `01-gtgt-2.8.3-khbs-annex12-lan2`)

Not port checks (non-gating, `releaseGate` false). Exactly case 5's two rounds: round 1 imports, summarises and saves case 4's
exact B1 file (two plants, one place each); round 2 opens B2, selects 01-2, imports the web B2 file, checks its annex,
restores the head CQTs, summarises, exports and compares the whole tree. Main sheet as case 5 ([32] 1.500.000). Each B2
annex is a contract **variant** (`htkk_annex12_web_cases.VARIANTS`), never a native annex case:

| Case | B2 annex (vs the capture B1) | Leaves (annex + main + KHBS) |
| --- | --- | --- |
| `01GTGT-khbs-annex12-lan2-add-plant-M10-2026` | third plant `99996` ([10] 5, two rows 60,00/40,00 at the plants' place); 7 rows | 527 (125 + 70 + 332) |
| `01GTGT-khbs-annex12-lan2-remove-plant-M10-2026` | plant 2 removed; plant 1 unchanged | 362 (38 + 70 + 254) |
| `01GTGT-khbs-annex12-lan2-two-places-M10-2026` | plant 2's rows 2-3 at a second place: Xã Phúc Lộc `10131091`, Thuế cơ sở 25 Thành phố Hà Nội `10131` (same tỉnh, head CQT `10100`) | 478 (89 + 70 + 319) |
| `01GTGT-khbs-annex12-lan2-ct10-M10-2026` | plant 2's [10] 3 -> 4 (its [12] 1,5/0,75/0,75 -> 2/1/1) | 452 (89 + 70 + 293) |

The web file's 01-2 hồ sơ group and Muc_I.2 are htkk_web's STATIC reading of HTKK 5.8.2 (`computeKhbsAnnex12Wide`, read
from frmWinToKhai.CollectionDynamic01_1_KHBS and CollectionDetailSoThuePhaiNopTungTinh_01_KHBS): pass 1 over the current rows
(each against the first previous row of its key, written when the two values differ as numbers), pass 2 over the previous
rows (skipped when the key already has a row for that item; else compared with the only current row of the key, or 0), and a
Muc_I.2 row for every place whose Σ[12] changed, removed places included. A mismatch (`gtgt-amendment-khbs-not-matched`) is
therefore possible; the raw export is retained to port HTKK's output. The driver checks the B2 annex in round 2 per case
(`KhbsAnnexWideRound2`: names, codes, [10], percentages, types and each row's ward); the head-CQT restoration selects each
row's own local CQT (`Annex12WardCqtName`; only the two fixed wards are accepted) and handles up to seven rows
(`Annex12MaxRestoredRows`; `annex12WebHeadAuthorityRepairCount` at most 4 × 7 = 28). Automation limit 240 s (case 5 keeps
210 s). Cases 6-9 are the evidence the htkk_web gate `KHBS_01GTGT_ANNEX_WIDE_RELEASED` waits for.

**Results (builder 44daec1, web 6312552).** add-plant (run 43549118061), remove-plant (run 43549120429) and two-places (run
43549123678) matched the whole tree; htkk_web releases them (`KHBS_01GTGT_ANNEX_WIDE_RELEASED`). ct10 (run 43549126253)
differed only at leaves 419/420: ct06/ct7 of plant 2's first [12] row (1,5 -> 2, shown "2" -> "2") are "1" in HTKK, the web
wrote "0" (round half to even). HTKK wrote that row, confirming the numeric (not displayed) difference rule; its two −0,5 rows
are "0" and the remove-plant −1,5 row is "−2". htkk_web now writes the displayed text as observed (`displayRound`), so
`ROWS_ANNEX12_CT10` carries "1"/"1" there and the case is expected to match on its next run; the [10] change stays behind
`KHBS_01GTGT_ANNEX_CT10_RELEASED` until it does.

## Cases 10-11: captures of the released verified scope's two possible deviations (non-gating)

Same two rounds and B1 as cases 5-9.

| Case | B2 annex (vs the capture B1) | Web file | Leaves |
| --- | --- | --- | --- |
| `01GTGT-khbs-annex12-lan2-equal-rows-M10-2026` | plant 1 at 40/60; plant 2 at two EQUAL rows 50,00/50,00 (row 3 dropped) | wide reading: pass 2 writes plant 2 "50,00 -> 0,00" and [12] "2" -> "0" (no single current row of the key) | 424 (74 + 70 + 280) |
| `01GTGT-khbs-annex12-lan2-display-same-M10-2026` | plant 1 at 35/65 (first [12] 2,3331 -> 2,45, shown "2" both) | since run 43555407694: HTKK's output (the [12] row "2" -> "2", ct06/ct7 0 included) | 465 (89 + 70 + 306) |

Either outcome is retained raw; the released verified scope changes only after HTKK has decided.

**Results (builder 8dd4a53, web 1585a559).** ct10 matched (run 43555403183, 452 leaves) after the displayRound port;
equal-rows matched (run 43555405226, 424 leaves), confirming pass 2 for equal duplicate rows. display-same differed
structurally (run 43555407694, mismatch mask 1, first difference 357): HTKK writes the [12] row whose value changes but
whose display does not (`[12] 2 -> 2`, ct06 0, ct7 0), which the released web computation omitted. htkk_web now uses the
same rules for every 01-2 amendment, so `ROWS_ANNEX12_DISPLAY_SAME` is HTKK's fragment (355 rows, 306 fragment leaves) and the
case is expected to match on its next run.

## Cases 12-13: QUARTERLY captures (non-gating; adapters `01-gtgt-2.8.3-khbs` / `-khbs-lan2`, period `quarter` `3/2026`)

htkk_web releases bổ sung for monthly AND quarterly 01/GTGT, but cases 1-11 are all monthly. Cases 12-13 are case 1 and case 3
on **quý 3/2026** (most small taxpayers file 01/GTGT quarterly). Static reading of the pinned 5.8.2 payload (nothing executed):

- `GeneralFunctions.GetHanNopToKhai` (TAX.HTKK.Business, KieuKy Q): quý 4 -> 30/01 of the next year, 3 -> 30/10, 2 -> 30/07,
  1 -> 01/05; then the DMNgayLe rows of the period's own KieuKy (only Q rows 30/04/2021 and 01/05/2021 exist) and Saturday +2 /
  Sunday +1. 30/10/2026 is a Friday, so the due date is 30/10/2026 (the law's 31/10 would move to 02/11; htkk_web follows HTKK).
- `GeneralFunctions.SoNgayNopCham` = ngày lập KHBS − hạn nộp in days (min 0): the fixed ngày lập 13/11/2026 gives **14** days.
  `CheckPeriodKhbs` (KieuKy not D) refuses only a date after today (0224) or after hạn nộp + 10 years (0507).
- `WinDoWorkEvent.GetFileNameBySheet`, D1, KieuKy Q, `TuThang` empty (GetPeriodInfo sets it only while mskTuThang is visible; the proven quý-4 web case exports an empty kyKKhaiTuThang): C0 file
  `01_GTGT_TT80_CQTQL10129_00_Q032026_283.xml` ("_Q" + String.Format("{0}{1}",Quy,Nam).PadLeft(6,'0')) and, for LoaiToKhai B,
  `bs1_01_GTGT_TT80_CQTQL10129_00_Q032026_283.xml` ("_Q0" + Quy + Nam). If HTKK names them otherwise, the run stops at
  `gtgt-amendment-prior-file-missing` (bounded), which is itself the finding.

| Case | Flow | Web file | Leaves |
| --- | --- | --- | --- |
| `01GTGT-khbs-zero-to-sale10-Q3-2026` (producer `khbs-q3-zero-to-sale10`) | case 1 on Q3/2026: zero C0 Ghi, B1 imports sale10 | ct10 100.000, ct3a_2 **14**, ct3b **420** (0,03% x 14 x 100.000) | 270 |
| `01GTGT-khbs-lan2-sale10-Q3-2026` (producer `khbs-q3-lan2-sale10`) | case 3 on Q3/2026: round 1 imports case 12's exact file, Ghi; round 2 [32] 1.500.000 | ct10 50.000, ct3a_2 14, ct3b **210** | 270 |

Driver: `KhbsQuarterCase()` selects `chkTKQuy` and `cbbQuy` "3" in the period dialog for C0, B1 and B2 (`QuarterPeriod()`,
`PeriodQuarter()`; the zero quý-4 web case keeps "4"), and TTPeriodInfo must read KieuKy Q, Quy 3 at the C0 sheet and at every
reopening (`amendmentOpenPeriodMatched`). Input privacy: the exact PLuc rows (the KHBS headers carry Q, 3/2026, 01/07/2026,
30/09/2026), then the main header projected in memory onto the M10 baseline (`Q3_PERIOD`) and the unchanged no-annex allowlist.
The case-13 prior must be case 12's file (kyKKhai 3/2026). Automation limit 150 s / 175 s (as cases 1 / 3).

## Cases 14-15: captures of the ct06/ct7 display rounding (non-gating; adapters `-khbs-annex12` / `-khbs-annex12-lan2`)

htkk_web's `displayRound` is fitted to three observed points only (+0,5 -> "1", −0,5 -> "0", −1,5 -> "−2"). These cases add
+1,5, +2,5 and −2,5 (and a .5 annex-group total), all exact in binary64:

| Case | Flow | Annex | Web writes ([12] ct04 -> ct05, ct06) | Leaves |
| --- | --- | --- | --- | --- |
| `01GTGT-khbs-annex12-round-M10-2026` (producer `khbs-annex12-round`) | case 4's (C0 without annex, B1 adds 01-2) | `htkk_annex12_web_cases.ROUND_B1_VARIANT`: plant 1 [10] 3, plant 2 [10] 5, each two rows 50,00/50,00 | 0 -> 2, "2" (+1,5) twice; 0 -> 2, "3" (+2,5) twice; tongCong_7 100008 | 463 (74 + 70 + 319) |
| `01GTGT-khbs-annex12-lan2-round-M10-2026` (producer `khbs-annex12-lan2-round`) | case 5's two rounds, round 1 imports case 14's exact file | `ROUND_B2_VARIANT`: plant 1 [10] 8 (rows 4/4), plant 2 removed | 2 -> 4, "3" (+2,5) twice; 2 -> 0, "-2" (−2,5, pass 2); tongCong_7 50002 | 388 (38 + 70 + 280) |

They also pin two other .5 displays the web reads statically: the 01-2 XML `ct12` of 2,5 (web "3") and the 01-1/KHBS ct04/ct05
of 2,5 (web roundEven "2"). Driver: `KhbsAnnexRound` gives the expected imported annex per round (names, codes, [10],
percentages, types, the fixed ward); everything else is case 4's / case 5's flow. Automation limit 175 s / 240 s.

**Results (builder a960f8c, web 3c6ea8e3).** Case 12 (run 43591669543) and case 13 (run 43591672052) matched the whole tree
(270 leaves each): the quarterly period dialog, the static file names `…_Q032026_283.xml` / `bs1_…`, the 30/10/2026 due date
and 14 late days (ct3b 420 / 210) are as read. Case 14 (run 43591674509) differed only at leaves 442/455 and case 15 (run
43591676788) at 379/384, all in PL01_1_KHBS: ct06/ct7 were exactly as `displayRound` predicted (+1,5 "2", +2,5 "3", −2,5
"−2"), but HTKK shows the [12] ct04/ct05 of 2,5 as "3" (web wrote "2", round half to even) and the annex group tongCong_7
50.002,5 as "50003" (web "50002"). htkk_web now uses the same display rule for ct04/ct05, tongCong_7, Muc_I.2 ct7 and
tongCong_ct11; the raw exports are pinned there byte-identical and re-export equal, so `ROWS_ANNEX12_ROUND` /
`ROWS_ANNEX12_LAN2_ROUND` carry "3" / "3" / "50003" and both cases are expected to match on their next run.

## Cases 16-20: lần 1 on a lần đầu with 01-2, quý 3 with 01-2, negative display rounding (non-gating)

**Static reading (HTKK.exe `331ed84a…f98a`, dnfile only, nothing executed).** `TongHopKhbsMoi` reads the previous version of
EACH annex sheet listed by `GetDMToKhaiPhuLucKHBS`, 01-2 included, through `WinFnProcess.ReadSheet_LanTruoc(sheet)`, which for
D1 calls `WinDoWorkEvent.GetFileNameLoadKhbs(TTPeriodInfo, DataFile, DataFiles\<MST>\, 0)`: SoLan "1" gives the lần đầu name
(`01_GTGT_TT80_CQTQL10129_00_102026_283.xml`), SoLan N the `bs<N-1>_` name; the current lần's own `bs<N>_` file is used only when
the last argument is non-zero (IL 0xd38-0xd56 and 0x12ff-0x131d), never here. `GetDetailSheetInfo` then reads the sheet from that
file the same way. No method of `TongHopKhbsMoi`, `CollectionDynamicHeader01_1_KHBS`, `CollectionDynamic01_1_KHBS`,
`CollectionDetailSoThuePhaiNopTungTinh_01_KHBS`, `DanhDauNeuCoPhanBo` or the `GeneralFunctions` / `WinSpreadProcess` /
`WinFnProcess` helpers they call reads `SoLan` or `LoaiToKhai`. So the 01-2 hồ sơ group and Muc_I.2 of lần 1 against a lần đầu
with 01-2 are computed exactly as lần N against lần N-1; htkk_web's producer files for cases 16-17 equal those of cases 5-6
except `soLan` (`ROWS_ANNEX12_LAN1_*`), and htkk_web keeps the scope behind `KHBS_01GTGT_ANNEX_LAN1_EXISTING_RELEASED=false`.

| Case | Flow | Annex (B1 / B2) | Web writes | Leaves |
| --- | --- | --- | --- | --- |
| `01GTGT-khbs-annex12-lan1-ct11-M10-2026` (`khbs-annex12-lan1-ct11`) | C0 imports the staged lần đầu (the proven annex web case `01GTGT-annex12-two-plants-nonzero-M10-2026`'s own file, `priorCaseId`), 01-2 selected, head CQTs restored, Ghi; B1 as case 4 | `TWO_PLANTS_CHANGED_VARIANT` (plant 1 at 40/60), main [32] 1.500.000 | case 5's fragments, soLan 1 | 465 |
| `01GTGT-khbs-annex12-lan1-add-plant-M10-2026` (`khbs-annex12-lan1-add-plant`) | as case 16 | `ADD_PLANT_VARIANT` (third plant 99996) | case 6's fragments, soLan 1 | 527 |
| `01GTGT-khbs-annex12-capture-Q3-2026` (`khbs-q3-annex12-capture`) | case 4 on quý 3/2026 (zero C0, `…_Q032026_283.xml`) | the proven two-plant annex | 14 late days, ct3b 0 (HTKK, run 43642289420; see results) | 504 |
| `01GTGT-khbs-annex12-round3-M10-2026` (`khbs-annex12-round3`) | case 14's | `ROUND3_B1_VARIANT`: [10] 7 / 9 / 7, rows 50/50 | [12] 0 -> 4 "4", 0 -> 5 "5" (+3,5 / +4,5) | 564 |
| `01GTGT-khbs-annex12-lan2-neg-round-M10-2026` (`khbs-annex12-lan2-neg-round`) | case 15's, round 1 imports case 19's exact file | `NEG_ROUND_B2_VARIANT`: plant 1 [10] 6 (rows 3/3), plants 2-3 removed | ct06/ct7 "0" (−0,5) twice, "-4" (−4,5), "-4" (−3,5); tongCong_7 49991 | 427 |

Driver for cases 16-17 (`KhbsLan1ExistingCase`): the C0 period dialog selects 01-2 (`SelectOriginalAnnex12`); once the C0 sheet
is matched, `PrepareKhbsOriginalImport` hands C0 to the phases `c0-import-ready` -> `c0-import-result` (original "Nhập từ XML" of
`.web-prior.xml`, "Nhập dữ liệu từ XML thành công.", FileNameLoading = the prior, LoaiToKhai still C; `khbsPriorImportSucceeded`)
-> `c0-annex-restore` (`InspectOriginalImportedAnnex12` with the proven two-plant annex, `RestoreImportedAnnex12HeadAuthorities`)
-> `c0-main-ready` (main sheet = `KhbsSale10B1`, import state reset) -> the original Ghi (`StartOriginalAmendmentPriorSave`, which
then requires 01-2 selected and the vector; the saved file must carry the vector, `khbsSavedMoneyMatched`). The C0 sheet watcher
stands aside once the import began. B1 reopens with 01-2 selected again (or observed if HTKK keeps it), opens on the C0 vector (3)
or zero (1), and runs case 4's B1 (import, annex check: plant 1 at 40/60 or case 6's annex, restore, Tổng hợp, export, compare).
A dirty flag left after the C0 Ghi takes case 2's bounded discard path. Automation limit 240 s (cases 16-17, 20), 175 s (18-19).
The previous version of cases 16-17 is staged like a lần-2 prior (`01GTGT-prior.xml` -> `.web-prior.xml`) and validated by the
annex web case's own contract.

What each run decides: cases 16-17 match -> htkk_web may open `KHBS_01GTGT_ANNEX_LAN1_EXISTING_RELEASED`; case 18 matches ->
`KHBS_01GTGT_ANNEX_QUARTER_RELEASED` (late interest with 01-2 for a quarter); case 20's "-4" for −4,5 confirms the web's
round-half-to-even negative branch (away from zero would give "-5"), "-4" for −3,5 rules out truncation toward zero.

**Results (builder 23b7abf, web 18e72dc9).** Case 16 (run 43642284685) matched the whole tree (465 leaves): the C0 import flow works
and lần 1 against the annexed lần đầu is exactly case 5's computation. Cases 19 (run 43642291803, 564 leaves) and 20 (run
43642294376, 427 leaves) matched: −4,5 -> "-4", −3,5 -> "-4", −0,5 -> "0" confirm htkk_web's negative `displayRound` branch. Case
17 failed before any tax step (profile-wait-timeout) and reruns with the next release. Case 18 (run 43642289420) differed only at
leaf 213, PL01_KHBS Muc_3 ct3b: HTKK wrote 0 where the web wrote 420 (ct3a_1 and 14 days as the web).
`TinhSoTienPhatNopCham` copies the FIXED cell AA38 of 01-KHBS, whose formula `0.03/100*P71*O49` names fixed cells (P71 the days
cell, O49 Σ Muc_I.1 of `KHBS_01_TT80_DIA_BAN_283.xls`); the second Muc_I.2 row is inserted above row 71, so P71 is then an empty
template cell. htkk_web ports it (`khbsAnnex12LateInterest`: 2-11 Muc_I.2 rows give 0) and `ROWS_ANNEX12_CAPTURE_Q3` now carries
ct3b 0; the raw exports are pinned in htkk_web byte-identical and the producer reproduces every leaf of all four.

## Cases 21-23: a late month with 01-2, and [10] = 0 with a Muc_I.2 total (non-gating; htkk_web issue 422)

**Static reading (HTKK.exe 5.8.2 `331ed84a…f98a`; the lambda paths re-read on the 5.8.1 binary, dnfile only, nothing executed).**
`TinhSoNgayNopCham`, `TinhSoTienPhatNopCham` and `AnHienSoNgayVaSoTienNopCham_01_KHBS` do not read `KieuKy`; only `GetHanNopToKhai`
does (the due date). So a month with 01-2 and late days takes the quarter's rules (case 18): ct3b is AA38 = `0.03/100*P71*O49`, the
computed interest with at most one Muc_I.2 row, 0 with two to eleven. `AnHienSoNgayVaSoTienNopCham_01_KHBS` reads the cells of
`PL01_KHBS/Muc_A/Muc_I/Muc_1/tongCong_ct10` and `Muc_2/DSachPLuc/tongCong_ct11` (`Convert.ToDouble` of `Cell.Value`) and clears the
date, days and interest only when BOTH are 0 (IL: `(ct10 != 0) || (ct11 != 0)`). With 01-2, [10] can be 0 while the Muc_I.2 total is
not; htkk_web wrote ct3a_1 empty there before, and now refuses that shape until case 23 matches
(`KHBS_01GTGT_ANNEX_ZERO_CT10_RELEASED=false`). The late month stays behind `KHBS_01GTGT_ANNEX_MONTH_LATE_RELEASED=false`.

| Case | Flow | Annex (B1 / B2) | Web writes | Leaves |
| --- | --- | --- | --- | --- |
| `01GTGT-khbs-annex12-capture-M09-2026` (`khbs-annex12-capture-m09`) | case 4 on M09/2026 (zero C0, `…_092026_283.xml`) | the proven two-plant annex | 24 late days, two Muc_I.2 rows, ct3b 0 | 504 |
| `01GTGT-khbs-annex12-lan2-ct10-M09-2026` (`khbs-annex12-lan2-ct10-m09`) | case 8 on M09/2026, round 1 imports case 21's exact file (saved `bs1_…_092026_283.xml`) | `CT10_VARIANT` (plant 2 [10] 4) | 24 days, ONE Muc_I.2 row, ct3b 0,03% × 24 × 50.000 = 360 | 452 |
| `01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026` (`khbs-annex12-lan2-zero-ct10`) | case 8 on M10/2026 (round 1 case 4's file) | `CT10_VARIANT` | B2 main `SALE_PURCHASE`: [32] 2.000.000, [23] 1.000.000, [24]/[25] 100.000, [40] stays 100.000; Muc_I.1 empty ([10] 0), Muc_I.2 +1, ct3a_1 13/11/2026, 0 days, ct3b 0 | 452 |

Driver: cases 4 and 8 unchanged (`KhbsAnnexM09Case` gives `PeriodMonth` 09 and the M09 C0/B1 file names; `KhbsCt10AnnexCaseId`
gives cases 22-23 case 8's B2 annex). Rows generated from htkk_web's goldens. What each run decides: cases 21-22 match -> htkk_web may
open `KHBS_01GTGT_ANNEX_MONTH_LATE_RELEASED` (case 22 is the first native ct3b with an annex and one Muc_I.2 row); case 23 matches ->
`KHBS_01GTGT_ANNEX_ZERO_CT10_RELEASED`. Not covered: more than eleven Muc_I.2 rows (P71 would then be the tỉnh text of an inserted
Muc_I.2 row, so AA38 is not determined statically).

## Case 24: a plant in another tỉnh (non-gating; htkk_web issue 422)

`01GTGT-khbs-annex12-other-province-M10-2026` (`khbs-annex12-other-province`, adapter `01-gtgt-2.8.3-khbs-annex12`, M10/2026,
amendmentOrder 1): case 4's flow and checks (zero C0, B1 adds 01-2, on time, 504 leaves) with plant 2 (99997, all three rows) at a
place outside Hà Nội: xã 22117047 Phường Việt Yên, tỉnh 221 "Thành phố Bắc Ninh", CQT 22117 "Thuế cơ sở 2 thành phố Bắc Ninh"
(`OTHER_PROVINCE_VARIANT`; public HTKK 5.8.2 catalogues as htkk_web `data/htkk-taxpayer-profile.json` pins them). htkk_web computes
the 01-1/KHBS keys and Muc_I.2 by (plant, xã, tỉnh, CQT) only, so the fragments are case 4's with that place (plant 2's Muc_I.2 row
carries ct05 221 and ct06 22117). Rows generated from htkk_web's golden.

Driver: `RestoreImportedAnnex12HeadAuthorities` no longer pins "Thuế Thành phố Hà Nội". Every text and code it selects or checks
comes from the case data of the row's ward (`Annex12Places`: ward, tỉnh code AH, head CQT code AJ and display R, local CQT code AK
and display S). The two Hà Nội wards keep exactly the earlier values (10100 "Thuế Thành phố Hà Nội", 10129/10131), so cases 1-23 and
the annex web cases run as before; the Bắc Ninh ward has head CQT 22100 "Thuế thành phố Bắc Ninh" (the catalogue's own lower-case
"thành phố"; AJ = the ward's first three digits + "00", as `GetParentCodeFromChildCellInTable` writes it). `InspectOriginalImportedAnnex12`
checks AH/AJ/AK of each imported row against the same data. An unknown ward still fails closed. If the run matches, htkk_web has a
native case for a plant in another tỉnh (the web already accepts it inside the released verified scope).

**Run 44122393792 (release 8f6e9ee): not ready at `gtgt-annex12-web-import-checking`.** The import matched (sheet matched, two
groups, five rows; AH 221, AJ 22100, AK 22117 re-read on the Bắc Ninh rows; display-empty mask 8659208 = only R blank, as in every
Hà Nội case). Failure mask 2752 = 2048 | 512 | (2+1)<<6: rows 1-2 (Hà Nội) were restored, the FIRST R pick of row 3, the first
Bắc Ninh row, threw. Combo mask 2027 still carries 64|128 of row 2's completed re-pick, so row 3 never reached the retry: neither
code 22100 nor the combo shape of that row was the cause. The public catalogue (`Catalogue_CQT_Dia_Ban.xml` as htkk_web pins it)
lists the head CQT of every merged tỉnh twice under one name (22100 and 22300 are both "Thuế thành phố Bắc Ninh"), while "Thuế
Thành phố Hà Nội" is listed once; `SelectImportedAnnex12Combo` refuses a text found twice in the vendor list. Fix (`work/provfix`):
`SelectImportedAnnex12Head` keeps the old pick when R's Items list the head text once (every Hà Nội row, byte-for-byte the same
calls); otherwise R is entered by the proven real Left key first (EnterCell installs the ward's list), and a text still listed
twice is picked at the single entry whose ItemData is the pinned head code (22100). The retry's neighbour/re-pick uses the same
code rule. New bounded result `annex12WebHeadAuthorityListMask` (0..511) reports the list shape at that first pick (text 0/1/2+
times, key entry, ItemData aligned, text count after it, code entry found, pick by code), so a further failure names its cause
without any item text.

## Raw native output retention

After the run reaches `gtgt-amendment-khbs-inspected` **or** `gtgt-amendment-khbs-not-matched`, the probe
stages `RUNNER_TEMP/htkk-khbs-native-output/` (`khbs-native.xml`, byte-identical to HTKK's
`DataFiles/9999999997/reference-khbs-output/01GTGT-khbs.xml`, plus `provenance.json`,
format `htkk-khbs-native-output-staging-v1` with the bounded harness fields). The workflow step "Retain raw
native KHBS export privately" runs `scripts/publish-htkk-khbs-native-output.py`: it downloads the case's own
immutable private web input, validates the native file against it (HTKK service identity, fresh
ngayLapTKhai, exact synthetic identity leaves, attributes `id`/`xsi:nil` only, and every other text either a
value of that synthetic input or a bounded number/date/code shape), recomputes the whole-tree comparison
(same region bits as CompareKhbs, up to 16 mismatching leaf ordinals, agreement with the harness), and
publishes an orphan commit with `khbs-native.xml` + `manifest.json` (format
`htkk-khbs-native-output-reference-v1`) to the case's private output branch (`…-output-htkk582`) and an
immutable tag. It retains mismatches too; it never grants qualification. The web repository pins such bytes
under `tests/fixtures/htkk-khbs-native-reexport/` (index-driven test `tests/htkk-khbs-web-native-reexport.test.ts`).

## 01/NTNN (I9) and 01/NTNN, NCCNN (Y8): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-01-NTNN.md, `lib/htkk-ntnn01-khbs.ts`, hidden behind `KHBS_01NTNN_*_RELEASED=false`) ports the
KHBS of both menus statically from HTKK 5.8.2: KieuKHBS 3 like D1, but every MapMCT item is DYNAMIC (LoaiChiTieu 4), so the
01-1/KHBS rows come from `CollectionDynamic01_1_KHBS` per table row (row key = the TCTPath columns joined with " - "), tiểu mục
= `MapMCT_TieuMuc` MaTieuMuc (I9 1701/1052; Y8 part II 1052 for both GTGT and TNDN/TNCN), templates `KHBS_TT80_251.xls` /
`KHBS_TT80_309.xls` (same formulas as D1, AA38 included), output `KHBS_01_TT80_xml.xml` / `KHBS_01_1_TT80_xml.xml`, schemas
`KHBS_01_NTNN_TT80_251.xsd` / `KHBS_01_NTNN_NCCNN_TT89_309.xsd`.

`scripts/htkk_ntnn_khbs_web_cases.py` is the reviewed INPUT half of eight cases (sizes and SHA-256 of every staged file pinned,
bounded structural checks; the reviewed bytes themselves in `htkk_ntnn_khbs_web_inputs.json`; `test_ntnn_khbs_web_cases.py`).
The eight cases are registered in `htkk-native-cases.json` (adapters `01-ntnn-tt80-2.5.1-khbs`, `01-ntnn-tt80-2.5.1-khbs-lan2`,
`01-ntnn-nccnn-tt89-3.0.9-khbs`, `01-ntnn-nccnn-tt89-3.0.9-khbs-lan2`; driver `declaration-amendment-khbs-inspect`, HTKK 5.8.2) with `releaseGate: false`: they are
observation cases, dispatched by the cohort but never in `GATE_CASES`, so a mismatch neither blocks a release nor turns Assess red.

| Case | Menu | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- | --- |
| `01NTNN-khbs-grossup-lan1-M09-2026` | I9 | original, web | 216 |
| `01NTNN-khbs-lan2-M09-2026` | I9 | original, prior (= the case above's web file), web | 174 |
| `01NTNN-khbs-decrease-M09-2026` | I9 | original, web | 174 |
| `01NTNN-NCCNN-khbs-part1-M10-2026` | Y8 | original, web | 265 |
| `01NTNN-NCCNN-khbs-part2-M10-2026` | Y8 | original, web | 249 |
| `01NTNN-NCCNN-khbs-lan2-M10-2026` | Y8 | original, prior (= `01NTNN-NCCNN-khbs-part1-M10-2026`'s web file), web | 223 |
| `01NTNN-NCCNN-khbs-part1-nodate-M10-2026` | Y8 | original, web | 265 |
| `01NTNN-NCCNN-khbs-part2-nodate-M10-2026` | Y8 | original, web | 249 |

The two `nodate` cases check the trimmed 01-1/KHBS row key (`ct3_2_ten`) when its LAST part is empty. HTKK builds the key as
`ListToString(parts, " - ")` and exports every cell with `GetValueExportXML(...).ToString().Trim()` (see "03/NTNN" below), so a
key ending in an empty part is written without its trailing space. `part1-nodate` is the phần I case with (4) ngày hợp đồng left
empty (W60 never typed, contract HD-GL-202): key `… -  - HD-GL-202 -`. `part2-nodate` is the phần II case with the supplier's (6)
ngày thanh toán left empty (AE78 never typed, contract HD-GL-005): key `… - 01/09/2026 - 200000000 -`. Amounts, rows, tiểu mục and
leaf counts are those of their base cases; before htkk_web trimmed the cells (`lib/htkk-khbs-fragments.ts` `dotNetTrim`) the web
file would have ended these keys with a space.

Driver (`scripts/HtkkDeclarationKhbs.cs` on the declaration driver; step mask bits listed there):

1. Declaration flow up to the C0 sheet (menu chain 101 → 101_8 → I9/Y8, period month 09/2026 or 10/2026 with Chính thức).
   I9: original "Nhập từ XML" of `.web-original.xml` (I9 keeps its table on import, release 238). Y8: the tables are reset on
   import (`LockUnlock` deleteData, release 238), so C0 is TYPED with an entry plan as `01NTNN-NCCNN-entry-M10-2026` does
   (part I: M6; part II: M8, rows of NCCNN and CNKCT).
2. Original Ghi ("Đã ghi dữ liệu thành công!"), check the saved C0 file in `DataFiles\9999999997`, original Đóng (0013 → Không
   if the dirty flag stays set), as the D1 KHBS driver does.
3. Menu again; period dialog: OptBosung, txtLan (2 in round 2 of lần 2), `mskNgayLapKHBS` 13/11/2026, Đồng ý; TTPeriodInfo
   LoaiToKhai B, SoLan, NgayLapKHBS; sheets 01-KHBS and 01-1/KHBS present.
4. I9: original import of the bổ sung file (lần 2 round 1: `.web-prior.xml`, then Tổng hợp KHBS, Ghi `bs1_…`, Đóng, round 2).
   Y8: the changed cells typed (the B sheet may open reset; type every planned cell). Y8 lần 2 (phần I): round 1 types the
   lần 1 rows of `01NTNN-NCCNN-khbs-part1-M10-2026` (Tổng hợp KHBS, Ghi, Đóng), round 2 the lần 2 rows (AZ 240.000.000); the
   staged `.web-prior.xml` is verified against its pin but never imported.
5. Original "Tổng hợp KHBS" (0222), original export (schema pinned: the two KHBS XSDs above), whole-tree comparison
   with the web B file (C# leaf counts = targets above + 4 service leaves); the shared export readiness gate applies.

Probe (`probe-htkk-windows.ps1`): writes the profile-save permit for this mode like every mode whose registry `permit` is
`profile-save` (test_native_automation_registry pins the probe list to the registry); stages `declaration-original.xml` as `<host>.web-original.xml/.sha256` and, for the lần-2 case,
`declaration-prior.xml` as `<host>.web-prior.xml/.sha256` (manifest `originalXmlSha256`/`priorXmlSha256`); limit 420 s (above the
driver's own 400 s; release b352279 waited 300 s for a permit the probe never wrote, runs 43671647120-43671657019); success = stage `declaration-khbs-inspected`, the last round (1, or 2), step mask 1591 (lần 2: 1791), entry (Y8) or
import (I9) flags, export flags, KHBS XSD and whole tree matched. On `declaration-khbs-inspected` or
`declaration-export-not-matched` the original export is staged and `publish-htkk-declaration-native-output.py` retains it
(inputMode `khbs-web-xml-import-reexport` / `khbs-original-entry-export`) after `htkk_ntnn_khbs_web_cases.validate_native_output`:
HTKK service identity, fresh ngayLapTKhai, maTKhai/version, loaiTKhai B and soLan of the case, the synthetic NNT, and every text a
leaf text of the case's own reviewed files or the synthetic profile. The comparison is recomputed against the reviewed web file.

Cohort c741595 (Y8 runs 43742154547, 43742157400): `declarationKhbsEntryLengths` high byte 0x33: attempt A ({HOME} + first
character) and C (select all, first character doubled) both left another text, B was skipped. Read: {HOME} does not put the
caret at the start of this editor, and a second typing keeps every key, so only the very first key typed into the freshly
opened editor of a bổ sung round is lost. HTKK 5.8.2 itself does not drop it (static read: frmWinToKhai.winFpSpread_EditModeOn
adds winFpSpread_KeyPress, which only turns Enter into Tab and checks date-type keys; WinDoWorkEvent.KeyPress finds no KeyPress
on Ntnn01TT89Nckt309). Each bổ sung entry (text, number, date text) now first types one space by the value's own keyboard path
and erases it with BACKSPACE; the editor must be empty again; the fallback is one select-all retype. High byte bits: 4 space
lost, 8 space landed and erased, 16 not empty after, 1/2/3 the fallback outcome.

Cohort 9d45beb (Y8 runs 43733503058, 43733506098): shape 23305 again, no 32768: {HOME} and the first character (SendKeys) did
not take. The repair now makes up to three bounded keyboard attempts and records each outcome in the high byte of
`declarationKhbsEntryLengths` (2 bits each: 1 took, 2 still without the first character, 3 other): A {HOME} + SendKeys,
B {HOME} + KEYEVENTF_UNICODE, C select all and type the first character twice then the rest.

Cohort 455ecc7 (Y8 runs 43727202330, 43727204841): shape 23305: the FIRST character was missing and a select-all retype lost
it again. A bổ sung round now repairs only that: with the editor holding the typed text minus its first character, {HOME} and
the first character are typed (same keyboard path), for text, number and date-text entries; 16384/32768 record it. (Importing
the B file instead is not available for Y8: its original import resets the tables, release 238.)

Cohort f3b64d4 (Y8 runs 43705699385, 43705701482): round-1 entry 0 still code 12 with `declarationKhbsEntryShape` 2825 (cell
empty, editor = cell when opened, focus kept, own foreground) and lengths 30 / 34 for 31- / 35-character texts: one character of
the planned text did not land. A bổ sung round now selects with {END}+{HOME} only over a non-empty cell, lets the editor settle
(5 UI turns) before the first key and retypes once over a short result (shape bits 4096/8192 first/last character missing,
16384 retyped, 32768 retype took).

Cohort 1019e5f: `01NTNN-khbs-decrease-M09-2026` matched the whole tree (run 43686715380, retained). The other four:
- Gross-up (run 43686711369): exported and retained; one leaf differed, `PL01_KHBS/.../Muc_3/ct3b` (HTKK 7.778, web 0). HTKK
  computes AA38 over ct10 with two Muc_I.1 rows too; the web was fixed to HTKK and the pins of the gross-up web file and of the
  lần-2 prior (the same file) changed with it.
- Lần 2 (run 43686713666, and the 05/KK lần 2): every result was refused once round 2 clicked the menu a fourth time;
  `menuClickCount` allowed 3 for this mode. It now allows 9 (three menu traversals), as for `gtgt-amendment-khbs-inspect`.
- Y8 part1/part2 (runs 43686717364, 43686719047): round 1 failed at entry 0 (code 12): the B sheet opens with the saved C0
  values and the planned text was typed over a cell that already held it. A bổ sung round now leaves a planned cell that
  already holds its planned value as HTKK loaded it (read only), selects with {END}+{HOME} before typing over any other, and
  resets the combo counter per round.

Cohort 1a6f600 (runs 43676048794, 43676050610, 43676052218, 43676054472, 43676056452): permit written, the seven profile
inputs typed and the original profile Ghi clicked; four cases then never showed a valid result past `original-save-invoking`
(no success message, no HEADER.xml), part1 stopped after `waiting-profile-close-ready`, and none showed the driver's own 400 s
timeout before the probe's 420 s. The logs cannot tell a stalled save from results the reader refused, so the next run reports
`guiReferenceResultReads` (refused reads after a valid one, age of the last write) and, in this mode only, the profile-save
wait every 2 s in `declarationUiWaitSeconds` / `declarationUiVisibleForms` / `declarationUiForegroundKind`.

Cohort cbff9e0 (runs 43681376802-43681386953, and the five 05/KK KHBS cases): about 816 refused reads after the last valid
result in every run. Cause: the reader's `webCaseId` allowlist (registry `resultFields.webCaseId.values`) had none of the ten
KHBS case ids, so every result written after `VerifyDeclarationWebInput` set the case id was refused; the probe kept the
last result from before it (`original-save-invoking` / `success-modal-acknowledged` / `waiting-profile-close-ready`,
whichever read came last). Offline, a result built by the helper itself (mono) right after that step fails exactly on that
line and passes once the ids are listed. The ids are now listed, a test pins the allowlist to every registered case, and
`guiReferenceResultReads` counts refused (`invalidAfterValid`) and absent (`missingAfterValid`) results apart.

What only these runs decide (web predictions in its golden): the text of the row key `ct3_2_ten` (dates dd/MM/yyyy, rates "5"),
`ct04`/`ct05` of amounts ("1.000.000"), ct3b 0 when Muc_I.1 has two rows (gross-up case: 24 late days), negative ct3b −7.200
(decrease case) and 3.311 (lần 2), and the Y8 part II tiểu mục 1052.

## 05/KK-TNCN (L7) and 05/KK-TNCN TT89 (Z8): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-05-KK-TNCN.md, `lib/htkk-kk05-khbs.ts`, hidden behind `KHBS_05KK_*_RELEASED=false`) ports the
KHBS of both menus statically from HTKK 5.8.2: KieuKHBS 3, and both menus are in the menu list of `WinFnProcess.WinLoadFromFile`
and `WinDoWorkEvent.WinDoWorkGetExportSheetXML` that D1 is in, so the KHBS workbook is `KHBS_DIA_BAN_293.xls` / `_309.xls` (same
formulas as D1, AA38 included) and 01/KHBS is written with `KHBS_01_DIA_BAN_xml.xml` (Muc_I.2 with ma_Xa/ten_Xa). The main-sheet
items are static (`CollectionStatic01_1_KHBS`), tiểu mục 1001 for [29] (L7) / [42] (Z8); the 05-1/PBT-KK-TNCN items [10]…[14] are
dynamic (key MST - xã - tỉnh - CQT) and [14] feeds Muc_I.2 (`CollectionDetailSoThuePhaiNopTungTinh_01_KHBS`). Schemas
`KHBS_05_KK_TNCN_TT80_293.xsd` / `KHBS_05_KK_TNCN_TT89_309.xsd`.

`scripts/htkk_kk05_khbs_web_cases.py` holds the pins (sizes and SHA-256 of every staged file, never the files) and per-case
settings of seven cases; `htkk_ntnn_khbs_web_cases.py` merges them, so fetch, publishers and the probe lists check them exactly like
the 01/NTNN cases (`test_kk05_khbs_web_cases.py`). Registered in `htkk-native-cases.json` (adapters `05-kk-tncn-2.9.3-khbs`,
`-khbs-lan2`, `-khbs-pbt`, `05-kk-tncn-tt89-3.0.9-khbs`; HTKK 5.8.2) with `releaseGate: false`.

| Case | Menu | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- | --- |
| `05KK-khbs-increase-Q3-2026` | L7 | original, web | 213 |
| `05KK-khbs-lan2-Q3-2026` | L7 | original, prior (= the case above's web file), web | 161 |
| `05KK-khbs-decrease-Q3-2026` | L7 | original, web | 161 |
| `05KK-TT89-khbs-increase-Q4-2026` | Z8 | original, web | 174 |
| `05KK-PBT-khbs-Q3-2026` | L7 + 05-1/PBT | original, web | 230 |
| `05KK-PBT-nomst-khbs-Q3-2026` | L7 + 05-1/PBT | original, web | 230 |

`05KK-PBT-nomst-khbs-Q3-2026` is the PBT case with the branch's MST (ct08) left empty in both versions (L7 TT80 does not require it;
TT89 Validate_1 does, E_43). Its 01-1/KHBS row key (ct08, ten_xa, ct08b_tinh_ten, ct09_cqt_ten) then starts with an empty part and
is written trimmed, `- Phường Đồ Sơn - Thành phố Hải Phòng - Thuế cơ sở 6 Thành phố Hải Phòng`, and its Muc_I.2 row has an empty
ct3 (MST). Same rounds and KhbsImportTick plan as the PBT case.

Driver: the rounds of the 01/NTNN cases with the plans of `05KK-withheld-Q3-2026` / `05KK-TT89-withheld-Q4-2026` (menu 101 →
101_11 → L7/Z8, quý 3/2026 or quý 4/2026), every round imported. The PBT case ticks 05-1/PBT-KK-TNCN in the period dialog and, after
EACH import (C0 and bổ sung), chooses Thuế tỉnh/CCT and CQT quản lý again with the reviewed combo edits of
`05KK-PBT-two-provinces-Q3-2026` (`HtkkDeclarationCasePlans.KhbsImportTick`; path_15 has no XML leaf, Header B37 would refuse Ghi
and Kết xuất); the tick state is reset in `BeginDeclarationKhbsRound`. Probe: the success
predicate of the 01/NTNN cases (limit 420 s, as for them), with the tick flags for `$HtkkNtnnKhbsTickCases`; raw export retained with inputMode
`khbs-web-xml-import-reexport` or `khbs-web-xml-import-tick-reexport`.

What only these runs decide (web predictions in its golden): hạn nộp quý 30/10/2026 (14 late days, ct3b 4.200 / −4.200 / 2.100)
and Z8 quý 4/2026 30/01/2027 moved to 01/02/2027 (0 days, ct3a_1 still written); the 05-1/PBT hồ sơ group 000101 and its key text;
Muc_I.2 with ct04 = Thuế tỉnh/CCT of the row (path_24, saved by HTKK in its Sections file) and ct3 = the unit's MST; tongCong_7
adding the [14] row; ct3b kept with one Muc_I.2 row.

Cohort 1019e5f (HTKK 5.8.2): `05KK-khbs-increase-Q3-2026` (run 43686728548, 213 leaves), `05KK-khbs-decrease-Q3-2026` (run 43686732231,
161) and `05KK-TT89-khbs-increase-Q4-2026` (run 43686734447, 174) matched the whole tree. `05KK-PBT-khbs-Q3-2026` (run 43686736338)
got through every round, KhbsImportTick included, and differed only in leaves 141/142: HTKK writes Muc_I.2 `ct04_ma`/`ct04_ten`
EMPTY (the web had put the row's Thuế tỉnh/CCT there). htkk_web now writes them empty (its raw export reproduces every leaf);
the pinned web file of the PBT case changed accordingly (7460 bytes, f27e9cf3…b806; leaf target unchanged). `05KK-khbs-lan2-Q3-2026`
(run 43686730343) stopped in round 2 at `declaration-menu-click` (step mask 767, menuClickCount 3, every later result refused, none
missing): the reader caps `menuClickCount` at 3 for this mode while a third round clicks again, the shared lần-2 path of the
01/NTNN lần-2 case.


`05KK-khbs-increase-M03-2026` (observation, adapter `05-kk-tncn-2.9.3-khbs` now also takes month 03/2026): the increase case on L7
kỳ tháng 3/2026 (HTKK takes monthly 05/KK-TNCN until tháng 3/2026), its own period in the contract (`period_of`), plan month
03/2026 (`chkTkhaiThang`, KieuKy 19). Web prediction: hạn 20/04/2026, 207 late days, ct3b 62.100; 213 leaves. htkk_web released
KHBS 05/KK lần 1 without 05-1/PBT for L7 kỳ quý and Z8 only (runs 43686728548, 43686732231, 43686734447); kỳ tháng waits for this case.

## 01/CNKD TT50/2026 (U5 3.1.0): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-01-CNKD.md, `lib/htkk-cnkd01-khbs.ts`, hidden behind `KHBS_01CNKD_*_RELEASED=false`) read the
KHBS of U5 statically from HTKK 5.8.2: Menu.xml has `KieuKHBS=""` (VersionKHBS 3.1.0, sheet KHBS `Active="0"`), MapMCT.xml and
MapMCT_TieuMuc.xml have no U5 map, and `Validate/KHBS_01_CNKD_HKD_TT50_310.xsd` is the same bytes as `01_CNKD_HKD_TT50_310.xsd`
(no `PL01_KHBS`). `frmWinToKhai.LoadButton` shows `btnTongHopKHBS` only for LoaiToKhai B with a non-empty KieuKHBS, and
`frmHTKKPeriod.UpdatePeriodByVerSion` hides `pnVT2_PhuLucKeKhai` for a Bổ sung with an empty KieuKHBS. So the web bổ sung is the
whole declaration with loaiTKhai B and its lần: no 01/KHBS, no 01-1/KHBS, no tiền chậm nộp.

`scripts/htkk_cnkd_khbs_web_cases.py` holds the pins (sizes and SHA-256, never the files) and per-case settings of four cases, with
`khbsParts` empty (the merged contract `htkk_ntnn_khbs_web_cases.py` refuses a KHBS fragment in their B files and expects one in every
other KHBS case; `test_cnkd_khbs_web_cases.py`). Registered in `htkk-native-cases.json` (adapters `01-cnkd-hkd-3.1.0-khbs`,
`-khbs-lan2`, `-khbs-pl01`; HTKK 5.8.2, `summary: false`) with `releaseGate: false`.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `01CNKD-khbs-increase-Q3-2026` (group 01 300tr → 350tr) | original, web | 271 |
| `01CNKD-khbs-decrease-Q3-2026` (group 04 200tr → 150tr) | original, web | 271 |
| `01CNKD-khbs-lan2-Q3-2026` (lần 2 on the increase case, 350tr → 380tr) | original, prior (= the increase web file), web | 271 |
| `01CNKD-PL01-khbs-Q3-2026` (PL 01 NQ 43 on both, unticked group 02 150tr → 160tr) | original, web | 295 |

Driver: the rounds of the other KHBS cases with the plan of `01CNKD-TT50-310-pl01-three-groups-Q3-2026` (menu 101 → 101_37 → U5,
quý 3/2026; with PL 01 for the PL 01 case, without otherwise), schema `Validate/KHBS_01_CNKD_HKD_TT50_310.xsd`, every round imported.
`HtkkDeclarationCasePlans.KhbsSummary` is false for these cases: after the bổ sung input the round goes straight to Ghi (intermediate)
or Kết xuất (last) without clicking anything, and step bit 2048 records that `btnTongHopKHBS` was not shown (the probe expects 2048
instead of 32, `$HtkkNtnnKhbsNoSummaryCases`). In a Bổ sung period dialog the phụ lục list is hidden for U5: `SelectDeclarationAnnexes`
clicks nothing there, sets `declarationAnnexListMask` bit 4096 and leaves the annexes to the saved previous version (the imported
sheets are still checked). The PL 01 case makes the giảm thuế ticks again after EACH import with the reviewed tick plan of the lần
đầu PL 01 case (`KhbsImportTick`; rows 01 and 04 keep 300tr / 200tr in every version).

What only these runs decide: whether HTKK accepts the import of a loaiTKhai B file into the Bổ sung form; whether it writes anything
the web file does not (mục D `soTienChenhLech`, `ct46`); whether the PL 01 bổ sung reopens with the saved PL 01 sheet.

Cohort 9d45beb (HTKK 5.8.2), the four U5 cases: `01CNKD-khbs-increase-Q3-2026` (run 43733536472), `-decrease-` (43733539063) and
`-lan2-` (43733541969) got through every round: HTKK imported the loaiTKhai B files into the Bổ sung form, showed no "Tổng hợp KHBS"
(step bit 2048 set; masks 2583, lần 2 2783), saved the intermediate bổ sung, then stopped at the pinned-schema gate before Kết xuất
(`exportSchemaPinnedVerified` false, `declaration-export-not-matched`): `WinFnProcess.GetToKhaiInfo` sets `ToKhaiInfo.XsdFileName` to
`KHBS_<XsdSchema>_<VersionKBSXML>.xsd` only for LoaiToKhai B with a non-empty KieuKHBS, so for U5 it is the MAIN schema
`01_CNKD_HKD_TT50_310.xsd`. `CnkdKhbsPlan` now pins that path (same SHA-256 as before). `01CNKD-PL01-khbs-Q3-2026` (run 43733544586)
stopped in its bổ sung round at the first giảm thuế tick (`declaration-import-tick-not-matched`, code 7 = tick cell locked, mismatch
16 = AJ291) after the four edits matched: `CnkdHkd01TT50Nckt310.lockUnLockA_TK` sets `AJ.Locked = !(CE > 0)` for every row, and runs
only from `AutoBindData_0` and `ButtonClick_0`. The tick now records `declarationTickLockShape` (1 CE > 0, 2 U > 0, 4 L > 0, 8 ticked,
16 bổ sung round, 128 recorded) so the next run says whether the lock follows a zero CE or a refresh that did not run after the import.

PL 01 refresh (work/cnkd-khbs-4): the "Thêm phụ lục" route cannot re-run `lockUnLockA_TK`: `frmWinSelectPhuLuc.btnDongY_Click` calls
`ProcessSheet` (hence `AutoBindData_<index>`) only for annex sheets newly ticked there, never `AutoBindData_0`. The other caller is
`ButtonClick_0`, reached through `frmWinToKhai.winFpSpread_ButtonClicked` for a click on any button or checkbox cell of sheet 0; it
runs `lockUnLockA_TK` first. So when a tick cell is locked in a bổ sung round with CE > 0 (lock shape bits 1 and 16), the driver
makes ONE original SPACE on `AJ341`, the giảm thuế checkbox of the empty TMĐT row (`HtkkDeclarationCasePlans.KhbsTickRefresh`), only if
it is an unlocked, unticked checkbox; `ButtonClick_0` then clears and locks it again (its CE is 0; not table_1, so no
`daySangPLGiamThue`). The tick is retried once; `declarationTickRefreshMask` records each step (1 attempted, 2 checkbox, 4 unlocked,
8 unticked, 16 SPACE sent, 32 refresh cell unticked afterwards, 64 target unlocked afterwards, 128 original message, 256 recorded).
Cohort c741595 (HTKK 5.8.2): with the main-schema pin, `01CNKD-khbs-increase-Q3-2026` (run 43742193235),
`01CNKD-khbs-decrease-Q3-2026` (43742195682) and `01CNKD-khbs-lan2-Q3-2026` (43742197893) matched the whole tree (271 leaves); htkk_web
keeps the raw exports byte-identical (tests/fixtures/htkk-cnkd-khbs-native-reexport) and released U5 KHBS lần 1 and lần 2+. In those
runs the Bổ sung period dialog showed its phụ lục list (annex list mask 0, the case's annex ticked like round 0), so the static
reading of `UpdatePeriodByVerSion` (list hidden) did not hold; the 4096 branch never ran.
`01CNKD-PL01-khbs-Q3-2026` (run 43742200645) stopped again at AJ291 with `declarationTickLockShape` 151 (CE, U, L > 0, unticked,
bổ sung round): the lock is stale, set by `lockUnLockA_TK` when the sheet was bound before the import, and nothing re-runs it after
the import. In HTKK it runs only from `AutoBindData_0` (`WinSpreadProcess.ProcessSheet`: sheet load, the "Đồng ý" of
`frmWinSelectPhuLuc` behind btnThemPhuLuc, `frmWinToKhai.AddFullPLImportXML`) and `ButtonClick_0`. A candidate original route is the
"Thêm phụ lục" dialog after the import (not tried; the case stays an observation case and the web keeps PL 01 bổ sung hidden).

Run 43758208221 (PL 01 with the refresh): `declarationTickRefreshMask` 265 = attempted, AJ341 unticked, but AJ341 was neither a
checkbox nor unlocked: the TMĐT table moves down with the rows of table_1 (three rows here), so a fixed address misses it. The refresh
cell is now found by scanning column AJ below the target for the first visible, unlocked, unticked CheckBoxCellType whose row has
CE <= 0 and is not a planned cell (bit 512; `declarationTickRefreshRowOffset` = its row minus the target row). If none is found, or the
target stays locked (bit 64 clear), PL 01 bổ sung stays with HTKK (web flag false, the app already refuses it).

Run 43765180283 (PL 01 with the scan, builder 876871a): `declarationTickRefreshMask` 257 = attempted and recorded only, row offset 0:
no visible, unlocked, unticked giảm thuế checkbox with CE <= 0 below the target, so nothing was pressed; the target stayed locked
(lock shape 151, code 7). Every AJ of table_1 carries the stale lock and the other tables' rows are locked by `lockUnLockA_TK` too (no
TMĐT / LPS activity in the case header). The remaining checkboxes of sheet 0 are declaration data (header B_26…B_35, locked in a bổ sung
by `AutoBindData_0`; trụ sở chính G_260), and pressing one would change the declaration. Conclusion: with the original import followed by
original ticks, HTKK 5.8.2 gives no original action that re-runs `lockUnLockA_TK` for sheet 0 in a U5 bổ sung round, so this case
cannot reach Kết xuất. `01CNKD-PL01-khbs-Q3-2026` stays registered as a non-gating observation case; htkk_web keeps
`KHBS_01CNKD_PL01_RELEASED` false and refuses a 01/CNKD bổ sung with a phụ lục giảm thuế ("Trường hợp này lập bằng HTKK.").

Re-check for HTKK 5.8.4 and 5.8.5 (work/w1, static, nothing dispatched): `CnkdHkd01TT50Nckt310.lockUnLockA_TK`, `AutoBindData_0` and
`ButtonClick_0` have the same IL bodies in the 5.8.2, 5.8.4 and 5.8.5 Business.dll, and their only callers of `lockUnLockA_TK` are still
`AutoBindData_0` and `ButtonClick_0`. The "Thêm phụ lục" route (`frmWinSelectPhuLuc.btnDongY_Click`) changed in 5.8.4 (a Z5-only 0716
check before the loop), but its sheet loop still starts at index 1: it calls `GetHTKKSheetInfo`, `WinSpreadProcess.ProcessSheet` and
`WinDoWorkEvent.RefreshSheet` (`Refresh_<index>`) only for annex sheets newly ticked there, never for sheet 0, so it cannot run
`AutoBindData_0` and cannot clear the stale AJ lock; `ProcessSheet` and `AddFullPLImportXML` are byte-identical in the three releases.
The case therefore stays unreachable on 5.8.2, 5.8.4 and 5.8.5 with original actions; `KHBS_01CNKD_PL01_RELEASED` stays false.

### `01CNKD-khbs-increase-M10-2026` and `01CNKD-PL03-khbs-Q3-2026` (W5, HTKK 5.8.2, not yet run)

htkk_web gates `KHBS_01CNKD_MONTHLY_RELEASED` and `KHBS_01CNKD_PL03_RELEASED` (off). Menu.xml U5 has one KieuKy 21 entry (tháng, quý,
lần phát sinh), KieuKHBS "" and VersionKHBS 3.1.0 for every kỳ, so the kỳ tháng bổ sung is the same whole 3.1.0 B file; the case
runs on adapter `01-cnkd-hkd-3.1.0-khbs` (periods now quý 3/2026 and tháng 10/2026; per-case `period` in
`htkk_cnkd_khbs_web_cases.py`) with ô [02] tháng ticked (E_29). PL 03 of NQ 43/2026/QH16 on both versions runs on the new adapter
`01-cnkd-hkd-3.1.0-khbs-pl03` (tick): after each import `KhbsImportTick` repeats the L291 edit of the lần đầu PL 03 case so that
capNhatToKhai writes the thuế bù CF again (`CnkdKhbsPlan`: sheet 01-5 "PL 03 43/2026/QH16", web B 281 + 4 leaves).

### `01CNKD-annex13-khbs-Q3-2026`: the phụ lục giảm thuế GTGT on both versions (adapter `01-cnkd-hkd-3.1.0-khbs-annex13`, HTKK 5.8.2)

htkk_web gate `KHBS_01CNKD_ANNEX13_RELEASED` (off). The annex (Menu sheet 01-3 "PL 142/2024/QH15-174/2024/QH15-204/2025/QH15", XML
`PLuc/PL_NQ142_GTGT`) is ticked in every round's period dialog and imported with the file; unlike PL 01 its rows are typed in the
annex itself, not pushed by sheet-0 ticks, so the stale lock above does not apply and the rounds are the plain import. U5 has no
01/KHBS, so the B file is the whole declaration again with the annex. Lần đầu: the plain cases' rows plus an 8% purchase and a mục I
sale of group 01 (300tr, reduction 600.000). Bổ sung: group 01 and the annex sale 300tr → 350tr. Web leaf target 290. No 3.1.0 lần đầu
with this annex has run natively yet, so the case decides both the import and the bổ sung.

Run 46309326942 (builder 8dbed56, web 79e930be, HTKK 5.8.2): every round ran (step mask 3607: no "Tổng hợp KHBS", 2048), the
Bổ sung period dialog showed its list and the annex was ticked (annex list mask 0, one selected), the B file imported, then
`declaration-export-not-matched` with tree mask 32 and kind 3 at web element 2 (`HSoKhaiThue` child count). The retained export
has NO `PLuc`: the 19 annex leaves are missing, every other leaf matches the web file. `WinDoWorkExportXML` writes an annex only
when `SheetInfos[i]` exists and `WinSettings.DicSheet` has its SheetName, and removes an empty PLuc; which of these failed is not
in the result. `declarationKhbsAnnexStateMask` (after each bổ sung round's input: DicSheet readable 2, has the annex 4, value 1 / 2
8 / 16, SheetInfos entry 32, CoDuLieu 64, spread sheet 128, visible 256, read failed 512) tells it on the next run. The web file
is unchanged and `KHBS_01CNKD_ANNEX13_RELEASED` stays false.

## 02/QTT-TNCN TT80 (B8 2.7.3): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-02-QTT-TNCN.md, `lib/htkk-qtt02-khbs.ts`, hidden behind `KHBS_02QTT_RELEASED=false`) read the KHBS of
B8 statically from HTKK 5.8.2: Menu.xml has `KieuKHBS="3"` (VersionKHBS 2.7.3, sheets 02, 02-1, 01-KHBS, 01-1-KHBS), so
`btnTongHopKHBS` is shown for a bổ sung; B8 is in neither menu list of `WinFnProcess.WinLoadFromFile` /
`WinDoWorkEvent.WinDoWorkGetExportSheetXML`, so the workbook is `KHBS_TT80_273.xls` (D1 formulas) and the fragments use
`KHBS_01_TT80_xml.xml` / `KHBS_01_1_TT80_xml.xml`; schema `Validate/KHBS_02_QTT_TNCN_TT80_273.xsd` (b534fbed…7529). MapMCT: 29 static
items [20]…[48]; `CollectionStatic01_1_KHBS` writes NopThua into CE, so ct7 is −ct06 for [34], [36], [40], [41], [43]; [45] has
LoaiThue 2 (Muc_III); tiểu mục 1001. `GetHanNopToKhai` KieuKy Y over a whole year: the last day of the third month after the year
(năm 2025 → 31/03/2026), so 227 late days to the fixed ngày lập 13/11/2026.

`scripts/htkk_qtt02_khbs_web_cases.py` holds the pins (sizes and SHA-256, never the files) and per-case settings of four cases, merged
into `htkk_ntnn_khbs_web_cases.py` (annexParts `PLuc_02_1_BK_QTT_TNCN` before the two fragments; `test_qtt02_khbs_web_cases.py`).
Registered in `htkk-native-cases.json` (adapters `02-qtt-tncn-2.7.3-khbs`, `-khbs-lan2`; HTKK 5.8.2) with `releaseGate: false`.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `02QTT-khbs-increase-Y2025` ([21] 300tr → 330tr; [32] +3tr) | original, web | 326 |
| `02QTT-khbs-lan2-Y2025` (lần 2 on the increase case, [21] 340tr) | original, prior (= the increase web file), web | 326 |
| `02QTT-khbs-decrease-Y2025` ([34] 4tr → 5tr; ct7 −1tr) | original, web | 300 |
| `02QTT-khbs-refund-Y2025` (hoàn qua chuyển khoản on both: [34] 20tr → 22tr, [46] 16,12tr; Muc_III +2tr) | original, web | 326 |

Driver: the rounds of the other KHBS cases with the plan of `02QTT-dependants-Y2025` (menu 101 → 101_11 → B8, năm 2025, KieuKy 12,
annex 02-1; `cmdImportXML_Click` adds every B8 annex), KHBS schema above, every round imported, "Tổng hợp KHBS" in each bổ sung
round (no driver change). Năm 2025 only: the period dialog opens on Now.Year − 1, and HTKK refuses đến tháng 12/2026 before
01/12/2026. What only these runs decide (web predictions in its golden): hạn nộp 31/03/2026 and 227 days; the sign of ct7 for the
NopThua items; [45] in Muc_III with tongCong_9; negative ct3b; the [33] caption with its double space; whether the Bổ sung period
dialog shows the B8 annex list (handled by `SelectReviewedVisibleAnnexList` as in the năm 2026 cases).

Cohort e0ad917 (web 54ebb413; runs 43776168729 increase, 43776171044 lần 2, 43776173361 decrease, 43776176073 refund): every
round ran (step masks 1591 / 1791, round 1 / 2, import and summary acknowledged, export written and the KHBS schema pin held),
then `declaration-export-not-matched` with the same shape in all four: tree mask 48 (PLuc + structure), 202 compared leaves, four
text differences at web element ordinals 159, 160, 235, 236 = `kyKKhaiTuNgay` / `kyKKhaiDenNgay` of the two fragment Headers
(native text 10 characters, web empty). `WinDoWorkEvent.xmlExportTTinChungKHBS` writes `GetNgayDauKyKeKhai` /
`GetNgayCuoiKyKeKhai` as dd/MM/yyyy when TTinChung leaves them empty (KieuKy Y: 01/01/2025, 31/12/2025); htkk_web now writes them
(pins re-made, leaf targets unchanged). 202 leaves = the web count minus `DSachHSo` (BKeHSo + TongCong, 70 / 44 leaves): its child
count differs, i.e. HTKK writes another hồ sơ group (presumably 02-1/BK-QTT-TNCN). Retention was refused (`XML_PRIVACY`, native
leaf 206 = the first `ten_HSo`, a text outside the inputs), so no raw export exists yet. These cases now also accept the public B8
catalogue texts (`CATALOGUE_TEXTS`: sheet names, the 02-1 captions with and without "[nn] - ") and, on the 01-1/KHBS row key
leaf only, ' - '-joined keys of input pieces (`catalogue_texts`), so the next run retains the export and the web port follows HTKK.

Cohort fc800a2 (web b13c8cd9; runs 43790973810, 43790976608, 43790979591, 43790982675): the four fragment Header dates now match
(no text difference left); the only difference is the child count of `PL01_1_KHBS/Muc_A/DSachHSo` (web element 249, kind 3, 202
leaves). Retention stopped again (`XML_PRIVACY`), now at native leaf 209: the catalogue `ten_HSo` of leaf 206 passed, and leaf 209
is `ct3_ma` of the first row of the FIRST hồ sơ group. A main-sheet row would carry an input text ("[20]"…), so the first group is
the 02-1/BK-QTT-TNCN one and its rows name the 02-1 items. `CATALOGUE_TEXTS` now also holds the MapMCT codes [14]…[17].

Cohort aaf853d (web b0371ca1; runs 43818257270, 43818260608, 43818263782, 43818267354): retention passed for all four (output branches
`declaration-web-native-qtt02-khbs-*-y2025-output-htkk582`, `allTaxValuesMatched` false, mask 48, 202 leaves as before). The raw
exports show the second `DSachHSo` group: `001201` "02-1/BK-QTT-TNCN", one row per 02-1 row for [16] then for [17] although the table
is unchanged (key "họ tên -  - số giấy tờ", ct04 = ct05 = the month, ct06/ct7 0), none for [14]/[15]. htkk_web 94d441ce writes it and
reproduces every leaf of the four exports (kept byte-identical there); every other prediction (hạn 31/03/2026, 227 days, NopThua
signs, Muc_III, negative ct3b) held. New pins; leaf targets 326 / 300 (plans 330 / 304).

## 05/QTT-TNCN TT80 (B9 2.9.3): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-05-QTT-TNCN.md, `lib/htkk-qtt05-khbs.ts`, hidden behind `KHBS_05QTT_RELEASED=false`) read the KHBS of
B9 statically from HTKK 5.8.2: Menu.xml `KieuKHBS="3"` (VersionKHBS 2.9.3; sheets 05 0004, 05-1 000401, 05-2 000402, 05-3 000403), B9
in neither KHBS menu list, so `KHBS_TT80_293.xls` (D1 formulas) and the generic TT80 templates; schema
`Validate/KHBS_05_QTT_TNCN_TT80_293.xsd` (8f885a0f…931d, on TKhaiThue_DBHC.xsd). Every MapMCT B9 item is static: 26 of the tờ khai, the
totals of 05-1 (SheetIndex 1) and of 05-2 (SheetIndex 2), each sheet one hồ sơ group when it has rows; only [40] (LoaiThue 0) and [41]
(LoaiThue 0, NopThua 1) carry ct7; tiểu mục 1001; hạn 31/03/2026, 227 days to 13/11/2026.

`scripts/htkk_qtt05_khbs_web_cases.py` holds the pins and per-case settings of three cases (annexParts 05-1, 05-3 before the fragments),
merged into `htkk_ntnn_khbs_web_cases.py` (`test_qtt05_khbs_web_cases.py`). Learning from B8, the public B9 catalogue texts (sheet names
and captions of Menu.xml, MapMCT SheetNames, the codes of the annex totals, every MapMCT B9 caption) are in `CATALOGUE_TEXTS` from the
first run, so a differing export is retained. Registered in `htkk-native-cases.json` (adapters `05-qtt-tncn-2.9.3-khbs`, `-khbs-lan2`;
HTKK 5.8.2) with `releaseGate: false`.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `05QTT-khbs-increase-Y2025` (05-1 row A income 300tr → 330tr; [41] −3tr, ct7 +3tr) | original, web | 393 |
| `05QTT-khbs-lan2-Y2025` (lần 2 on the increase case, 350tr) | original, prior (= the increase web file), web | 393 |
| `05QTT-khbs-decrease-Y2025` (05-1 row A tax withheld 12tr → 13tr; ct7 −1tr) | original, web | 341 |

Driver: the rounds of the other KHBS cases with the plan of `05QTT-two-employees-Y2025` (menu 101 → 101_11 → B9, năm 2025, KieuKy 12,
annexes 05-1, 05-3; `cmdImportXML_Click` adds every B9 annex), KHBS schema above, every round imported, "Tổng hợp KHBS" in each bổ sung
round; no driver change. What only these runs decide: whether HTKK writes only the changed rows of the 05-1 totals (B8 wrote unchanged
dynamic rows of its annex), the ten_HSo of the 05-1 group ("05-1/BK-TNCN"), the 0016 checks of a B9 bổ sung after the import, and the
annex list of the Bổ sung period dialog.

Cohort 5cf04ba (web cccb59f8; runs 43845164240, 43845168874, 43845173606): every round ran (step masks 1591 / 1791, the Bổ sung period
dialog showed no annex list: `declarationAnnexListMask` 0), and the three exports were retained (`allTaxValuesMatched` false, mask 48,
63 leaves: the walk stopped at the child count of `HSoKhaiThue/PLuc`). The only difference: HTKK wrote `PLuc_05_2_BK_QTT` as its default
sheet (one empty row, totals 0) into every bổ sung although neither version had 05-2 (the lần đầu export of the same C0 had none).
htkk_web 2d7ead18 writes every bảng kê into a B9 bổ sung and reproduces every leaf of the three exports. The contract now separates the
lần đầu annexes (`originalAnnexParts`: 05-1, 05-3) from those of a B file (05-1, 05-2, 05-3); new pins, leaf targets 393 / 341
(plans 397 / 345). The KHBS groups (0004, 000401 "05-1/BK-TNCN", changed totals only), ct7 of [41], 227 days and ct3b held.

### W8: 05/QTT-TNCN and 02/QTT-TNCN bổ sung with people changed (observation cases, flags off in htkk_web)

htkk_web keeps every W8 widening behind its own flag in `lib/launch-hidden.ts`, all false: `KHBS_05QTT_PEOPLE_RELEASED`,
`KHBS_05QTT_DEPENDANTS_RELEASED`, `KHBS_05QTT_ANNEX_SET_RELEASED`, `KHBS_05QTT_HEADER_RELEASED`, `KHBS_02QTT_DEPENDANTS_RELEASED`,
`KHBS_02QTT_ANNEX_SET_RELEASED`, `KHBS_02QTT_HEADER_RELEASED`. The producers make these files with `unreleasedScope`; the released
files and goldens are unchanged. Static reading (HTKK 5.8.2 and 5.8.5, same IL modulo compiler names): `TongHopKhbsMoi` calls
`CollectionDynamic01_1_KHBS` only for MapMCT items with `Dynamic="1"`. B9 has none, so a person added, removed or renamed shows only
in the static totals (no row key); B8 has [14]…[17] of 02-1 (key `ct10###ct11###ct13`), written in two passes (current rows against
the first previous row of the key or "", then previous rows whose key has no row yet against the only current row or "").

| Case | Files | Web leaf target |
| --- | --- | --- |
| `05QTT-khbs-add-employee-Y2025` (employee C added, CCCD, not ủy quyền: no 1001, ct3a empty) | original, web | 471 |
| `05QTT-khbs-remove-employee-Y2025` (employee B removed) | original, web | 328 |
| `05QTT-khbs-replace-employee-Y2025` (B replaced by C) | original, web | 406 |
| `05QTT-khbs-authorise-Y2025` (A no longer ủy quyền: [35], 1001 +8.120.000) | original, web | 341 |
| `05QTT-khbs-lan2-add-employee-Y2025` (lần 2 on the increase case, C added) | original, prior (= the increase web file), web | 471 |
| `05QTT-khbs-dependants-Y2025` (dependant C of A added on 05-3) | original, web | 380 |
| `05QTT-khbs-add-annex-05-2-Y2025` (05-2 added with D: hồ sơ 000402) | original, web | 393 |
| `05QTT-khbs-header-Y2025` (Header [04] ticked, A 330tr) | original, web | 393 |
| `02QTT-khbs-add-dependant-Y2025` (dependant C added: [14]…[17] of C against "") | original, web | 427 |
| `02QTT-khbs-remove-dependant-Y2025` (dependant B removed: pass 2) | original, web | 355 |
| `02QTT-khbs-add-annex-Y2025` (lần đầu without 02-1) | original (no 02-1), web | 391 |
| `02QTT-khbs-remove-annex-Y2025` (02-1 removed: written as HTKK's default sheet) | original, web | 381 |
| `02QTT-khbs-header-Y2025` (tenTCCT, dchiTCCT written, [21] 330tr) | original, web | 326 |

Same driver and plans as the released cases (`Qtt05KhbsPlan`, `Qtt02KhbsPlan`, leaf counts in `Qtt05KhbsLeaves` / `Qtt02KhbsLeaves`).
What only these runs decide: that a B9 bổ sung lists no row per person; Muc_I.1 of a B9 bổ sung without a 1001 change; whether HTKK
keeps the Header of the imported bổ sung; the ct04 / ct05 texts HTKK writes for a new or removed dependant ([14] dd/MM/yyyy, months
MM/yyyy, "" on the missing side); and whether a B8 bổ sung without 02-1 carries the default 02-1 sheet (web assumption, as B9 05-2).

Release 46693777660 (web 13cb8256, collector 46700284646): the eight 05/QTT cases and `02QTT-khbs-add-annex-Y2025`,
`02QTT-khbs-header-Y2025` matched; `02QTT-khbs-add-dependant-Y2025` matched earlier in run 46686453393 (web 1e50af06, same input;
run 46699842347 stopped at readiness). `02QTT-khbs-remove-dependant-Y2025` (run 46699846208) and `02QTT-khbs-remove-annex-Y2025`
(46699854622) differed only in ct04 of [16] / [17] on pass-2 rows: HTKK keeps the previous month without "/" ("012025"). The
default 02-1 sheet was right. htkk_web cecf5d40 writes it so; the two cases have new web pins and wait for a re-run.

## 03/TNDN TT80 (N8 2.9.4): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-03-TNDN.md, `lib/htkk-tndn03-khbs.ts`, hidden behind `KHBS_03TNDN_RELEASED` / `_LATER_RELEASED` = false)
read the KHBS of N8 statically from HTKK 5.8.2: Menu.xml `KieuKHBS="3"`, VersionKHBS 2.9.4, tờ khai MaHoSo 0066; N8 is in the DIA_BAN
menu list of `WinFnProcess.WinLoadFromFile` / `WinDoWorkEvent.WinDoWorkGetExportSheetXML` (as D1, L7), so the workbook is
`KHBS_DIA_BAN_294.xls` (D1 formulas) and 01/KHBS uses `KHBS_01_DIA_BAN_xml.xml`; schema `Validate/KHBS_03_TNDN_TT80_294.xsd` (42f72f6a…8ba2).
MapMCT: 71 static tờ khai items, only the nine `E1_PN`/`E2_PN`/`E5_PN` items (NghiaVuThue/CtE*/tieuMuc*) have LoaiThue 0 (tiểu mục
1052/1056/1057/1099/1053), no NopThua, no item on 03-1A/1B/1C/03-2/03-5. `GetHanNopToKhai` has an N8 branch (T5,Y4,C6,C7,N8,H4; MaQuyetToan
01/04): the quarter after the one holding DenNgay, its last day: năm 2025 → 31/03/2026, 227 late days to 13/11/2026.

`scripts/htkk_tndn03_khbs_web_cases.py` holds the pins (sizes and SHA-256, never the files), per-case settings (annexParts
`PLuc_03_1A_TNDN`, import) and, from the start, the public N8 catalogue texts (`CATALOGUE_TEXTS`: Menu sheet names, every MapMCT N8 code
and caption with and without its "[nn] - " prefix, DM_MaTM names of the tờ khai tiểu mục), merged into `htkk_ntnn_khbs_web_cases.py`
(`test_tndn03_khbs_web_cases.py`). Registered with adapters `03-tndn-2.9.4-khbs`, `-khbs-lan2` (HTKK 5.8.2), `releaseGate: false`.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `03TNDN-khbs-increase-Y2025` ([B2] 25tr → 35tr, [B14] = [C7] 1,2 tỷ → 1,21 tỷ; 1052 +2tr) | original, web | 421 |
| `03TNDN-khbs-lan2-Y2025` (lần 2 on the increase case, 1052 +1tr) | original, prior (= the increase web file), web | 421 |
| `03TNDN-khbs-decrease-Y2025` (1052 −2tr, ct3b −136.200) | original, web | 421 |
| `03TNDN-khbs-rate15-Y2025` (C7 15% on both, 1052 +1,5tr) | original, web | 421 |

Driver: the rounds of the other KHBS cases with the plan of `03TNDN-profit20-Y2025` (menu 101 → 101_2 → N8, năm 2025, KieuKy 11, 03-1A
chosen in the period dialog), KHBS schema above, every round imported, "Tổng hợp KHBS" in each bổ sung round (no driver change). What only
these runs decide (web predictions in its golden): the row set of 01-1/KHBS (computed items B1, B13, C4, C6, H1, I included), ct3_ma
"E1_PN" with the "1052 - " caption, ct7 0 for items without LoaiThue, no 03-1A hồ sơ group in `DSachHSo`, hạn 31/03/2026.

Cohort for web 6c7096f01 / builder c8f0bfe: `03TNDN-khbs-increase-Y2025`, `-decrease-` and `-lan2-` matched the whole tree.
`03TNDN-khbs-rate15-Y2025` (run 43871378439) stopped at `declaration-export-not-matched`, tree mask 16 (PLuc text only), one text
mismatch at element ordinal 374 = `ct3_ten` of the C9 row (text shape 360: native 90 characters, neither a prefix of the other);
retention was refused (`XML_PRIVACY`, first ct3_ten path, text-other). MapMCT has "(C9 =(C7 x 20%) + (C8 x C8a))" while the tờ khai
cell C70 is ="…(C9 =(C7 x "&R66&"%) + (C8 x C8a))": htkk_web now writes the C9 caption with the case's rate (15%), the rate15 web pin
changed (11201 bytes, 918e23b7…1036), and `CATALOGUE_TEXTS` takes the C9 caption for 15/17/20% (space or line break) so the next
export is retained even if that reading is wrong.

## 03/NTNN (J1 3.0.8): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (docs/KE-KHAI-BO-SUNG-03-NTNN.md, `lib/htkk-ntnn01-khbs.ts` with `data/htkk-03-ntnn-khbs-rules.json`, hidden behind
`KHBS_03NTNN_RELEASED` / `KHBS_03NTNN_LATER_RELEASED` = false) reads the KHBS of J1 statically: Menu.xml `KieuKHBS="3"`, VersionKHBS 3.0.8,
tờ khai MaHoSo 0046, the generic workbook `KHBS_TT80_308.xls` (the formulas of the I9 `KHBS_TT80_251.xls`), the I9/Y8 output templates
and schema `Validate/KHBS_03_NTNN_TT80_308.xsd` (c99ad92b…7272). MapMCT J1: four DYNAMIC items of ThueNTNN, (8) ThueTNDN/ct8, (9) the
rate ThueTNDN/ct9, (10) ThueTNDN/ct10, (11) ThueTNDN/ct11 (LoaiThue 0), key TCTPath ct1a…ct5, ct7; MapMCT_TieuMuc gives (11) tiểu mục
1052. The J1 entries were read from the 5.8.1 payload (J1 is class (a) in HTKK-5.8.2-IMPACT.md and HTKK-5.8.3-IMPACT.md); these runs
also check that they hold on 5.8.2. Kỳ 09/2026: hạn 20/10/2026, 24 late days to 13/11/2026.

`scripts/htkk_ntnn03_khbs_web_cases.py` holds the pins (sizes and SHA-256, never the files), per-case settings (no annex,
`khbs-web-xml-import-tick-reexport`) and the public J1 catalogue texts (`CATALOGUE_TEXTS`), merged into `htkk_ntnn_khbs_web_cases.py`
(`test_ntnn03_khbs_web_cases.py`). Registered with adapters `03-ntnn-tt80-3.0.8-khbs`, `-khbs-lan2` (HTKK 5.8.2, `tick`), `releaseGate: false`.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `03NTNN-khbs-increase-M09-2026` (row A (6), (8) 800tr → 900tr at 5%: (8), (11); 1052 +5tr, ct3b 36.000) | original, web | 168 |
| `03NTNN-khbs-lan2-M09-2026` (lần 2 on the increase case: row A (8) → 1 tỷ; 1052 +5tr, ct3b 36.000) | original, prior (= the increase web file), web | 168 |
| `03NTNN-khbs-decrease-M09-2026` (row B (10) 1tr miễn giảm: (10), (11); 1052 −1tr, ct3b −7.200) | original, web | 168 |

Driver: the rounds of the I9 cases with the plan of `03NTNN-no-rate-M10-2026` for tháng 09/2026 (menu 101 → 101_8 → J1, KieuKy 18, no
annex), KHBS schema above, "Tổng hợp KHBS" in each bổ sung round. Ntnn03TT80Nckt308.FinishImportXML (0x6001937) clears every imported rate
[9] (BU := getThuSuatByMa(CR, "DC_97") = ""), so after EVERY import (C0, the intermediate lần 1 of the lần-2 case, the last round)
`HtkkDeclarationCasePlans.KhbsImportTick` types the rates of the files again through the original editor: `number|BU34|5`,
`number|BU35|2` (`$HtkkNtnnKhbsTickCases`; method pins `HtkkOracleBaseline.Ntnn03KhbsRateMethodPins`, the HTKK.exe editor path only:
the same bodies as the gtgt04tt89 pins; the J1 business methods are not pinned, no payload of 5.8.2 was on the review machine). No other
driver change. What only these runs decide (web predictions in its golden): the J1 MapMCT/MapMCT_TieuMuc of 5.8.2, the text of
`ct3_2_ten` with the empty ct3 / ct7 parts, `ct9` of a typed rate ("5.00" in the web file), no (9) row when the rate is typed again
equal, and the J1 tiền chậm nộp.

## 01/TCKT TT89/2026 3.1.0 (Y7 on HTKK 5.8.2): mode `declaration-amendment-khbs-inspect` (observation cases)

htkk_web (`lib/htkk-tckt01-khbs.ts`, docs/NGHIEP-VU-HKD.md "Kê khai bổ sung 01/TCKT 3.1.0", hidden behind `KHBS_01TCKT_TT89_RELEASED` /
`_LATER_RELEASED` = false) reads Y7 from the HTKK 5.8.2 Menu.xml (f26c2ea2…): `KieuKHBS="3"`, VersionXML and VersionKHBS 3.1.0, sheets
01-KHBS and 01-1/KHBS. So unlike U5 (KieuKHBS "") the bổ sung carries 01/KHBS and 01-1/KHBS, the rounds run "Tổng hợp KHBS" and the B file
is checked against `Validate/KHBS_01_TCKT_TT89_310.xsd` (52067 bytes, 4631d4c3…5020: the 3.1.0 tree plus PL01_KHBS / PL01_1_KHBS; the web
rebuilt it from the 5.8.2 main schema and the 5.8.1 KHBS block and checked it against the SHA-256 of the 5.8.2 payload and the MsiFileHash
entry). KHBS workbook `KHBS_TT80_310.xls` (same bytes as the 5.8.1 `KHBS_TT80_309.xls`, formulas of the 5.8.2 `KHBS_TT80_309.xls`), templates
`KHBS_01_TT80_xml.xml` / `KHBS_01_1_TT80_xml.xml`. The MapMCT / MapMCT_TieuMuc / DM_MaTM the web read are the 5.8.1 files (the 5.8.2 ones
were not available to it): main items [07] [08] [09] [11] [12] [13] static (tiểu mục [09] 1003, [12] 1701, [13] 1014), 01/BK-KTHTKD items
[04]…[09] dynamic keyed ct04 - ct05 - ct06_ten, 02/BK-KTBĐS items [05]…[12] keyed ct05 - ct06.

`scripts/htkk_tckt01_khbs_web_cases.py` holds the pins (sizes and SHA-256, never the files), per-case settings (annexParts
`PLuc_HKD_CNKD` / `PLuc_CANHAN_TTS`, import), the public Y7 catalogue texts (`CATALOGUE_TEXTS`: sheet names and MaHoSo, every MapMCT Y7 code
and caption with and without its "[nn] - " prefix, the DM_MaTM names of 1003 / 1701 / 1014) and `exportDates` (TKhaiThue/ngayKy is the
export day for Y7, as in the lần đầu cases), merged into `htkk_ntnn_khbs_web_cases.py` (`compare_tree` now passes a case's exportDates;
`test_tckt01_khbs_web_cases.py`). Registered with adapters `01-tckt-tt89-3.1.0-khbs-bk1`, `-khbs-bk1-lan2`, `-khbs-bk2` (HTKK 5.8.2),
`releaseGate: false`.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `01TCKT-310-khbs-hop-tac-kd-Q4-2026` (01/BK-KTHTKD quý 4/2026, row A 300tr → 350tr; 1003 +1tr) | original, web | 224 |
| `01TCKT-310-khbs-lan2-hop-tac-kd-Q4-2026` (lần 2 on the case above, 350tr → 380tr; 1003 +600.000) | original, prior (= the case above's web file), web | 224 |
| `01TCKT-310-khbs-decrease-hop-tac-kd-Q4-2026` (row B [08] 110tr → 100tr; 1003 −100.000) | original, web | 198 |
| `01TCKT-310-khbs-bds-M10-2026` (02/BK-KTBĐS tháng 10/2026, lessor A [08] +20tr; 1701 +1tr, 1014 +1tr) | original, web | 242 |

Driver: the rounds of the other KHBS cases with the plans of `01TCKT-310-hop-tac-kd-two-individuals-Q4-2026` (menu 101 → 101_37 → Y7, quý
4/2026, 01/BK-KTHTKD) and `01TCKT-310-bds-three-lessors-M10-2026` (tháng 10/2026, 02/BK-KTBĐS; tỉnh/xã panel of the period dialog), KHBS
schema above, every round imported (both bảng kê import with every leaf, runs 44044889464, 44044893474), 0699 closed as for the lần đầu
cases, "Tổng hợp KHBS" in each bổ sung round (no driver change; `Tckt01KhbsPlan`). Ngày lập 13/11/2026 is before both hạn nộp (quý 4/2026
01/02/2027, tháng 10/2026 20/11/2026): ct3a_1 written, 0 days, ct3b 0. What only these runs decide (web predictions in its golden): whether
the 5.8.2 MapMCT adds Y7 3.1.0 items (ct09a / ct12a, PL 01-3) to 01-1/KHBS; the static ct3_ten with its "[07] - " prefix (CollectionStatic
adds " - Tiểu mục" only with a TCTPath); the row key texts (the nhóm ngành name with its double space); the hồ sơ groups 0252 "01/TCKT",
025201 "01/BK-KTHTKD", 025202 "02/BK-KTBĐS"; tiểu mục 1003 / 1701 / 1014 and their names.

Cohort for web 97b0d3326 / builder 8234ee8 (run 44101960535 for `03NTNN-khbs-increase-M09-2026`; the other two the same): every round
passed (rates typed, Tổng hợp KHBS, export, KHBS schema), but `declaration-export-not-matched`: tree mask 16 (PLuc text only), two text
mismatches, codes 19354 / 20754 = ordinals 193 and 207 of the web file, kind 5 (leaf text), native class 4 = the two `ct3_2_ten` keys of
01-1/KHBS; first text shape 525 = native length 131 and a proper prefix of the 132-character web key. The J1 key ends with ct7 (ngày
thanh toán, empty here), so the ' - '-joined key ends in " - "; HTKK writes it with that trailing space removed ("… - 15/08/2026 -").
Retention was refused (`XML_PRIVACY`, leaf 149, section 16, `whitespace-variant`): the trimmed key is no text of the staged files.
The "mismatches": 0 lines of the run log are the profile-alias and tax-ID oracles, not this comparison. Cause in HTKK.exe (CLR 2.0):
`CollectionDynamic01_1_KHBS` puts `ListToString(pieces, " - ")` into the cell as it is, and `WinDoWorkEvent.ExportDataTableToTableNode`
writes every cell as `GetValueExportXML(...).ToString().Trim()` (.NET 2.0 String.Trim, both ends only). htkk_web now trims every KHBS
cell value the same way (`lib/htkk-khbs-fragments.ts` `dotNetTrim`), so the web file carries the HTKK text and no privacy exception is
needed; the J1 web pins changed (5933 / 5936 / 5968 bytes), the lần đầu file is unchanged.

Runs 44102029926 (`01TCKT-310-khbs-hop-tac-kd-Q4-2026`) and 44102047602 (`01TCKT-310-khbs-bds-M10-2026`), builder 8234ee8: round 0 (lần đầu)
was imported, saved and closed (step mask 519, round 1, sheet count 7), then the bổ sung period dialog of round 1 stopped at
`declaration-period-original-message-rejected` with both `declarationPeriodRejectedMessageId` and `declarationPeriodInfoMessageId` 699:
`btnDongY_Click` shows the Y7 notice 0699 on every period confirmation, the Bổ sung one included, and the driver closed it only once per
case. The driver now closes it once per period dialog (`declarationPeriodInfoClosed`, cleared by `BeginDeclarationKhbsRound`); the
predicate is unchanged (Y7 and 699 only), `declarationPeriodInfoMessageId` keeps the recorded id, and any other message, or a second 0699
in the same confirmation, is still a refusal.

## 01/GTGT TT89/2026 (Z5 3.0.9 on HTKK 5.8.4): mode `declaration-amendment-khbs-inspect` (observation cases)

Z5 has KieuKHBS 3 and VersionKHBS 3.0.9 in the HTKK 5.8.4 Menu.xml (sheets 01-KHBS `KHBS_01_01_GTGT_TT89`, 01-1/KHBS
`KHBS_01_1_01_GTGT_TT89`), so a B file carries PL01_KHBS and PL01_1_KHBS and the bổ sung rounds run "Tổng hợp KHBS". htkk_web read
HTKK 5.8.4 statically (`lib/htkk-gtgt01-tt89-khbs.ts`, `data/htkk-01-gtgt-tt89-khbs-rules.json`, nothing executed): for MenuID in
"Z5,Z6," `WinFnProcess.GetHTKKSheetInfo`, `WinLoadFromFile`, `Createa_PL_KHBS` and `WinDoWorkEvent.WinDoWorkGetExportSheetXML` take the
KHBS workbook `KHBS_DIA_BAN_THU_HOI_HOAN_309.xls`, the 01-KHBS control `KHBS_01_DIA_BAN_THU_HOI_HOAN_309.xml` and the output template
`KHBS_01_DIA_BAN_THU_HOI_HOAN_xml.xml` (Muc_B is the table `DsThuHoiHoan/CTietDsThuHoiHoan`, written with its default row); 01-1/KHBS
keeps `KHBS_01_1_TT80_309.xml` / `KHBS_01_1_TT80_xml.xml`. The KHBS workbook formulas are those of D1's `KHBS_01_TT80_DIA_BAN_283.xls`
(the signature cells ten rows lower). `Validate/KHBS_01_GTGT_TT89_309.xsd` is byte-identical to `Validate/01_GTGT_TT89_309.xsd`
(8481f7c9…). The "Tổng hợp KHBS" methods are the D1 ones (same IL in 5.8.2, 5.8.4 and 5.8.5); every file above is the same in 5.8.5.

`scripts/htkk_gtgt01_tt89_khbs_web_cases.py` holds the pins (sizes and SHA-256, never the files), per-case settings (no annexParts,
import, `htkkVersion` 5.8.4 written into the manifest) and the public Z5 catalogue texts (`CATALOGUE_TEXTS`: the tờ khai sheet name
and MaHoSo, the MapMCT Z5 MauToKhai, MCT codes and captions as written there, the DM_MaTM names of 1701 / 7551), merged into
`htkk_ntnn_khbs_web_cases.py` (`manifest_fields` reads a case's `htkkVersion`, 5.8.2 by default;
`test_gtgt01_tt89_khbs_web_cases.py`). Registered with adapter `01-gtgt-tt89-3.0.9-khbs` (HTKK 5.8.4), `releaseGate: false`; the
NTNN-KHBS case check now accepts the adapter's own oracle (5.8.2, or 5.8.4 for Z5).

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `01GTGT-TT89-khbs-increase-M10-2026` (tháng 10/2026, [32] 1tr → 3tr, [33] 100.000 → 300.000; ct7 +200.000 on [40]) | original, web | 304 |
| `01GTGT-TT89-khbs-decrease-M10-2026` (purchases added: [23] 2tr, path ct24 200.000, [25] 200.000; [40] 100.000 → 0, [43] 0 → 100.000) | original, web | 291 |

Lần đầu of both: the inputs of `01GTGT-TT89-sale10-M10-2026` (native-matched on 5.8.4 and 5.8.5), ngày lập 13/11/2026. Driver: the rounds
of the other KHBS cases with the plan of `01GTGT-TT89-sale10-M10-2026` (menu 101 → 101_1 → Z5, tháng 10/2026, no phụ lục), KHBS schema
above, every round imported, "Tổng hợp KHBS" in the bổ sung round (no driver change; `Gtgt01Tt89KhbsPlan`). Tháng 12/2026 is not used:
HTKK refuses it before 01/12/2026 (0044). What only these runs decide (web predictions in its files):

- the tiểu mục of [40] and [43]: MapMCT_TieuMuc Z5 gives MaTieuMucPath `path_1` (copied from D1), but no static cell of
  `01_GTGT_TT89_309.xml` has Path `path_1` (D1's control has `L_27`; Z5 keeps 1701 at P_24 with Path `tieuMucHachToan`).
  `TimTieuMucStatic` then returns "", and `ChuyenTu_01_1_KHBS_Sang_01_KHBS` skips a row whose tiểu mục is empty (its fallback looks only
  at rows of the same sheet, MCTPath and BX). The web files therefore keep 01/KHBS Muc_I.1 and Muc_II at their default row:
  `tongCong_ct10` 0, `ct3a_1` nil, `ct3a_2` 0, `ct3b` 0, while 01-1/KHBS `tongCong_7` is +200.000 / −100.000;
- the MapMCT Z5 labels as written: the path `GiaTriVaThueGTGTHHDVMuaVao/ct24` ([24] on the form) is "[23a] Trong đó: Giá trị hàng hóa,
  dịch vụ hàng hóa nhập khẩu" and `HangHoaDichVuNhapKhau/ct23a` ([23a] on the form) is "[24] Thuế giá trị gia tăng của hàng hóa, dịch
  vụ mua vào" (the decrease case has the ct24 row);
- the Muc_B default row of `DsThuHoiHoan` (ct_1, ct_4, ct_5 0; dates nil; texts empty).

Runs on HTKK 5.8.4 (web 9f373274, builder c1e4d90): `01GTGT-TT89-khbs-increase-M10-2026` run 45088687164 matched the whole tree, so
HTKK wrote the predicted 01/KHBS (Muc_I.1 default row, `tongCong_ct10` 0, `ct3a_1` nil, no tiền chậm nộp) although [40] rose by
200.000. `01GTGT-TT89-khbs-decrease-M10-2026` run 45088690753: `declarationTreeMismatchMask` 16 (PLuc), one text mismatch, code 28554 =
web element ordinal 285, kind 5 (leaf text), native class 4 = `PL01_1_KHBS/.../ChiTiet/ct05` of the [36] row (web "-100.000"); first
text shape 36 = native length 9, no prefix relation. `WinSpreadProcess.InsertNumberCell` sets `NegativeFormat` 0 (the .NET pattern
"(n)"), so HTKK shows and exports "(100.000)". Retention then refused the output (`XML_PRIVACY`, section 16, `numeric-other`):
"(100.000)" is no text of the staged files; `leafOrdinal` 196 is the first leaf of the same path (`_where` reports the first leaf at
the path, the [23] row's ct05), not a second problem. htkk_web now writes a negative ct04/ct05 of Z5 in parentheses; the decrease web
pin changed (8204 bytes), the lần đầu and the increase file are unchanged, leaf targets unchanged.

### Bổ sung lần 2 of Z5 (adapter `01-gtgt-tt89-3.0.9-khbs-lan2`, HTKK 5.8.4, `amendmentOrder` 2; observation cases)

htkk_web keeps Z5 lần 2 hidden (`GTGT01_TT89_KHBS_LATER_RELEASED` false) until these two cases match. Its static reading of HTKK.exe 5.8.4
and 5.8.5 (same IL after token normalisation, but for S8 added to another menu list): `WinDoWorkEvent.GetFileNameLoadKhbs` takes the D1
branch for Z5 and, for a monthly main sheet, loads the lần đầu file when `SoLan` is 1 and the `bs<SoLan−1>_` file otherwise;
`WinFnProcess.ReadSheet_LanTruoc` reads that file's main sheet, so lần 2 is compared with bổ sung lần 1, not with the lần đầu.
`frmHTKKPeriod.CheckPeriodKhbs` (Z5 in its menu list) refuses lần N without that file (0296), as for D1. The two KHBS fragments of lần 1
are not carried over (`CollectionStatic01_1_KHBS` compares the main sheet only).

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `01GTGT-TT89-khbs-lan2-increase-M10-2026` (on the increase lần 1: [32] 3tr → 5tr, [33] 300.000 → 500.000; nine rows, [40] ct04 300.000, ct7 +200.000) | original, prior (= the increase web file), web | 304 |
| `01GTGT-TT89-khbs-lan2-decrease-M10-2026` (on the decrease lần 1: purchases halved; rows [23] [23a] [25] [36] [41] [43], no [40a] / [40] row since both lần have 0 there; [36] ct04 "(100.000)", tongCong_8 −100.000) | original, prior (= the decrease web file), web | 265 |

Driver: the rounds of the I9 lần-2 case on the Z5 plan (`Gtgt01Tt89KhbsPlan`, leaf counts 308 / 269): round 0 imports and saves the
lần đầu, round 1 imports `.web-prior.xml` with Bổ sung lần 1, runs "Tổng hợp KHBS" and saves (`bs1_`), round 2 opens Bổ sung lần 2
(txtLan 2), imports the web file, runs "Tổng hợp KHBS", exports and compares the whole tree (no driver change; `KhbsSoLan` 2, step mask
1791). Profile and period place are the defaults (`htkk_case_geography.py`). What only these runs decide: that the 01-1/KHBS ct04 of
lần 2 is the lần 1 figure, that rows unchanged since lần 1 are left out, the first negative ct04 of Z5 ("(100.000)"; lần 1 had only a
negative ct05), and 01/KHBS still at its default rows with no tiền chậm nộp.

### Z5 kỳ quý and hoạt động khác tỉnh: three non-gating cases on HTKK 5.8.4 (not yet run)

htkk_web reading of HTKK 5.8.4 (the same IL in 5.8.5), nothing executed:

- Kỳ quý: `GetFileNameLoadKhbs` has, under KieuKy Q with TuThang/DenThang empty (the Z5 quarter XML leaves `kyKKhaiTuThang` /
  `kyKKhaiDenThang` empty), its own D1 / Z5 branch: file `[bs<N>_]` + MST + `_CQTQL…_` + tiểu mục + `_Q0` + quý + năm, `SoLan` 1 the
  lần đầu, `SoLan` N the `bs<N−1>_` file (each unless `bs<N>_` already exists; `ReadSheet_LanTruoc` passes false as the last
  argument), the month branch's rule. htkk_web already opens quarter KHBS lần 1 and lần 2 under its existing gates; these two cases
  are its first quarter evidence.
- Hoạt động khác tỉnh: `GetNameNopTheoTinhCQT` for NopTheoTinhCQT 3 puts only "CQTQL" + maCQTQuanLy into those file names (never the
  tỉnh / xã of the period dialog), and 0611 keeps maCQTQuanLy at the profile's CQT; `CollectionStatic01_1_KHBS` compares only the
  MapMCT Z5 main-sheet items ([21]–[43]), none of which is [09]–[11]. htkk_web keeps this behind `GTGT01_TT89_KHBS_OTHER_PROVINCE_RELEASED`
  (off) and requires the same [09], [10], [11a], [11c] and maCQTNoiNop in both versions.

| Case | Files | Web leaf target (no TTinDVu) |
| --- | --- | --- |
| `01GTGT-TT89-khbs-increase-Q4-2026` (quý 4/2026; lần đầu = `01GTGT-TT89-quarter-Q4-2026`; [32] 50tr → 200tr, [33] 5tr → 20tr; eleven rows, [36] ct04 "(10.000.000)", tongCong_7 5.000.000, tongCong_8 −10.000.000) | original, web | 330 |
| `01GTGT-TT89-khbs-lan2-increase-Q4-2026` (on the quý lần 1: [32] → 250tr, [33] → 25tr; nine rows, [40] ct04 5.000.000, ct7 +5.000.000) | original, prior (= the quý lần 1 web file), web | 304 |
| `01GTGT-TT89-khbs-other-province-M10-2026` (lần đầu = `01GTGT-TT89-other-province-M10-2026`; [32] 200tr → 300tr, [33] 20tr → 30tr; nine rows, ct7 +10.000.000) | original, web | 304 |

Registry: adapters `01-gtgt-tt89-3.0.9-khbs` / `-khbs-lan2` now also allow quarter 4/2026; each case carries its own `period` in
`htkk_gtgt01_tt89_khbs_web_cases.py`. The khác tỉnh case carries the `taxpayerProfile` / `periodLocation` of its lần đầu case (profile
82500 / 82500, period 103 / 10309019 / 82500 / 82500): `htkk_native_cases.py` now accepts a place on a case of adapter
`01-gtgt-tt89-3.0.9-khbs` (`GEOGRAPHY_KHBS_ADAPTERS`), since every KHBS round's period dialog goes through the same
`ConfigureDeclarationPeriod` (HtkkDeclarationWebImport.cs) that reads `HtkkDeclarationCasePlans.Geography`. Plans: `Gtgt01Tt89KhbsPlan`
takes the quarter period of `01GTGT-TT89-quarter-Q4-2026` for the `-Q4-2026` cases (leaf counts 334 / 308 / 308); `KhbsSoLan` 2 for the
quý lần 2. What only these runs decide: that HTKK compares quý lần 2 with quý lần 1, and that with [09]–[11] the bổ sung tờ khai and
its 01/KHBS, 01-1/KHBS are the same as without them (rows, captions, no row for [09]–[11]).

## Kê khai bổ sung with the NQ 204/2025/QH15 annex: Z5 PL 204/2025/QH15 and D1 01-10/GTGT (observation cases, work/w1)

htkk_web gates (all off): `GTGT01_TT89_KHBS_NQ204_RELEASED`, `GTGT01_TT89_KHBS_NQ204_ADD_RELEASED` (Z5), `KHBS_01GTGT_ANNEX10_RELEASED`,
`KHBS_01GTGT_ANNEX10_ADD_RELEASED` (D1). Static reading (HTKK.exe; `TongHopKhbsMoi`, `CollectionStatic01_1_KHBS`, `GetDMToKhaiPhuLucKHBS`,
`ReadSheet_LanTruoc`, `FormatValueLanTruocStatic`, `SetSheetNameToTableHeader`, `GetMaHoSo_01_1_KHBS` have the same IL bodies in 5.8.2,
5.8.4 and 5.8.5; `RemoveTableF7IfNull` differs between 5.8.2 and 5.8.4):

- MapMCT has five static items with ToSheetIndex 01-1 for the reduction annex: SheetIndex 7 for D1 (Menu sheet 01_10), 9 for Z5 (Menu
  sheet 01_11): (3) and (4) of mục I, (3) and (6) of mục II, [09]. LoaiThue is empty for all five, so their ct7 is 0 and nothing of the
  annex reaches 01/KHBS directly; the reduction reaches it through the main sheet ([33] = ROUND([32] × 10% − I9), then [40]).
- `GetDMToKhaiPhuLucKHBS` lists every MapMCT sheet with a 01-1 item (main sheet, then the annex); `TongHopKhbsMoi` reads each sheet's
  lần trước with `ReadSheet_LanTruoc(index)` (null when the saved previous version has no data file for that sheet) and writes one hồ
  sơ group per sheet: ten_HSo = the MapMCT SheetName "PL 142/2024/QH15-174/2024/QH15-204/2025/QH15", ma_HSo =
  `GetMaHoSo_01_1_KHBS(SheetIndex, SheetName)`: the MaHoSo of the first Menu sheet with exactly that SheetName, else the first sheet's
  for SheetIndex 0 only, else "". D1 names its Menu sheet 01_10 with the MapMCT name (002609); Z5 names 01_11 "PL 204/2025/QH15", so
  its ma_HSo is EMPTY (see the cohort below). An empty group is removed.
- `CollectionStatic01_1_KHBS` writes a row when the value differs from the lần trước (string, then numeric equality); with no lần trước
  sheet it skips the comparison, so EVERY item gets a row with ct04 "0" (`FormatValueLanTruocStatic` of an empty controltype 16 value),
  equal values included. A sheet present before and absent now takes another branch (removal): htkk_web refuses it.

Cases (driver `declaration-amendment-khbs-inspect`, every round the original import; `HtkkDeclarationCasePlans.RoundPlan` opens round 0
of an "add" case without the annex, `KhbsAnnexAddedCaseIds`):

| Case | Adapter, oracle | Shape | Web leaf target |
| --- | --- | --- | --- |
| `01GTGT-TT89-khbs-nq204-increase-M10-2026` | `01-gtgt-tt89-3.0.9-khbs-nq204`, 5.8.4 | PL 204 on both (lần đầu = `01GTGT-TT89-nq204-M10-2026`); sale 2 100.000.025 → 150.000.025: nine main rows, PL 204 rows (3) bán ra, (6), [09] | 363 |
| `01GTGT-TT89-khbs-nq204-Q4-2026` | same, quý 4/2026 | the same on quý 4/2026 | 363 |
| `01GTGT-TT89-khbs-nq204-add-annex-M10-2026` | `01-gtgt-tt89-3.0.9-khbs-nq204-add`, 5.8.4 | lần đầu without phụ lục, PL 204 added ([09] 0): six main rows, all five PL 204 rows with ct04 0 | 345 |
| `01GTGT-khbs-annex10-increase-M10-2026` | `01-gtgt-2.8.3-khbs-annex10-decl`, 5.8.2 | 01-10 on both; the same sale change; tiểu mục 1701, ct10 +4.000.000 | 329 |
| `01GTGT-khbs-annex10-Q3-2026` | same, quý 3/2026 | the same on quý 3/2026 (14 late days, ct3b 16.800) | 329 |
| `01GTGT-khbs-add-annex10-M10-2026` | `01-gtgt-2.8.3-khbs-annex10-decl-add`, 5.8.2 | 01-10 added: six main rows, all five 01-10 rows with ct04 0 | 311 |

Cohort 8dbed56 (web 79e930be, release 46306827611, HTKK 5.8.4): the three Z5 cases ran every round and stopped at
`declaration-export-not-matched` with one text difference each (tree mask 16 = PLuc, kind 5, native text class 1 = empty): web
element 385 (increase, Q4) / 337 (add-annex) = `ma_HSo` of the PL 204 group (`mismatchLeafOrdinals` 322 / 278). The retained exports
write `<ma_HSo/>` where the web file had 002609; every row, ct04 "0" of the five added rows included, matched. htkk_web follows HTKK
(empty ma_HSo) and re-pinned the three web files; `_NQ204_SHEET` no longer lists 002609. The three D1 01-10 cases matched.

The D1 cases are the first D1 cases on this driver (`Gtgt01KhbsAnnex10Plan`: menu 101 → 101_1 → D1, Gtgt01TT80Nckt283, KieuKy 19, the
5.8.2 workbook / layout pins, `KHBS_01_GTGT_TT80_283.xsd` over `TKhaiThue.xsd`): the older D1 KHBS driver types its lần đầu and cannot
carry the annex. Whether this driver's generic period dialog and import suit D1 is part of what the first runs show. Pins only; not
dispatched.

## Case 25: negative amounts on 01-1/KHBS (non-gating; adapter `01-gtgt-2.8.3-khbs`, HTKK 5.8.2)

`01GTGT-khbs-negative-zero-to-purchase-M10-2026` (htkk_web producer `khbs-negative-zero-to-purchase`): case 1's flow (the all-zero
C0 typed and saved in HTKK, tháng 10/2026, ngày lập 13/11/2026) with a B1 of purchases only: [23] 1.000.000, [24] 100.000, [25]
100.000, so [36] = −100.000 and [41] = [43] = 100.000. 01-1/KHBS rows [23] [24] [25] [36] [41] [43]; the [36] row has ct04 "0",
ct05 "-100.000", ct06 −100000. 01/KHBS: Muc_II 1701 +100.000 ([43] has tiểu mục 1701 through L_27), tongCong_ct10 0, ct3a_1 nil.
Web file 7175 bytes, 161 fragment leaves, 231 tax leaves (`PURCHASE_NEGATIVE` is the case's main-sheet money vector, [36]
negative). What it decides: HTKK 5.8.4 wrote the same shape of 01/GTGT TT89 (Z5) as "(100.000)" (`InsertNumberCell` sets
`NegativeFormat` 0; htkk_web run 45088690753). If HTKK 5.8.2 does the same for D1, this case differs at that one leaf and the
raw export is retained to port it; htkk_web's D1 export is not changed before the run.
It is also the first D1 case with ct10 and ct11 both 0 (ct3a_1 nil); no earlier D1 run covered that Muc_3 shape.

Run 45111455530 (HTKK 5.8.2, web 1f4573fb, builder 1c6cc51): import, summary and export succeeded; `khbsLeafCount` 231 as planned,
`khbsMismatchMask` 32 (leaf text of PL01_1_KHBS only: the main sheet and the whole PL01_KHBS, `ct3a_1` nil included, matched),
`khbsFirstDifferenceOrdinal` 197 = ct05 of the [36] row (web "-100.000"). `khbsOriginalMoneyMatched` / `khbsSavedMoneyMatched`
false is the expected state of a zero-C0 case (the probe requires them false there, as for case 1). Retention refused the export
(`XML_PRIVACY`, `leafOrdinal` 201 = the same leaf, the publisher counts the four TTinDVu leaves): its text is no text of the staged
file. Cause (HTKK.exe, the same IL in 5.8.2 and 5.8.4): `CollectionStatic01_1_KHBS` saves the main cell's CellType
(`GeneralFunctions.UpsertCellType`), `FormatCol4567` puts it on ct04/ct05, and `WinSpreadProcess.InsertNumberCell` made that
cell with `NegativeFormat` 0 ("(n)"). htkk_web now writes "(100.000)"; `ROWS_NEGATIVE_ZERO_TO_PURCHASE` carries it, web file 7176
bytes. No other D1 case has a negative ct04/ct05, so their files are unchanged.

## 03/TNDN negative amounts: `03TNDN-khbs-negative-Y2025` (observation, adapter `03-tndn-2.9.4-khbs`, HTKK 5.8.2)

Lần đầu as the other N8 cases (03TNDN-profit20-Y2025). The bổ sung lowers [B14] = [C7] from 1,2 tỷ to 900tr ([B2] unchanged): [C9] and
[E1] 240tr → 180tr, below the tạm nộp 200tr, so [I] and [I1] go from +40tr to −20tr. 01-1/KHBS rows B14 C1 C4 C6 C9 C17 E E1 H1 I I1
E1_PN; 1052 −60.000.000, 227 late days, ct3b −4.086.000. 382 compared leaves (plan 386).

Runs 45159198564 and 45165450375 (HTKK 5.8.2) both differed in two leaves only: ct05 of the [I] and [I1] rows of 01-1/KHBS (input
positions 408 and 422). The web text was "-20.000.000" (11 characters); HTKK's was 12 characters with no shared prefix, i.e.
"(20.000.000)" (not retained, `XML_PRIVACY`). Cause (HTKK.exe, FarPoint.Win.Spread.dll, FarPoint.Win.dll; the same in 5.8.2, 5.8.4
and 5.8.5): a controltype 16 cell wider than ±999.999.999.999.999 goes from `WinSpreadProcess.InsertNumberCell` to
`InsertCurrencyCell`, whose `CurrencyCellType` leaves NegativeFormat at −1; `CurrencyCellType.GetNegativeFormatValue` then takes
`RegionalSettings.DefaultSettings`, built from `CultureInfo.CurrentCulture`, and HTKK's `Program.Main` sets that to
`InvariantCulture`, whose CurrencyNegativePattern 0 is "($n)" (no symbol shown). So both numeric cell types write a negative in
parentheses. htkk_web now writes "(20.000.000)" for N8 (web file 10459 bytes, sha256 08a3eb9d…); the four matched N8 cases have no
negative ct04/ct05 and keep their bytes.

Every other released KHBS form was re-checked against the 5.8.2 control files and workbooks (table in htkk_web
docs/KE-KHAI-BO-SUNG-01-GTGT.md "Số âm ở ct04/ct05"): L7, Z8, B8, B9, I9, Y8, J1 have MinValue 0 on every numeric cell of the tờ khai
and the bảng kê in the giải trình, and their only subtractions are clamped at 0 in the formula or bounded by a blocking check
(B8 [33], [48]; B9 [24], [32]); U5 has no 01-1/KHBS. None gets a negative ct04/ct05, so no further case is added.

01/TCKT 3.1.0 (Y7) gets no such case: its [07]…[13] are totals of bảng kê columns with MinValue 0, and a bổ sung with PL 01-3 (whose
cells may be negative) is outside the app's KHBS scope, so no input makes a negative ct04/ct05 there.

## 01/NTNN, NCCNN on HTKK 5.8.5: three observation cases (adapter `01-ntnn-nccnn-tt89-3.0.9-khbs-585`, `htkkVersion` 5.8.5)

HTKK 5.8.5 changed two Y8 inputs of "Tổng hợp KHBS" (HTKK-5.8.5-IMPACT.md section 2): `MapMCT_TieuMuc.xml` gives ThueNCCNN [9] / [13]
tiểu mục 1749 / 1099 and ThueCNKCT [9] / [13] 1701 / 1003 (all four were 1052), and `MapMCT.xml` points the ThueCNKCT items (10)-(13)
at `ThueTNCN/…`. `KHBS_TT80_309.xls`, both KHBS output templates, `KHBS_01_NTNN_NCCNN_TT89_309.xsd` and `DM_MaTM.xml` keep their 5.8.2
bytes, and the KHBS methods of HTKK.exe (TongHopKhbsMoi, CollectionDynamic01_1_KHBS, FindIndexTieuMuc, …) have the same
token-normalised IL as in 5.8.2; `WinLoadFromFile` changed only for Z5/Z6. The htkk_web producer makes these files under its HTKK 5.8.5
rules (`htkkRules: '5.8.5'`, tables read from the 5.8.5 payload into its `data/htkk-585-y8-khbs-rules.json`); the app itself still
refuses a Y8 bổ sung with mục II and a contract dated today or later until these cases match. The three cases type their rounds like
their 5.8.2 bases (`KhbsEntry`) and accept the public DM_MaTM names of the five Y8 tiểu mục in the native export (`catalogueTexts`),
so a differing 01/KHBS is retained: the 5.8.5 run of `01NTNN-NCCNN-khbs-part2-M10-2026` (44911601565) stopped at `XML_PRIVACY` and
could not be read leaf by leaf.

- `01NTNN-NCCNN-khbs-part2-585-M10-2026`: the rounds of `01NTNN-NCCNN-khbs-part2-M10-2026` (the supplier's GTGT and TNDN revenues
  200.000.000 → 240.000.000, same lần đầu file). Web 01/KHBS Muc_I.1: 1749 "Hàng hóa, dịch vụ khác" 2.000.000 and 1099 "Thuế thu nhập
  doanh nghiệp khác" 2.000.000 (5.8.2 rules: one 1052 row of 4.000.000). Web file 8772 bytes, 252 compared leaves (plan 256).
- `01NTNN-NCCNN-khbs-part2-tncn-585-M10-2026`: as above, and the individual's GTGT / TNCN revenues 100.000.000 → 150.000.000 in round 1
  ((5) stays: it is part of the row key). Ten 01-1/KHBS rows; Muc_I.1 1749 2.000.000, 1099 2.000.000, 1701 2.500.000, 1003 1.000.000,
  ct10 7.500.000. Under the 5.8.2–5.8.4 tables the individual's TNCN change is no item (ThueTNDN/… is not in ThueCNKCT). Web file 10983
  bytes, 323 compared leaves (plan 327).
- `01NTNN-NCCNN-khbs-part1-future-contract-M10-2026`: the rounds of `01NTNN-NCCNN-khbs-part1-M10-2026` with (4) ngày hợp đồng W60
  31/12/2027 and contract HD-GL-203. 5.8.4 refused that date on Ghi (`checkTKChinh` E_36 "Ngày Hợp đồng phải nhỏ hơn ngày hiện tại");
  5.8.5 has no E_33 / E_36. Same 01-1/KHBS rows and Muc_I.1 as the phần I case. Web file 9307 bytes (lần đầu 3742), 265 compared
  leaves (plan 269).

Negative ct04 / ct05 do not arise for Y8: every amount cell of the three tables has MinValue 0 in the 5.8.5 control template (byte-identical
to 5.8.1), (13) is `IF(… − BH < 0, 0, …)`, and Header rows 28 / 38 / 39 refuse (12) > (10) × (11); only ct06 / ct7 can be negative.

01/GTGT TT80 (D1) from tháng 01/2027 gets no case: HTKK 5.8.4 refuses it in the period dialog, and the native framework has no
expected-refusal mode (every driver ends with an export to compare). `notBefore` only defers a case that is expected to export.

## 04/GTGT (D4 TT80 2.7.4, Z3 TT89 3.0.9) on HTKK 5.8.5: ten observation cases (`htkk_gtgt04_khbs_web_cases.py`)

htkk_web reads the rules statically from HTKK 5.8.5 (`scripts/import-htkk-gtgt04-khbs-rules.py`, `data/htkk-04-gtgt-khbs-rules.json`
there; the 04/GTGT control files, KHBS workbooks KHBS_TT80_274.xls / _309.xls, KHBS controls, output templates and KHBS schemas are
byte-identical in 5.8.2, 5.8.4 and 5.8.5, the D4 / Z3 entries of Menu.xml, MapMCT.xml and MapMCT_TieuMuc.xml equal, and the
token-normalised IL of TongHopKhbsMoi, CollectionStatic01_1_KHBS, CollectionDynamic01_1_KHBS, GetDMToKhaiPhuLucKHBS, GetMaHoSo_01_1_KHBS,
ReadSheet_LanTruoc and GetHanNopToKhai the same in the three releases):

- Menu.xml: D4 and Z3 have KieuKHBS 3 and VersionKHBS = VersionXML; the rounds run "Tổng hợp KHBS". Neither menu is in the DVT
  ("I7,I4,…"), DIA_BAN ("D1,N8,…") or "Z5,Z6," lists of GetHTKKSheetInfo / WinLoadFromFile / Createa_PL_KHBS /
  WinDoWorkGetExportSheetXML, so HTKK writes KHBS_01_TT80_xml.xml (no Muc_B table) and KHBS_01_1_TT80_xml.xml, as for 01/TCKT.
- 01-1/KHBS: one row per changed MapMCT item of the tờ khai (SheetIndex 0, LoaiChiTieu 2; ma_HSo 0029, ten_HSo "04/GTGT"); [31] and
  [37] have LoaiThue 0 and tiểu mục 1701 (MapMCT_TieuMuc MaTieuMuc), so ct7 and 01/KHBS Muc_I.1 come from [31]; D4's [21] is an
  amount and is compared. Mục B ([33]–[35]) is a dynamic table keyed by its name, empty in these files.
- GetDMToKhaiPhuLucKHBS lists Z3 indices 0 and 3. The MapMCT Z3 index-3 items are copies of D4's PL 01-3 items (paths PL_NQ142_GTGT/…),
  but the Z3 workbook has four sheets (tờ khai, PL 01-1 "PL 204/2025/QH15", 01-KHBS, 01-1/KHBS): index 3 is the 01-1/KHBS sheet,
  CollectionStatic01_1_KHBS returns when no static cell Path equals the MCTPath and no table matches the TablePath, and
  RemoveTableF7IfNull drops the empty group (its ma_HSo would be "": GetMaHoSo_01_1_KHBS matches the Menu SheetName exactly, else the
  first sheet's MaHoSo for index 0 only). The real PL 01-1 sheet has no MapMCT item: a Z3 bổ sung with the annex lists only tờ khai rows.
- Hạn nộp: GetHanNopToKhai has no D4 / Z3 branch (month: the 20th of the next month; quý as D1); tiền chậm nộp 0,03 % a day on ct10.

| Case | Adapter | Lần đầu | Bổ sung | Web B (bytes, leaves) |
|---|---|---|---|---|
| `04GTGT-TT89-khbs-increase-M10-2026` | `04-gtgt-tt89-3.0.9-khbs` | 04GTGT-TT89-one-group-M10-2026 | [22] 200tr → 250tr; 1701 +500.000 | 6997, 229 (plan 233) |
| `04GTGT-TT89-khbs-decrease-M10-2026` | `04-gtgt-tt89-3.0.9-khbs` | same | [22] → 150tr, [21a] 5tr → 3tr; 1701 −500.000 | 7270, 242 (246) |
| `04GTGT-TT89-khbs-lan2-increase-M10-2026` | `04-gtgt-tt89-3.0.9-khbs-lan2` | same; prior = the increase B | [22] 250tr → 280tr; 1701 +300.000 | 6997, 229 (233) |
| `04GTGT-TT89-khbs-increase-Q4-2026` | `04-gtgt-tt89-3.0.9-khbs` | 04GTGT-TT89-quarter-Q4-2026 | [24] 150tr → 170tr; 1701 +1.000.000 | 7069, 229 (233) |
| `04GTGT-TT89-khbs-annex-M10-2026` | `04-gtgt-tt89-3.0.9-khbs-pl011` (tick) | 04GTGT-TT89-reduction-annex-M10-2026 | row A 123.456.750 → 150.000.000; 1701 +212.347 | 8726, 262 (266) |
| `04GTGT-TT80-khbs-increase-M09-2026` | `04-gtgt-tt80-2.7.4-khbs` | 04GTGT-TT80-one-group-M09-2026 | [22] 200tr → 260tr; 1701 +600.000; 24 days, ct3b 4.320 | 6472, 205 (209) |
| `04GTGT-TT80-khbs-decrease-Q3-2026` | `04-gtgt-tt80-2.7.4-khbs` | 04GTGT-TT80-quarter-Q3-2026 | [28] 30tr → 20tr, [21] 0 → 2tr; 1701 −200.000; 14 days, ct3b −840 | 6748, 218 (222) |

Ngày lập 13/11/2026 in every file and round. The annex case completes each round's import with the thuế suất choices of
`04GTGT-TT89-reduction-annex-M10-2026` (`KhbsImportTick`; Gtgt04TT89Nckt309.FinishImportXML clears column E of the annex rows). All seven
are `releaseGate: false`; the web gates GTGT04_TT89_KHBS_RELEASED, GTGT04_TT89_KHBS_LATER_RELEASED, GTGT04_TT89_KHBS_ANNEX_RELEASED and
GTGT04_TT80_KHBS_RELEASED stay false until they match. Not dispatched.

### 04GTGT-TT89-khbs-annex-M10-2026: PROVENANCE, not a mismatch (runs 46481608464, 46497555385)

Both runs (releases before and at 46490937324, builder 24b7b36) matched the whole tree on HTKK 5.8.5: `declarationTreeMatched` true,
262 leaves, `declarationTickReadbackMatched` true (the five thuế suất choices of `KhbsImportTick` in each round), then the retention
step stopped with `{"status":"rejected","code":"PROVENANCE"}`. probe-htkk-windows.ps1 records `inputMode`
`khbs-web-xml-import-tick-reexport` for a case of `$HtkkNtnnKhbsTickCases` (the `04-gtgt-tt89-3.0.9-khbs-pl011` adapter is `tick`), while
htkk_gtgt04_khbs_web_cases.py declared `khbs-web-xml-import-reexport` for all seven cases, and validate_provenance compares the two
exactly. The case now declares the tick mode; test_gtgt04_khbs_web_cases.py checks that every KHBS case's contract mode is the one the
harness records for it.

### W23: D4 lần 2, D4 with PL 01-3/GTGT, Z3 adding PL 01-1/GTGT (three observation cases)

Three more non-gating cases on the same driver and oracle, one per htkk_web gate (all off): `GTGT04_TT80_KHBS_LATER_RELEASED`,
`GTGT04_TT80_KHBS_ANNEX_RELEASED`, `GTGT04_TT89_KHBS_ANNEX_ADD_RELEASED`. htkk_web's importer now also pins
`InterfaceTemplates/xml/04_3_MGT_GTGT_TT80_274.xml` (byte-identical in 5.8.2, 5.8.4, 5.8.5) and the name-resolved IL of
UpdateCtForDoiTac, FormatValueDieuChinh, FormatValueLanTruoc, FormatCol4567, GetTableByKeyBody, GetRowValueInTable, ListToString,
CheckInListEmpty, ReplaceFromStart, BindDataToPhuLucSpread and GetPhuLucDaKeKhai (the same in the three releases).

- D4 lần 2: WinFnProcess.ReadSheet_LanTruoc finds the saved lần trước of D4 by GetFileNameLoadKhbs (D4 is not in its
  "N7~M1~…~Z3~…" list, which takes GetFileNameLoadKhbsNew), the path of D1, whose lần 2 matched.
- D4 with PL 01-3 on both versions: MapMCT D4 SheetIndex 3 has the dynamic items (3) giaTriHHDV, (4) thueSuatTheoQuyDinh (combobox
  DC_124), (5) thueSuatSauGiam, (6) thueGTGTDuocGiam of table PL_NQ142_GTGT/HH_DV_BanRaTrongKy/BangKeTenHHDV, TCTPath
  pathStt###tenHHDV (pathStt is the STT column B, the row number, with no XML leaf), then the static [09] PL_NQ142_GTGT/ChenhLech/ct9.
  CollectionDynamic01_1_KHBS (two passes) and UpdateCtForDoiTac (LoaiChiTieu 4: ct3_ten = caption without "(n) - ", ct3_2_ten = the key)
  give a second group, ma_HSo 002903, ten_HSo "PL 142/2024/QH15-174/2024/QH15-204/2025/QH15", after the tờ khai group. Only giá trị
  changes, so (4) and (5) give no row. Plain import in every round: 04GTGT-TT80-reduction-annex-Q2-2026 matched without a tick.
- Z3 adding PL 01-1: no 01-1/KHBS row of its own (no MapMCT item). Round 0 without the annex (`KhbsAnnexAddedCaseIds`), round 1 ticked
  and completed by the thuế suất choices of 04GTGT-TT89-reduction-annex-M10-2026 (`KhbsImportTick(caseId, round)`). Removing a phụ lục
  is not tried: WinSpreadProcess.BindDataToPhuLucSpread ticks and locks every phụ lục the saved lần trước declared, whatever the menu
  (release 46824387088 showed it for D1 01-2/GTGT).

| Case | Adapter | Lần đầu | Bổ sung | Web B (bytes, leaves) |
|---|---|---|---|---|
| `04GTGT-TT80-khbs-lan2-increase-M09-2026` | `04-gtgt-tt80-2.7.4-khbs-lan2` | 04GTGT-TT80-one-group-M09-2026; prior = the D4 increase B | [22] 260tr → 280tr; 1701 +200.000; 24 days, ct3b 1.440 | 6472, 205 (209) |
| `04GTGT-TT80-khbs-annex-Q3-2026` | `04-gtgt-tt80-2.7.4-khbs-pl013` | the five 01-3 rows of 04GTGT-TT80-reduction-annex-Q2-2026, quý 3/2026 | row A 123.456.750 → 150.000.000; group 002903: (3), (6) of "1 - HANG HOA A - GIẢ LẬP", [09]; 1701 +212.347; 14 days, ct3b 892 | 9380, 279 (283) |
| `04GTGT-TT89-khbs-add-annex-M10-2026` | `04-gtgt-tt89-3.0.9-khbs-add-pl011` (tick) | no phụ lục, each group's doanh thu as the annex totals it | adds PL 01-1 with the five rows; [23], [25], [27], [29], [31]; 1701 −1.258.028 | 8583, 249 (253) |

What only these runs decide: whether (4), a combobox, gives a row when unchanged and which text it would carry; whether the key is
"STT - tên" (the STT the saved lần trước keeps); whether D4 lần 2 reads its lần trước; whether round 1 of the Z3 add case needs the
rate choices. Not dispatched.

## W13: Z5 kê khai bổ sung with PL 01-7/GTGT (observation case, work/w13)

One non-gating case on the same driver, htkk_web gate `GTGT01_TT89_KHBS_PL017_RELEASED` (off), adapter `-khbs-pl017` (Menu 01_7, ticked
in every round). The lần đầu is the input of `01GTGT-TT89-pl017-M10-2026` (not yet run natively either). MapMCT Z5 has no item of
SheetIndex 5, so, as with 01-8/GTGT, 01-1/KHBS keeps the tờ khai group only and 01/KHBS has no Muc_I.2 row of the annex.

| Case | Leaves (web B + 4) | Reading (htkk_web, static, HTKK 5.8.4 / 5.8.5) |
|---|---|---|
| `01GTGT-TT89-khbs-pl017-M10-2026` | 331 | [32] 2.000.000.000 -> 2.100.000.000 and [08a] 1.000.000.002 -> 1.200.000.000: the nine increase rows of the tờ khai, tongCong_7 10.000.000, no annex row; the B file carries Pluc_01_7_GTGT with its current values. |

Release 47034352482 (run 47038526988, web 275767ef2, builder 9e66205, HTKK 5.8.4): 01/KHBS, 01-1/KHBS and the tờ khai matched (khbsMismatchMask 0), only
the annex leaves 122, 123, 126, 127 did not: HTKK writes [13] = [14] = 0 on the second chi nhánh, a row its XML import adds with the
template formula of row 63, which still divides by sheet row 65 (the empty separator row once a row is inserted; see
DECLARATION-NATIVE-CASES.md). W13b re-pins the web B file to that reading (9374 bytes, lần đầu 4033 bytes); the leaf count is unchanged.

## W14: Z5 kê khai bổ sung with the PL 01-8/GTGT tables (observation case, work/w14)

One non-gating case on the same driver, htkk_web gate `GTGT01_TT89_KHBS_PL018_TABLES_RELEASED` (off), adapter `-khbs-pl018-5pct` (Menu
01_9, ticked in every round). The lần đầu is the input of `01GTGT-TT89-pl018-5pct-tables-M10-2026` (one row in each danh sách tờ khai list
and one bù trừ row; not yet run natively either). As in W10, MapMCT Z5 has no item of the 01-8 sheets, so 01-1/KHBS keeps the tờ khai
group only.

| Case | Leaves (web B + 4) | Reading (htkk_web, static, HTKK 5.8.4) |
|---|---|---|
| `01GTGT-TT89-khbs-pl018-tables-M10-2026` | 450 | The W10 5% change ([26], [34] rows), with the tables carried as imported: N359 290.000.000, `CTietDsTKTangGiam`, `CTietDsTKCoBS`, `CTietBuTru` unchanged in the B file. |

Not dispatched from this branch.

## W21: Z5 kê khai bổ sung with several rows in the PL 01-8/GTGT tables (observation case, work/w21)

One non-gating case on the same driver, htkk_web gate `GTGT01_TT89_PL018_TABLES_MULTI_ROW_RELEASED` (off), adapter `-khbs-pl018-5pct`
(Menu 01_9, ticked in every round). The lần đầu is the input of `01GTGT-TT89-pl018-5pct-tables-rows-M10-2026` (3 điều chỉnh, 2 có kê khai
bổ sung and 3 bù trừ rows; not yet run natively either). HTKK's XML import adds N - 1 rows below each template row and moves every cell
below (Menu.xml `TaiDuLieuLon="1"` on 01_9: `WinSpreadProcess.ProcessingLargeDataOnSpread`, `InsertTableRowsSpreadFormLargeData`). The
tờ khai group is the W14 one.

| Case | Leaves (web B + 4) | Reading (htkk_web, static, HTKK 5.8.4) |
|---|---|---|
| `01GTGT-TT89-khbs-pl018-tables-rows-M10-2026` | 517 | The W10 5% change ([26], [34] rows), with all eight table rows carried as imported, in file order: N364 250.000.000 (moved from N359). |

Not dispatched from this branch.

## W11b: rerun 46961102253 (web c6271a0bc, builder 511aa61, collector 46968189878)

- 01-2: HTKK 5.8.4 still exported the default Muc_I.2 group, now with tongCong_ct11 0 and ct3a_1 empty (the web file carried the
  default row): HTKK builds no 01-2 Muc_I.2 row on Z5 and the total follows the table. -only, -move-location, -nq204 matched; -increase,
  -lan2, -Q4, -add-annex differed only there. Expected values (ct11 0, ct3a_1 "") and pins updated; htkk_web reproduces all seven files.
- 01-6: the five cases exported the rows htkk_web reads statically, after a leading default group; the web files now write that group
  and the rows (new pins and leaf counts 289, 328, 406, 289, 484).
- 01GTGT-TT89-pl016-cssx-M10-2026 run 46967764392: STARTUP_WINDOW_NOT_OBSERVED (environment; run 46957644533 of the same release matched).

## W11: Z5 kê khai bổ sung with PL 01-6/GTGT, and the W10 01-2 result (observation cases, work/w11)

Release run 46906118817 (web f445ef64a, builder 55d9f97, collector 46914600657): the five W10 01-8 cases matched; the seven 01-2 cases
(runs 46914432475, 46914437258, 46914442050, 46914448011, 46914453644, 46914459118, 46914464586) all differed only in 01/KHBS Muc_I.2:
HTKK 5.8.4 exports the BKePLuc table as its template default (ma_PLuc / ten_PLuc empty, one row with ct7 0) while tongCong_ct11 and
Muc_3 follow the rows it computed. htkk_web now writes that default row; the seven web pins and leaf counts are new (`allocation` in
the expected values stays what htkk_web computes, shown on its tab and summed into ct11).

Five new non-gating cases on the same driver, htkk_web gate `GTGT01_TT89_KHBS_PL016_RELEASED` (off), lần đầu inputs of the native-matched
`01GTGT-TT89-pl016-cssx-M10-2026`, `-cssx-ratio-M10-2026`, `-dtvt-M10-2026`; adapters `-khbs-pl016-cssx` (Menu 01_6) and `-khbs-pl016-dtvt`
(01_6_2), the annex ticked in every round but round 0 of the add case (`KhbsAnnexAddedCaseIds`).

| Cases | Leaves (web B + 4) | Reading (htkk_web, static, HTKK 5.8.4 / 5.8.5) |
|---|---|---|
| `01GTGT-TT89-khbs-pl016-cssx-M10-2026`, `-dtvt-M10-2026` | 278, 278 | Only [06] raised: group 002603 / 002605 with [06], [20]; no tờ khai group; ct11 10.000.000 from the static [20] row (CollectionDetailSoThuePhaiNopTungTinh_Static_01_KHBS, taxpayer header). |
| `01GTGT-TT89-khbs-pl016-cssx-row-M10-2026` | 304 | Row 2 [15] raised: [20] then [15], [16], [17] in MapMCT order; ct11 0. |
| `01GTGT-TT89-khbs-pl016-cssx-ratio-M10-2026` | 369 | Ratio branch to formula branch: the static [24] meets the [20] row and adds its current value 0, so ct11 41.666.667. |
| `01GTGT-TT89-khbs-pl016-add-annex-M10-2026` | 434 | CSSX added: every static item (ct04 "0"), dynamic rows against 0; ct11 50.000.000. |

Not dispatched from this branch.

## W10: Z5 kê khai bổ sung with PL 01-8/GTGT or PL 01-2/GTGT (observation cases, work/w10)

Twelve non-gating cases on the declaration KHBS driver, HTKK 5.8.4, every round the original import; htkk_web gates
`GTGT01_TT89_KHBS_PL018_RELEASED` and `GTGT01_TT89_KHBS_PL012_RELEASED`, both off. The lần đầu inputs are those of the native-matched
lần đầu cases `01GTGT-TT89-pl018-{5pct,xk,gt}-M10-2026` and `01GTGT-TT89-pl012-M10-2026`; `Gtgt01Tt89KhbsPlan` ticks the case's annex
(`WithAnnex`) in every round, round 0 of the two add cases excepted (`KhbsAnnexAddedCaseIds`). Adapters: one per 01-8 sheet
(`-khbs-pl018-xk` 01_8, `-khbs-pl018-5pct` 01_9, `-khbs-pl018-gt` 01_10, `-khbs-pl018-5pct-lan2`) and `-khbs-pl012`, `-khbs-pl012-lan2`
(01_2). What they settle (htkk_web static reading of HTKK 5.8.4 / 5.8.5):

| Cases | Leaves (web B + 4) | Reading |
|---|---|---|
| `01GTGT-TT89-khbs-pl018-5pct-M10-2026`, `-xk-`, `-gt-`, `-lan2-` | 450, 510, 361, 450 | `GetDMToKhaiPhuLucKHBS` lists only the MapMCT Z5 sheet indexes with a 01-1 item (0, 1, 2, 3, 4, 9): no group for the 01-8 sheets. The bổ sung adds [26] outside the refund: rows [26], [34]. |
| `01GTGT-TT89-khbs-pl018-add-annex-M10-2026` | 450 | 01-8 (5%) added with [42] 300.000.000 (lần đầu: [43] 300.000.000): rows [42] (Muc_III 7551) and [43] (no tiểu mục). Whether HTKK takes [42] in a bổ sung. |
| `01GTGT-TT89-khbs-pl012-only-M10-2026`, `-move-location-` | 326, 326 | Group 002601 (exact Menu name "01-2/GTGT") from `CollectionDynamic01_1_KHBS` (two passes, key path_20 - xã - tỉnh - CQT), no tờ khai group; Muc_I.2 ± per plant/xã/tỉnh/CQT with tiểu mục 1701 (AM = TRIM(01!P24)), ct11 0. |
| `01GTGT-TT89-khbs-pl012-increase-M10-2026`, `-lan2-`, `-Q4-2026` | 419 | Tờ khai rows and [12] × 2; Muc_I.2 +20.000.000 with ct10 0, so ct3a_1 is the ngày lập and ct3b 0 (AA38 = 0.03% × P71 × O49). |
| `01GTGT-TT89-khbs-pl012-add-annex-M10-2026` | 404 | 01-2 added: every current row against 0, four Muc_I.2 rows. |
| `01GTGT-TT89-khbs-pl012-nq204-M10-2026` (adapter `-khbs-pl012-nq204`, 01_2 and 01_11 ticked) | 380 | 01-2 and PL 204 on both versions, tờ khai equal: group 002601 then the PL 204 group (ma_HSo empty), GetDMToKhaiPhuLucKHBS order. |

The registry bound in `htkk_native_cases.py` moves from 256 to 320 cases for these (a parse bound like `PUBLICATION_MAX_BYTES`; each
case is dispatched on its own). Not dispatched from this branch.

## W2: simple 01/GTGT kê khai bổ sung shapes (observation cases, work/w2)

Eight non-gating cases (seven after the retirement below) on the declaration KHBS driver (`declaration-amendment-khbs-inspect`, every round the original import). Each
shape is behind its own htkk_web gate, all off; the web files carry htkk_web's static reading, so the first native run either matches
or names the leaves where HTKK differs. Every case keeps `catalogueTexts` (Z5: the MapMCT Z5 and PL 204 texts; D1: the MapMCT D1 main
and 01-2 texts), so a differing export is still retained. Not dispatched from this branch.

| Case | Adapter | Leaves (web B + 4) | What it settles (htkk_web reading) |
|---|---|---|---|
| `01GTGT-TT89-khbs-ct21-on-to-sale-M10-2026` | `01-gtgt-tt89-3.0.9-khbs` (5.8.4) | 321 | [21] ticked → unticked with a sale. `CollectionStatic01_1_KHBS` writes the [21] row (Controltype 2: R/V the texts of `FormatValueLanTruocStatic` / `FormatValueDieuChinhStatic`, BW "2" so BM/AD give ct06 = ct7 = 0), then `FormatCol4567` puts the CheckBoxCellType on R/V. Web: ct04 "True", ct05 "False". The exported text of those cells is the observation. |
| ~~`01GTGT-TT89-khbs-nq204-remove-M10-2026`~~ (retired) | — | — | Run 46636834509 stopped at the round-1 period dialog: HTKK `frmHTKKPeriod.LoadPhuLucSpread` → `GetPhuLucDaKeKhai` → `BindDataToPhuLucSpread` ticks AND locks every phụ lục the saved previous version declared, so a bổ sung cannot drop PL 204. The shape does not exist in HTKK; htkk_web refuses it with that reason. |
| `01GTGT-TT89-khbs-nq204-only-M10-2026` | `01-gtgt-tt89-3.0.9-khbs-nq204` (5.8.4) | 248 | Only table I of PL 204 changes ((3), (4) mua vào, [09]); the tờ khai is equal. `RemoveTableF7IfNull` runs for every menu but I7, I4, C7, I8, C8, S1, S5, S6, S9, W3 and drops the tờ khai group without rows: one hồ sơ group. |
| `01GTGT-TT89-khbs-other-province-change-M10-2026` | `01-gtgt-tt89-3.0.9-khbs` (5.8.4, geography of the other-province case) | 308 | [09] and [10] renamed, same tỉnh, xã and CQT. `GetNameNopTheoTinhCQT` (NopTheoTinhCQT 3) names the lần trước file by CQTQL + mã CQT only; MapMCT Z5 has no item for [09]–[11]: the nine increase rows. |
| `01GTGT-TT89-khbs-refund-recovery-M10-2026` | `01-gtgt-tt89-3.0.9-khbs` (5.8.4) | 308 | One typed Mục B row (`DsThuHoiHoan/CTietDsThuHoiHoan`; KHBS_DIA_BAN_THU_HOI_HOAN_309.xls has no formula there). Whether the KHBS import and "Tổng hợp KHBS" keep it, and the texts of its combo cells. |
| `01GTGT-khbs-ct21-on-to-sale-M10-2026` | `01-gtgt-2.8.3-khbs-w2-decl` (5.8.2) | 287 | D1 [21] (cell I_36): as Z5, with the MapMCT D1 caption of [21] as the catalogue writes it. |
| `01GTGT-khbs-annex12-remove-M10-2026` | `01-gtgt-2.8.3-khbs-w2-decl` (5.8.2) | 341 | 01-2 on the lần đầu only. D1 Menu sheet 01_2 is Period_DefaultValue/Period_DefaultLock 1 (always open, nothing to tick). `CollectionDynamic01_1_KHBS` pass 2 (every previous key → 0) and `CollectionDetailSoThuePhaiNopTungTinh_01_KHBS` pass 2. Also shown: whether "Nhập XML" into the bổ sung clears the 01-2 rows carried from the lần đầu (if not, HTKK sees no change and keeps PLuc_01_2_GTGT). |
| `01GTGT-khbs-annex12-only-M10-2026` | `01-gtgt-2.8.3-khbs-w2-decl` (5.8.2) | 350 | Only plant 1's [11] changes; the tờ khai group is dropped, the 01-2 group follows the first-previous-row rule. |

Input contracts: `htkk_gtgt01_tt89_khbs_web_cases.py` (Z5) and `htkk_gtgt01_khbs_w2_web_cases.py` (D1, merged through
`htkk_gtgt01_khbs_annex10_web_cases.py`, the same D1 menu and period). htkk_web producers:
`scripts/generate-htkk-web-gtgt01-tt89-khbs-reference.mjs` (`gtgt01Tt89KhbsW2ReferenceCases`) and
`scripts/generate-htkk-web-gtgt01-khbs-w2-reference.mjs`.

### W2 runs in release 46631906629 (web 558dd104, builder b3612f8; collector 46636862026)

- Matched the whole tree, outputs retained: `01GTGT-TT89-khbs-ct21-on-to-sale-M10-2026` (run 46636830815, 317 leaves),
  `01GTGT-khbs-ct21-on-to-sale-M10-2026` (46636848899, 283), `01GTGT-TT89-khbs-nq204-only-M10-2026` (46636837984, 244),
  `01GTGT-TT89-khbs-other-province-change-M10-2026` (46636841633, 304). HTKK wrote the [21] row first with ct04 "True", ct05 "False",
  ct06 0, ct7 0 on 5.8.4 and 5.8.2; dropped the empty tờ khai group when only PL 204 changed; kept the new [09]/[10].
- `01GTGT-TT89-khbs-nq204-remove-M10-2026` (46636834509): `declaration-period-inputs-not-matched` in round 1 with PL 204 still selected.
  HTKK locks the previous version's phụ lục in a bổ sung (`BindDataToPhuLucSpread`); the case is retired (table above).
- `01GTGT-khbs-annex12-remove-M10-2026` (46636852843) and `-annex12-only-M10-2026` (46636856010): `declaration-khbs-step-rejected` in
  round 0, message 0015 at Ghi: the import leaves the 01-2 CQT cấp Cục combos empty. The rounds whose file carries 01-2 now run the D1
  annex restoration (`RestoreImportedAnnex12HeadAuthorities`) first (`KhbsAnnex12RestoreRound`).
- `01GTGT-TT89-khbs-refund-recovery-M10-2026` (46636844963): `declaration-export-not-matched`, output retained
  (declaration-web-native-gtgt01-tt89-khbs-refund-recovery-m10-2026-output-htkk584, 9aaa426d). Leaves 154–161 differ (section mask 48):
  HTKK wrote the Mục B source default row (ct_1 0, empty texts, nil dates, ct_4 0, ct_5 0) where the web file had the typed row, so the
  "Nhập XML" + "Tổng hợp KHBS" route does not carry Mục B. The case cannot observe typed Mục B this way; it stays registered as the
  record of that (htkk_web keeps GTGT01_TT89_KHBS_REFUND_RECOVERY_RELEASED off). Observing typed Mục B needs a round that types the
  row in the 01-KHBS grid after the summary.

## W4: list-row amendments (01/NTNN, 03/NTNN, 01/TCKT, 05/KK-TNCN with 05-1/PBT)

Fourteen non-gating observation cases on HTKK 5.8.2, driver `declaration-amendment-khbs-inspect`. The htkk_web producers make
them with `unreleasedScope` while every W4 flag is false there (KHBS_NTNN_ROWS/REKEY/OCCURRENCE_RELEASED,
KHBS_01TCKT_ROWS/OCCURRENCE/TABLE_ONLY_RELEASED, KHBS_05KK_PBT_ROWS/ADD/TT89_PBT/ONLY_RELEASED). The static reading of HTKK 5.8.2
and 5.8.5 (CollectionDynamic01_1_KHBS, FormatValueLanTruoc, FormatValueDieuChinh, GetHanNopToKhai): rows are keyed by their TCTPath
columns joined with " - ", and an all-empty key is skipped. Pass 1 compares each current row with the first previous row that has
the same key; with no such row the previous value is "" (text, date) or "0" (Controltype 16). Pass 2 takes the previous rows whose key
is gone. A pair is written unless both values are empty, they are equal ignoring case, or they are equal numbers. Kỳ D is due on the
day + 10, then DMNgayLe D and the weekend shift. An empty tờ khai group is dropped (RemoveTableF7IfNull).

| Case | Input | What it observes |
|---|---|---|
| `01NTNN-NCCNN-khbs-add-row-M10-2026` | Y8 typed; round 1 inserts row 61 with F5 | items of a new row against ""/0 |
| `01NTNN-khbs-remove-row-M09-2026` | I9 imported | pass 2 against 0 |
| `01NTNN-NCCNN-khbs-rekey-contract-M10-2026` | Y8 typed | contract number in the key: both keys written |
| `01NTNN-khbs-rekey-date-M09-2026` | I9 imported | payment date in the key |
| `01NTNN-NCCNN-khbs-occurrence-D15-10-2026` | Y8 typed, KieuKy 18 day | due 26/10/2026, 18 days |
| `03NTNN-khbs-add-row-M09-2026` | J1 imported, rates typed (BU34–36 in round 1) | (9) of a new row |
| `01TCKT-310-khbs-add-row-hop-tac-kd-Q4-2026`, `-remove-row-` | Y7 01/BK-KTHTKD | text items [04]–[06] against "" |
| `01TCKT-310-khbs-table-only-hop-tac-kd-Q4-2026` | Y7 | only the 025201 group |
| `01TCKT-310-khbs-occurrence-D15-10-2026` | Y7 02/BK-KTBĐS, KieuKy 21 day | due 26/10/2026 |
| `05KK-PBT-khbs-add-row-Q3-2026` | L7; round 0 has the head office alone (two combos) | a new 05-1/PBT row and its Muc_I.2 group |
| `05KK-PBT-khbs-add-annex-Q3-2026` | L7; round 0 without 05-1/PBT (RoundPlan) | the table added on the bổ sung |
| `05KK-TT89-PBT-khbs-Q4-2026` | Z8 with 05-1/PBT (new adapter) | empty xã key part; every current row against 0; no Muc_I.2 row |
| `05KK-PBT-khbs-only-Q3-2026` | L7 | only the 000101 group; Muc_I.2 ±1.000.000 |

KhbsImportTick now takes the round, because the W4 files differ in rows from one round to the next. Removing a phụ lục declared in
the previous version is not a case: HTKK ticks and locks those phụ lục (BindDataToPhuLucSpread).

## 03/TNDN năm 2026 (W9): ngày lập KHBS theo ca

Các ca `03TNDN-khbs-*-Y2026` (HTKK 5.8.5) bổ sung năm 2026, nên ngày lập 13/11/2026 cố định của driver rơi vào trong năm được bổ sung
và HTKK có thể từ chối. Ngày lập KHBS nay theo ca: `HtkkDeclarationCasePlans.KhbsDateText` (04/01/2027 cho các ca này, 13/11/2026 cho
mọi ca khác) và `KhbsDateMatches` ở `ConfigureDeclarationKhbsPeriod`; phía Python `htkk_ntnn_khbs_web_cases.fixed_date(case)` (trường
`fixedDate` của ca) kiểm `ngayLapTKhai` của tệp web và `ngayLapKHBS` của manifest. Registry đặt `notBefore` 2027-01-04 cho năm ca này:
trước ngày đó chúng không được dispatch. 04/01/2027 vẫn trước hạn nộp 31/03/2027, nên không có ngày chậm nộp.

## 03/TNDN năm 2026 với phụ lục ưu đãi 03-3A…03-3D (W15, observation cases)

htkk_web (`lib/htkk-tndn03-khbs.ts`, docs/KE-KHAI-BO-SUNG-03-TNDN.md "Phụ lục ưu đãi 03-3A…03-3D", cờ `KHBS_03TNDN_ANNEX033_RELEASED`
đang tắt) đọc tĩnh HTKK 5.8.4 và 5.8.5 (MapMCT N8 SheetIndex 5…8, MapMCT_TieuMuc N8, các tệp điều khiển 03_3x_TNDN_TT80_294.xml, IL của
`frmWinToKhai.TongHopKhbsMoi`, `CollectionDynamicHeader01_1_KHBS`, `CollectionDynamicPhanBo_01_KHBS`,
`CollectionDetailSoThuePhaiNopTungTinhHeader_01_KHBS`; hai bản giống nhau): khối ưu đãi cùng tỉnh (`uuDai_ma` 01) có chỉ tiêu KHBS
([16] `path_ct_khbs` của 03-3A/3B, [21] `thueTNDN_phaiNop/ct21` của 03-3C, [23] `path_ct_khbs` của 03-3D) bằng 0 ở hai bản thì không sinh
dòng 01-1/KHBS hay Muc_I.2: bổ sung chỉ có các dòng của tờ khai. Khối khác tỉnh web vẫn từ chối.

Bốn ca, adapter `03-tndn-2.9.4-khbs-annex033a`…`-annex033d` (03-1A và phụ lục ưu đãi được tích ở hộp chọn kỳ, khối lấy từ tệp nhập, không
sửa thêm), HTKK 5.8.5, ngày lập 04/01/2027, `releaseGate: false`. Lần đầu là bản lần đầu của các ca đã khớp native
`03TNDN-annex033a-cung-tinh-Y2026`, `-annex033b-cung-tinh-`, `-annex033c-lao-dong-nu-`, `-annex033d-chuyen-giao-khcn-`.

| Case | Thay đổi | Lá web (không TTinDVu) |
| --- | --- | --- |
| `03TNDN-khbs-annex033a-Y2026` | 03-3A giữ nguyên; [B2] 25tr → 35tr, [B14] = [C7] 1,2 tỷ → 1,21 tỷ (1052 +2tr) | 497 |
| `03TNDN-khbs-annex033b-values-Y2026` | 03-3B dòng 1 Y 500tr → 600tr: C10, C11, C13 … (1052 −15tr) | 435 |
| `03TNDN-khbs-annex033c-Y2026` | 03-3C giữ nguyên; tờ khai như ca 03-3A (1052 +2tr) | 457 |
| `03TNDN-khbs-annex033d-values-Y2026` | 03-3D dòng 1 P 900tr → 1 tỷ: C10, C13 … (1052 −10tr) | 396 |

Chỉ các lần chạy này quyết được: giá trị `path_ct_khbs` HTKK lưu cho bản trước, và việc 01/KHBS, 01-1/KHBS giữ đúng cấu trúc của ca không
có phụ lục ưu đãi (không nhóm 03-3x, Muc_I.2 như cũ) khi phụ lục có mặt.

### W4 release 46693777660 (collector 46700284646)

Nine cases matched every leaf: 01TCKT-310-khbs-add-row / -remove-row / -table-only (Q4) and -occurrence-D15-10-2026, 05KK-PBT-khbs-add-row
/ -add-annex / -only-Q3-2026, 01NTNN-khbs-remove-row-M09-2026 and 01NTNN-khbs-rekey-date-M09-2026. Five failed:

- 01NTNN-NCCNN-khbs-add-row-M10-2026 (run 46700215670), -rekey-contract- (46700224921), 03NTNN-khbs-add-row-M09-2026 (46700241270):
  structure and leaf counts matched (the F5 row insert in round 1 worked), only ct04 / ct05 / ct06 of the tỷ lệ rows differed (6, 12,
  3 leaves): HTKK writes "0,00" / "5,00" (the source cell's format) and ct06 "5". Fixed in htkk_web; the pins follow the new files.
- 01NTNN-NCCNN-khbs-occurrence-D15-10-2026 (46700235224): matched every leaf, but the probe's typed-entry list did not name it;
  fixed (the list now names the three W4 typed cases and is checked against the inputMode of the contract).
- 05KK-TT89-PBT-khbs-Q4-2026 (46700273357): the 05-1/PBT group had another number of rows and HTKK wrote a Muc_I.2 row; the export
  was refused by the privacy check (a text-other leaf, most likely a row key built from the case's own texts). The case now carries
  the KHBS key allowance (catalogueTexts) so its rerun is retained; htkk_web writes Muc_I.2 as for L7 with an empty xã.
  Superseded by the decode below (that reading took the tree ordinals as plain element indexes).

Release 46743322713 (collector 46749059279) reran it as 46749039821: again not matched and not retained (XML_PRIVACY, a grouped
ct05 in the 01-1/KHBS section). HtkkDeclarationTreeComparison counts only the elements it walks, so a subtree skipped on a
child-count difference shifts every later ordinal. Read that way, both runs agree:

- Muc_I.2 is HTKK's empty template row. Run 46700273357 had one text difference and matched the web's empty Muc_I.2; run
  46749039821 differed at exactly the 12 filled leaves of the web's Muc_I.2 row (ordinals 167, 168, 171, 172 first, native empty).
- The 05-1/PBT group's CTietHSo had another child count (leaf count 224 = the web's 237 less that group's one ChiTiet), and the
  remaining text difference is tongCong_7, 8 characters long in the native file of run 46700273357 (FirstTextShape 32). With the
  case's numbers only 14000000 fits: [42] 1.000.000 plus both [14] rows 8.000.000 and 5.000.000 written against 0, with no previous
  row. The refusals are those rows' items: a [10]..[13] ct3_ma (text-other, run 1), then a grouped ct05 such as 120.000.000 (run 2).

htkk_web now writes every current Z8 05-1/PBT row against 0 and no Muc_I.2 row (ct11 0); the pin, leafTarget 354 (the C# plan 358)
and the expected rows follow. KHBS_05KK_TT89_PBT_RELEASED stays off until a rerun matches.

### W4: cases for the last two NTNN flags (htkk_web KHBS_NTNN_REKEY_RELEASED, KHBS_NTNN_OCCURRENCE_RELEASED, both off)

Release 46743322713 (collector 46749059279) matched the Y8 add-row, rekey-contract and occurrence cases and the J1 add-row case, so
htkk_web released KHBS_NTNN_ROWS_RELEASED. The two other NTNN flags also open shapes on I9 and J1 that no case covers yet; four
non-gating cases (HTKK 5.8.2, pins of htkk_web 0cc78318, every flag off there, producer unreleasedScope) cover them:

| Case | Menu, kỳ | Change | Expected |
|---|---|---|---|
| `03NTNN-khbs-rekey-rate-M09-2026` | J1, 09/2026 | row B rate (9) 2% → 3% (an item of J1, not in its key); round 1 types BU35 3 | (9) "2,00" → "3,00", ct06 "1"; (11) +3.000.000; 24 days, ct3b 21.600 |
| `03NTNN-khbs-rekey-contract-M09-2026` | J1, 09/2026 | row B contract HD-GL-032 → HD-GL-034 (in the key) | (8), (9), (11) under the new key against 0 and under the old key to 0; ct10 0 |
| `03NTNN-khbs-occurrence-D20-10-2026` | J1, D 20/10/2026 | row A (8) 800tr → 900tr; (7) BE is the day in every key | hạn 30/10/2026, 14 days, ct3b 21.000 |
| `01NTNN-khbs-occurrence-D20-09-2026` | I9, D 20/09/2026 | revenue 100tr → 110tr; (6) AE is the day | hạn 30/09/2026, 44 days, ct3b 13.200 |

The days are those of the matched lần đầu cases 03NTNN-occurrence-D20-10-2026 and 01NTNN-occurrence-D20-09-2026 (HTKK 5.8.2 refuses
an I9 day period after 30/09/2026). The J1 rounds are imported then their rates typed again (KhbsImportTick); the I9 rounds are
imported. Adapters `01-ntnn-tt80-2.5.1-khbs` and `03-ntnn-tt80-3.0.8-khbs` also take those days.

### D1 01-2 W2 cases in release 46787791745 (builder 934fd21, web input unchanged: same bytes and SHA-256 as release 46631906629)

Both runs ended at the probe deadline (`waitSeconds` 420; probe step 02:39:54 → 02:47:54, against 65 s in run 46636852843) with
`declarationKhbsRound` 0 and `declarationKhbsStepMask` 0, so the 01-2 restoration of 242cfb5 (phase `khbs-annex12-restore`, entered
from `DeclarationKhbsInputDone`) was never reached:
- `01GTGT-khbs-annex12-remove-M10-2026` (46792303839): the lần đầu import succeeded (`roundtripImportSucceeded`, path matched) and the
  last record is stage `declaration-import-sheet-checking` with `declarationImportSheetMatched` false. The `import-inspect` phase ends
  the run itself after 3 s (sheet not matched) or 20 s (owner not ready); neither terminal stage was recorded, so the automation
  stopped being called on the UI thread right after the success message was closed.
- `01GTGT-khbs-annex12-only-M10-2026` (46792306619): the last record is stage `gtgt-import-original-reading`, the file dialog submitted
  but `roundtripImportSucceeded` and `roundtripImportPathMatched` false: the same stall one step earlier, inside the original import.
Same period dialog as before (`periodGeographyMatched` true, `declarationPeriodGeographyMask` 65535: the first pass matched, so 934fd21's
second pass did not run). The D1 case without 01-2 (`01GTGT-khbs-ct21-on-to-sale-M10-2026`, 46792301356) passed on the same builder, and
in release 46631906629 both 01-2 cases passed this import in seconds and stopped later at Ghi (0015).

Correction (release 46809069175, builder 99368f2: runs 46814075250 and 46814077749 stopped the same way): this was not a UI stall. The
probe report's `guiReferenceResultReads` gives `invalidAfterValid` 804 / 792 (and 795 / 803 in 46792303839 / 46792306619), `missingAfterValid`
0 and `lastWriteAgeSeconds` 383 to 389: the helper kept writing its result file until the deadline, but `Get-HtkkSafeGuiReferenceResult`
refused every record after the last valid one. The 01-2 restoration (`InspectOriginalImportedAnnex12`, `RestoreImportedAnnex12HeadAuthorities`,
`SelectImportedAnnex12Head`) sets nine `annex12Web*` result fields (`ImportSheetMatched`, `ImportGroupCount`, `ImportRowCount`,
`ImportDisplayEmptyMask`, `HeadAuthorityRestored`, `HeadAuthorityRepairCount`, `HeadAuthorityFailureMask`, `HeadAuthorityComboMask`,
`HeadAuthorityListMask`) whose `activeModes` were only `gtgt-web-import-inspect` and `gtgt-amendment-khbs-inspect`; a non-default value in
`declaration-amendment-khbs-inspect` makes the record invalid, so the reader kept showing the record written just before the first of
them (round 0: `declaration-import-sheet-checking`; for the annex-only case the earlier record shown was the one before its import
finished). The registry now lists `declaration-amendment-khbs-inspect` in those nine fields' `activeModes` (regenerated reader;
`test_gtgt01_khbs_w2_web_cases` checks the restore's fields against the reader). Whether the restoration itself then lets Ghi pass is
still to be seen in the next run.

### D1 01-2 W2 cases in release 46824387088 (builder 97db13f, the registry fix above; collector 46828772296: both not retained)

Both runs got further: no refused records (`invalidAfterValid` 0), the lần đầu import, the 01-2 restoration (`annex12WebHeadAuthorityComboMask`
2027, `ListMask` 2, `FailureMask` 0, the import shape 2 groups / 5 rows) and Ghi passed (`declarationKhbsStepMask` 519), then round 1 stopped at
`declaration-period-inputs-not-matched` after 32 / 38 s: `declarationPeriodMatched` true (period, Bổ sung, geography), `declarationAnnexMatched`
false with `declarationAnnexSelectedCount` 1 against a plan without annexes. HTKK 5.8.2 `frmHTKKPeriod.LoadPhuLucSpread` calls
`WinFnProcess.GetPhuLucDaKeKhai` then `WinSpreadProcess.BindDataToPhuLucSpread`, which sets Value true and Locked true on each phụ lục row whose
SheetName is in `DicSheet`, i.e. each annex the saved previous version declared: the lần đầu of both cases carries PLuc_01_2_GTGT, so every
bổ sung opens with 01-2/GTGT ticked and locked (the same rule as the retired PL 204 removal). On the lần đầu D1's 01_2 is
Period_DefaultValue/Period_DefaultLock 1 and the plan with no annex matched. The bổ sung rounds of the two cases now expect 01-2/GTGT
(`HtkkDeclarationCasePlans.RoundPlan` → `WithCarriedAnnex12`); the row is locked, so it is matched, never clicked. For
`01GTGT-khbs-annex12-remove-M10-2026` this means HTKK keeps 01-2 open in the bổ sung: what its import of a file without PLuc_01_2_GTGT
then does to the carried 01-2 rows is what the next run shows.

### W25: 02/NTNN, 04/NTNN quyết toán (C9, X9, D6, Y1), bổ sung lần 1 khi chỉ sửa tờ khai (htkk_web flags off)

htkk_web reads the KHBS of the four quyết toán menus statically from HTKK 5.8.5 (scripts/import-htkk-ntnn-qt-khbs-rules.py there,
lib/htkk-ntnn-qt-khbs.ts; the same Menu.xml / MapMCT / MapMCT_TieuMuc entries, control files, KHBS workbooks, templates and schemas in
5.8.2 and 5.8.4, apart from the 5.8.3 Validity dates). KieuKHBS 3 with VersionKHBS = VersionXML, KieuKy 22 (PeriodInfo.KieuKy D_D); no
DVT, DIA_BAN or "Z5,Z6," list, so the generic KHBS_01_TT80_xml.xml / KHBS_01_1_TT80_xml.xml; every tờ khai item static (LoaiChiTieu 2,
CollectionStatic01_1_KHBS), LoaiThue 0 on (5a.5), (5b.5) (C9, X9) and (5.5) (D6, Y1), tiểu mục 1701 / 1052; one hồ sơ group 0070
"02/NTNN" or 0071 "04/NTNN"; GetHanNopToKhai D_D = đến ngày + 45 days, Saturday +2, Sunday +1 (no DMNgayLe); xmlExportTTinChungKHBS
writes kieuKy "Y" for these menus. Each htkk_web menu has its own flag (KHBS_02NTNN_TT80_RELEASED, KHBS_02NTNN_TT89_RELEASED,
KHBS_04NTNN_TT80_RELEASED, KHBS_04NTNN_TT89_RELEASED). Four non-gating cases on HTKK 5.8.5 (htkk_ntnn_qt_khbs_web_cases.py, merged by
htkk_ntnn_khbs_web_cases.py; NtnnQtKhbsPlan with the lần đầu plans' workbook, layout and phụ lục ticks and the menu's KHBS schema):

| Case | Menu, kỳ | Change | Expected |
|---|---|---|---|
| `02NTNN-TT80-khbs-increase-to-31-08-2026` | C9, 01/01–31/08/2026, 02-1 and 02-2 | (5b.4) 40tr → 44tr | 6 rows; 1052 +4.000.000; hạn 15/10/2026, 29 days, ct3b 34.800 |
| `02NTNN-TT89-khbs-decrease-to-07-10-2026` | X9, 01/07–07/10/2026, 02-1 and 02-2 | (5a.4) 90tr → 85tr | 7 rows, (5.5) / (5a.5) in parentheses; 1701 −5.000.000; hạn 23/11/2026, 0 days |
| `04NTNN-TT80-khbs-increase-to-31-08-2026` | D6, 01/01–31/08/2026, 02-2 | (5.4) 100tr → 110tr | 3 rows; 1052 +10.000.000; 29 days, ct3b 87.000 |
| `04NTNN-TT89-khbs-decrease-to-07-10-2026` | Y1, 01/07–07/10/2026, 02-2 | (5.4) 75tr → 70tr | 4 rows, (5.5) "(2.000.000)"; 1052 −5.000.000; 0 days |

The lần đầu inputs are those of the matched 02NTNN-TT80-two-annexes-2026, 02NTNN-TT89-two-annexes-to-07-10-2026,
04NTNN-TT80-one-subcontractor-2026 and 04NTNN-TT89-one-subcontractor-to-07-10-2026; the TT80 cases end on 31/08/2026 (HTKK 5.8.5 takes
đến ngày up to 06/10/2026, 0719) so the D_D hạn nộp lies before the fixed ngày lập 13/11/2026. Both ranges are accepted today: no
notBefore. What only these runs decide: that the unchanged phụ lục rows give no 01-1/KHBS row (their dynamic items include dates and
an empty MST read back from the saved lần trước), the fragment Headers' kieuKy / kyKKhai, the D_D hạn nộp and the bổ sung period dialog
of a KieuKy 22 menu on this driver.

### W27: 01/TTS (G7), bổ sung lần 1 khi chỉ sửa tờ khai (htkk_web flag off)

htkk_web reads the KHBS of 01/TTS TT40/2021 statically from HTKK 5.8.5 (scripts/import-htkk-tts01-khbs-rules.py there,
lib/htkk-tts01-khbs.ts; the same G7 Menu.xml / MapMCT / MapMCT_TieuMuc entries, control files, KHBS workbook, templates and schema in
5.8.2 and 5.8.4). KieuKHBS 3 with VersionKHBS = VersionXML 2.8.3, KieuKy 42 (năm, quý, tháng, kỳ thanh toán); no DVT, DIA_BAN or
"Z5,Z6," list, so the generic KHBS_01_TT80_xml.xml / KHBS_01_1_TT80_xml.xml and the sổ KHBS_TT80_283.xls (D1 formulas); the tờ khai
items [23]-[29] static (CollectionStatic01_1_KHBS), LoaiThue 0 on [25] and [29], tiểu mục 1701 / 1014; one hồ sơ group 0133 "01/TTS".
Every MapMCT item of the bảng kê 01-1/BK-TTS and 01-2/BK-TTS has Manual 1: TongHopKhbsMoi skips Manual items, and
CheckNeuNhapThuCong_01_1_KHBS only opens their groups' rows for typing. GetHanNopToKhai has no G7 branch (năm: 31/12 + 90 days; quý as
01/GTGT; tháng the 20th); xmlExportTTinChungKHBS rewrites kieuKy only for G7 D_D. htkk_web flag KHBS_01TTS_RELEASED. Four non-gating
cases on HTKK 5.8.5 (htkk_tts01_khbs_web_cases.py, merged by htkk_ntnn_khbs_web_cases.py; Tts01KhbsPlan with the lần đầu plans'
workbook, layout and bảng kê ticks and the KHBS schema KHBS_01_TTS_TT40_283.xsd):

| Case | Kỳ, bảng kê | Change | Expected |
|---|---|---|---|
| `01TTS-khbs-increase-Y2025` | năm 2025, 01-1 | [27] 10.000.010 → 20.000.000 | [27], [28], [29]; 1014 +499.999; hạn 31/03/2026, 227 days, ct3b 34.050 |
| `01TTS-khbs-decrease-Y2025` | năm 2025, 01-1 | [27] 10.000.010 → 0 | [27], [28], [29]; 1014 −500.001; 227 days, ct3b −34.050 |
| `01TTS-organization-khbs-increase-Q3-2026` | quý 3/2026, 01-2 | [27] 0 → 4.000.000 | [27], [28], [29]; 1014 +200.000; hạn 30/10/2026, 14 days, ct3b 840 |
| `01TTS-organization-khbs-increase-M10-2026` | tháng 10/2026, 01-2 | [27] 0 → 1.000.010 | [27], [28], [29]; 1014 +50.001; hạn 20/11/2026, 0 days |

The lần đầu inputs are those of the matched 5.8.2 cases 01TTS-individual-one-contract-Y2025, 01TTS-organization-two-individuals-Q3-2026
and 01TTS-organization-monthly-M10-2026 (01_TTS_TT40_283.xls / .xml have the same bytes in 5.8.5); the three kỳ are accepted today: no
notBefore. What only these runs decide: whether the Manual groups of the unchanged bảng kê stay out of the exported 01-1/KHBS, the
năm hạn nộp of 90 days, the fragment Headers' kieuKy, whether the import into the bổ sung recomputes anything in the bảng kê, and that
[27] can be imported in tổ chức khai thay mode.
