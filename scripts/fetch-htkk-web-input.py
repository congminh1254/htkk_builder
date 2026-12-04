"""Read only a fixed PRIVATE synthetic web XML input; never fetch source code.

Original downloaded bytes are staged unchanged. In-memory service replacement is
only a privacy-allowlist adapter, never native provenance or filing validation.
"""
import base64,datetime,hashlib,importlib.util,io,json,os,pathlib,re,shutil,tarfile,tempfile,urllib.error,urllib.parse,urllib.request,zlib
import xml.etree.ElementTree as ET
REPO='htkk-net/htkk_web'
BUILDER='congminh1254/htkk_builder'
BRANCH='gtgt-web-reference-input'
NAMES=('01GTGT-web.xml','manifest.json')
_case_spec=importlib.util.spec_from_file_location('trusted_case_input_metadata',pathlib.Path(__file__).with_name('htkk_native_cases.py'));case_registry=importlib.util.module_from_spec(_case_spec);_case_spec.loader.exec_module(case_registry)
CASES={id:c['format']for id,c in case_registry.CASES.items()}
_rate_spec=importlib.util.spec_from_file_location('htkk_github_rate_limit',pathlib.Path(__file__).with_name('github_rate_limit.py'));rate=importlib.util.module_from_spec(_rate_spec);_rate_spec.loader.exec_module(rate)
SALE10={'ct32':'1000000','ct33':'100000','ct27':'1000000','ct28':'100000','ct34':'1000000','ct35':'100000','ct36':'100000','ct40a':'100000','ct40':'100000'}
SALE10_HALF={key:('5' if key in ('ct32','ct27','ct34') else '1') for key in SALE10}
SALE10_MANUAL={key:('1000000' if key in ('ct32','ct27','ct34') else '7') for key in SALE10}
SALE5_HALF={('ct30' if key=='ct32' else 'ct31' if key=='ct33' else key):('10' if key in ('ct32','ct27','ct34') else '1') for key in SALE10}
SALE5_MANUAL={('ct30' if key=='ct32' else 'ct31' if key=='ct33' else key):('1000000' if key in ('ct32','ct27','ct34') else '7') for key in SALE10}
CASE_MONEY={'01GTGT-zero-M10-2026':{},'01GTGT-sale10-M10-2026':SALE10,'01GTGT-sale10-half-M10-2026':SALE10_HALF,'01GTGT-sale10-manual-M10-2026':SALE10_MANUAL,'01GTGT-sale5-half-M10-2026':SALE5_HALF,'01GTGT-sale5-manual-M10-2026':SALE5_MANUAL,'01GTGT-noactivity-zero-M10-2026':{},'01GTGT-noactivity-reset-sale10-M10-2026':{},'01GTGT-noactivity-cancel-sale10-M10-2026':SALE10,'01GTGT-noactivity-uncheck-sale10-M10-2026':{},'01GTGT-noactivity-keep-credit-M10-2026':{'ct22':'7','ct41':'7','ct43':'7'},'01GTGT-zero-Q4-2026':{},'01GTGT-native-import-sale10-M10-2026':SALE10,'01GTGT-annex12-zero-two-locations-M10-2026':{},'01GTGT-annex12-two-plants-nonzero-M10-2026':SALE10}
PERIOD_FIELDS={'kieuKy':('M','Q'),'kyKKhai':('10/2026','4/2026'),'kyKKhaiTuNgay':('01/10/2026','01/10/2026'),'kyKKhaiDenNgay':('31/10/2026','31/12/2026')}
CASE_CHECKBOX={case:('1' if case in ('01GTGT-noactivity-zero-M10-2026', '01GTGT-noactivity-reset-sale10-M10-2026', '01GTGT-noactivity-keep-credit-M10-2026') else '0') for case in CASES}
MAX_XML=262144
MAX_MANIFEST=16384
MAX_API=600000
# 01/GTGT is verified against HTKK, so the web exporter (htkk_web lib/export-labelling.ts) writes no
# pre-root comment and the neutral tool identity. The earlier draft disclaimer (COMMENT) is now
# rejected like any other comment.
COMMENT='<!-- BẢN NHÁP; KHÔNG NỘP THUẾ; CHƯA KIỂM CHỨNG ĐẦY ĐỦ VỚI HTKK WINDOWS. -->'
PREAMBLE='<?xml version="1.0" encoding="UTF-8"?>\n'
SERVICE={'maDVu':'CCKK','tenDVu':'Công cụ Kê khai','pbanDVu':'0.9.2','ttinNhaCCapDVu':'hotrokekhai.net — Công cụ Kê khai, công cụ độc lập'}
CODES=frozenset(('AUTH','RATE_LIMIT','HTTP','NETWORK','API_SIZE','API_JSON','API_SHAPE','PRIVATE_REPO','SOURCE_COMMIT','MANIFEST','HASH','XML_SIZE','XML_ENCODING','XML_DECLARATION','XML_PARSE','XML_SERVICE','XML_PRIVACY','STAGING','BUILDER','IO','INTERNAL','CONTEXT_MISSING','CONTEXT_SHAPE','CONTEXT_REQUEST','CONTEXT_CASE','CONTEXT_ADAPTER','CONTEXT_SOURCE','CONTEXT_PRODUCER','CONTEXT_XML','CONTEXT_PLAN'))
_spec=importlib.util.spec_from_file_location('htkk_export_privacy',pathlib.Path(__file__).with_name('publish-gtgt-export-evidence.py'))
privacy=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(privacy)
_annex_spec=importlib.util.spec_from_file_location('htkk_annex12_web_input_contract',pathlib.Path(__file__).with_name('htkk_annex12_web_cases.py'))
annex12=importlib.util.module_from_spec(_annex_spec);_annex_spec.loader.exec_module(annex12)
if set(annex12.CASES)!=set(case_registry.ANNEX12_CASES):raise ValueError('CASE_POLICY')
# Annex manifests come from a separate application producer with its own fixed keys.
ANNEX_PRODUCER='scripts/generate-htkk-web-annex12-reference.mjs'
ANNEX_NATIVE_REFERENCE='6956eea0fa865e98da71ad3ce23ed6a527e7a17761c6fb11032a11fc0a97b8cb'
ANNEX_NATIVE_NODES={annex12.ZERO_CASE:(True,131),annex12.TWO_PLANTS_CASE:(False,0)}
# 01-10/GTGT (PL_NQ142_GTGT, oracle HTKK 5.8.2): own producer, manifest keys and exact allowlist.
_annex10_spec=importlib.util.spec_from_file_location('htkk_annex10_web_input_contract',pathlib.Path(__file__).with_name('htkk_annex10_web_cases.py'))
annex10=importlib.util.module_from_spec(_annex10_spec);_annex10_spec.loader.exec_module(annex10)
if set(annex10.CASES)!=set(case_registry.ANNEX10_CASES):raise ValueError('CASE_POLICY')
ANNEX10_PRODUCER='scripts/generate-htkk-web-annex10-reference.mjs'
ANNEX10_NATIVE_BASE='6956eea0fa865e98da71ad3ce23ed6a527e7a17761c6fb11032a11fc0a97b8cb'
CASE_MONEY.update({case:annex10.money(case) for case in annex10.CASES})
# 01-6/GTGT (CSSX) (Pluc_01_6_GTGT_CSSX, oracle HTKK 5.8.2): own producer, manifest keys and exact allowlist.
_annex16_spec=importlib.util.spec_from_file_location('htkk_annex16_cssx_web_input_contract',pathlib.Path(__file__).with_name('htkk_annex16_cssx_web_cases.py'))
annex16=importlib.util.module_from_spec(_annex16_spec);_annex16_spec.loader.exec_module(annex16)
if set(annex16.CASES)!=set(case_registry.ANNEX16_CASES):raise ValueError('CASE_POLICY')
ANNEX16_PRODUCER='scripts/generate-htkk-web-annex16-cssx-reference.mjs'
ANNEX16_DVVT_PRODUCER='scripts/generate-htkk-web-annex16-dvvt-reference.mjs'
def annex16_files(case):return ('lib/htkk-gtgt-annex16-dvvt-xml.ts',ANNEX16_DVVT_PRODUCER) if case in case_registry.ANNEX16_DVVT_CASES else ('lib/htkk-gtgt-annex16-cssx-xml.ts',ANNEX16_PRODUCER)
CASE_MONEY.update({case:annex16.money(case) for case in annex16.CASES})
# Kê khai bổ sung lần 1 (KHBS, oracle HTKK 5.8.2): own producer, manifest keys and exact PLuc allowlist.
_khbs_spec=importlib.util.spec_from_file_location('htkk_khbs_web_input_contract',pathlib.Path(__file__).with_name('htkk_khbs_web_cases.py'))
khbs=importlib.util.module_from_spec(_khbs_spec);_khbs_spec.loader.exec_module(khbs)
if set(khbs.CASES)!=set(case_registry.KHBS_CASES):raise ValueError('CASE_POLICY')
CASE_MONEY.update({case:khbs.money(case) for case in khbs.CASES})
# Declaration-family cases (03/TNDN, BCTC, TNCN, 01/CNKD): own producer, file names and allowlist.
_declaration_spec=importlib.util.spec_from_file_location('htkk_declaration_web_input_contract',pathlib.Path(__file__).with_name('htkk_declaration_web_cases.py'))
declaration=importlib.util.module_from_spec(_declaration_spec);_declaration_spec.loader.exec_module(declaration)
# Expected-refusal cases of the declaration driver (htkk_period_refusal_cases.py): the web input is the app's refusal record of the
# period (period-refusal.xml), never a declaration; the module accepts only its exact reviewed bytes.
refusal=case_registry.refusal
if set(declaration.CASES)|set(refusal.CASES)!=set(case_registry.DECLARATION_CASES) or set(declaration.CASES)&set(refusal.CASES):raise ValueError('CASE_POLICY')
DECLARATION_NAMES=('declaration-web.xml','manifest.json')
REFUSAL_ERRORS={'SIZE':'XML_SIZE','ENCODING':'XML_ENCODING','DECLARATION':'XML_DECLARATION'}
# Kê khai bổ sung 01/NTNN (mode declaration-amendment-khbs-inspect): every staged file pinned by htkk_ntnn_khbs_web_cases.py.
_ntnn_spec=importlib.util.spec_from_file_location('htkk_ntnn_khbs_web_input_contract',pathlib.Path(__file__).with_name('htkk_ntnn_khbs_web_cases.py'))
ntnn=importlib.util.module_from_spec(_ntnn_spec);_ntnn_spec.loader.exec_module(ntnn)
if set(ntnn.CASES)!=set(case_registry.NTNN_KHBS_CASES):raise ValueError('CASE_POLICY')
NTNN_ERRORS={'SIZE':'XML_SIZE','HASH':'HASH','ENCODING':'XML_ENCODING','DECLARATION':'XML_DECLARATION','PARSE':'XML_PARSE','NAMESPACE':'XML_PRIVACY','SERVICE':'XML_SERVICE','MANIFEST':'MANIFEST','CASE':'MANIFEST','NAMES':'STAGING'}
DECLARATION_PRODUCER='scripts/generate-htkk-declaration-reference.mjs'
DECLARATION_ERRORS={'SIZE':'XML_SIZE','ENCODING':'XML_ENCODING','DECLARATION':'XML_DECLARATION','PARSE':'XML_PARSE','SERVICE':'XML_SERVICE','MANIFEST':'MANIFEST'}
def names(case_id):
 if case_id not in CASES:raise InputError('MANIFEST')
 if declaration.is_case(case_id):return DECLARATION_NAMES
 if refusal.is_case(case_id):return refusal.names(case_id)
 if ntnn.is_case(case_id):return ntnn.names(case_id)
 # A KHBS case whose previous version must exist in HTKK first (bổ sung lần 2) also stages that exact prior web file.
 return (NAMES[0],khbs.PRIOR_NAME,NAMES[1]) if khbs.is_case(case_id) and khbs.prior_case(case_id) else NAMES
