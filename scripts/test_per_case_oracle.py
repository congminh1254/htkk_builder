"""Offline contracts of the per-case HTKK oracle (registry 'htkkVersion', default 5.8.1).

A case without the field dispatches, reports and is authenticated exactly as before; a 5.8.2
case gets the probe input htkk_version, the ' [HTKK 5.8.2]' run title and the '@htkk582' status
context, and never gates a release. No network, no native evidence.
"""
import copy, datetime, importlib.util, json, pathlib, tempfile, unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).parent


def load(name, file, folder=ROOT):
    spec = importlib.util.spec_from_file_location(name, folder / file); module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module


d = load('per_case_oracle_dispatch', 'dispatch-native-cases.py')
registry = d.case_registry
batch = load('per_case_oracle_batch', 'native_batch.py')
import native_preflight_retry as retry
import test_login_ready_retry as login
import test_native_preflight_retry as preflight

RAW = json.loads((ROOT / 'htkk-native-cases.json').read_text())
BUILDER_SHA = '9' * 40
START = datetime.datetime(2026, 11, 11, 10, 0, 0, tzinfo=datetime.timezone.utc)
GATE = registry.GATE_CASES[0]
CANDIDATE = '01NTNN-NCCNN-entry-M10-2026'
# U5 3.1.0 exists only in HTKK 5.8.2, so its adapter is pinned to that oracle; the 01-10/GTGT candidate also runs on 5.8.2.
U5_310 = '01CNKD-TT50-310-pl01-three-groups-Q3-2026'
ANNEX10 = '01GTGT-annex10-nq204-M10-2026'
# Z8 05/KK-TNCN TT89 3.0.9 exists only in HTKK 5.8.2 as well (adapter 05-kk-tncn-tt89-3.0.9 pinned to that oracle).
Z8_TT89 = '05KK-TT89-withheld-Q4-2026'
OTHER = '03TNDN-profit20-Y2025'


def on_582(*cases, module=registry):
    """The trusted registry with these candidate cases moved to the 5.8.2 oracle (in memory only)."""
    return patch.dict(module.CASES, {c: dict(module.CASES[c], htkkVersion='5.8.2') for c in cases})


def publication(*cases):
    return {'format': 'htkk-web-input-publication-v2', 'sourceCommit': 'a' * 40, 'requestId': '4242', 'planSha256': 'f' * 64, 'cases': [{'caseId': c, 'artifactCommit': str(i + 1) * 40} for i, c in enumerate(cases)]}


def record(calls):
    def send(url, token, payload): calls.append((url, payload))
    return send


