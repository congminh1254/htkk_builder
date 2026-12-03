import copy,importlib.util,json,pathlib,unittest
ROOT=pathlib.Path(__file__).parent
def load(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
design=load('descriptor_native_cases','htkk_descriptor_native_cases.py')
native=load('native_cases_for_descriptor_test','htkk_native_cases.py')
RAW=json.loads((ROOT/'htkk-descriptor-native-cases.json').read_text())
class DescriptorNativeCaseDesign(unittest.TestCase):
 def test_registry_has_zero_and_amount_cases_per_menu(self):
  self.assertEqual(design.CASE_IDS,('05KK-zero-Q3-2026','05KK-withheld-Q3-2026','05QTT-zero-Y2025','05QTT-two-employees-Y2025','02QTT-zero-Y2025','02QTT-dependants-Y2025','01NTNN-zero-M09-2026','01NTNN-two-contractors-M09-2026','01NTNN-NCCNN-zero-M10-2026','01NTNN-NCCNN-two-parts-M10-2026','03NTNN-zero-M10-2026','03NTNN-no-rate-M10-2026','01NTNN-NCCNN-entry-zero-M10-2026','01NTNN-NCCNN-entry-M10-2026','01NTNN-NCCNN-entry-part-II1-M10-2026','01NTNN-NCCNN-entry-part-II2-M10-2026','01NTNN-NCCNN-entry-future-contract-M10-2026','04NTNN-TT80-zero-2026','04NTNN-TT80-one-subcontractor-2026','04NTNN-TT80-one-subcontractor-to-06-10-2026','04NTNN-TT89-one-subcontractor-2026','04NTNN-TT89-one-subcontractor-to-07-10-2026','04NTNN-TT89-one-subcontractor-from-01-06-2026','02NTNN-TT89-two-annexes-2026','02NTNN-TT89-two-annexes-to-07-10-2026','02NTNN-TT89-two-annexes-from-01-06-2026','02NTNN-TT80-zero-2026','02NTNN-TT80-two-annexes-2026','02NTNN-TT80-two-annexes-to-06-10-2026','01NTNN-occurrence-D20-09-2026','01NTNN-NCCNN-occurrence-D20-10-2026','03NTNN-occurrence-D20-10-2026','05KK-TT89-zero-Q4-2026','05KK-TT89-withheld-Q4-2026','05KK-PBT-two-provinces-Q3-2026','05KK-TT89-PBT-two-provinces-Q4-2026','02QTT-refund-transfer-Y2025','02QTT-dependants-Y2026','01TTS-individual-one-contract-Y2025','01TTS-individual-two-contracts-Y2025','01TTS-organization-two-individuals-Q3-2026','01TTS-organization-monthly-M10-2026','01TTS-declared-changed-Y2025','01TTS-organization-declared-M10-2026','01TTS-partial-months-Y2025','01TTS-organization-partial-month-M10-2026','01TTS-mixed-declared-first-Y2025','01TTS-organization-declared-Q4-2026','01TTS-organization-partial-months-Q4-2026','01TCKT-hop-tac-kd-two-individuals-Q4-2026','01TCKT-bds-three-lessors-M10-2026','01TCKT-bds-occurrence-D15-10-2026','01TCKT-310-hop-tac-kd-two-individuals-Q4-2026','01TCKT-310-bds-three-lessors-M10-2026','01TCKT-310-bds-occurrence-D15-10-2026','01TCKT-310-bds-other-province-M10-2026','01TCKT-310-rates-midpoint-Q4-2026','01TCKT-310-rate-half-percent-Q4-2026','01TCKT-310-pl-nq43-hop-tac-kd-Q4-2026','04GTGT-TT80-zero-M09-2026','04GTGT-TT80-one-group-M09-2026','04GTGT-TT80-quarter-Q3-2026','04GTGT-TT80-four-groups-rounding-M08-2026','04GTGT-TT80-reduction-annex-Q2-2026','04GTGT-TT89-zero-M10-2026','04GTGT-TT89-one-group-M10-2026','04GTGT-TT89-quarter-Q4-2026','04GTGT-TT89-four-groups-rounding-M10-2026','04GTGT-TT89-reduction-annex-M10-2026','01GTGT-TT89-zero-M10-2026','01GTGT-TT89-sale10-M10-2026','01GTGT-TT89-quarter-Q4-2026','01GTGT-TT89-no-activity-M11-2026','01GTGT-TT89-full-M12-2026','01GTGT-TT89-nq204-M12-2026','01GTGT-TT89-full-M10-2026','01GTGT-TT89-nq204-M10-2026','01GTGT-TT89-pl016-cssx-M10-2026','01GTGT-TT89-pl016-cssx-ratio-M10-2026','01GTGT-TT89-pl016-dtvt-M10-2026','01GTGT-TT89-other-province-M10-2026','01GTGT-TT89-pl018-5pct-M10-2026','01GTGT-TT89-pl018-xk-M10-2026','01GTGT-TT89-pl018-gt-M10-2026','01GTGT-TT89-pl012-M10-2026','01GTGT-TT89-pl017-M10-2026','01GTGT-TT89-pl017-dvvt-M10-2026','01GTGT-TT89-pl018-5pct-tables-M10-2026','01GTGT-TT89-pl018-xk-tables-M10-2026','01GTGT-TT89-pl018-gt-offset-M10-2026','01GTGT-TT89-pl017-one-branch-M10-2026','01GTGT-TT89-pl018-5pct-tables-rows-M10-2026','01GTGT-TT89-pl018-xk-tables-rows-M10-2026','01GTGT-TT89-pl018-gt-offset-rows-M10-2026','05QTT-two-employees-Y2026','05QTT-dissolution-M06-2026','02QTT-refund-transfer-Y2026'))
  self.assertEqual({c['unit']['menuId'] for c in design.DESIGN['cases']},{'L7','B9','B8','I9','Y8','J1','D6','Y1','X9','C9','Z8','G7','D4','Z3','Y7','Z5'})
 def test_design_cannot_be_dispatched_or_gate_a_release(self):
  self.assertFalse(design.DESIGN['dispatchable'])
  # Only reviewed cases are promoted, through the declaration driver and never as a gate.
  promoted=set(design.CASE_IDS)&set(native.CASES)
  self.assertEqual(promoted,{'05KK-withheld-Q3-2026','05QTT-two-employees-Y2025','02QTT-dependants-Y2025','01NTNN-two-contractors-M09-2026','03NTNN-no-rate-M10-2026','01NTNN-NCCNN-entry-M10-2026','04NTNN-TT80-one-subcontractor-2026','04NTNN-TT89-one-subcontractor-2026','02NTNN-TT89-two-annexes-2026','02NTNN-TT80-two-annexes-2026','01NTNN-occurrence-D20-09-2026','01NTNN-NCCNN-occurrence-D20-10-2026','03NTNN-occurrence-D20-10-2026','05KK-TT89-withheld-Q4-2026','05KK-PBT-two-provinces-Q3-2026','05KK-TT89-PBT-two-provinces-Q4-2026','02QTT-refund-transfer-Y2025','02QTT-dependants-Y2026','02QTT-refund-transfer-Y2026','01TTS-individual-one-contract-Y2025','01TTS-individual-two-contracts-Y2025','01TTS-organization-two-individuals-Q3-2026','01TTS-organization-monthly-M10-2026','01TTS-declared-changed-Y2025','01TTS-organization-declared-M10-2026','01TTS-partial-months-Y2025','01TTS-organization-partial-month-M10-2026','01TTS-mixed-declared-first-Y2025','01TTS-organization-declared-Q4-2026','01TTS-organization-partial-months-Q4-2026','01TCKT-hop-tac-kd-two-individuals-Q4-2026','01TCKT-bds-three-lessors-M10-2026','01TCKT-bds-occurrence-D15-10-2026','01TCKT-310-hop-tac-kd-two-individuals-Q4-2026','01TCKT-310-bds-three-lessors-M10-2026','01TCKT-310-bds-occurrence-D15-10-2026','01TCKT-310-bds-other-province-M10-2026','01TCKT-310-rates-midpoint-Q4-2026','01TCKT-310-rate-half-percent-Q4-2026','01TCKT-310-pl-nq43-hop-tac-kd-Q4-2026','04GTGT-TT80-one-group-M09-2026','04GTGT-TT80-quarter-Q3-2026','04GTGT-TT80-four-groups-rounding-M08-2026','04GTGT-TT80-reduction-annex-Q2-2026','04GTGT-TT89-one-group-M10-2026','04GTGT-TT89-quarter-Q4-2026','04GTGT-TT89-four-groups-rounding-M10-2026','04GTGT-TT89-reduction-annex-M10-2026','01GTGT-TT89-zero-M10-2026','01GTGT-TT89-sale10-M10-2026','01GTGT-TT89-quarter-Q4-2026','01GTGT-TT89-no-activity-M11-2026','01GTGT-TT89-full-M12-2026','01GTGT-TT89-nq204-M12-2026','01GTGT-TT89-full-M10-2026','01GTGT-TT89-nq204-M10-2026','02NTNN-TT89-two-annexes-to-07-10-2026','04NTNN-TT89-one-subcontractor-to-07-10-2026','01NTNN-NCCNN-entry-part-II1-M10-2026','01NTNN-NCCNN-entry-part-II2-M10-2026','02NTNN-TT80-two-annexes-to-06-10-2026','04NTNN-TT80-one-subcontractor-to-06-10-2026','02NTNN-TT89-two-annexes-from-01-06-2026','04NTNN-TT89-one-subcontractor-from-01-06-2026','01NTNN-NCCNN-entry-future-contract-M10-2026','01GTGT-TT89-pl016-cssx-M10-2026','01GTGT-TT89-pl016-cssx-ratio-M10-2026','01GTGT-TT89-pl016-dtvt-M10-2026','01GTGT-TT89-other-province-M10-2026','01GTGT-TT89-pl018-5pct-M10-2026','01GTGT-TT89-pl018-xk-M10-2026','01GTGT-TT89-pl018-gt-M10-2026','01GTGT-TT89-pl012-M10-2026','01GTGT-TT89-pl017-M10-2026','01GTGT-TT89-pl017-dvvt-M10-2026','01GTGT-TT89-pl018-5pct-tables-M10-2026','01GTGT-TT89-pl018-xk-tables-M10-2026','01GTGT-TT89-pl018-gt-offset-M10-2026','01GTGT-TT89-pl017-one-branch-M10-2026','01GTGT-TT89-pl018-5pct-tables-rows-M10-2026','01GTGT-TT89-pl018-xk-tables-rows-M10-2026','01GTGT-TT89-pl018-gt-offset-rows-M10-2026','05QTT-two-employees-Y2026','05QTT-dissolution-M06-2026'})
  for case in promoted:self.assertEqual(native.driver(case),'declaration-web-import-inspect');self.assertIs(native.CASES[case]['releaseGate'],False)
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  for case in set(design.CASE_IDS)-promoted:self.assertNotIn(case,workflow)
  for mutate in (lambda v:v.__setitem__('dispatchable',True),lambda v:v.__setitem__('status','ready'),lambda v:v['cases'][0].__setitem__('releaseGate',True)):
   value=copy.deepcopy(RAW);mutate(value)
   with self.assertRaises(ValueError):design.validate(value)
 def test_rejects_identity_period_annex_and_privacy_drift(self):
  mutations=[
   lambda v:v['adapters'][0].__setitem__('xmlVersion','2.8.3'),
   lambda v:v['adapters'][1].__setitem__('menuId','B8'),
   lambda v:v['cases'][0]['unit'].__setitem__('periodType','year'),
   lambda v:v['cases'][2]['unit'].__setitem__('periodValue','10/2025'),
   lambda v:v['cases'][3]['unit'].__setitem__('annexes',['01-KHBS']),
   lambda v:v['cases'][1]['expectedLeaves'].__setitem__('ct16','Nguyen Van A'),
   lambda v:v['cases'][1]['expectedLeaves'].__setitem__('mst_cu','0100109106'),
   lambda v:v['cases'][3].pop('expectedRows'),
   lambda v:v['cases'][1]['unit'].__setitem__('amendmentOrder',1),
   lambda v:v.__setitem__('producer','scripts/other.mjs'),
   lambda v:v['cases'].pop(0),
   lambda v:v['cases'][4].__setitem__('caseId',v['cases'][5]['caseId']),
   # Z8 3.0.9 exists only in HTKK 5.8.2: its adapter and cases name that oracle, and no other adapter or case does.
   lambda v:v['adapters'][-1].pop('htkkVersion'),
   lambda v:v['adapters'][-1].__setitem__('htkkVersion','5.8.1'),
   lambda v:v['cases'][-1].pop('htkkVersion'),
   lambda v:v['cases'][-1].__setitem__('htkkVersion','5.8.3'),
   lambda v:v['adapters'][0].__setitem__('htkkVersion','5.8.2'),
   lambda v:v['cases'][0].__setitem__('htkkVersion','5.8.2'),
   lambda v:v['cases'][-1]['unit'].__setitem__('periodType','month'),
  ]
  for mutate in mutations:
   value=copy.deepcopy(RAW);mutate(value)
   with self.assertRaises(ValueError):design.validate(value)
 def test_expectations_are_hand_computed_from_source_formulas(self):
  cases={c['caseId']:c['expectedLeaves'] for c in design.DESIGN['cases']}
  kk=cases['05KK-withheld-Q3-2026']
  self.assertEqual(int(kk['ct18']),int(kk['ct19'])+int(kk['ct20']))
  self.assertEqual(int(kk['ct21']),int(kk['ct22'])+int(kk['ct23']))
  self.assertEqual(int(kk['ct26']),int(kk['ct27'])+int(kk['ct28']))
  self.assertEqual(int(kk['ct29']),int(kk['ct30'])+int(kk['ct31']))
  self.assertEqual(int(kk['ct32']),int(int(kk['ct24'])*10/100+0.5))
  qtt=cases['05QTT-two-employees-Y2025']
  self.assertEqual(int(qtt['ct41']),max(0,int(qtt['ct36'])+0-int(qtt['ct38'])))
  # Năm 2026 (05_QTT_TNCN_TT80_293 2026 branch): [21] = 500tr - (15,5tr*12 + (12+6)*6,2tr) - 20tr; BM24 5 bậc on [21]/12;
  # [38] = ROUND(BM24*12), [41] = [36] - [38].
  qtt26=cases['05QTT-two-employees-Y2026']
  income=500000000-(15500000*12+(12+6)*6200000)-20000000
  self.assertEqual(income,182400000)
  monthly=income/12;self.assertEqual(int(qtt26['ct38']),round(((monthly-10000000)*0.1+500000)*12))
  self.assertEqual(int(qtt26['ct41']),int(qtt26['ct36'])-int(qtt26['ct38']))
  # Đến tháng 06/2026 (trường hợp 05): AX5 = 6, so [21] = 300tr - (15,5tr*6 + (6+3)*6,2tr) - 10tr and BM24 runs on [21]/6.
  part=cases['05QTT-dissolution-M06-2026'];income=300000000-(15500000*6+(6+3)*6200000)-10000000
  self.assertEqual(income,141200000);self.assertEqual(int(part['ct38']),round(((income/6-10000000)*0.1+500000)*6))
  self.assertEqual(int(part['ct41']),int(part['ct36'])-int(part['ct38']))
  self.assertEqual(int(cases['02QTT-dependants-Y2025']['ct27']),(6+12)*4400000)
  # Refund by bank transfer (năm 2025, XLS 2.7.3 keeps 11tr/4,4tr and the 7-level table): [31] = [21] - 12*11tr - [27];
  # [32] = ROUND(((88,8tr/12 - 5tr)*10% + 250.000)*12); [44] = [33] - [32]; [46] = [44] -> [45] = [46] + [47], [48] = [44] - [45].
  r=cases['02QTT-refund-transfer-Y2025']
  self.assertEqual(int(r['ct27']),(6+12)*4400000)
  self.assertEqual(int(r['ct31']),int(r['ct21'])-12*11000000-int(r['ct27']))
  self.assertEqual(int(r['ct32']),round(((int(r['ct31'])/12-5000000)*10/100+250000)*12))
  self.assertEqual(int(r['ct44']),int(r['ct33'])-int(r['ct32']))
  self.assertEqual((int(r['ct45']),int(r['ct48'])),(int(r['ct46'])+int(r['ct47']),int(r['ct44'])-int(r['ct45'])))
  self.assertEqual((r['soTienHoanTra'],r['chuyenKhoan'],r['tienMat']),(r['ct46'],'1','0'))
  # Header B51: [46] > 5 triệu requires chuyển khoản.
  self.assertGreater(int(r['ct46']),5000000)
  # Năm 2026 (02QTT-*-Y2026): template 2.7.3 has no year branch (11tr/4,4tr and the 7-level table), so the same synthetic
  # inputs give the same expected leaves and rows as năm 2025; only the period differs.
  full={c['caseId']:c for c in design.DESIGN['cases']}
  for name in ('02QTT-dependants','02QTT-refund-transfer'):
   a,b=full[name+'-Y2025'],full[name+'-Y2026']
   self.assertEqual((b['expectedLeaves'],b.get('expectedRows'),b['adapterId'],b.get('htkkVersion')),(a['expectedLeaves'],a.get('expectedRows'),a['adapterId'],a.get('htkkVersion')))
   self.assertEqual((a['unit']['periodValue'],b['unit']['periodValue']),('2025','2026'))
  # 04/NTNN (XLS sheet 01 rows 32-39): [4] = [2] - [3] if positive; [5] = quyết toán - kê khai; [7] = [5] - [6].
  for case in ('04NTNN-TT80-one-subcontractor-2026','04NTNN-TT89-one-subcontractor-2026'):
   c=cases[case];row2,row4=('DThuChuaGomGTGT','DThuTinhThue') if case.startswith('04NTNN-TT80') else ('DThuTinhThue','DThuTinhThueNTNN')
   self.assertEqual(int(c[row4+'/quyetToan']),max(0,int(c[row2+'/quyetToan'])-int(c['DThuNTPhu/quyetToan'])))
   self.assertEqual(int(c['SoThueConPNop/quyetToan']),int(c['SoThueTNDNPNop/chenhLech'])+0)
 def test_04ntnn_range_period_and_no_zero_case_only_for_y1(self):
  bad=[lambda v:v['cases'][-1]['unit'].__setitem__('periodValue','07/2026'),
       lambda v:v['cases'][-1]['unit'].__setitem__('periodValue','01/07/2026-31/13/2026'),
       lambda v:v['cases'][-1]['unit'].__setitem__('periodType','month'),
       # D6 keeps its zero case; only Y1 (Header B42 blocks [5] = 0) is exempt.
       lambda v:v.__setitem__('cases',[c for c in v['cases'] if c['caseId']!='04NTNN-TT80-zero-2026'])]
  for mutate in bad:
   value=copy.deepcopy(RAW);mutate(value)
   with self.assertRaises(ValueError):design.validate(value)
  # 05-1/PBT adapters: the annex needs at least one complete row (Header B35-B39), no zero declaration with it.
  # The 02/QTT refund adapter needs [44] > 0 and [46] > 0: no zero declaration either.
  # 01/TTS: a table needs a contract row and a payment period, so neither bảng kê adapter has a zero case.
  # 04/GTGT with PL 01-3 (D4) / PL 01-1 (Z3): the annex needs a sale row with a rate; the adapters without it keep a zero case.
  self.assertEqual(design.NO_ZERO_CASE,{'01-gtgt-tt89-3.0.9-pl017','01-gtgt-tt89-3.0.9-pl017-dvvt','01-gtgt-tt89-3.0.9-nq204','04-ntnn-tt89-3.0.9','02-ntnn-tt89-3.0.9','05-kk-tncn-2.9.3-pbt','05-kk-tncn-tt89-3.0.9-pbt','02-qtt-tncn-2.7.3-refund','01-tts-tt40-2.8.3-bk1','01-tts-tt40-2.8.3-bk2','01-tts-tt40-2.8.3-bk1-tick','01-tts-tt40-2.8.3-bk2-tick','04-gtgt-tt80-2.7.4-pl013','04-gtgt-tt89-3.0.9-pl011','01-tckt-tt89-3.0.9-bk1','01-tckt-tt89-3.0.9-bk2','01-tckt-tt89-3.1.0-bk1','01-tckt-tt89-3.1.0-bk2','01-tckt-tt89-3.1.0-bk2-585','01-tckt-tt89-3.1.0-bk1-pl013','01-gtgt-tt89-3.0.9-pl016-cssx','01-gtgt-tt89-3.0.9-pl016-dtvt','01-gtgt-tt89-3.0.9-pl018-5pct','01-gtgt-tt89-3.0.9-pl018-xk','01-gtgt-tt89-3.0.9-pl018-gt','01-gtgt-tt89-3.0.9-pl012'})
if __name__=='__main__':unittest.main()