def validate_prior(files,manifest,today=None):
 """The prior file of a KHBS case: exactly the manifest's hash and size, and the full contract of its own prior case."""
 case=manifest['caseId']
 if ntnn.is_case(case):
  # The lần đầu file and (lần 2) the previous bổ sung, each against its own pin.
  try:
   for name,role in ((ntnn.ORIGINAL_NAME,'original'),(ntnn.PRIOR_NAME,'prior')):
    if name in ntnn.names(case):ntnn.validate_xml(files.get(name),case,role)
  except ntnn.NtnnKhbsWebCaseError as error:raise InputError(NTNN_ERRORS.get(error.code,'XML_PRIVACY')) from None
  return {'privacyValuesVerified':True,'serviceIdentity':'web-tool','nativeProvenance':False}
 if not (khbs.is_case(case) and khbs.prior_case(case)):return None
 body=files.get(khbs.PRIOR_NAME)
 if not isinstance(body,bytes) or manifest['priorBytes']!=len(body) or manifest['priorXmlSha256']!=hashlib.sha256(body).hexdigest():raise InputError('HASH')
 return validate_web_xml(body,today,khbs.prior_case(case))
def xml_name(case_id):return ntnn.WEB_NAME if ntnn.is_case(case_id) else names(case_id)[0]
class InputError(ValueError):
 def __init__(self,code,**context):
  if code not in CODES:raise ValueError('Invalid safe input error')
  self.code=code;self.context=safe_context(context);super().__init__(code)