class Registry(unittest.TestCase):
    def test_committed_registry_keeps_every_case_on_the_default_oracle(self):
        # Only U5 3.1.0 and Z8 05/KK-TNCN TT89 (XML versions that exist only in HTKK 5.8.2) and the 01-10/GTGT candidate
        # (HTKK 5.8.2 accepts negative goods values there) name 5.8.2, as does the KHBS amendment case (TT80 01/KHBS of
        # HTKK 5.8.2, the release in use for 2026 periods) and the 02/QTT refund-by-transfer case name 5.8.2; every other case stays
        # on the default oracle.
        NEWER = {U5_310, '01TCKT-310-hop-tac-kd-two-individuals-Q4-2026', '01TCKT-310-bds-three-lessors-M10-2026', '01TCKT-310-bds-occurrence-D15-10-2026', '01TCKT-310-pl-nq43-hop-tac-kd-Q4-2026', '01CNKD-TT50-310-pl03-two-groups-Q3-2026', ANNEX10, Z8_TT89, '03TNDN-rate15-Y2025', '03TNDN-rate17-Y2025', '01GTGT-khbs-zero-to-sale10-M10-2026', '01GTGT-khbs-sale5-to-sale10-M09-2026', '01GTGT-khbs-lan2-sale10-M10-2026', '01GTGT-khbs-annex12-capture-M10-2026', '01GTGT-khbs-annex12-lan2-changed-M10-2026', '01GTGT-khbs-annex12-lan2-add-plant-M10-2026', '01GTGT-khbs-annex12-lan2-remove-plant-M10-2026', '01GTGT-khbs-annex12-lan2-two-places-M10-2026', '01GTGT-khbs-annex12-lan2-ct10-M10-2026', '01GTGT-khbs-annex12-lan2-equal-rows-M10-2026', '01GTGT-khbs-annex12-lan2-display-same-M10-2026', '01GTGT-khbs-zero-to-sale10-Q3-2026', '01GTGT-khbs-lan2-sale10-Q3-2026', '01GTGT-khbs-annex12-round-M10-2026', '01GTGT-khbs-annex12-lan2-round-M10-2026', '05KK-PBT-two-provinces-Q3-2026', '05KK-TT89-PBT-two-provinces-Q4-2026', '02QTT-refund-transfer-Y2025', '02QTT-dependants-Y2026', '02QTT-refund-transfer-Y2026', '01GTGT-khbs-annex12-lan1-ct11-M10-2026', '01GTGT-khbs-annex12-lan1-add-plant-M10-2026', '01GTGT-khbs-annex12-capture-Q3-2026', '01GTGT-khbs-annex12-round3-M10-2026', '01GTGT-khbs-annex12-lan2-neg-round-M10-2026', '01GTGT-khbs-annex12-capture-M09-2026', '01GTGT-khbs-annex12-lan2-ct10-M09-2026', '01GTGT-khbs-annex12-lan2-zero-ct10-M10-2026', '01GTGT-khbs-annex12-other-province-M10-2026', '01NTNN-khbs-grossup-lan1-M09-2026', '01NTNN-khbs-lan2-M09-2026', '01NTNN-khbs-decrease-M09-2026', '01NTNN-NCCNN-khbs-part1-M10-2026', '01NTNN-NCCNN-khbs-part2-M10-2026', '01NTNN-NCCNN-khbs-lan2-M10-2026', '01TTS-individual-one-contract-Y2025', '01TTS-individual-two-contracts-Y2025', '01TTS-organization-two-individuals-Q3-2026', '01TTS-organization-monthly-M10-2026', '04GTGT-TT80-one-group-M09-2026', '04GTGT-TT80-quarter-Q3-2026', '04GTGT-TT80-four-groups-rounding-M08-2026', '04GTGT-TT80-reduction-annex-Q2-2026', '04GTGT-TT89-one-group-M10-2026', '04GTGT-TT89-quarter-Q4-2026', '04GTGT-TT89-four-groups-rounding-M10-2026', '04GTGT-TT89-reduction-annex-M10-2026',
                 '05KK-khbs-increase-Q3-2026', '05KK-khbs-lan2-Q3-2026', '05KK-khbs-decrease-Q3-2026', '05KK-TT89-khbs-increase-Q4-2026', '05KK-PBT-khbs-Q3-2026', '01GTGT-annex16-cssx-formula-M10-2026', '01GTGT-annex16-cssx-ratio-M10-2026', '01GTGT-annex16-dvvt-M10-2026', '05KK-khbs-increase-M03-2026',
                 '01NTNN-NCCNN-khbs-part1-nodate-M10-2026', '01NTNN-NCCNN-khbs-part2-nodate-M10-2026', '05KK-PBT-nomst-khbs-Q3-2026',
                 '01CNKD-khbs-increase-Q3-2026', '01CNKD-khbs-decrease-Q3-2026', '01CNKD-khbs-lan2-Q3-2026', '01CNKD-PL01-khbs-Q3-2026',
                 '02QTT-khbs-increase-Y2025', '02QTT-khbs-lan2-Y2025', '02QTT-khbs-decrease-Y2025', '02QTT-khbs-refund-Y2025',
                 '05QTT-khbs-increase-Y2025', '05QTT-khbs-lan2-Y2025', '05QTT-khbs-decrease-Y2025',
                 '05QTT-khbs-add-employee-Y2025', '05QTT-khbs-remove-employee-Y2025', '05QTT-khbs-replace-employee-Y2025', '05QTT-khbs-authorise-Y2025',
                 '05QTT-khbs-lan2-add-employee-Y2025', '05QTT-khbs-dependants-Y2025', '05QTT-khbs-add-annex-05-2-Y2025', '05QTT-khbs-header-Y2025',
                 '02QTT-khbs-add-dependant-Y2025', '02QTT-khbs-remove-dependant-Y2025', '02QTT-khbs-add-annex-Y2025', '02QTT-khbs-remove-annex-Y2025', '02QTT-khbs-header-Y2025',
                 '03TNDN-khbs-increase-Y2025', '03TNDN-khbs-lan2-Y2025', '03TNDN-khbs-decrease-Y2025', '03TNDN-khbs-rate15-Y2025', '03TNDN-khbs-negative-Y2025',
                 '03NTNN-khbs-increase-M09-2026', '03NTNN-khbs-lan2-M09-2026', '03NTNN-khbs-decrease-M09-2026',
                 '01TCKT-310-khbs-hop-tac-kd-Q4-2026', '01TCKT-310-khbs-lan2-hop-tac-kd-Q4-2026', '01TCKT-310-khbs-decrease-hop-tac-kd-Q4-2026', '01TCKT-310-khbs-bds-M10-2026',
                 # W4 list-row observation cases (HTKK 5.8.2).
                 '01NTNN-NCCNN-khbs-add-row-M10-2026', '01NTNN-khbs-remove-row-M09-2026', '01NTNN-NCCNN-khbs-rekey-contract-M10-2026', '01NTNN-khbs-rekey-date-M09-2026',
                 '01NTNN-NCCNN-khbs-occurrence-D15-10-2026', '03NTNN-khbs-add-row-M09-2026', '01TCKT-310-khbs-add-row-hop-tac-kd-Q4-2026', '01TCKT-310-khbs-remove-row-hop-tac-kd-Q4-2026',
                 '01TCKT-310-khbs-table-only-hop-tac-kd-Q4-2026', '01TCKT-310-khbs-occurrence-D15-10-2026', '05KK-PBT-khbs-add-row-Q3-2026', '05KK-PBT-khbs-add-annex-Q3-2026',
                 '05KK-TT89-PBT-khbs-Q4-2026', '05KK-PBT-khbs-only-Q3-2026',
                 # The cases for the I9 / J1 parts of the last two NTNN flags (HTKK 5.8.2).
                 '01NTNN-khbs-occurrence-D20-09-2026', '03NTNN-khbs-rekey-rate-M09-2026', '03NTNN-khbs-rekey-contract-M09-2026', '03NTNN-khbs-occurrence-D20-10-2026',
                 '01GTGT-khbs-negative-zero-to-purchase-M10-2026',
                 # Kê khai bổ sung with the NQ 204/2025/QH15 annex on HTKK 5.8.2: D1 with 01-10/GTGT, U5 with the phụ lục giảm thuế GTGT.
                 '01GTGT-khbs-annex10-increase-M10-2026', '01GTGT-khbs-annex10-Q3-2026', '01GTGT-khbs-add-annex10-M10-2026', '01CNKD-annex13-khbs-Q3-2026', '01CNKD-khbs-increase-M10-2026', '01CNKD-PL03-khbs-Q3-2026',
                 # 01/TTS contracts already declared and periods not in whole months (web W5 flags), HTKK 5.8.2.
                 '01TTS-declared-changed-Y2025', '01TTS-organization-declared-M10-2026', '01TTS-partial-months-Y2025', '01TTS-organization-partial-month-M10-2026', '01TTS-mixed-declared-first-Y2025', '01TTS-organization-declared-Q4-2026', '01TTS-organization-partial-months-Q4-2026',
                 # 01/TCKT nhóm 01 / 04 rates (web TCKT01_DECIMAL_RATE_RELEASED), HTKK 5.8.2.
                 '01TCKT-310-rates-midpoint-Q4-2026', '01TCKT-310-rate-half-percent-Q4-2026',
                 # W2 observation cases of D1 on HTKK 5.8.2.
                 '01GTGT-khbs-ct21-on-to-sale-M10-2026', '01GTGT-khbs-annex12-remove-M10-2026', '01GTGT-khbs-annex12-only-M10-2026'}

        # HTKK 5.8.3 observation cases: X9/Y1 with đến ngày 07/10/2026 and Y8 with one part II table (HTKK-5.8.3-IMPACT.md);
        # C9/D6 to 06/10/2026 (0719) and X9/Y1 with từ ngày before 01/07/2026 (no 0441 in 5.8.3).
        NEWER_583 = {'02NTNN-TT89-two-annexes-to-07-10-2026', '04NTNN-TT89-one-subcontractor-to-07-10-2026', '01NTNN-NCCNN-entry-part-II1-M10-2026', '01NTNN-NCCNN-entry-part-II2-M10-2026', '02NTNN-TT80-two-annexes-to-06-10-2026', '04NTNN-TT80-one-subcontractor-to-06-10-2026', '02NTNN-TT89-two-annexes-from-01-06-2026', '04NTNN-TT89-one-subcontractor-from-01-06-2026'}
        # HTKK 5.8.4 observation cases: 01/GTGT TT89 (Z5), a menu that exists only in HTKK 5.8.4 (W10: bổ sung with 01-8 / 01-2 first).
        NEWER_584 = {'01GTGT-TT89-khbs-pl018-tables-rows-M10-2026', '01GTGT-TT89-khbs-pl018-tables-M10-2026', '01GTGT-TT89-khbs-pl017-M10-2026', '01GTGT-TT89-khbs-pl016-cssx-M10-2026','01GTGT-TT89-khbs-pl016-cssx-row-M10-2026','01GTGT-TT89-khbs-pl016-cssx-ratio-M10-2026','01GTGT-TT89-khbs-pl016-dtvt-M10-2026','01GTGT-TT89-khbs-pl016-add-annex-M10-2026', '01GTGT-TT89-khbs-pl018-5pct-M10-2026', '01GTGT-TT89-khbs-pl018-xk-M10-2026', '01GTGT-TT89-khbs-pl018-gt-M10-2026', '01GTGT-TT89-khbs-pl018-lan2-M10-2026', '01GTGT-TT89-khbs-pl018-add-annex-M10-2026', '01GTGT-TT89-khbs-pl012-only-M10-2026', '01GTGT-TT89-khbs-pl012-increase-M10-2026', '01GTGT-TT89-khbs-pl012-lan2-M10-2026', '01GTGT-TT89-khbs-pl012-Q4-2026', '01GTGT-TT89-khbs-pl012-add-annex-M10-2026', '01GTGT-TT89-khbs-pl012-move-location-M10-2026', '01GTGT-TT89-khbs-pl012-nq204-M10-2026',
                     '01GTGT-TT89-khbs-ct21-on-to-sale-M10-2026', '01GTGT-TT89-khbs-nq204-only-M10-2026', '01GTGT-TT89-khbs-other-province-change-M10-2026', '01GTGT-TT89-khbs-refund-recovery-M10-2026',
                     '01GTGT-TT89-khbs-nq204-increase-M10-2026', '01GTGT-TT89-khbs-nq204-Q4-2026', '01GTGT-TT89-khbs-nq204-add-annex-M10-2026', '01GTGT-TT89-zero-M10-2026', '01GTGT-TT89-sale10-M10-2026', '01GTGT-TT89-quarter-Q4-2026', '01GTGT-TT89-no-activity-M11-2026', '01GTGT-TT89-full-M12-2026', '01GTGT-TT89-nq204-M12-2026', '01GTGT-TT89-full-M10-2026', '01GTGT-TT89-nq204-M10-2026', '01GTGT-TT89-khbs-increase-M10-2026', '01GTGT-TT89-khbs-decrease-M10-2026', '01GTGT-TT89-khbs-lan2-increase-M10-2026', '01GTGT-TT89-khbs-lan2-decrease-M10-2026', '01GTGT-TT89-khbs-increase-Q4-2026', '01GTGT-TT89-khbs-lan2-increase-Q4-2026', '01GTGT-TT89-khbs-other-province-M10-2026', '01GTGT-TT89-pl016-cssx-M10-2026', '01GTGT-TT89-pl016-cssx-ratio-M10-2026', '01GTGT-TT89-pl016-dtvt-M10-2026', '01GTGT-TT89-other-province-M10-2026'}
        # HTKK 5.8.5 observation cases of Y8 (HTKK-5.8.5-IMPACT.md): mục II KHBS under the 5.8.5 tiểu mục tables and contracts dated
        # after the run day (checkTKChinh 5.8.5 drops E_33 / E_36), the main declaration typed and a phần I bổ sung.
        # Quyết toán năm 2026 on HTKK 5.8.5 (the release filers use for FY2026): 03/TNDN, BCTC TT133/TT200 and 05/QTT-TNCN năm 2026.
        # Expected refusals (period-refusal-observe) on HTKK 5.8.5: D1 after its EndDate 31/12/2026, C9 0719 and Y1 0718.
        # W9: 03/TNDN năm 2026 with 03-4/TNDN and the widened KHBS (non-gating); W9b: with 03-8/TNDN.
        # W15: 03/TNDN KHBS with one ưu đãi annex 03-3A…03-3D (non-gating).
        NEWER_585 = {'01DKTDKTT-vat-Y2027', '01DKTDKTT-pit-Y2027', '01DKTDKTT-vat-pit-Y2027', 'BCTC133-B01b-basic-Y2026', 'BCTC133-B01b-direct-Y2026', 'BCTC133-KLT-basic-Y2026', 'BCTC133-KLT-direct-Y2026', '01GTGT-TT89-pl018-5pct-tables-rows-M10-2026', '01GTGT-TT89-pl018-xk-tables-rows-M10-2026', '01GTGT-TT89-pl018-gt-offset-rows-M10-2026', '03TNDN-khbs-annex033a-Y2026', '03TNDN-khbs-annex033b-values-Y2026', '03TNDN-khbs-annex033c-Y2026', '03TNDN-khbs-annex033d-values-Y2026', '01GTGT-TT89-pl017-M10-2026', '01GTGT-TT89-pl017-one-branch-M10-2026', '01GTGT-TT89-pl017-dvvt-M10-2026', '03TNDN-annex033a-cung-tinh-Y2026', '03TNDN-annex033b-cung-tinh-Y2026', '03TNDN-annex033b-khac-tinh-Y2026', '03TNDN-annex033c-lao-dong-nu-Y2026', '03TNDN-annex033c-khac-tinh-Y2026', '03TNDN-annex033d-chuyen-giao-khcn-Y2026', '03TNDN-annex033d-khac-tinh-Y2026', '03TNDN-annex033a-khac-tinh-Y2026', '03TNDN-annex038-two-sites-Y2026', '03TNDN-annex038-head-office-Y2026', '03TNDN-annex038-rounding-Y2026', '03TNDN-annex034-one-country-Y2026', '03TNDN-annex034-two-countries-Y2026', '03TNDN-annex034-capped-Y2026', '03TNDN-khbs-increase-Y2026', '03TNDN-khbs-annex-values-Y2026', '03TNDN-khbs-rate-change-Y2026', '03TNDN-khbs-header-industry-Y2026', '03TNDN-khbs-annex034-Y2026', '05QTT-dissolution-M06-2026', '03TNDN-profit20-Y2026', '03TNDN-rate15-Y2026', 'BCTC133-B01a-basic-Y2026', 'BCTC200-LT-basic-Y2026', '05QTT-two-employees-Y2026', '01GTGT-TT80-refused-M01-2027', '01GTGT-TT80-refused-Q1-2027', '02NTNN-TT80-refused-to-07-10-2026', '04NTNN-TT89-refused-to-06-10-2026', 'BCTC99-LT-basic-Y2026', 'BCTC99-LT-direct-Y2026', 'BCTC99-LT-capital-Y2026', 'BCTC99-KLT-basic-Y2026', 'BCTC99-KLT-direct-Y2026', 'BCTC99-KLT-capital-Y2026', '01NTNN-NCCNN-khbs-part2-585-M10-2026', '01NTNN-NCCNN-khbs-part2-tncn-585-M10-2026', '01NTNN-NCCNN-khbs-part1-future-contract-M10-2026', '01NTNN-NCCNN-entry-future-contract-M10-2026', '01GTGT-TT89-pl018-5pct-M10-2026', '01GTGT-TT89-pl018-xk-M10-2026', '01GTGT-TT89-pl018-gt-M10-2026', '01GTGT-TT89-pl012-M10-2026', '01TCKT-310-bds-other-province-M10-2026', '04GTGT-TT89-khbs-increase-M10-2026', '04GTGT-TT89-khbs-decrease-M10-2026', '04GTGT-TT89-khbs-lan2-increase-M10-2026', '04GTGT-TT89-khbs-increase-Q4-2026', '04GTGT-TT89-khbs-annex-M10-2026', '04GTGT-TT80-khbs-increase-M09-2026', '04GTGT-TT80-khbs-decrease-Q3-2026', '04GTGT-TT80-khbs-lan2-increase-M09-2026', '04GTGT-TT80-khbs-annex-Q3-2026', '04GTGT-TT89-khbs-add-annex-M10-2026', '01GTGT-TT89-pl018-5pct-tables-M10-2026', '01GTGT-TT89-pl018-xk-tables-M10-2026', '01GTGT-TT89-pl018-gt-offset-M10-2026', '05DKTH-TT90-register-two-residents', '05DKTH-TT90-register-foreigner', '05DKTH-TT90-change-two', '20DKTH-TT86-register-two-dependants', '20DKTH-TT86-register-foreign-dependant', '20DKTH-TT86-change-one', '02NTNN-TT80-khbs-increase-to-31-08-2026', '02NTNN-TT89-khbs-decrease-to-07-10-2026', '04NTNN-TT80-khbs-increase-to-31-08-2026', '04NTNN-TT89-khbs-decrease-to-07-10-2026',
                     # W27: 01/TTS KHBS lần 1 (non-gating).
                     '01TTS-khbs-increase-Y2025', '01TTS-khbs-decrease-Y2025', '01TTS-organization-khbs-increase-Q3-2026', '01TTS-organization-khbs-increase-M10-2026'}
        self.assertEqual(registry.oracle.DEFAULT, '5.8.1')
        self.assertEqual({c['caseId'] for c in RAW['cases'] if 'htkkVersion' in c}, NEWER | NEWER_583 | NEWER_584 | NEWER_585)
        self.assertEqual({c for c in registry.CASES if registry.htkk_version(c) != '5.8.1'}, NEWER | NEWER_583 | NEWER_584 | NEWER_585)
        self.assertTrue(all(registry.htkk_version(c) == '5.8.5' and not registry.CASES[c]['releaseGate'] for c in NEWER_585))
        self.assertEqual(registry.status_context('01NTNN-NCCNN-khbs-part2-585-M10-2026'), 'htkk-native/ntnn01-nccnn-khbs-part2-585-m10-2026@htkk585')
        self.assertTrue(all(registry.htkk_version(c) == '5.8.4' and not registry.CASES[c]['releaseGate'] for c in NEWER_584))
        self.assertEqual(registry.status_context('01GTGT-TT89-sale10-M10-2026'), 'htkk-native/gtgt01-tt89-sale10-m10-2026@htkk584')
        self.assertTrue(all(registry.htkk_version(c) == '5.8.2' and not registry.CASES[c]['releaseGate'] for c in NEWER))
        self.assertTrue(all(registry.htkk_version(c) == '5.8.3' and not registry.CASES[c]['releaseGate'] for c in NEWER_583))
        self.assertEqual(registry.status_context('02NTNN-TT89-two-annexes-to-07-10-2026'), 'htkk-native/ntnn02-tt89-two-annexes-to-07-10-2026@htkk583')
        self.assertEqual(registry.status_context(U5_310), 'htkk-native/cnkd01-310-pl01-three-groups-q3-2026@htkk582')
        self.assertEqual(registry.status_context(ANNEX10), 'htkk-native/annex10-nq204@htkk582')
        self.assertEqual(registry.status_context(Z8_TT89), 'htkk-native/tncn05kk-tt89-withheld-q4-2026@htkk582')
        self.assertEqual({c: registry.status_context(c) for c in registry.CASES if c not in NEWER | NEWER_583 | NEWER_584 | NEWER_585}, {c: v["statusContext"] for c, v in registry.CASES.items() if c not in NEWER | NEWER_583 | NEWER_584 | NEWER_585})

    def test_an_adapter_of_a_later_release_runs_only_on_that_oracle(self):
        index = {c['caseId']: i for i, c in enumerate(RAW['cases'])}
        adapters = {a['adapterId']: i for i, a in enumerate(RAW['adapters'])}
        for mutate in (lambda r: r['cases'][index[U5_310]].pop('htkkVersion'),
                       lambda r: r['adapters'][adapters['01-cnkd-hkd-3.1.0-pl01']].update(htkkVersion='5.8.1'),
                       lambda r: r['adapters'][adapters['01-cnkd-hkd-2.9.8']].update(htkkVersion='5.8.2'),
                       lambda r: r['cases'][index[Z8_TT89]].pop('htkkVersion'),
                       lambda r: r['adapters'][adapters['05-kk-tncn-tt89-3.0.9']].update(htkkVersion='5.8.1'),
                       lambda r: r['adapters'][adapters['05-kk-tncn-2.9.3']].update(htkkVersion='5.8.2')):
            with self.subTest(), self.assertRaises(ValueError):
                self.mutated(mutate)

    def test_case_version_accepts_only_a_reviewed_non_default_oracle_on_a_candidate(self):
        candidate = copy.deepcopy(registry.CASES[CANDIDATE]); gate = copy.deepcopy(registry.CASES[GATE])
        self.assertEqual(registry.case_version(candidate), '5.8.1')
        self.assertEqual(registry.case_version(dict(candidate, htkkVersion='5.8.2')), '5.8.2')
        # One spelling per version (absent = default), reviewed versions only, never on a release gate.
        for bad in (dict(candidate, htkkVersion='5.8.1'), dict(candidate, htkkVersion='5.8.6'), dict(candidate, htkkVersion=''), dict(candidate, htkkVersion=582),
                    dict(candidate, htkkVersion=None), dict(gate, htkkVersion='5.8.2'), dict(candidate, oracle='5.8.2')):
            with self.subTest(bad=bad.get('htkkVersion', bad.get('oracle'))), self.assertRaises(ValueError):
                registry.case_version(bad)

    def mutated(self, mutate):
        value = copy.deepcopy(RAW); mutate(value)
        with tempfile.TemporaryDirectory() as directory:
            folder = pathlib.Path(directory); (folder / 'htkk-native-cases.json').write_text(json.dumps(value))
            for name in ('htkk_native_cases.py', 'htkk_oracle.py', 'htkk_case_geography.py', 'htkk_period_refusal_cases.py', 'generate-htkk-oracle-baselines.py', 'htkk-oracle-baselines.json'):
                (folder / name).write_bytes((ROOT / name).read_bytes())
            return load('per_case_oracle_registry', 'htkk_native_cases.py', folder)

    def test_registry_file_loads_a_5_8_2_candidate_and_refuses_a_5_8_2_gate(self):
        index = {c['caseId']: i for i, c in enumerate(RAW['cases'])}
        self.assertEqual(self.mutated(lambda r: None).CASES, registry.CASES)  # the copied loader itself is sound
        module = self.mutated(lambda r: r['cases'][index[CANDIDATE]].update(htkkVersion='5.8.2'))
        self.assertEqual(module.htkk_version(CANDIDATE), '5.8.2'); self.assertEqual(module.htkk_version(OTHER), '5.8.1')
        self.assertEqual(module.status_context(CANDIDATE), 'htkk-native/ntnn01-nccnn-entry-m10-2026@htkk582')
        self.assertEqual(module.GATE_CASES, registry.GATE_CASES)
        for mutate in (lambda r: r['cases'][index[GATE]].update(htkkVersion='5.8.2'), lambda r: r['cases'][index[CANDIDATE]].update(htkkVersion='5.8.1'),
                       lambda r: r['cases'][index[CANDIDATE]].update(htkkVersion='5.8.6')):
            with self.subTest(), self.assertRaises(ValueError):
                self.mutated(mutate)


