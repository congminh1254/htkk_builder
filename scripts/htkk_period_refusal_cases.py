"""Expected-refusal native cases: HTKK must REFUSE a period in its own period dialog.

A refusal case (registry adapter mode ``period-refusal-observe`` of the declaration driver) never imports or exports a
declaration. The Windows driver saves the synthetic profile, opens the menu, types the reviewed period, presses the original
"Đồng ý" and observes what HTKK does:

* PASS only when HTKK shows exactly one modal message before any sheet opens, that message is the expected one (its pinned
  Message.xml catalogue id, or 9999 for a literal that is not in the catalogue, AND its exact text), the period boxes held the
  reviewed period when Đồng ý was pressed, and no sheet, import or export happened.
* Anything else fails: HTKK opens the tờ khai (``declaration-period-refusal-not-observed``), another message, the right id with
  another text, a period that was not typed as planned, a timeout.

The web input is not a declaration. It is a fixed record (``period-refusal.xml``) that the htkk_web producer
``scripts/generate-htkk-period-refusal-reference.mjs`` writes from the product's own period rule (lib/htkk-period-end-rules.ts
periodEndError) for the same period: the app's refusal text. This module accepts the record only when it is byte for byte the
expected rendering, so the app text must equal HTKK's text. The native run then shows that HTKK refuses with that text.

Expected texts and ids come from static reading of the pinned HTKK 5.8.5 package (HTKK.exe, TAX.HTKK.Business.dll, Menu.xml,
Message.xml; nothing executed):

* frmHTKKPeriod.btnDongY_Click calls GeneralFunctions.CheckToKhaiHetHieuLuc(menuID, TTPeriodInfo) for the menus
  "78~A1~A2~R4~C9~D6~Q9~M9~J5~L2~L7~D3~D4~D5~L8~I9~P1~M8~R9~R6~E9~D1~D2~" before CheckToKhaiBatDauCoHieuLuc and CheckPeriod;
  a non-empty result is shown as the literal "Tờ khai hiệu lực đến " + result (frmMessage, no Message.xml id). For KieuKy M the
  result is "tháng " + MM/yyyy of Menu.xml EndDate when the period's month is after it; for KieuKy Q "quý " +
  ConvertDateToQuarterYear(EndDate). D1 EndDate 31/12/2026 (Menu.xml 5.8.4 and 5.8.5).
* frmHTKKPeriod.CheckHLToKhaiTT80 (HTKK 5.8.3 to 5.8.5, KieuKy D_D): C9/D6 refuse đến ngày after 06/10/2026 with Message.xml 0719
  "Tờ khai hiệu lực đến ngày 06/10/2026", X9/Y1 refuse đến ngày before 07/10/2026 with 0718 "Tờ khai hiệu lực từ ngày
  07/10/2026" (HTKK-5.8.3-IMPACT.md section 3; Message.xml 5.8.5 unchanged).
"""
import re

NS = 'urn:hotrokekhai:htkk-period-refusal:v1'
FORMAT = 'htkk-web-period-refusal-v1'
PRODUCER = 'scripts/generate-htkk-period-refusal-reference.mjs'
EXPORTER = 'lib/htkk-period-end-rules.ts'
NAMES = ('period-refusal.xml', 'manifest.json')
PREAMBLE = '<?xml version="1.0" encoding="UTF-8"?>\n'
MAX_RECORD = 4096
# A literal message that is not an entry of the pinned Message.xml (OriginalMessageCatalogueId returns 9999).
LITERAL = 9999
FIELDS = ('caseId', 'menuId', 'maTKhai', 'pbanTKhaiXML', 'kieuKy', 'kyKKhai', 'kyKKhaiTuNgay', 'kyKKhaiDenNgay', 'appMessage')