def safe_context(context):
 result={}
 for key,minimum,maximum in (('httpStatus',100,599),('leafIndex',0,len(privacy.LEAF_ORDER))):
  value=context.get(key)
  if type(value) is int and minimum<=value<=maximum:result[key]=value
 if isinstance(context.get('valueShape'),str) and context['valueShape'] in privacy.SHAPES:result['valueShape']=context['valueShape']
 return result
def safe_failure(error):
 code='INTERNAL';context={}
 if isinstance(error,InputError):code=error.code if isinstance(error.code,str) and error.code in CODES else 'INTERNAL';context=safe_context(error.context if isinstance(error.context,dict) else {})
 # A rate-limited 429/403 (headers only) is not an authorization failure; any other 401/403 is.
 elif isinstance(error,urllib.error.HTTPError):code='RATE_LIMIT' if rate.rate_limited(error) else 'AUTH' if error.code in (401,403) else 'HTTP';context=safe_context({'httpStatus':error.code})
 elif isinstance(error,urllib.error.URLError):code='NETWORK'
 elif isinstance(error,OSError):code='IO'
 return {'format':'htkk-web-reference-input-fetch-status-v1','status':'rejected','code':code,**context}
class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,*args):return None
def json_object(body,code):
 def unique(pairs):
  value={}
  for key,item in pairs:
   if key in value:raise InputError(code)
   value[key]=item
  return value
 try:
  value=json.loads(body.decode('utf-8-sig'),object_pairs_hook=unique)
  if not isinstance(value,dict):raise InputError(code)
  return value
 except (UnicodeError,json.JSONDecodeError):raise InputError(code) from None
def api(path,token):
 # Read-only GET: a rate-limited response is retried within the process budget (github_rate_limit.py).
 while True:
  try:return api_once(path,token)
  except urllib.error.HTTPError as error:
   if not rate.process_budget().wait(error):raise
   error.close()