class Dispatch(unittest.TestCase):
    def test_default_case_dispatch_is_byte_for_byte_unchanged(self):
        calls = []
        d.dispatch(publication(GATE, OTHER), 'builder', 'source', record(calls))
        # The exact body: the pre-field keys, order and values, then the case context; no htkk_version.
        for (status, probe), case, artifact in zip(zip(calls[::2], calls[1::2]), (GATE, OTHER), ('1' * 40, '2' * 40)):
            self.assertEqual(json.dumps(status[1], separators=(',', ':')), json.dumps({'state': 'pending', 'context': registry.CASES[case]['statusContext'], 'description': 'Fixed synthetic native case queued input:' + artifact}, separators=(',', ':')))
            expected = {'ref': 'main', 'inputs': {'install_and_probe': True, 'synthetic_login': True, 'acknowledge_registration': True, 'runtime_host': 'clr2-x86-reference', 'gui_automation': registry.driver(case),
                                                  'web_source_sha': 'a' * 40, 'web_case_id': case, 'web_artifact_commit': artifact,
                                                  'web_request_id': '4242', 'web_plan_sha256': 'f' * 64}}
            self.assertEqual(json.dumps(probe[1], separators=(',', ':')), json.dumps(expected, separators=(',', ':')))
            self.assertEqual(d.run_title(case), 'HTKK native case ' + case + ' (' + registry.driver(case) + ')')
        # The whole default-oracle cohort never names a version; only the 5.8.2 cases are dispatched on 5.8.2.
        calls = []
        d.dispatch({'format': 'htkk-web-input-publication-v2', 'sourceCommit': 'a' * 40, 'requestId': '4242', 'planSha256': 'f' * 64, 'cases': [{'caseId': c, 'artifactCommit': 'b' * 40} for c in d.CASES if registry.htkk_version(c) == '5.8.1']}, 'builder', 'source', record(calls))
        self.assertFalse(any('htkk_version' in p.get('inputs', {}) or '@' in p.get('context', '') for _, p in calls))
        calls = []
        d.dispatch(publication(U5_310), 'builder', 'source', record(calls))
        self.assertEqual([p['inputs'].get('htkk_version') for _, p in calls if 'inputs' in p], ['5.8.2'])
        self.assertTrue(all(p['context'].endswith('@htkk582') for _, p in calls if 'context' in p))

    def test_5_8_2_case_dispatches_with_its_version_title_and_context(self):
        calls = []
        with on_582(CANDIDATE):
            d.dispatch(publication(OTHER, CANDIDATE), 'builder', 'source', record(calls))
            self.assertEqual(d.run_title(CANDIDATE), 'HTKK native case ' + CANDIDATE + ' (declaration-web-import-inspect) [HTKK 5.8.2]')
            self.assertEqual(d.run_title(OTHER), 'HTKK native case ' + OTHER + ' (declaration-web-import-inspect)')
        (s1, p1), (s2, p2) = (calls[0][1], calls[1][1]), (calls[2][1], calls[3][1])
        self.assertEqual(s1['context'], 'htkk-native/tndn03-profit20-y2025'); self.assertNotIn('htkk_version', p1['inputs'])
        self.assertEqual(s2['context'], 'htkk-native/ntnn01-nccnn-entry-m10-2026@htkk582')
        self.assertEqual(list(p2['inputs'])[-1], 'htkk_version'); self.assertEqual(p2['inputs']['htkk_version'], '5.8.2')
        self.assertEqual({k: v for k, v in p2['inputs'].items() if k != 'htkk_version'}, d.inputs('a' * 40, {'caseId': CANDIDATE, 'artifactCommit': '2' * 40}, '4242', 'f' * 64))
        # The probe workflow accepts exactly this input value and renders exactly this title suffix.
        workflow = (ROOT.parent / '.github/workflows/probe-htkk-windows.yml').read_text()
        self.assertIn("options: ['5.8.1', '5.8.2', '5.8.3', '5.8.4', '5.8.5']", workflow); self.assertIn("inputs.htkk_version == '5.8.2' && ' [HTKK 5.8.2]' || inputs.htkk_version == '5.8.3' && ' [HTKK 5.8.3]' || inputs.htkk_version == '5.8.4' && ' [HTKK 5.8.4]' || inputs.htkk_version == '5.8.5' && ' [HTKK 5.8.5]' || ''", workflow)

    def test_5_8_2_dispatch_failure_reports_on_its_own_context(self):
        calls = []
        def send(url, token, payload):
            calls.append((url, payload))
            if '/dispatches' in url: raise RuntimeError('unpublished')
        with on_582(CANDIDATE), self.assertRaises(RuntimeError):
            d.dispatch(publication(CANDIDATE), 'builder', 'source', send)
        self.assertEqual([(p['state'], p['context']) for u, p in calls if '/statuses/' in u], [('pending', 'htkk-native/ntnn01-nccnn-entry-m10-2026@htkk582'), ('failure', 'htkk-native/ntnn01-nccnn-entry-m10-2026@htkk582')])

    def test_run_lookup_tells_the_two_oracles_of_one_case_apart(self):
        def run(title): return {'id': 1, 'path': d.PROBE, 'event': 'workflow_dispatch', 'head_branch': 'main', 'head_sha': BUILDER_SHA, 'repository': {'full_name': d.BUILDER}, 'created_at': '2026-11-11T10:00:01Z', 'display_title': title}
        default_title = 'HTKK native case ' + CANDIDATE + ' (declaration-web-import-inspect)'
        def listing(*titles): return lambda url, token: {'total_count': len(titles), 'workflow_runs': [run(t) for t in titles]}
        self.assertIs(d.created(CANDIDATE, BUILDER_SHA, START, 't', listing(default_title)), True)
        self.assertIs(d.created(CANDIDATE, BUILDER_SHA, START, 't', listing(default_title + ' [HTKK 5.8.2]')), False)
        with on_582(CANDIDATE):
            self.assertIs(d.created(CANDIDATE, BUILDER_SHA, START, 't', listing(default_title)), False)
            self.assertIs(d.created(CANDIDATE, BUILDER_SHA, START, 't', listing(default_title + ' [HTKK 5.8.2]')), True)
            self.assertIsNone(d.created(CANDIDATE, BUILDER_SHA, START, 't', listing('Kiểm tra điều kiện chạy HTKK Windows')))