D1_END = 'GeneralFunctions.CheckToKhaiHetHieuLuc, D1 Menu.xml EndDate 31/12/2026, literal "Tờ khai hiệu lực đến " + result'
TT80_583 = 'frmHTKKPeriod.CheckHLToKhaiTT80 (HTKK 5.8.3 to 5.8.5)'
CASES = {
    # 01/GTGT TT80 from tháng 01/2027 (the 20/02/2027 deadline): HTKK 5.8.4/5.8.5 keep only 01/GTGT TT89 (Z5).
    '01GTGT-TT80-refused-M01-2027': {
        'producerCase': 'gtgt01-tt80-refused-m01-2027', 'menuId': 'D1', 'maTKhai': '842', 'pbanTKhaiXML': '2.8.3',
        'period': ('M', '01/2027', '01/01/2027', '31/01/2027'), 'messageId': LITERAL,
        'text': 'Tờ khai hiệu lực đến tháng 12/2026', 'source': D1_END + ' (KieuKy M)'},
    '01GTGT-TT80-refused-Q1-2027': {
        'producerCase': 'gtgt01-tt80-refused-q1-2027', 'menuId': 'D1', 'maTKhai': '842', 'pbanTKhaiXML': '2.8.3',
        'period': ('Q', '1/2027', '01/01/2027', '31/03/2027'), 'messageId': LITERAL,
        'text': 'Tờ khai hiệu lực đến quý 4/2026', 'source': D1_END + ' (KieuKy Q)'},
    # 02/NTNN TT80 quyết toán ending 07/10/2026: TT89 (X9) from that day.
    '02NTNN-TT80-refused-to-07-10-2026': {
        'producerCase': 'ntnn02-tt80-refused-to-07-10-2026', 'menuId': 'C9', 'maTKhai': '921', 'pbanTKhaiXML': '2.5.1',
        'period': ('Y', '2026', '01/01/2026', '07/10/2026'), 'messageId': 719,
        'text': 'Tờ khai hiệu lực đến ngày 06/10/2026', 'source': TT80_583 + ', Message.xml 0719'},
    # 04/NTNN TT89 quyết toán ending 06/10/2026: still TT80 (D6) for that day.
    '04NTNN-TT89-refused-to-06-10-2026': {
        'producerCase': 'ntnn04-tt89-refused-to-06-10-2026', 'menuId': 'Y1', 'maTKhai': '2015', 'pbanTKhaiXML': '3.0.9',
        'period': ('Y', '2026', '01/07/2026', '06/10/2026'), 'messageId': 718,
        'text': 'Tờ khai hiệu lực từ ngày 07/10/2026', 'source': TT80_583 + ', Message.xml 0718'},
}


class PeriodRefusalCaseError(ValueError):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


def reject(code):
    raise PeriodRefusalCaseError(code)


def is_case(case_id):
    return case_id in CASES


def case(case_id):
    if case_id not in CASES:
        reject('CASE')
    return CASES[case_id]


def names(case_id):
    case(case_id)
    return NAMES


def _escape(text):
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def values(case_id):
    """The record's leaves in their fixed order: the case identity, the period as HTKK's TTinChung writes it, the app text."""
    c = case(case_id)
    kieu, ky, tu, den = c['period']
    return (case_id, c['menuId'], c['maTKhai'], c['pbanTKhaiXML'], kieu, ky, tu, den, c['text'])


def expected_record(case_id):
    """The only accepted bytes of the web record (the htkk_web producer writes exactly this layout)."""
    body = ''.join('  <%s>%s</%s>\n' % (name, _escape(value), name) for name, value in zip(FIELDS, values(case_id)))
    return (PREAMBLE + '<HtkkPeriodRefusal xmlns="' + NS + '">\n' + body + '</HtkkPeriodRefusal>\n').encode('utf-8')


def validate_record(body, case_id):
    """Fail closed unless the record is exactly the reviewed one: the app refuses the case's period with HTKK's own text."""
    case(case_id)
    if not isinstance(body, (bytes, bytearray)) or not 0 < len(body) <= MAX_RECORD:
        reject('SIZE')
    try:
        text = bytes(body).decode('utf-8')
    except UnicodeError:
        reject('ENCODING')
    if not text.startswith(PREAMBLE) or re.search(r'<!|<\?(?!xml\s)', text, re.I) or text.count('<?') != 1:
        reject('DECLARATION')
    if bytes(body) != expected_record(case_id):
        reject('VALUE')
    return {'privacyValuesVerified': True, 'periodRefusal': True, 'appMessageMatched': True, 'leafCount': len(FIELDS)}


def manifest_fields(case_id):
    """The fixed manifest keys of a refusal input (besides sourceCommit, producerSha256, xmlSha256 and bytes)."""
    c = case(case_id)
    return {'exporter': EXPORTER, 'producer': PRODUCER, 'menuId': c['menuId'], 'xmlVersion': c['pbanTKhaiXML'], 'nativeQualified': False, 'filingEnabled': False}


def expected_message(case_id):
    """(catalogue id or 9999, exact text) the native period dialog must show."""
    c = case(case_id)
    return c['messageId'], c['text']


for _id, _c in CASES.items():
    if not re.fullmatch('[A-Za-z0-9-]{1,100}', _id) or set(_c) != {'producerCase', 'menuId', 'maTKhai', 'pbanTKhaiXML', 'period', 'messageId', 'text', 'source'}:
        raise ValueError('REFUSAL_CASE_POLICY')
    if not (type(_c['messageId']) is int and 1 <= _c['messageId'] <= LITERAL) or not _c['text'] or any(ch in _c['text'] for ch in '<>&'):
        raise ValueError('REFUSAL_CASE_POLICY')