def api_once(path,token):
 if not isinstance(token,str) or not token:raise InputError('AUTH')
 request=urllib.request.Request('https://api.github.com/repos/'+REPO+path,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','User-Agent':'HTKK-Private-Web-Input-Read/1.0','Accept-Encoding':'identity'})
 with urllib.request.build_opener(NoRedirect()).open(request,timeout=30) as response:
  if response.status!=200:raise InputError('HTTP',httpStatus=response.status)
  raw=response.read(MAX_API+1)
 if len(raw)>MAX_API:raise InputError('API_SIZE')
 return json_object(raw,'API_JSON')
def git_sha(value,code='API_SHAPE'):
 if not isinstance(value,str) or not re.fullmatch('[0-9a-f]{40}',value):raise InputError(code)
 return value
def content_file(envelope,name,maximum):
 if not isinstance(envelope,dict) or envelope.get('type')!='file' or envelope.get('name')!=name or envelope.get('path')!=name or envelope.get('encoding')!='base64' or type(envelope.get('size')) is not int or not 0<envelope['size']<=maximum:raise InputError('API_SHAPE')
 encoded=envelope.get('content')
 if not isinstance(encoded,str) or len(encoded)>maximum*2 or not re.fullmatch('[A-Za-z0-9+/=\r\n]*',encoded):raise InputError('API_SHAPE')
 try:body=base64.b64decode(encoded.replace('\r','').replace('\n',''),validate=True)
 except (ValueError,base64.binascii.Error):raise InputError('API_SHAPE') from None
 if len(body)!=envelope['size'] or not 0<len(body)<=maximum:raise InputError('API_SIZE')
 # Verify GitHub's Git blob identity, not only its declared decoded size.
 actual=hashlib.sha1(b'blob '+str(len(body)).encode()+b'\0'+body).hexdigest()
 if git_sha(envelope.get('sha'))!=actual:raise InputError('HASH')
 return body
def validate_manifest(body):
 if not isinstance(body,bytes) or not 0<len(body)<=MAX_MANIFEST:raise InputError('MANIFEST')
 manifest=json_object(body,'MANIFEST')
 case=manifest.get('caseId')
 if not isinstance(case,str) or case not in CASES:raise InputError('MANIFEST')
 if ntnn.is_case(case):
  try:ntnn.validate_manifest(manifest)
  except ntnn.NtnnKhbsWebCaseError:raise InputError('MANIFEST') from None
  if manifest['format']!=CASES[case] or case_registry.htkk_version(case)!=manifest['htkkVersion']:raise InputError('MANIFEST')
  return manifest
 fixed={'format':CASES[case],'sourceRepository':REPO,'sourceVersion':'0.9.2','caseId':case,'inputsSynthetic':True,'exporter':'lib/htkk-xml.ts'}
 variable={'sourceCommit','producerSha256','xmlSha256','bytes'}
 if declaration.is_case(case):
  spec=declaration.case(case);c=case_registry.CASES[case]
  fixed.update(exporter='lib/htkk-declaration-engines.ts',producer=DECLARATION_PRODUCER,menuId=spec['menuId'],engine=spec.get('manifestEngine',spec['family']),xmlVersion=spec['xmlVersion'],schemaId=spec['schemaId'],annexes=c['unit']['annexes'],leafCount=spec['leafCount'],nativeQualified=False,filingEnabled=False)
  # A per-case oracle the web manifest names must be the registry case version (never the default spelling).
  if case in declaration.MANIFEST_HTKK_VERSION_CASES:fixed['htkkVersion']=case_registry.htkk_version(case)
 if refusal.is_case(case):fixed.update(refusal.manifest_fields(case),htkkVersion=case_registry.htkk_version(case))
 if annex12.is_case(case):
  compared,nodes=ANNEX_NATIVE_NODES[case]
  fixed.update(exporter='lib/htkk-gtgt-annex12-xml.ts',producer=ANNEX_PRODUCER,nativeAnnexReferenceSha256=ANNEX_NATIVE_REFERENCE,fullCompatibilityVerified=False,independentXsdPassed=True,nativeLeafComparisonPassed=compared,nativeNodesCompared=nodes,nativeAnnexRoundTripVerified=False)
  variable=variable|{'expectedAnnexLeaves'}
 if annex10.is_case(case):
  fixed.update(exporter='lib/htkk-gtgt-annex10-xml.ts',producer=ANNEX10_PRODUCER,htkkVersion=case_registry.htkk_version(case),nativeBaseSha256=ANNEX10_NATIVE_BASE,fullCompatibilityVerified=False,independentXsdPassed=True,nativeAnnexRoundTripVerified=False,expectedMainMoney=annex10.money(case))
  variable=variable|{'expectedAnnexLeaves'}
 if annex16.is_case(case):
  fixed.update(exporter=annex16_files(case)[0],producer=annex16_files(case)[1],htkkVersion=case_registry.htkk_version(case),nativeBaseSha256=ANNEX10_NATIVE_BASE,fullCompatibilityVerified=False,independentXsdPassed=True,nativeAnnexRoundTripVerified=False,expectedMainMoney=annex16.money(case))
  variable=variable|{'expectedAnnexLeaves'}
 if khbs.is_case(case):
  fixed.update(khbs.manifest_fields(case));fixed['htkkVersion']=case_registry.htkk_version(case)
  if khbs.prior_case(case):variable=variable|{'priorBytes','priorXmlSha256'}
 if set(manifest)!=set(fixed)|variable:raise InputError('MANIFEST')
 if any(type(manifest[key]) is not type(value) or manifest[key]!=value for key,value in fixed.items()):raise InputError('MANIFEST')
 git_sha(manifest['sourceCommit'],'MANIFEST')
 for key in ('producerSha256','xmlSha256'):
  if not isinstance(manifest[key],str) or not re.fullmatch('[0-9a-f]{64}',manifest[key]):raise InputError('MANIFEST')
 if type(manifest['bytes']) is not int or not 0<manifest['bytes']<=MAX_XML:raise InputError('MANIFEST')
 if khbs.is_case(case) and khbs.prior_case(case):
  if type(manifest['priorBytes']) is not int or not 0<manifest['priorBytes']<=MAX_XML or not isinstance(manifest['priorXmlSha256'],str) or not re.fullmatch('[0-9a-f]{64}',manifest['priorXmlSha256']):raise InputError('MANIFEST')
 if annex12.is_case(case) or annex10.is_case(case) or annex16.is_case(case):
  rows=manifest['expectedAnnexLeaves']
  if type(rows) is not list or not 0<len(rows)<=256 or any(type(row) is not list or len(row)!=3 or any(type(item) is not str or len(item)>160 for item in row) for row in rows):raise InputError('MANIFEST')
 return manifest
def annex_manifest_leaves(root):
 # Recompute the producer's canonical annex rows from the validated XML itself:
 # every leaf and every attributed element below PLuc, in document order.
 rows=[];prefix='{'+privacy.NS+'}'
 def visit(node,path):
  name=node.tag[len(prefix):];current=path+'/'+name if path else name
  attrs=';'.join(key+'='+value for key,value in node.attrib.items())
  if len(node)==0 or node.attrib:rows.append([current,(node.text or '') if len(node)==0 else '',attrs])
  for child in node:visit(child,current)
 pluc=root.find('./'+prefix+'HSoKhaiThue/'+prefix+'PLuc')
 for child in pluc:visit(child,'')
 return rows
def validate_web_xml(body,today=None,case_id='01GTGT-zero-M10-2026',manifest=None):
 if case_id not in CASES:raise InputError('MANIFEST')
 if ntnn.is_case(case_id):
  try:ntnn.validate_xml(body,case_id,'web')
  except ntnn.NtnnKhbsWebCaseError as error:raise InputError(NTNN_ERRORS.get(error.code,'XML_PRIVACY')) from None
  return {'privacyValuesVerified':True,'serviceIdentity':'web-tool','nativeProvenance':False,'amendmentLeafTarget':ntnn.case(case_id)['leafTarget']}
 if declaration.is_case(case_id):
  try:return declaration.validate_web_input(body,case_id,manifest)
  except declaration.DeclarationWebCaseError as error:raise InputError(DECLARATION_ERRORS.get(error.code,'XML_PRIVACY')) from None
 if refusal.is_case(case_id):
  try:return refusal.validate_record(body,case_id)
  except refusal.PeriodRefusalCaseError as error:raise InputError(REFUSAL_ERRORS.get(error.code,'XML_PRIVACY')) from None
 annex=annex12 if annex12.is_case(case_id) else annex10 if annex10.is_case(case_id) else annex16 if annex16.is_case(case_id) else None;amendment=khbs.is_case(case_id)
 fixed_day=datetime.date.fromisoformat(annex.FIXED_DATE if annex else khbs.FIXED_DATE if amendment else '2026-10-25')
 if not isinstance(body,bytes) or not 0<len(body)<=MAX_XML:raise InputError('XML_SIZE')
 try:text=body.decode('utf-8')
 except UnicodeError:raise InputError('XML_ENCODING') from None
 # The actual exporter emits the XML declaration and then the root, nothing else. No
 # comment (the old draft disclaimer included), declaration or entity reaches the parser.
 if not text.startswith(PREAMBLE+'<HSoThueDTu '):raise InputError('XML_DECLARATION')
 no_comment=text
 if re.search(r'<!|<\?(?!xml\s)',no_comment,re.I) or no_comment.count('<?')!=1:raise InputError('XML_DECLARATION')
 try:
  for event,(prefix,uri) in ET.iterparse(io.BytesIO(no_comment.encode('utf-8')),events=('start-ns',)):
   if (prefix,uri) not in (('',privacy.NS),('xsi',privacy.XSI)):raise InputError('XML_PRIVACY')
  root=ET.fromstring(no_comment)
 except ET.ParseError:raise InputError('XML_PARSE') from None
 ns='{'+privacy.NS+'}'
 # This producer is a fixed historical fixture, not a daily native export.
 # Validate both business dates exactly before reusing the zero-case allowlist.
 for name in ('ngayLapTKhai','ngayKy'):
  nodes=root.findall('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue/'+ns+name)
  if len(nodes)!=1 or nodes[0].text!=fixed_day.isoformat():raise InputError('XML_PRIVACY')
 services=root.findall('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinDVu')
 if len(services)!=1:raise InputError('XML_SERVICE')
 service=services[0]
 if [child.tag for child in service]!=[ns+name for name in SERVICE]:raise InputError('XML_SERVICE')
 for child,(name,value) in zip(service,SERVICE.items()):
  if child.attrib or len(child) or child.text!=value:raise InputError('XML_SERVICE')
 if case_id=='01GTGT-zero-Q4-2026':
  for name,(baseline,expected) in PERIOD_FIELDS.items():
   nodes=root.findall('./'+ns+'HSoKhaiThue/'+ns+'TTinChung/'+ns+'TTinTKhaiThue/'+ns+'TKhaiThue/'+ns+'KyKKhaiThue/'+ns+name)
   if len(nodes)!=1 or nodes[0].attrib or len(nodes[0]) or nodes[0].text!=expected:raise InputError('XML_PRIVACY')
   nodes[0].text=baseline
 if annex:
  # Exact fixed annex subtree first; then an IN-MEMORY projection without it
  # reuses the unchanged no-annex allowlist. Staged bytes are never changed.
  try:
   annex.validate_annex(root,case_id)
   if manifest is not None and manifest.get('expectedAnnexLeaves')!=annex_manifest_leaves(root):raise InputError('MANIFEST')
   annex.strip_annex(root)
  except annex.AnnexWebContractError:raise InputError('XML_PRIVACY') from None
 if amendment:
  # Exact fixed PL01_KHBS/PL01_1_KHBS subtree and B/1 header first; then an IN-MEMORY first-declaration
  # projection reuses the unchanged no-annex allowlist. Staged bytes are never changed.
  try:
   if khbs.annex12_case(case_id):
    # Capture case: PLuc is exactly the annex web case's 01-2 subtree, then the two KHBS fragments. The annex is checked
    # by its own exact contract on an in-memory copy, then removed in memory before the KHBS checks.
    pluc=root.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
    if pluc is None or len(pluc)!=3 or pluc[0].tag!=ns+'PLuc_01_2_GTGT':raise InputError('XML_PRIVACY')
    annex_only=ET.fromstring(ET.tostring(root));annex_pluc=annex_only.find('./'+ns+'HSoKhaiThue/'+ns+'PLuc')
    for child in list(annex_pluc)[1:]:annex_pluc.remove(child)
    annex12.validate_annex(annex_only,khbs.annex12_case(case_id));pluc.remove(pluc[0])
   khbs.validate_khbs(root,case_id)
   khbs.project_first_declaration(root,case_id)
  except (khbs.KhbsWebContractError,annex12.AnnexWebContractError):raise InputError('XML_PRIVACY') from None
 # Verify the fixed checkbox before adapting only the in-memory privacy copy.
 nodes=root.findall('./'+ns+'HSoKhaiThue/'+ns+'CTieuTKhaiChinh/'+ns+'ct21')
 if len(nodes)!=1 or nodes[0].attrib or len(nodes[0]) or nodes[0].text!=CASE_CHECKBOX[case_id]:raise InputError('XML_PRIVACY')
 nodes[0].text='0'
 # Exact fixed monetary case adapter; no arbitrary taxpayer amounts accepted.
 # Replacements occur ONLY in the in-memory privacy copy, never staged bytes.
 if CASE_MONEY[case_id]:
  for name,value in CASE_MONEY[case_id].items():
   nodes=root.findall('.//'+ns+name)
   if len(nodes)!=1 or nodes[0].attrib or len(nodes[0]) or nodes[0].text!=value:raise InputError('XML_PRIVACY')
   nodes[0].text='0'
 # Only four already-verified service leaf values are changed IN MEMORY to
 # reuse the existing complete zero-case privacy allowlist. Original bytes stay
 # untouched and are the sole bytes consumed by the Windows import probe.
 for child in service:
  local=child.tag[len(ns):]
  child.text='0'*32 if local=='ttinNhaCCapDVu' else privacy.BASE_HEADER['TTinDVu/'+local]
 ET.register_namespace('',privacy.NS);ET.register_namespace('xsi',privacy.XSI)
 try:privacy.validate_xml(ET.tostring(root,encoding='utf-8'),fixed_day)
 except privacy.EvidenceError as error:raise InputError('XML_PRIVACY',**safe_context(error.context)) from None
 result={'privacyValuesVerified':True,'serviceIdentity':'web-tool','nativeProvenance':False}
 if annex:result['annexTaxLeafCount']=annex.tax_leaves(case_id)
 if amendment:result['amendmentTaxLeafCount']=khbs.tax_leaves(case_id)
 return result
CONTEXT_NAME='case-context.json';MAX_CONTEXT=4096
CONTEXT_KEYS=frozenset(('format','sourceCommit','requestId','caseId','adapterId','unit','profilePolicy','producerSha256','xmlSha256','planSha256'))
def expected_context(request_id,plan_sha256):
 """What the dispatcher intended, from the run's inputs: the release's request id (builder run id) and the sha256 of
 the source case plan ('none' when the source had no plan). Both are required for a dispatched (pinned) case."""
 if not isinstance(request_id,str) or not re.fullmatch('[1-9][0-9]{0,19}',request_id):raise InputError('CONTEXT_MISSING')
 if plan_sha256=='none':return {'requestId':request_id,'planSha256':None}
 if not isinstance(plan_sha256,str) or not re.fullmatch('[0-9a-f]{64}',plan_sha256):raise InputError('CONTEXT_MISSING')
 return {'requestId':request_id,'planSha256':plan_sha256}
def verify_case_context(body,manifest,case,source,expected):
 """case-context.json of the pinned artifact commit, field by field against the dispatcher's intent (request id, plan),
 the trusted registry (case, adapter, unit, profile policy) and the already verified manifest (source, producer, XML).
 Raises one fixed code per field; never echoes a value."""
 if not isinstance(body,bytes) or not 0<len(body)<=MAX_CONTEXT:raise InputError('CONTEXT_SHAPE')
 value=json_object(body,'CONTEXT_SHAPE')
 if set(value)!=CONTEXT_KEYS or value.get('format')!='htkk-case-context-v1':raise InputError('CONTEXT_SHAPE')
 if type(value['requestId']) is not str or value['requestId']!=expected['requestId']:raise InputError('CONTEXT_REQUEST')
 if value['caseId']!=case or manifest.get('caseId')!=case:raise InputError('CONTEXT_CASE')
 policy=case_registry.policy(case);adapter=case_registry.ADAPTERS[policy['adapterId']]
 if value['adapterId']!=policy['adapterId'] or value['unit']!=policy['unit'] or value['profilePolicy']!=adapter['profilePolicy']:raise InputError('CONTEXT_ADAPTER')
 if value['sourceCommit']!=source or manifest.get('sourceCommit')!=source:raise InputError('CONTEXT_SOURCE')
 if type(value['producerSha256']) is not str or value['producerSha256']!=manifest.get('producerSha256'):raise InputError('CONTEXT_PRODUCER')
 if type(value['xmlSha256']) is not str or value['xmlSha256']!=manifest.get('xmlSha256'):raise InputError('CONTEXT_XML')
 if value['planSha256']!=expected['planSha256'] or (value['planSha256'] is not None and type(value['planSha256']) is not str):raise InputError('CONTEXT_PLAN')
 return value
# Git object ids computed locally (also used by the publishers to verify every tree they write).
def git_blob_sha(body):return hashlib.sha1(b'blob '+str(len(body)).encode('ascii')+b'\0'+body).hexdigest()
def git_tree_sha(entries):
 """Id of a git tree from (mode, name, sha) entries; mode '100644' for a file, '40000' for a directory."""
 def order(entry):return entry[1].encode('utf-8')+(b'/' if entry[0]=='40000' else b'')
 body=b''.join(mode.encode('ascii')+b' '+name.encode('utf-8')+b'\0'+bytes.fromhex(value) for mode,name,value in sorted(entries,key=order))
 return hashlib.sha1(b'tree '+str(len(body)).encode('ascii')+b'\0'+body).hexdigest()
def files_tree_sha(files):
 """Id of the git tree holding exactly these regular (non-executable) files, {relative path: bytes}."""
 children={}
 for path,body in files.items():
  head,_,rest=path.partition('/')
  children.setdefault(head,{})
  if rest:
   if '' in children[head]:raise InputError('API_SHAPE')
   children[head][rest]=body
  else:
   if children[head]:raise InputError('API_SHAPE')
   children[head]['']=body
 entries=[]
 for name,value in children.items():
  if '' in value:entries.append(('100644',name,git_blob_sha(value[''])))
  else:entries.append(('40000',name,files_tree_sha(value)))
 return git_tree_sha(entries)

# One commit archive replaces the per-file content reads: one REST request (its codeload download carries no
# credential and is not an API request), verified as a whole against the commit's git tree id.
ARCHIVE_HOST='codeload.github.com'
MAX_ARCHIVE=33554432;MAX_ARCHIVE_FILES=4096;MAX_ARCHIVE_BYTES=134217728
def fetch_archive(commit,token):
 git_sha(commit,'SOURCE_COMMIT')
 if not isinstance(token,str) or not token:raise InputError('AUTH')
 request=urllib.request.Request('https://api.github.com/repos/'+REPO+'/tarball/'+commit,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','User-Agent':'HTKK-Private-Web-Input-Read/1.0'})
 while True:
  try:
   with urllib.request.build_opener(NoRedirect()).open(request,timeout=30) as response:raise InputError('HTTP',httpStatus=response.status)
  except urllib.error.HTTPError as error:
   if error.code==302:
    location=(error.headers or {}).get('Location') or '';error.close();break
   if not rate.process_budget().wait(error):raise
   error.close()
 parsed=urllib.parse.urlsplit(location)
 if parsed.scheme!='https' or parsed.hostname!=ARCHIVE_HOST or parsed.username or parsed.password or parsed.port not in (None,443):raise InputError('API_SHAPE')
 # The signed download location is never logged; an error from it reports only its status code.
 with urllib.request.build_opener(NoRedirect()).open(urllib.request.Request(location,headers={'User-Agent':'HTKK-Private-Web-Input-Read/1.0','Accept-Encoding':'identity'}),timeout=60) as response:
  if response.status!=200:raise InputError('HTTP',httpStatus=response.status)
  body=response.read(MAX_ARCHIVE+1)
 if len(body)>MAX_ARCHIVE:raise InputError('API_SIZE')
 return body
def archive_tree(body,commit,tree_sha):
 """Every file of a commit archive: only regular non-executable files and directories under one root,
 no .gitattributes, the pax header naming exactly this commit, and the git tree id of the files equal
 to the commit's tree (so every byte is bound to the pinned commit)."""
 git_sha(commit,'SOURCE_COMMIT');git_sha(tree_sha)
 if not isinstance(body,bytes) or len(body)>MAX_ARCHIVE:raise InputError('API_SIZE')
 try:
  with tarfile.open(fileobj=io.BytesIO(body),mode='r:gz') as archive:
   members=[];total=0
   for member in archive:
    members.append(member);total+=max(member.size,0)
    if len(members)>MAX_ARCHIVE_FILES or total>MAX_ARCHIVE_BYTES:raise InputError('API_SIZE')
   if archive.pax_headers.get('comment')!=commit:raise InputError('SOURCE_COMMIT')
   roots=[m for m in members if '/' not in m.name.rstrip('/')]
   if len(roots)!=1 or not roots[0].isdir():raise InputError('API_SHAPE')
   prefix=roots[0].name.rstrip('/')+'/';files={}
   for member in members:
    if member is roots[0]:continue
    if not member.name.startswith(prefix):raise InputError('API_SHAPE')
    relative=member.name[len(prefix):].rstrip('/');parts=relative.split('/')
    if any(part in ('','.','..','.gitattributes') for part in parts):raise InputError('API_SHAPE')
    if member.isdir():continue
    if not member.isreg() or member.mode&0o111:raise InputError('API_SHAPE')
    stream=archive.extractfile(member);data=stream.read(member.size+1) if stream else None
    if data is None or len(data)!=member.size or relative in files:raise InputError('API_SHAPE')
    files[relative]=data
 except InputError:raise
 except (tarfile.TarError,EOFError,OSError,zlib.error,ValueError):raise InputError('API_SHAPE') from None
 if not files or files_tree_sha(files)!=tree_sha:raise InputError('HASH')
 return files
def case_files(tree,case):
 """The files of one case: a per-case artifact keeps them at its root; a cohort artifact under <caseId>/."""
 root={path:body for path,body in tree.items() if '/' not in path}
 if root:
  if len(root)!=len(tree):raise InputError('API_SHAPE')
  return root
 if case is None:raise InputError('MANIFEST')
 prefix=case+'/';chosen={path[len(prefix):]:body for path,body in tree.items() if path.startswith(prefix)}
 if not chosen or any('/' in name for name in chosen):raise InputError('API_SHAPE')
 return chosen
def download(token,fetch=None,today=None,expected_source=None,expected_case=None,artifact_commit=None,context=None,archive=None,check_private=True,check_source=True):
 """The case's files from the pinned artifact. With an archive reader (the default transport) one commit archive,
 verified against the pinned commit's tree, replaces the per-file content reads; the checks are the same."""
 # context (expected_context()) binds the pinned artifact to the dispatching release; it needs the pin, source and case.
 if context is not None and (artifact_commit is None or expected_source is None or expected_case is None or set(context)!={'requestId','planSha256'}):raise InputError('CONTEXT_MISSING')
 if artifact_commit is not None:git_sha(artifact_commit,'SOURCE_COMMIT')
 if expected_case is not None and expected_case not in CASES:raise InputError('MANIFEST')
 if expected_source is not None:git_sha(expected_source,'SOURCE_COMMIT')
 if not isinstance(token,str) or not token:raise InputError('AUTH')
 if fetch is None:fetch=api;archive=archive or fetch_archive
 if check_private:
  info=fetch('',token)
  if not isinstance(info,dict) or info.get('private') is not True or info.get('full_name')!=REPO:raise InputError('PRIVATE_REPO')
 pinned_mode=artifact_commit is not None
 if artifact_commit is None:
  ref=fetch('/git/ref/heads/'+BRANCH,token)
  if not isinstance(ref,dict) or ref.get('ref')!='refs/heads/'+BRANCH or not isinstance(ref.get('object'),dict) or ref['object'].get('type')!='commit':raise InputError('API_SHAPE')
  artifact_commit=git_sha(ref['object'].get('sha'))
 if archive is not None or pinned_mode:
  pinned=fetch('/git/commits/'+artifact_commit,token)
  if not isinstance(pinned,dict) or pinned.get('sha')!=artifact_commit:raise InputError('SOURCE_COMMIT')
 if archive is not None:
  tree=pinned.get('tree')
  if not isinstance(tree,dict):raise InputError('API_SHAPE')
  stored=case_files(archive_tree(archive(artifact_commit,token),artifact_commit,git_sha(tree.get('sha'))),expected_case)
  def read(name,maximum,missing='API_SHAPE'):
   if name not in stored:raise InputError(missing)
   if not 0<len(stored[name])<=maximum:raise InputError('API_SIZE')
   return stored[name]
 else:
  query='?ref='+artifact_commit
  def read(name,maximum,missing=None):
   try:envelope=fetch('/contents/'+name+query,token)
   except urllib.error.HTTPError as error:
    if missing is not None and error.code==404:raise InputError(missing) from None
    raise
   return content_file(envelope,name,maximum)
 manifest_body=read('manifest.json',MAX_MANIFEST)
 manifest=validate_manifest(manifest_body)
 if expected_case is not None and manifest['caseId']!=expected_case:raise InputError('MANIFEST')
 if expected_source is not None and manifest['sourceCommit']!=expected_source:raise InputError('SOURCE_COMMIT')
 if check_source:
  source=fetch('/git/commits/'+manifest['sourceCommit'],token)
  if not isinstance(source,dict) or source.get('sha')!=manifest['sourceCommit']:raise InputError('SOURCE_COMMIT')
 name=xml_name(manifest['caseId'])
 body=read(name,MAX_XML)
 if manifest['bytes']!=len(body) or manifest['xmlSha256']!=hashlib.sha256(body).hexdigest():raise InputError('HASH')
 validate_web_xml(body,today,manifest['caseId'],manifest)
 files={name:body,'manifest.json':manifest_body}
 if ntnn.is_case(manifest['caseId']):
  for extra in ntnn.names(manifest['caseId']):
   if extra not in files:files[extra]=read(extra,MAX_XML)
  validate_prior(files,manifest,today)
 if khbs.is_case(manifest['caseId']) and khbs.prior_case(manifest['caseId']):
  files[khbs.PRIOR_NAME]=read(khbs.PRIOR_NAME,MAX_XML)
  validate_prior(files,manifest,today)
 if context is not None:
  # Checked, never staged: the staged file set stays names(case).
  verify_case_context(read(CONTEXT_NAME,MAX_CONTEXT,'CONTEXT_MISSING'),manifest,expected_case,expected_source,context)
 # An archived case holds exactly its fixed files (and at most its case context).
 if archive is not None and not set(stored)<=set(names(manifest['caseId']))|{CONTEXT_NAME}:raise InputError('API_SHAPE')
 return files
# Fetch once per job: this step records a digest of exactly the files it verified and staged. The later
# retention step (after the supplier ran) re-reads the staged files and accepts them only if they still match
# this digest, so it needs no second download of the pinned artifact.
DIGEST_OUTPUT='input_digest'
def input_digest(files,artifact_commit,case):
 git_sha(artifact_commit,'SOURCE_COMMIT')
 if case not in CASES or not isinstance(files,dict) or set(files)!=set(names(case)) or any(not isinstance(body,bytes) for body in files.values()):raise InputError('STAGING')
 listing={name:hashlib.sha256(body).hexdigest() for name,body in sorted(files.items())}
 return hashlib.sha256(json.dumps({'format':'htkk-web-input-digest-v1','artifactCommit':artifact_commit,'caseId':case,'files':listing},sort_keys=True,separators=(',',':')).encode('ascii')).hexdigest()
def verify_files(files,expected_source,expected_case,today=None):
 """The download checks that need no network, for files that were verified once and staged."""
 git_sha(expected_source,'SOURCE_COMMIT')
 if expected_case not in CASES or not isinstance(files,dict) or set(files)!=set(names(expected_case)) or any(not isinstance(body,bytes) for body in files.values()):raise InputError('STAGING')
 manifest=validate_manifest(files['manifest.json'])
 if manifest['caseId']!=expected_case:raise InputError('MANIFEST')
 if manifest['sourceCommit']!=expected_source:raise InputError('SOURCE_COMMIT')
 body=files[xml_name(expected_case)]
 if manifest['bytes']!=len(body) or manifest['xmlSha256']!=hashlib.sha256(body).hexdigest():raise InputError('HASH')
 validate_web_xml(body,today,expected_case,manifest)
 if ntnn.is_case(expected_case) or (khbs.is_case(expected_case) and khbs.prior_case(expected_case)):validate_prior(files,manifest,today)
 return files
def stage(files,runner_temp,today=None):
 if not isinstance(files,dict) or 'manifest.json' not in files or any(not isinstance(body,bytes) for body in files.values()):raise InputError('STAGING')
 manifest=validate_manifest(files['manifest.json']);xml=xml_name(manifest['caseId'])
 if set(files)!=set(names(manifest['caseId'])):raise InputError('STAGING')
 if manifest['bytes']!=len(files[xml]) or manifest['xmlSha256']!=hashlib.sha256(files[xml]).hexdigest():raise InputError('HASH')
 validate_web_xml(files[xml],today,manifest['caseId'],manifest)
 validate_prior(files,manifest,today)
 parent=pathlib.Path(runner_temp);destination=parent/'htkk-web-reference-input'
 if parent.is_symlink() or not parent.is_dir() or destination.exists() or destination.is_symlink():raise InputError('STAGING')
 temporary=pathlib.Path(tempfile.mkdtemp(prefix='.htkk-web-reference-input-',dir=parent))
 try:
  for name in names(manifest['caseId']):
   with (temporary/name).open('xb') as stream:stream.write(files[name])
  # rename never overwrites an existing destination directory on Windows.
  if destination.exists() or destination.is_symlink():raise InputError('STAGING')
  temporary.rename(destination)
 except Exception:
  shutil.rmtree(temporary,ignore_errors=True);raise
 return destination
def main():
 try:
  if os.environ.get('GITHUB_REPOSITORY')!=BUILDER:raise InputError('BUILDER')
  token=os.environ.get('SOURCE_READ_TOKEN')
  if not token:raise InputError('AUTH')
  expected=git_sha(os.environ.get('EXPECTED_WEB_SOURCE_SHA'),'SOURCE_COMMIT')
  case=os.environ.get('EXPECTED_WEB_CASE_ID')
  if case not in CASES:raise InputError('MANIFEST')
  artifact=os.environ.get('WEB_ARTIFACT_COMMIT') or None
  # A dispatched case is pinned to an artifact commit and must match the dispatching release's case context.
  # The manual branch mode (no artifact commit) has no dispatcher, so nothing to bind it to.
  context=expected_context(os.environ.get('EXPECTED_WEB_REQUEST_ID'),os.environ.get('EXPECTED_WEB_PLAN_SHA256')) if artifact else None
  # A dispatched job's fetch writes nothing to the repository. The retention step that writes this job's output
  # checks, before its first write, that the repository is private and that main is this source commit (which
  # proves the commit exists), so the pinned read does not read either a second time. The manifest and the
  # case context are still checked against the expected source commit here (SOURCE_COMMIT, CONTEXT_SOURCE).
  files=download(token,expected_source=expected,expected_case=case,artifact_commit=artifact,context=context,check_private=not artifact,check_source=not artifact);stage(files,os.environ['RUNNER_TEMP']);manifest=validate_manifest(files['manifest.json'])
  output=os.environ.get('GITHUB_OUTPUT')
  if artifact and output:
   with open(output,'a',encoding='ascii') as stream:stream.write(DIGEST_OUTPUT+'='+input_digest(files,artifact,case)+'\n')
  print(json.dumps({'format':'htkk-web-reference-input-fetch-status-v1','status':'staged','bytes':manifest['bytes'],'xmlSha256':manifest['xmlSha256'],'sourceCommit':manifest['sourceCommit']},separators=(',',':')))
 except Exception as error:
  print(json.dumps(safe_failure(error),separators=(',',':')));raise SystemExit('Private synthetic web input unavailable; no XML, path, token or raw remote error published.')
if __name__=='__main__':main()