class Authenticator(unittest.TestCase):
    def statuses(self, context, state='failure', artifact='1' * 40):
        return [{'context': context, 'state': state, 'description': 'Fixed synthetic native case did not pass input:' + artifact, 'target_url': 'https://github.com/congminh1254/htkk_builder/actions/runs/77'}]

    def discover(self, statuses):
        seen = []
        def retry_hint(status, context, source, builder, artifact): seen.append(context); return False
        result = batch.discover(publication(CANDIDATE), BUILDER_SHA, statuses, get=lambda *a: self.fail('no evidence read for a candidate'), retry=retry_hint)
        return result, seen

    def test_candidate_is_tracked_on_its_own_oracle_context_and_never_gates(self):
        plain, versioned = 'htkk-native/ntnn01-nccnn-entry-m10-2026', 'htkk-native/ntnn01-nccnn-entry-m10-2026@htkk582'
        self.assertEqual(self.discover(self.statuses(plain))[1], [plain])
        self.assertEqual(self.discover(self.statuses(versioned))[1], [])  # another oracle's status is not this case's
        with on_582(CANDIDATE, module=batch.registry):
            result, seen = self.discover(self.statuses(versioned))
            self.assertEqual(seen, [versioned]); self.assertEqual(result['cases'], [])
            self.assertEqual(self.discover(self.statuses(plain))[1], [])

    def test_gate_rules_are_unchanged(self):
        # A failed gate on its default context still rejects the cohort; a 5.8.2 status never satisfies it.
        with self.assertRaises(ValueError):
            batch.discover(publication(GATE), BUILDER_SHA, self.statuses(registry.CASES[GATE]['statusContext']), get=lambda *a: self.fail())
        self.assertIsNone(batch.discover(publication(GATE), BUILDER_SHA, self.statuses(registry.CASES[GATE]['statusContext'] + '@htkk582', 'success'), get=lambda *a: self.fail()))


class PreflightRetry(unittest.TestCase):
    def fixture(self, version):
        jobs, records = login.gtgt(); records[0]['version'] = version
        f = preflight.NativePreflightRetry.fixture(preflight.NativePreflightRetry(), 'startup'); f['steps'][:] = jobs['jobs'][0]['steps']; f['records'][:] = records
        return f

    def recover(self, f, context):
        return retry.recover(f['status'], context, preflight.SOURCE, preflight.BUILDER, preflight.INPUT, f['get'], lambda x: x, f['send'], 'actions-placeholder', 'status-placeholder', f['state'])

    def test_contexts_admit_only_reviewed_oracle_suffixes(self):
        for context in ('htkk-native/zero', 'htkk-native/zero@htkk582', 'htkk-native/zero@htkk583'):
            self.assertTrue(retry.CONTEXT.fullmatch(context))
        for context in ('htkk-native/zero@htkk581', 'htkk-native/zero@htkk586', 'htkk-native/zero@evil', 'htkk-native/zero@htkk582@htkk582', 'other/zero@htkk582'):
            self.assertFalse(retry.CONTEXT.fullmatch(context), context)
            self.assertFalse(self.recover(self.fixture('5.8.1'), context))

    def test_classification_requires_the_report_of_the_runs_own_oracle(self):
        jobs, records = login.gtgt()
        self.assertEqual(retry.classify(jobs, records), 'synthetic-login-not-ready')
        self.assertIsNone(retry.classify(jobs, records, '5.8.2'))
        records[0]['version'] = '5.8.2'
        self.assertIsNone(retry.classify(jobs, records)); self.assertEqual(retry.classify(jobs, records, '5.8.2'), 'synthetic-login-not-ready')

    def test_a_5_8_2_run_is_retried_once_on_its_own_context(self):
        f = self.fixture('5.8.2')
        self.assertFalse(self.recover(f, 'htkk-native/zero')); self.assertEqual(f['calls'], [])
        f = self.fixture('5.8.2')
        self.assertTrue(self.recover(f, 'htkk-native/zero@htkk582'))
        self.assertIn('/rerun-failed-jobs', f['calls'][0][0]); self.assertEqual(f['calls'][1][2]['context'], 'htkk-native/zero@htkk582')
        f = self.fixture('5.8.1')
        self.assertFalse(self.recover(f, 'htkk-native/zero@htkk582'))
        f = self.fixture('5.8.1')
        self.assertTrue(self.recover(f, 'htkk-native/zero')); self.assertEqual(f['calls'][1][2]['context'], 'htkk-native/zero')


if __name__ == '__main__':
    unittest.main()
