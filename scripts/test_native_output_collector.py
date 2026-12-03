"""Collected retention of the candidate native cases: dispatcher, job record, collector rounds and workflow wiring.

Offline fakes only. Each test runs the real dispatcher, callback and collector code; the web repository fake is
strict about paths, so every request the collector makes to it is named and counted.
"""
import base64,datetime,importlib.util,json,pathlib,re,unittest,urllib.error,urllib.parse
from unittest.mock import patch

ROOT=pathlib.Path(__file__).resolve().parent
def load(name,file):
 spec=importlib.util.spec_from_file_location(name,ROOT/file);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module
c=load('collector_under_test','collect-native-outputs.py')
d=c.dispatch;registry=c.registry;transport=c.transport
report=load('collector_report_case','report-native-case.py')
gits=load('collector_git_support','git_test_support.py')
SOURCE='a'*40;BUILDER_SHA='c'*40;INPUT='d'*40;REQUEST='4242';OTHER_INPUT='9'*40
DISPATCHED=datetime.datetime(2026,12,2,8,0,0,tzinfo=datetime.timezone.utc)
COHORT={'sourceCommit':SOURCE,'requestId':REQUEST,'inputCommit':INPUT,'builderCommit':BUILDER_SHA,'planSha256':None,'collectorRunId':'777'}
COLLECTOR_URL='https://github.com/'+c.BUILDER+'/actions/runs/777'
CANDIDATES=c.collected_cases(DISPATCHED)
def http_error(code):return urllib.error.HTTPError('https://api.github.com/',code,'SECRET PRIVATE REMOTE BODY',{},None)
def out(index):return '%040x'%(0x1000+index)

class Web:
 """The private web repository: fixed paths only, every request recorded."""
 def __init__(self,main=SOURCE,private=True,branches=None,full_name=None):
  self.main=main;self.private=private;self.full_name=full_name or c.SOURCE;self.calls=[];self.git=gits.Git();self.commits={};self.tags={};self.statuses=[];self.missing_commits=set();self.missing_trees=set()
  self.branches=dict(branches) if branches is not None else {c.branch(case):'0'*40 for case in registry.CASES}|{c.INDEX_BRANCH:'0'*40}
 def __call__(self,path,token,payload=None,method=None):
  self.calls.append((path,payload,method))
  assert token=='publish-token',path
  if path=='':return {'private':self.private,'full_name':self.full_name}
  if path=='/git/trees':return self.git.tree(payload)
  if path=='/git/commits':
   sha='%040x'%(0xabc000+len(self.commits));self.commits[sha]=payload
   return {'sha':sha,'tree':{'sha':payload['tree']},'parents':[{'sha':p} for p in payload['parents']]}
  if path.startswith('/git/commits/'):
   sha=path[len('/git/commits/'):]
   if sha not in self.commits:
    # A job's output commit: parentless, of the recorded tree, unless the test made it unreadable.
    if sha in self.missing_commits:raise http_error(404)
    return {'sha':sha,'tree':{'sha':'f'*40},'parents':[]}
   commit=self.commits[sha]
   return {'sha':sha,'message':commit['message'],'tree':{'sha':commit['tree']},'parents':[{'sha':p} for p in commit['parents']]}
  if path.startswith('/git/trees/'):
   sha=path[len('/git/trees/'):]
   if sha in self.missing_trees or (sha!='f'*40 and sha not in self.git.trees):raise http_error(404)
   return {'sha':sha,'tree':[{'path':'manifest.json','mode':'100644','type':'blob','sha':'0'*40}],'truncated':False}
  if path.startswith('/contents/index.json?ref='):
   body=self.git.trees[self.commits[path.split('=',1)[1]]['tree']]['index.json']
   return {'type':'file','encoding':'base64','content':base64.b64encode(body).decode('ascii'),'sha':gits.blob_id(body),'size':len(body)}
  if path=='/git/ref/heads/main':return {'ref':'refs/heads/main','object':{'type':'commit','sha':self.main}}
  if path.startswith('/git/ref/tags/'):
   name='refs/'+path[len('/git/ref/'):]
   if name in self.tags:return {'ref':name,'object':{'type':'commit','sha':self.tags[name]}}
   raise http_error(404)
  if path=='/git/refs':
   if payload['ref'].startswith('refs/tags/'):self.tags[payload['ref']]=payload['sha']
   else:self.branches[payload['ref'][len('refs/heads/'):]]=payload['sha']
   return {'ref':payload['ref'],'object':{'type':'commit','sha':payload['sha']}}
  if path.startswith('/git/refs/heads/') and method=='PATCH':
   name=path[len('/git/refs/heads/'):]
   if name not in self.branches:raise http_error(422)
   self.branches[name]=payload['sha'];return {'ref':'refs/heads/'+name,'object':{'type':'commit','sha':payload['sha']}}
  if path.startswith('/git/ref/heads/'):
   name=path[len('/git/ref/heads/'):]
   if name in self.branches:return {'ref':'refs/heads/'+name,'object':{'type':'commit','sha':self.branches[name]}}
   raise http_error(404)
  raise AssertionError('Unexpected web path '+path)
 def paths(self):return [path for path,_,_ in self.calls]

def record(case,artifact,input_commit=INPUT,status='committed',source=SOURCE):
 return {'format':c.FORMATS[registry.driver(case)],'status':status,'caseId':case,'sourceCommit':source,'artifactCommit':artifact,'nativeOutputSha256':'e'*64,'bytes':4096,'treeSha':'f'*40,'inputCommit':input_commit}

class Builder:
 """The builder's own Actions API: probe runs, their jobs and readiness logs."""
 def __init__(self):self.runs={};self.logs={};self.requests=[];self.reruns=[]
 def add(self,case,run_id,records=(),status='completed',conclusion='success',attempt=1,title=None,sha=BUILDER_SHA,path=None):
  self.runs[run_id]={'id':run_id,'path':path or d.PROBE,'event':'workflow_dispatch','head_branch':'main','head_sha':sha,'repository':{'full_name':c.BUILDER},'display_title':title or d.run_title(case),'status':status,'conclusion':conclusion if status=='completed' else None,'run_attempt':attempt,'created_at':'2026-12-02T08:01:00Z'}
  self.logs[run_id]='\n'.join('2026-12-02T08:30:00.0000000Z '+json.dumps(r) for r in records)
 def __call__(self,repo,path):
  assert repo==c.BUILDER,repo;self.requests.append(path)
  if path.startswith('actions/workflows/probe-htkk-windows.yml/runs?'):
   query=dict(urllib.parse.parse_qsl(path.split('?',1)[1]))
   assert query['head_sha']==BUILDER_SHA and query['event']=='workflow_dispatch' and query['branch']=='main' and query['created']=='>=2026-12-02T07:59:30Z',query
   listing=[self.runs[k] for k in sorted(self.runs)];page=int(query['page'])
   return {'total_count':len(listing),'workflow_runs':listing[(page-1)*100:page*100]}
  match=re.fullmatch(r'actions/runs/(\d+)/attempts/(\d+)/jobs\?per_page=100',path)
  if match:
   run=self.runs[int(match[1])];assert int(match[2])==run['run_attempt']
   return {'total_count':1,'jobs':[{'id':int(match[1])*10,'name':'readiness','status':'completed','conclusion':run['conclusion'],'steps':[]}]}
  match=re.fullmatch(r'actions/jobs/(\d+)/logs',path)
  if match:return self.logs[int(match[1])//10]
  match=re.fullmatch(r'actions/runs/(\d+)',path)
  if match:return self.runs[int(match[1])]
  raise AssertionError('Unexpected builder path '+path)

class Clock:
 def __init__(self):self.now=0.0
 def __call__(self):return self.now
 def sleep(self,seconds):self.now+=seconds

def run_collect(web,builder,clock=None,on_poll=None,cases=None,resume=False,where=None,logs=None):
 clock=clock or Clock();statuses=[];reruns=[]
 def send(url,token,payload):
  if '/statuses/' in url:assert url=='https://api.github.com/repos/'+c.SOURCE+'/statuses/'+SOURCE and token=='status-token';statuses.append(payload)
  else:assert token=='actions-token';reruns.append(url)
 def sleep(seconds):
  clock.sleep(seconds)
  if on_poll:on_poll(clock.now)
 with patch.object(c,'collected_cases',lambda at:cases if cases is not None else CANDIDATES),patch('builtins.print'):
  result=c.collect(COHORT,DISPATCHED,'publish-token','status-token','actions-token',COLLECTOR_URL,get=builder,fetch=web,send=send,sleep=sleep,clock=clock,log=(lambda *a,**k:logs.append(a[0])) if logs is not None else (lambda *a,**k:None),where=where,resume_rounds=resume)
 return result,statuses,reruns

class CollectedJob(unittest.TestCase):
 def test_collected_retention_is_selected_only_by_the_exact_input(self):
  self.assertIs(transport.collected({}),False);self.assertIs(transport.collected({'NATIVE_OUTPUT_RETENTION':'direct'}),False)
  self.assertIs(transport.collected({'NATIVE_OUTPUT_RETENTION':'collected'}),True)
  for bad in ('Collected','staged','none'):
   with self.subTest(bad=bad),self.assertRaises(transport.PublicationError):transport.collected({'NATIVE_OUTPUT_RETENTION':bad})
 def test_collected_case_callback_posts_no_status(self):
  env={'GITHUB_REPOSITORY':d.BUILDER,'NATIVE_OUTPUT_RETENTION':'collected','COMMIT_SHA':SOURCE,'WEB_CASE_ID':CANDIDATES[0],'PROBE_RESULT':'success','GITHUB_SERVER_URL':'https://github.com','GITHUB_RUN_ID':'5'}
  with patch.dict('os.environ',env,clear=True),patch.object(report,'publish_status',side_effect=AssertionError('no status')),patch('builtins.print') as printed:report.main()
  self.assertIn('no per-case status',printed.call_args[0][0])
  with patch.dict('os.environ',dict(env,NATIVE_OUTPUT_RETENTION='bogus'),clear=True),patch.object(report,'publish_status',side_effect=AssertionError('no status')),patch('builtins.print'),self.assertRaises(SystemExit):report.main()

class CollectedDispatch(unittest.TestCase):
 def publication(self):
  return {'format':'htkk-web-input-publication-v2','sourceCommit':SOURCE,'requestId':REQUEST,'planSha256':'f'*64,'cases':[{'caseId':case,'artifactCommit':INPUT} for case in d.CASES]}
 def test_candidates_get_no_status_and_one_collector_for_the_cohort(self):
  calls=[];collected=frozenset(registry.CANDIDATE_CASES)
  # After every notBefore, the W9 năm 2026 03/TNDN bổ sung cases' 2027-01-04 included.
  count=d.dispatch(self.publication(),'actions-token','status-token',lambda *a:calls.append(a),now=lambda:datetime.datetime(2027,1,4,8,0,0,tzinfo=datetime.timezone.utc),collected=collected)
  self.assertEqual(count,len(d.CASES))
  statuses=[p for url,t,p in calls if '/statuses/' in url];probes=[p for url,t,p in calls if url.endswith('/probe-htkk-windows.yml/dispatches')]
  collectors=[(t,p) for url,t,p in calls if url.endswith('/native-collect.yml/dispatches')]
  # Release-gating cases keep their pending status; the collected cohort has exactly one aggregate status.
  self.assertEqual([s['context'] for s in statuses],[d.context(case) for case in registry.GATE_CASES]+[d.COLLECTED_CONTEXT])
  self.assertEqual(statuses[-1],{'state':'pending','context':d.COLLECTED_CONTEXT,'description':str(len(collected))+' collected native candidate cases queued input:'+INPUT})
  self.assertEqual(len(probes),len(d.CASES))
  for probe in probes:
   case=probe['inputs']['web_case_id'];expected=d.inputs(SOURCE,{'caseId':case,'artifactCommit':INPUT},REQUEST,'f'*64,case in collected)
   self.assertEqual(probe['inputs'],expected)
   self.assertEqual(probe['inputs'].get('output_retention'),'collected' if case in collected else None)
  self.assertEqual(collectors,[('actions-token',{'ref':'main','inputs':{'commit_sha':SOURCE,'request_id':REQUEST,'input_commit':INPUT,'plan_sha256':'f'*64,'dispatched_at':'2027-01-04T08:00:00Z'}})])
  # The gating statuses and probe dispatches come first; the collector is dispatched last.
  self.assertTrue(calls[-1][0].endswith('/native-collect.yml/dispatches'))
 def test_a_release_gating_case_is_never_collected(self):
  with self.assertRaises(ValueError):d.dispatch(self.publication(),'a','s',lambda *a:None,now=lambda:DISPATCHED,collected={registry.GATE_CASES[0]})
 def test_without_collected_cases_the_dispatch_is_unchanged(self):
  calls=[];d.dispatch(self.publication(),'a','s',lambda *a:calls.append(a),now=lambda:DISPATCHED)
  self.assertFalse(any('native-collect' in url or (p.get('context')==d.COLLECTED_CONTEXT) for url,_,p in calls))
  self.assertFalse(any('output_retention' in p.get('inputs',{}) for _,_,p in calls))
 def test_deferred_collected_cases_are_not_counted_and_the_collector_derives_the_same_set(self):
  november=datetime.datetime(2026,11,30,12,0,tzinfo=datetime.timezone.utc);calls=[]
  with patch('builtins.print'):d.dispatch(self.publication(),'a','s',lambda *a:calls.append(a),now=lambda:november,collected=frozenset(registry.CANDIDATE_CASES))
  sent=[p['inputs']['web_case_id'] for url,_,p in calls if url.endswith('/probe-htkk-windows.yml/dispatches') and p['inputs'].get('output_retention')]
  self.assertEqual(tuple(sent),c.collected_cases(november));self.assertLess(len(sent),len(registry.CANDIDATE_CASES))
  self.assertTrue(next(p for url,_,p in calls if p.get('context')==d.COLLECTED_CONTEXT)['description'].startswith(str(len(sent))+' collected'))
 def test_a_failed_collected_or_collector_dispatch_reports_the_aggregate_failure(self):
  for target in ('probe-htkk-windows.yml','native-collect.yml'):
   calls=[]
   def send(url,token,payload,target=target):
    calls.append((url,payload))
    if url.endswith(target+'/dispatches') and (target=='native-collect.yml' or payload['inputs'].get('output_retention')):raise RuntimeError('unpublished')
   with self.subTest(target=target),self.assertRaises(RuntimeError):d.dispatch(self.publication(),'a','s',send,now=lambda:DISPATCHED,collected=frozenset(registry.CANDIDATE_CASES))
   self.assertEqual(calls[-1][1]['state'],'failure');self.assertEqual(calls[-1][1]['context'],d.COLLECTED_CONTEXT)
 def test_collector_dispatch_is_resent_only_once_its_run_is_proven_absent(self):
  def run(title):return {'id':1,'path':d.COLLECTOR,'event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER_SHA,'repository':{'full_name':d.BUILDER},'created_at':'2026-12-02T08:00:01Z','display_title':title}
  listing=lambda *titles:(lambda url,token:{'total_count':len(titles),'workflow_runs':[run(t) for t in titles]})
  title=d.collector_title(REQUEST)
  self.assertIs(d.created(None,BUILDER_SHA,DISPATCHED,'t',listing(title),workflow=d.COLLECTOR,title=title),True)
  self.assertIs(d.created(None,BUILDER_SHA,DISPATCHED,'t',listing(d.collector_title('4243')),workflow=d.COLLECTOR,title=title),False)
  self.assertIsNone(d.created(None,BUILDER_SHA,DISPATCHED,'t',listing('HTKK trusted builder'),workflow=d.COLLECTOR,title=title))
  calls=[];errors=[http_error(502)]
  def send(url,token,payload):
   calls.append(url)
   if url.endswith('native-collect.yml/dispatches') and errors:raise errors.pop(0)
  get=lambda url,token:(self.assertIn('/actions/workflows/native-collect.yml/runs?',url),{'total_count':0,'workflow_runs':[]})[1] if 'native-collect' in url else {'total_count':0,'workflow_runs':[]}
  with patch('builtins.print'):d.dispatch(self.publication(),'a','s',send,builder=BUILDER_SHA,get=get,sleep=lambda s:None,now=lambda:DISPATCHED,collected=frozenset(registry.CANDIDATE_CASES))
  self.assertEqual(sum(url.endswith('native-collect.yml/dispatches') for url in calls),2)

class CollectorReads(unittest.TestCase):
 def test_run_identity_title_and_cohort_decide_whose_output_is_kept(self):
  case=CANDIDATES[0];builder=Builder()
  builder.add(case,11,[record(case,out(1))])
  builder.add(case,12,[record(case,out(2))],sha='e'*40) # another builder commit
  builder.add(case,13,[record(case,out(3))],path='.github/workflows/build.yml')
  builder.add(case,14,[record(case,out(4))],title=d.run_title(case)+' [HTKK 5.8.9]')
  runs=c.by_case(c.list_runs(builder,BUILDER_SHA,DISPATCHED-c.CLOCK_SKEW),CANDIDATES,BUILDER_SHA)
  self.assertEqual([r['id'] for r in runs[case]],[11])
  entry=c.outcome(case,runs[case],SOURCE,INPUT,builder)
  self.assertEqual(entry,{'caseId':case,'runId':'11','runAttempt':1,'conclusion':'success','retained':True,'outputCommit':out(1),'outputTree':'f'*40,'nativeOutputSha256':'e'*64,'branch':c.branch(case)})
 def test_records_are_checked_against_case_source_and_cohort(self):
  case=CANDIDATES[0]
  def entry(records,**run):
   builder=Builder();builder.add(case,21,records,**run);return c.outcome(case,[builder.runs[21]],SOURCE,INPUT,builder)
  self.assertEqual(entry([])['retained'],False) # no output: the result is recorded, nothing written
  self.assertEqual(entry([],conclusion='failure')['conclusion'],'failure')
  self.assertEqual(entry([record(case,out(1),status='published')])['conclusion'],'foreign') # a direct run
  self.assertEqual(entry([record(case,out(1),input_commit=OTHER_INPUT)])['conclusion'],'foreign') # another release's cohort
  self.assertIsNone(entry([record(case,out(1))],status='in_progress'))
  # In a collector run, a rejected record rejects that case alone.
  builder=Builder();web=Web();builder.add(CANDIDATES[0],41,[dict(record(CANDIDATES[0],out(1)),sourceCommit='b'*40)]);builder.add(CANDIDATES[1],42,[record(CANDIDATES[1],out(2))])
  result,statuses,_=run_collect(web,builder,cases=CANDIDATES[:2])
  index=json.loads(web.git.trees[web.commits[result['anchor']]['tree']]['index.json'])
  self.assertEqual([(e['caseId'],e['conclusion'],e['retained']) for e in index['cases']],[(CANDIDATES[0],'rejected',False),(CANDIDATES[1],'success',True)])
  self.assertNotIn(out(1),[p for commit in web.commits.values() for p in commit['parents']]);self.assertEqual(statuses[-1]['state'],'failure')
  for bad in (dict(caseId=CANDIDATES[1]),dict(sourceCommit='b'*40),dict(artifactCommit='x'),dict(treeSha=None),dict(nativeOutputSha256='E'*64),dict(bytes=0),dict(bytes=True)):
   with self.subTest(bad=bad),self.assertRaises(c.CollectError) as error:entry([dict(record(case,out(1)),**bad)])
   self.assertEqual(error.exception.code,'RECORD')
  with self.assertRaises(c.CollectError):entry([record(case,out(1)),record(case,out(2))])
  # Records of another publisher's format are not this case's.
  other=dict(record(case,out(1)),format='htkk-web-native-output-publication-status-v1' if c.FORMATS[registry.driver(case)]!='htkk-web-native-output-publication-status-v1' else 'htkk-khbs-native-output-publication-status-v1')
  self.assertFalse(entry([other])['retained'])
 def test_two_releases_runs_of_one_case_keep_only_this_cohorts_output(self):
  case=CANDIDATES[0];builder=Builder()
  builder.add(case,31,[record(case,out(1),input_commit=OTHER_INPUT)]);builder.add(case,32,[record(case,out(2))])
  runs=c.by_case(c.list_runs(builder,BUILDER_SHA,DISPATCHED-c.CLOCK_SKEW),CANDIDATES,BUILDER_SHA)[case]
  self.assertEqual(c.outcome(case,runs,SOURCE,INPUT,builder)['outputCommit'],out(2))
  builder.runs[32]['status']='in_progress';self.assertIsNone(c.outcome(case,runs,SOURCE,INPUT,builder))
  builder.add(case,32,[]);runs=c.by_case(c.list_runs(builder,BUILDER_SHA,DISPATCHED-c.CLOCK_SKEW),CANDIDATES,BUILDER_SHA)[case]
  self.assertEqual(c.outcome(case,runs,SOURCE,INPUT,builder)['conclusion'],'ambiguous')
 def test_listing_pages_and_identity_fields_are_bounded(self):
  builder=Builder()
  for i in range(250):builder.add(CANDIDATES[i%len(CANDIDATES)],1000+i,[])
  self.assertEqual(len(c.list_runs(builder,BUILDER_SHA,DISPATCHED-c.CLOCK_SKEW)),250);self.assertEqual(sum('/runs?' in p for p in builder.requests),3)
  with self.assertRaises(c.CollectError):c.list_runs(lambda repo,path:{'total_count':1},BUILDER_SHA,DISPATCHED-c.CLOCK_SKEW)
  with self.assertRaises(c.CollectError):c.by_case([dict(builder.runs[1000],run_attempt='1')],CANDIDATES,BUILDER_SHA)

class CollectorRounds(unittest.TestCase):
 def entries(self,count,offset=0):
  return [{'caseId':case,'runId':str(100+i),'runAttempt':1,'conclusion':'success','retained':True,'outputCommit':out(offset+i),'outputTree':'f'*40,'nativeOutputSha256':'e'*64,'branch':c.branch(case)} for i,case in enumerate(CANDIDATES[offset:offset+count])]
 def test_one_round_is_fixed_requests_plus_one_branch_per_case(self):
  web=Web();entries=self.entries(5)
  anchor=c.write_round(web,'publish-token',COHORT,1,entries,None,entries)
  tag='/git/ref/tags/htkk-case-output/'+SOURCE+'/cohort/'+anchor
  self.assertEqual(web.paths(),['','/git/trees','/git/commits','/git/ref/heads/main',tag,'/git/refs']+['/git/refs/heads/'+e['branch'] for e in entries]+['/git/refs/heads/'+c.INDEX_BRANCH])
  commit=web.commits[anchor];self.assertEqual(commit['parents'],[e['outputCommit'] for e in entries])
  index=json.loads(web.git.trees[commit['tree']]['index.json']);self.assertEqual(index['format'],'htkk-native-output-cohort-v1')
  self.assertEqual({k:index[k] for k in ('sourceCommit','requestId','inputCommit','builderCommit','round','previous')},{'sourceCommit':SOURCE,'requestId':REQUEST,'inputCommit':INPUT,'builderCommit':BUILDER_SHA,'round':1,'previous':None})
  self.assertEqual(index['cases'],entries)
  for e in entries:self.assertEqual(web.branches[e['branch']],e['outputCommit'])
  self.assertEqual(web.branches[c.INDEX_BRANCH],anchor);self.assertEqual(web.tags,{'refs/tags/htkk-case-output/'+SOURCE+'/cohort/'+anchor:anchor})
  # The next round's index commit keeps the previous one (and with it every earlier output commit) reachable.
  more=self.entries(3,5);second=c.write_round(web,'publish-token',COHORT,2,more,anchor,entries+more)
  self.assertEqual(web.commits[second]['parents'],[anchor]+[e['outputCommit'] for e in more])
  with self.assertRaises(c.CollectError):c.write_round(web,'publish-token',COHORT,3,self.entries(c.ROUND_CASES+1),second,[])
 def test_privacy_then_main_are_checked_before_any_ref_write(self):
  for web,code in ((Web(private=False),'PRIVATE_REPO'),(Web(full_name='other/repo'),'PRIVATE_REPO')):
   with self.subTest(code=code),self.assertRaises(c.CollectError) as error:c.write_round(web,'publish-token',COHORT,1,self.entries(2),None,[])
   self.assertEqual(error.exception.code,code);self.assertEqual(web.paths(),[''])
  web=Web(main='b'*40)
  with self.assertRaises(transport.PublicationError) as error:c.write_round(web,'publish-token',COHORT,1,self.entries(2),None,[])
  self.assertEqual(c.safe_failure(error.exception),{'format':'htkk-native-output-collection-status-v1','status':'superseded','code':'STALE_SOURCE'})
  self.assertEqual(web.paths(),['','/git/trees','/git/commits','/git/ref/heads/main']);self.assertEqual(web.tags,{})
 def test_a_missing_branch_is_created_only_after_an_explicit_get_404(self):
  case=CANDIDATES[0];name=c.branch(case);web=Web(branches={})
  c.point(web,'publish-token',name,out(1))
  self.assertEqual(web.paths(),['/git/refs/heads/'+name,'/git/ref/heads/'+name,'/git/refs']);self.assertEqual(web.branches[name],out(1))
  # A refused update of an existing branch is never turned into a create.
  class Refusing(Web):
   def __call__(self,path,token,payload=None,method=None):
    if method=='PATCH':self.calls.append((path,payload,method));raise http_error(422)
    return super().__call__(path,token,payload,method)
  web=Refusing(branches={name:out(9)})
  with self.assertRaises(c.CollectError):c.point(web,'publish-token',name,out(1))
  self.assertNotIn('/git/refs',web.paths())
  for code in (401,403,404,500):
   class Failing(Web):
    def __call__(self,path,token,payload=None,method=None,code=code):raise http_error(code)
   with self.subTest(code=code),self.assertRaises(urllib.error.HTTPError):c.point(Failing(),'publish-token',name,out(1))
 def test_commit_response_must_be_the_index_tree_with_the_given_parents(self):
  class Wrong(Web):
   def __call__(self,path,token,payload=None,method=None):
    value=super().__call__(path,token,payload,method)
    if path=='/git/commits':value['parents']=value['parents'][:-1]
    return value
  web=Wrong()
  with self.assertRaises(c.CollectError):c.write_round(web,'publish-token',COHORT,1,self.entries(2),None,[])
  self.assertFalse(any(p.startswith('/git/ref') for p in web.paths()))

class CollectorRun(unittest.TestCase):
 def test_rounds_follow_completion_and_the_final_index_records_every_result(self):
  cases=CANDIDATES[:60];builder=Builder();web=Web()
  # Every case's run exists; a third finish per poll; two fail (one with a retained output), one has no output.
  for i,case in enumerate(cases):builder.add(case,500+i,[],status='queued')
  def finish(now):
   step=int(now//c.POLL)
   for i,case in enumerate(cases):
    if i//20<step and builder.runs[500+i]['status']!='completed':
     conclusion='failure' if i in (3,4) else 'success';records=[] if i in (4,7) else [record(case,out(i))]
     builder.add(case,500+i,records,conclusion=conclusion)
  result,statuses,reruns=run_collect(web,builder,on_poll=finish,cases=cases)
  self.assertEqual(result['status'],'complete');self.assertEqual(result['retained'],58);self.assertEqual(reruns,[])
  anchors=[s for s in web.commits if web.commits[s]['message'].startswith('Private native output cohort')]
  self.assertEqual(result['rounds'],len(anchors));self.assertEqual(result['anchor'],anchors[-1])
  index=json.loads(web.git.trees[web.commits[anchors[-1]]['tree']]['index.json'])
  self.assertEqual([e['caseId'] for e in index['cases']],list(cases))
  self.assertEqual({e['caseId'] for e in index['cases'] if not e['retained']},{cases[4],cases[7]})
  self.assertEqual({e['caseId'] for e in index['cases'] if e['conclusion']!='success'},{cases[3],cases[4]})
  # Every retained output commit is reachable from the last index commit, each branch points at its own output.
  reachable=set();todo=[anchors[-1]]
  while todo:
   sha=todo.pop();reachable.add(sha)
   todo+=[p for p in web.commits.get(sha,{}).get('parents',[]) if p in web.commits]
   reachable.update(web.commits.get(sha,{}).get('parents',[]))
  for e in index['cases']:
   if e['retained']:self.assertIn(e['outputCommit'],reachable);self.assertEqual(web.branches[e['branch']],e['outputCommit'])
  self.assertTrue(all(len(web.commits[a]['parents'])<=c.ROUND_CASES+1 for a in anchors))
  self.assertEqual([s['state'] for s in statuses][-1],'failure');self.assertTrue(all(s['state']=='pending' for s in statuses[:-1]))
  self.assertTrue(statuses[-1]['description'].startswith('58/60 kept, 2 failed, 0 pending; cohort '+anchors[-1][:12]))
  self.assertTrue(all(s['context']==d.COLLECTED_CONTEXT and s['target_url']==COLLECTOR_URL and len(s['description'])<=140 for s in statuses))
  # Web requests: per round seven fixed, per case one branch update, the final main check; one status per round.
  rounds=result['rounds'];self.assertEqual(rounds,2)
  self.assertEqual(len(web.calls),rounds*7+58+1);self.assertEqual(len(statuses),rounds)
 def test_all_passing_cohort_reports_success(self):
  cases=CANDIDATES[:3];builder=Builder();web=Web()
  for i,case in enumerate(cases):builder.add(case,600+i,[record(case,out(i))])
  result,statuses,_=run_collect(web,builder,cases=cases)
  self.assertEqual(result['rounds'],1);self.assertEqual([s['state'] for s in statuses],['success'])
  self.assertEqual(len(web.calls),7+3+1)
 def test_a_failed_first_attempt_gets_the_classified_retry_without_a_case_status(self):
  case=CANDIDATES[0];builder=Builder();web=Web();builder.add(case,700,[],conclusion='failure')
  seen=[]
  def recover(status,context,source,builder_sha,input_commit,get,records,send,actions_token,status_token,retried,report=True):
   seen.append((status,context,report,status_token));send('https://api.github.com/repos/'+c.BUILDER+'/actions/runs/700/rerun-failed-jobs',actions_token,{})
   builder.add(case,700,[record(case,out(1))],attempt=2);return True
  with patch.object(c.preflight,'recover',recover):result,statuses,reruns=run_collect(web,builder,cases=(case,))
  self.assertEqual(len(seen),1);status,context,flag,token=seen[0]
  self.assertEqual((context,flag,token),(registry.status_context(case),False,None))
  self.assertEqual(status,{'state':'failure','description':'input:'+INPUT,'target_url':'https://github.com/'+c.BUILDER+'/actions/runs/700'})
  self.assertEqual(reruns,['https://api.github.com/repos/'+c.BUILDER+'/actions/runs/700/rerun-failed-jobs']);self.assertEqual(result['retained'],1)
  self.assertEqual([s['state'] for s in statuses],['success'])
 def test_real_recover_with_report_false_posts_no_status(self):
  sent=[]
  run={'id':700,'repository':{'full_name':c.BUILDER},'path':d.PROBE,'event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER_SHA,'run_attempt':1,'status':'completed','conclusion':'failure'}
  # report=False classifies the run as collected (its report_failure job is skipped by design).
  modes=[]
  with patch.object(c.preflight,'classify',lambda jobs,records,version=None,collected=False:modes.append(collected) or 'gui-pre-export-timeout'),patch('builtins.print'):
   result=c.preflight.recover({'state':'failure','description':'input:'+INPUT,'target_url':'https://github.com/'+c.BUILDER+'/actions/runs/700'},registry.status_context(CANDIDATES[0]),SOURCE,BUILDER_SHA,INPUT,
    lambda repo,path:run if path=='actions/runs/700' else {'total_count':1,'jobs':[{'name':'readiness','id':1,'conclusion':'failure'}]} if path.endswith('/jobs?per_page=100') else '',lambda log:[],lambda *a:sent.append(a),'actions-token',None,set(),report=False)
  self.assertIs(result,True);self.assertEqual([a[0] for a in sent],['https://api.github.com/repos/'+c.BUILDER+'/actions/runs/700/rerun-failed-jobs'])
  self.assertEqual(modes,[True])
  # Unchanged default: a status token is still required, and the per-case pending status is still posted.
  self.assertIs(c.preflight.recover({'state':'failure'},'htkk-native/x',SOURCE,BUILDER_SHA,INPUT,None,None,None,'actions-token',None,set()),False)
 def test_a_null_reference_host_result_declines_the_retry_and_records_the_failure(self):
  # Release 47091671109: a collected declaration case's probe failed before the x86 reference host started, so its
  # supplier report kept referenceHostResult (and syntheticLogin) null. The real classifier raised AttributeError on
  # it and stopped the collector (INTERNAL, stage read, request job-log). It is no classified pre-tax failure: no
  # rerun is requested and the case is recorded with its conclusion, nothing retained. Synthetic records only.
  case=next(x for x in CANDIDATES if registry.driver(x)==c.preflight.DECLARATION_MODE);other=next(x for x in CANDIDATES if x!=case)
  supplier={'version':registry.htkk_version(case),'stage':'blocked','blockedReason':'X86_REFERENCE_HOST_PREPARATION_FAILED','guiReferenceAutomationMode':c.preflight.DECLARATION_MODE,
   'referenceHostResult':None,'syntheticLogin':None,'guiAutomationPermitBoundary':dict.fromkeys(c.preflight.PERMIT_KEYS,True),
   'supplierProcessBoundary':{'cleanupVerified':True,'supplierStopped':True,'rootStopped':True,'jobEmpty':True},'taxDataUsed':False,'runtimeRoundTrip':False}
  class Failed(Builder):
   def __call__(self,repo,path):
    value=super().__call__(repo,path)
    if path=='actions/runs/900/attempts/1/jobs?per_page=100':
     value['jobs'][0]['steps']=[{'number':1,'name':c.preflight.PROBE,'status':'completed','conclusion':'failure'},{'number':2,'name':c.preflight.DECLARATION_RETAIN,'status':'completed','conclusion':'success'}]
     value['jobs'].append({'id':9001,'name':'report_failure','status':'completed','conclusion':'skipped','steps':[]});value['total_count']=2
    return value
  builder=Failed();web=Web();builder.add(case,900,[supplier],conclusion='failure');builder.add(other,901,[record(other,out(1))])
  self.assertIsNone(c.preflight.classify(builder(c.BUILDER,'actions/runs/900/attempts/1/jobs?per_page=100'),[supplier],registry.htkk_version(case),collected=True))
  result,statuses,reruns=run_collect(web,builder,cases=(case,other))
  self.assertEqual(reruns,[]);self.assertEqual(result['retained'],1)
  index=json.loads(web.git.trees[web.commits[result['anchor']]['tree']]['index.json'])
  self.assertEqual([(e['caseId'],e['conclusion'],e['retained']) for e in index['cases']],[(case,'failure',False),(other,'success',True)])
  self.assertEqual(statuses[-1]['state'],'failure')
 def test_a_cancelled_or_skipped_readiness_job_is_recorded_without_reading_its_log(self):
  # Release 47184518768: run 47190829313 was cancelled; its readiness job (completed/cancelled) has no log and the
  # log endpoint answered 404 for good, which stopped the collector (HTTP 404, stage read, request job-log). Such a
  # run is final and recorded with its conclusion, never retained, and its log is never requested. Synthetic data.
  cases=CANDIDATES[:3]
  class NoLog(Builder):
   def __call__(self,repo,path):
    match=re.fullmatch(r'actions/jobs/(\d+)/logs',path)
    if match and int(match[1])//10 in (950,951):self.requests.append(path);raise http_error(404)
    value=super().__call__(repo,path)
    if path=='actions/runs/951/attempts/1/jobs?per_page=100':value['jobs'][0]['conclusion']='skipped'
    return value
  builder=NoLog();web=Web()
  builder.add(cases[0],950,[],conclusion='cancelled');builder.add(cases[1],951,[],conclusion='failure');builder.add(cases[2],952,[record(cases[2],out(1))])
  logs=[]
  result,statuses,reruns=run_collect(web,builder,cases=cases,logs=logs)
  self.assertEqual(reruns,[]);self.assertEqual(result['retained'],1)
  self.assertNotIn('actions/jobs/9500/logs',builder.requests);self.assertNotIn('actions/jobs/9510/logs',builder.requests)
  index=json.loads(web.git.trees[web.commits[result['anchor']]['tree']]['index.json'])
  self.assertEqual([(e['caseId'],e['conclusion'],e['retained']) for e in index['cases']],[(cases[0],'cancelled',False),(cases[1],'failure',False),(cases[2],'success',True)])
  self.assertEqual(statuses[-1]['state'],'failure')
  # The retry classifier's recover() never fetches the log of a readiness job that did not fail.
  run={'id':953,'repository':{'full_name':c.BUILDER},'path':d.PROBE,'event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER_SHA,'run_attempt':1,'status':'completed','conclusion':'failure'}
  for conclusion in ('cancelled','skipped'):
   reads=[]
   def get(repo,path):
    reads.append(path)
    if path=='actions/runs/953':return run
    if path.endswith('/jobs?per_page=100'):return {'total_count':2,'jobs':[{'name':'readiness','id':9530,'conclusion':conclusion,'steps':[]},{'name':'report_failure','id':9531,'conclusion':'failure','steps':[]}]}
    raise http_error(404)
   with self.subTest(conclusion=conclusion):
    self.assertIs(c.preflight.recover({'state':'failure','description':'input:'+INPUT,'target_url':'https://github.com/'+c.BUILDER+'/actions/runs/953'},registry.status_context(cases[0]),SOURCE,BUILDER_SHA,INPUT,get,c.evidence.records,lambda *a:self.fail('rerun requested'),'actions-token',None,set(),report=False),False)
    self.assertFalse([p for p in reads if p.endswith('/logs')])
 def test_a_moved_main_ends_collection_without_refs_or_status(self):
  cases=CANDIDATES[:2];builder=Builder();web=Web(main='b'*40)
  for i,case in enumerate(cases):builder.add(case,800+i,[record(case,out(i))])
  with self.assertRaises(transport.PublicationError) as error:run_collect(web,builder,cases=cases)
  self.assertEqual(error.exception.code,'STALE_SOURCE');self.assertEqual(web.tags,{});self.assertFalse(any(m=='PATCH' for _,_,m in web.calls))
 def test_deadline_records_unfinished_cases_as_not_collected(self):
  cases=CANDIDATES[:2];builder=Builder();web=Web()
  builder.add(cases[0],900,[record(cases[0],out(0))]);builder.add(cases[1],901,[],status='in_progress')
  result,statuses,_=run_collect(web,builder,cases=cases)
  index=json.loads(web.git.trees[web.commits[result['anchor']]['tree']]['index.json'])
  self.assertEqual([(e['caseId'],e['conclusion']) for e in index['cases']],[(cases[0],'success'),(cases[1],'not-collected')])
  self.assertEqual(statuses[-1]['state'],'failure');self.assertIn('1/2 kept',statuses[-1]['description'])

class Flaky:
 """Wraps a fake: raises the queued errors for the first matching requests, then answers normally."""
 def __init__(self,inner,match,errors):self.inner=inner;self.match=match;self.errors=list(errors);self.seen=[]
 def __call__(self,*args):
  if self.match(*args) and self.errors:self.seen.append(args);raise self.errors.pop(0)
  return self.inner(*args)
 def __getattr__(self,name):return getattr(self.inner,name)

def finished(count,base):
 """A builder whose first count candidates all finished with this cohort's output."""
 builder=Builder();cases=CANDIDATES[:count]
 for i,case in enumerate(cases):builder.add(case,base+i,[record(case,out(i))])
 return builder,cases

class CollectorReliability(unittest.TestCase):
 """Runs 46468302871 and 46481623758 failed as a bare HTTP code during a poll: transient errors are retried where a
 repeat is safe, and a failure names its status, stage, round and request kind."""
 def test_transient_builder_reads_are_retried_within_bounds_and_logged_value_free(self):
  for kind,match in (('run-list',lambda repo,path:'/runs?' in path),('run-jobs',lambda repo,path:'/jobs?' in path),('job-log',lambda repo,path:path.endswith('/logs'))):
   for error in (http_error(500),http_error(502),http_error(503),http_error(504),urllib.error.URLError('reset'),ConnectionResetError()):
    builder,cases=finished(2,1100);web=Web();logs=[]
    flaky=Flaky(builder,match,[error,error])
    with self.subTest(kind=kind,error=type(error).__name__):
     result,statuses,_=run_collect(web,flaky,cases=cases,logs=logs)
     self.assertEqual(result['retained'],2);self.assertEqual(statuses[-1]['state'],'success')
     self.assertEqual(len([l for l in logs if l.startswith('Transient GitHub API error')]),2)
     self.assertTrue(all(re.fullmatch(r'Transient GitHub API error \((HTTP 50[0234]|network)\) at stage (poll|read), request '+kind+r'; bounded retry [12] of 3\.',l) for l in logs if l.startswith('Transient')),logs)
  # A log can read 404 for a moment right after its job completed.
  builder,cases=finished(1,1200);result,_,_=run_collect(Web(),Flaky(builder,lambda repo,path:path.endswith('/logs'),[http_error(404)]),cases=cases)
  self.assertEqual(result['retained'],1)
 def test_a_persistent_or_final_error_stops_with_its_status_stage_and_request(self):
  for match,error,expected,tries in (
    (lambda repo,path:'/runs?' in path,http_error(502),{'code':'HTTP','httpStatus':502,'stage':'poll','request':'run-list'},4),
    (lambda repo,path:'/runs?' in path,http_error(404),{'code':'HTTP','httpStatus':404,'stage':'poll','request':'run-list'},1),
    (lambda repo,path:'/runs?' in path,http_error(401),{'code':'AUTH','httpStatus':401,'stage':'poll','request':'run-list'},1),
    (lambda repo,path:'/jobs?' in path,http_error(422),{'code':'HTTP','httpStatus':422,'stage':'read','request':'run-jobs'},1),
    (lambda repo,path:path.endswith('/logs'),http_error(410),{'code':'HTTP','httpStatus':410,'stage':'read','request':'job-log'},1)):
   builder,cases=finished(1,1300);where=c.Where();flaky=Flaky(builder,match,[error]*5)
   with self.subTest(expected=expected),self.assertRaises(urllib.error.HTTPError) as raised:run_collect(Web(),flaky,cases=cases,where=where)
   self.assertEqual(c.safe_failure(raised.exception,where),{'format':'htkk-native-output-collection-status-v1','status':'rejected',**expected})
   self.assertEqual(len(flaky.seen),tries)
 def test_a_bare_403_waits_once_and_a_second_one_fails_as_auth(self):
  # A secondary rate limit may answer 403 without rate-limit headers: one wait of a minute, then AUTH.
  builder,cases=finished(2,1700);logs=[];clock=Clock()
  result,_,_=run_collect(Flaky(Web(),lambda path,token,payload=None,method=None:method=='PATCH',[http_error(403)]),builder,cases=cases,logs=logs,clock=clock)
  self.assertEqual(result['retained'],2)
  self.assertEqual([l for l in logs if '403' in l],['GitHub API refusal (HTTP 403, possibly a secondary rate limit) at stage round, request branch-update; one bounded retry after 60 s.'])
  builder,cases=finished(1,1800);where=c.Where();flaky=Flaky(builder,lambda repo,path:'/runs?' in path,[http_error(403)]*3)
  with self.assertRaises(urllib.error.HTTPError) as raised:run_collect(Web(),flaky,cases=cases,where=where)
  self.assertEqual(c.safe_failure(raised.exception,where),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'AUTH','httpStatus':403,'stage':'poll','request':'run-list'})
  self.assertEqual(len(flaky.seen),2)
  # A 403 on the rerun request is never repeated.
  case=CANDIDATES[0];builder=Builder();builder.add(case,1900,[],conclusion='failure');posts=[]
  def recover(status,context,source,builder_sha,input_commit,get,records,send,actions_token,status_token,retried,report=True):
   send('https://api.github.com/repos/'+c.BUILDER+'/actions/runs/1900/rerun-failed-jobs',actions_token,{})
  def send(url,token,payload):posts.append(url);raise http_error(403)
  with patch.object(c.preflight,'recover',recover),patch.object(c,'collected_cases',lambda at:(case,)),patch('builtins.print'),self.assertRaises(urllib.error.HTTPError):
   c.collect(COHORT,DISPATCHED,'publish-token','status-token','actions-token',COLLECTOR_URL,get=builder,fetch=Web(),send=send,sleep=lambda s:None,clock=Clock(),log=lambda *a,**k:None)
  self.assertEqual(len(posts),1)
 def test_web_requests_are_retried_only_where_a_repeat_converges(self):
  # A forced branch update to one exact sha, the tree and the main check: retried, and the round completes.
  for match,kind in ((lambda path,token,payload=None,method=None:method=='PATCH','branch-update'),(lambda path,token,payload=None,method=None:path=='/git/trees','tree'),(lambda path,token,payload=None,method=None:path=='/git/ref/heads/main','main-check'),(lambda path,token,payload=None,method=None:path=='/git/commits','commit')):
   builder,cases=finished(2,1400);web=Web();logs=[]
   with self.subTest(kind=kind):
    result,statuses,_=run_collect(Flaky(web,match,[http_error(503)]),builder,cases=cases,logs=logs)
    self.assertEqual(result['retained'],2);self.assertIn('request '+kind+';',logs[0]);self.assertIn('stage round',logs[0])
  # Persistent: the failing round and request are named.
  builder,cases=finished(2,1500);where=c.Where()
  with self.assertRaises(urllib.error.HTTPError) as raised:run_collect(Flaky(Web(),lambda path,token,payload=None,method=None:method=='PATCH',[http_error(502)]*9),builder,cases=cases,where=where)
  self.assertEqual(c.safe_failure(raised.exception,where),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'HTTP','httpStatus':502,'stage':'round','round':1,'request':'branch-update'})
 def test_a_rerun_request_and_a_status_are_never_repeated_by_the_collector(self):
  case=CANDIDATES[0];builder=Builder();builder.add(case,1600,[],conclusion='failure');where=c.Where();posts=[]
  def recover(status,context,source,builder_sha,input_commit,get,records,send,actions_token,status_token,retried,report=True):
   send('https://api.github.com/repos/'+c.BUILDER+'/actions/runs/1600/rerun-failed-jobs',actions_token,{})
  def send(url,token,payload):posts.append(url);raise http_error(502)
  with patch.object(c.preflight,'recover',recover),patch.object(c,'collected_cases',lambda at:(case,)),patch('builtins.print'),self.assertRaises(urllib.error.HTTPError) as raised:
   c.collect(COHORT,DISPATCHED,'publish-token','status-token','actions-token',COLLECTOR_URL,get=builder,fetch=Web(),send=send,sleep=lambda s:None,clock=Clock(),log=lambda *a,**k:None,where=where)
  self.assertEqual(posts,['https://api.github.com/repos/'+c.BUILDER+'/actions/runs/1600/rerun-failed-jobs'])
  self.assertEqual(c.safe_failure(raised.exception,where)['request'],'rerun')
 def test_rate_limit_waits_are_bounded_per_poll(self):
  c.dispatch.rate.process_budget().retries=c.dispatch.rate.MAX_RETRIES;c.transport.rate.process_budget().retries=c.transport.rate.MAX_RETRIES
  c.fresh_rate_budgets()
  self.assertEqual(c.dispatch.rate.process_budget().retries,0);self.assertEqual(c.transport.rate.process_budget().retries,0)
 def test_safe_failure_names_only_fixed_words(self):
  where=c.Where();where.stage='/tmp/private';where.request='SECRET';where.round=True
  self.assertEqual(c.safe_failure(http_error(502),where),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'HTTP','httpStatus':502})
  for kind in ('run-list','run','run-jobs','job-log'):self.assertIn(kind,c.REQUESTS)
  self.assertEqual(c.builder_kind('actions/workflows/probe-htkk-windows.yml/runs?page=1'),'run-list');self.assertEqual(c.builder_kind('contents/x'),'other')

class Poisoned(Web):
 """GitHub refuses (404) an index commit with a parent it cannot fully read, as for release 46798391310."""
 def __init__(self,poisoned,**k):super().__init__(**k);self.poisoned=set(poisoned)
 def __call__(self,path,token,payload=None,method=None):
  if path=='/git/commits' and self.poisoned & set(payload['parents']):self.calls.append((path,payload,method));raise http_error(404)
  return super().__call__(path,token,payload,method)

class CollectorUnreadableOutputs(unittest.TestCase):
 """Collector run 46803584084 failed twice with HTTP 404 at round 1 'commit': 14 of the release's output commits
 existed but their trees read 404/422 in the web repository. Those cases are recorded as not collected."""
 def test_an_unreadable_output_is_recorded_as_not_collected_and_the_round_is_written_without_it(self):
  for missing in ('tree','commit'):
   # The unreadable output's record names tree 'e'*40, which the web repository cannot serve (or its commit is gone).
   builder,cases=finished(3,2300);bad=out(1)
   class Reads(Poisoned):
    def __call__(self,path,token,payload=None,method=None,missing=missing):
     if missing=='tree' and path=='/git/commits/'+bad:self.calls.append((path,payload,method));return {'sha':bad,'tree':{'sha':'e'*40},'parents':[]}
     return super().__call__(path,token,payload,method)
   web=Reads({bad});web.missing_trees.add('e'*40)
   if missing=='commit':web.missing_commits.add(bad)
   builder.add(cases[1],2301,[dict(record(cases[1],bad),treeSha='e'*40)])
   logs=[]
   with self.subTest(missing=missing):
    result,statuses,_=run_collect(web,builder,cases=cases,logs=logs)
    self.assertEqual((result['retained'],result['rounds']),(2,1))
    index=json.loads(web.git.trees[web.commits[result['anchor']]['tree']]['index.json'])
    self.assertEqual([(e['caseId'],e['conclusion'],e['retained']) for e in index['cases']],[(cases[0],'success',True),(cases[1],'not-collected',False),(cases[2],'success',True)])
    self.assertEqual(web.commits[result['anchor']]['parents'],[out(0),out(2)])
    # Nothing of the refused attempt was written; the unreadable case's branch never moves.
    self.assertEqual(web.branches[c.branch(cases[1])],'0'*40);self.assertEqual(len(web.tags),1)
    self.assertEqual(sum(1 for p,_,m in web.calls if p=='/git/commits' and m is None),2)
    self.assertIn(json.dumps({'format':'htkk-native-output-collection-status-v1','status':'outputs-unreadable','round':1,'cases':1},separators=(',',':')),logs)
    self.assertEqual(statuses[-1]['state'],'failure');self.assertTrue(statuses[-1]['description'].startswith('2/3 kept, 1 failed'))
 def test_a_refused_commit_with_every_output_readable_still_stops_with_its_diagnostics(self):
  builder,cases=finished(2,2400);where=c.Where()
  with self.assertRaises(urllib.error.HTTPError) as raised:run_collect(Poisoned({out(0)}),builder,cases=cases,where=where)
  self.assertEqual(c.safe_failure(raised.exception,where),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'HTTP','httpStatus':404,'stage':'round','round':1,'request':'commit'})
 def test_readability_requires_the_recorded_parentless_commit_and_tree(self):
  entry={'outputCommit':out(1),'outputTree':'f'*40}
  web=Web();self.assertTrue(c.output_readable(web,'publish-token',entry))
  for change in ({'tree':{'sha':'e'*40}},{'parents':[{'sha':out(2)}]},{'sha':out(3)}):
   class Changed(Web):
    def __call__(self,path,token,payload=None,method=None,change=change):
     value=super().__call__(path,token,payload,method)
     return dict(value,**change) if path.startswith('/git/commits/') else value
   with self.subTest(change=change):self.assertFalse(c.output_readable(Changed(),'publish-token',entry))
  web=Web();web.missing_trees.add('f'*40);self.assertFalse(c.output_readable(web,'publish-token',entry))
  for code in (401,403,500):
   class Failing(Web):
    def __call__(self,path,token,payload=None,method=None,code=code):raise http_error(code)
   with self.subTest(code=code),self.assertRaises(urllib.error.HTTPError):c.output_readable(Failing(),'publish-token',entry)

class CollectorRerun(unittest.TestCase):
 """A rerun of a collector run after a partial write keeps the written rounds and accepts refs already in place."""
 def setup_partial(self,count=60):
  cases=CANDIDATES[:count];builder=Builder();web=Web()
  for i,case in enumerate(cases):builder.add(case,2000+i,[record(case,out(i))])
  # Attempt 1: round 1 (49 cases) is written, then round 2 fails at its index commit.
  calls={'n':0}
  def match(path,token,payload=None,method=None):
   if path=='/git/commits':calls['n']+=1;return calls['n']>=2
   return False
  with self.assertRaises(urllib.error.HTTPError):run_collect(Flaky(web,match,[http_error(422)]),builder,cases=cases)
  return cases,builder,web
 def test_a_rerun_resumes_after_the_written_rounds(self):
  cases,builder,web=self.setup_partial()
  first=web.branches[c.INDEX_BRANCH];tags=dict(web.tags);before=len(web.calls)
  result,statuses,_=run_collect(web,builder,cases=cases,resume=True)
  self.assertEqual(result['rounds'],2);self.assertEqual(result['retained'],60)
  second=result['anchor'];self.assertEqual(web.commits[second]['parents'][0],first)
  index=json.loads(web.git.trees[web.commits[second]['tree']]['index.json'])
  self.assertEqual((index['round'],index['previous']),(2,first));self.assertEqual([e['caseId'] for e in index['cases']],list(cases))
  # Round 1's 49 branches are not written again; only round 2's 11 branches and the index branch move.
  calls=web.calls[before:]
  self.assertEqual(sum(m=='PATCH' for _,_,m in calls),11+1);self.assertEqual(set(web.tags)-set(tags),{'refs/tags/htkk-case-output/'+SOURCE+'/cohort/'+second})
  self.assertEqual([p for p,_,_ in calls[:4]],['/git/ref/heads/'+c.INDEX_BRANCH,'/git/commits/'+first,'/contents/index.json?ref='+first,'/git/ref/tags/htkk-case-output/'+SOURCE+'/cohort/'+first])
  for e in index['cases']:self.assertEqual(web.branches[e['branch']],e['outputCommit'])
  self.assertEqual(statuses[-1]['state'],'success');self.assertTrue(statuses[-1]['description'].startswith('60/60 kept'))
 def test_an_index_of_another_cohort_or_without_its_tag_starts_afresh(self):
  for change in ('cohort','tag','message','tampered'):
   cases,builder,web=self.setup_partial()
   first=web.branches[c.INDEX_BRANCH]
   if change=='cohort':
    other=dict(COHORT,collectorRunId='778')
    web.commits[first]=dict(web.commits[first],tree=web.git.tree({'tree':[{'path':'index.json','mode':'100644','type':'blob','content':json.dumps({'format':'htkk-native-output-cohort-v1',**other,'round':1,'previous':None,'cases':[]})}]})['sha'])
   if change=='tag':web.tags.clear()
   if change=='message':web.commits[first]=dict(web.commits[first],message='Private native output cohort '+'b'*40+' request '+REQUEST+' round 1')
   with self.subTest(change=change):
    if change=='tampered':
     # The file read back must be the commit's own tree: a mismatch is an API shape error, never trusted.
     web.git.trees[web.commits[first]['tree']]=dict(web.git.trees[web.commits[first]['tree']],**{'index.json':b'{}'})
     with self.assertRaises(c.CollectError) as raised:run_collect(web,builder,cases=cases,resume=True)
     self.assertEqual(raised.exception.code,'API_SHAPE');continue
    result,statuses,_=run_collect(web,builder,cases=cases,resume=True)
    self.assertEqual(result['rounds'],2);self.assertEqual(result['retained'],60)
    index=json.loads(web.git.trees[web.commits[result['anchor']]['tree']]['index.json'])
    self.assertEqual(len(index['cases']),60);self.assertEqual(statuses[-1]['state'],'success')
    # Afresh: the first round is rewritten from no previous index commit; every branch still ends at its output.
    self.assertNotEqual(index['previous'],first)
    self.assertNotIn(first,web.commits[index['previous']]['parents'])
    for e in index['cases']:self.assertEqual(web.branches[e['branch']],e['outputCommit'])
 def test_no_index_branch_starts_afresh_and_the_first_attempt_reads_nothing_extra(self):
  builder,cases=finished(3,2100);web=Web(branches={c.branch(case):'0'*40 for case in registry.CASES})
  result,_,_=run_collect(web,builder,cases=cases,resume=True)
  self.assertEqual(result['rounds'],1);self.assertEqual(web.paths()[0],'/git/ref/heads/'+c.INDEX_BRANCH)
  builder,cases=finished(3,2200);web=Web();run_collect(web,builder,cases=cases)
  self.assertNotIn('/git/ref/heads/'+c.INDEX_BRANCH,web.paths())

class CollectorRefConflicts(unittest.TestCase):
 def test_a_refused_ref_write_is_accepted_only_when_the_ref_is_already_exactly_there(self):
  case=CANDIDATES[0];name=c.branch(case)
  class Refusing(Web):
   def __init__(self,code,**k):super().__init__(**k);self.code=code
   def __call__(self,path,token,payload=None,method=None):
    if method=='PATCH':self.calls.append((path,payload,method));raise http_error(self.code)
    return super().__call__(path,token,payload,method)
  for code in (409,422):
   web=Refusing(code,branches={name:out(1)});c.point(web,'publish-token',name,out(1))
   self.assertNotIn('/git/refs',web.paths())
  web=Refusing(409,branches={name:out(9)})
  with self.assertRaises(urllib.error.HTTPError) as raised:c.point(web,'publish-token',name,out(1))
  self.assertEqual(raised.exception.code,409);self.assertEqual(web.branches[name],out(9))
  web=Refusing(409,branches={})
  with self.assertRaises(urllib.error.HTTPError):c.point(web,'publish-token',name,out(1))
  self.assertNotIn('/git/refs',web.paths())
  # A create that meets a ref created meanwhile: adopted only at exactly this commit.
  for there,ok in ((out(1),True),(out(9),False)):
   class Racing(Web):
    def __call__(self,path,token,payload=None,method=None,there=there):
     if path=='/git/refs':self.calls.append((path,payload,method));self.branches[name]=there;raise http_error(422)
     return super().__call__(path,token,payload,method)
   web=Racing(branches={})
   with self.subTest(there=there):
    if ok:c.point(web,'publish-token',name,out(1))
    else:
     with self.assertRaises(c.CollectError):c.point(web,'publish-token',name,out(1))
    self.assertEqual(web.branches[name],there)

class CollectorEntry(unittest.TestCase):
 def env(self,**extra):
  return {'GITHUB_REPOSITORY':c.BUILDER,'GITHUB_REF':'refs/heads/main','COMMIT_SHA':SOURCE,'GITHUB_SHA':BUILDER_SHA,'INPUT_COMMIT':INPUT,'REQUEST_ID':REQUEST,'PLAN_SHA256':'none','DISPATCHED_AT':'2026-12-02T08:00:00Z','GITHUB_RUN_ID':'777',**extra}
 def test_request_is_validated_before_any_request(self):
  cohort,at,url=c.request_from(self.env());self.assertEqual(cohort,COHORT);self.assertEqual(at,DISPATCHED);self.assertEqual(url,COLLECTOR_URL)
  for key,value in (('GITHUB_REPOSITORY','other/repo'),('GITHUB_REF','refs/heads/x'),('COMMIT_SHA','a'*39),('INPUT_COMMIT',''),('REQUEST_ID','0'),('PLAN_SHA256','F'*64),('DISPATCHED_AT','2026-12-02 08:00'),('GITHUB_RUN_ID','x')):
   with self.subTest(key=key),self.assertRaises(c.CollectError):c.request_from(self.env(**{key:value}))
 def test_release_run_and_input_anchor_bind_the_request(self):
  run={'id':4242,'path':c.RELEASE,'event':'workflow_dispatch','head_branch':'main','head_sha':BUILDER_SHA,'repository':{'full_name':c.BUILDER}}
  self.assertEqual(c.release_run(lambda repo,path:run,REQUEST,BUILDER_SHA),run)
  for change in ({'path':d.PROBE},{'head_sha':'e'*40},{'id':4243},{'head_branch':'x'},{'event':'push'}):
   with self.subTest(change=change),self.assertRaises(c.CollectError):c.release_run(lambda repo,path:dict(run,**change),REQUEST,BUILDER_SHA)
  web=Web();web.tags['refs/tags/htkk-case-input/'+SOURCE+'/cohort/'+INPUT]=INPUT
  c.input_anchor(web,'publish-token',SOURCE,INPUT)
  web.tags['refs/tags/htkk-case-input/'+SOURCE+'/cohort/'+INPUT]=OTHER_INPUT
  with self.assertRaises(c.CollectError):c.input_anchor(web,'publish-token',SOURCE,INPUT)
 def test_main_reports_value_free_and_a_moved_main_is_not_an_error(self):
  printed=[]
  tokens=dict(SOURCE_PUBLISH_TOKEN='publish-token',SOURCE_STATUS_TOKEN='status-token',BUILDER_ACTIONS_TOKEN='actions-token',GH_TOKEN='gh-token')
  with patch.dict('os.environ',self.env(SOURCE_PUBLISH_TOKEN='publish-token'),clear=True),patch.object(c,'release_run',side_effect=AssertionError('no request without every token')),patch('builtins.print',lambda *a,**k:printed.append(a[0])),self.assertRaises(SystemExit):c.main()
  self.assertEqual(json.loads(printed[-1])['code'],'AUTH')
  with patch.dict('os.environ',self.env(**tokens),clear=True),patch.object(c,'release_run',side_effect=transport.PublicationError('STALE_SOURCE')),patch('builtins.print',lambda *a,**k:printed.append(a[0])):c.main()
  self.assertEqual(json.loads(printed[-1]),{'format':'htkk-native-output-collection-status-v1','status':'superseded','code':'STALE_SOURCE','stage':'release'})
  with patch.dict('os.environ',self.env(**tokens),clear=True),patch.object(c,'release_run',side_effect=http_error(403)),patch('builtins.print',lambda *a,**k:printed.append(a[0])),self.assertRaises(SystemExit):c.main()
  self.assertEqual(json.loads(printed[-1]),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'AUTH','httpStatus':403,'stage':'release'})
  self.assertNotIn('SECRET',''.join(printed))
  # The release read itself is named, and a transient 5xx on it is retried (bounded) before it fails.
  calls=[]
  def failing(repo,path):calls.append(path);raise http_error(502)
  with patch.dict('os.environ',self.env(**tokens),clear=True),patch.object(c.evidence,'api',failing),patch.object(c.time,'sleep',lambda s:None),patch('builtins.print',lambda *a,**k:printed.append(a[0])),self.assertRaises(SystemExit):c.main()
  self.assertEqual(json.loads(printed[-1]),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'HTTP','httpStatus':502,'stage':'release','request':'run'})
  self.assertEqual(calls,['actions/runs/'+REQUEST]*(len(c.RETRY_DELAYS)+1));self.assertNotIn('SECRET',''.join(printed))
  # A malformed run attempt is refused before any request.
  with patch.dict('os.environ',self.env(GITHUB_RUN_ATTEMPT='0',**tokens),clear=True),patch.object(c,'release_run',side_effect=AssertionError('no request')),patch('builtins.print',lambda *a,**k:printed.append(a[0])),self.assertRaises(SystemExit):c.main()
  self.assertEqual(json.loads(printed[-1])['code'],'BUILDER')

class CollectedWorkflows(unittest.TestCase):
 def test_probe_retention_and_callback_receive_the_mode_and_the_default_is_direct(self):
  workflow=(ROOT.parent/'.github/workflows/probe-htkk-windows.yml').read_text()
  self.assertIn("      output_retention:\n        description: ",workflow)
  self.assertIn("        type: choice\n        options: [direct, collected]\n        default: direct\n        required: false\n",workflow)
  for script in ('publish-htkk-web-native-output.py','publish-htkk-declaration-native-output.py','publish-htkk-khbs-native-output.py','report-native-case.py'):
   step=workflow.split('run: python ./scripts/'+script,1)[0].rsplit('- name:',1)[1]
   self.assertIn('NATIVE_OUTPUT_RETENTION: ${{ inputs.output_retention }}',step,script)
  failure=workflow[workflow.index('  report_failure:'):]
  self.assertTrue(failure.split('\n    needs:',1)[0].endswith("&& inputs.output_retention != 'collected'"))
  # Still no public artifact or cache of any kind.
  for banned in ('upload-artifact','download-artifact','actions/cache'):self.assertNotIn(banned,workflow)
 def test_release_dispatch_reads_the_rollback_variable(self):
  build=(ROOT.parent/'.github/workflows/build.yml').read_text()
  step=build.split('run: python3 builder/scripts/dispatch-native-cases.py',1)[0].rsplit('- name:',1)[1]
  self.assertIn('NATIVE_CANDIDATE_RETENTION: ${{ vars.NATIVE_CANDIDATE_RETENTION }}',step);self.assertIn('BUILDER_ACTIONS_TOKEN: ${{ github.token }}',step)
 def test_collector_workflow_is_main_only_credential_scoped_and_artifact_free(self):
  workflow=(ROOT.parent/'.github/workflows/native-collect.yml').read_text()
  self.assertIn('run-name: HTKK native output collector ${{ inputs.request_id }}\n',workflow)
  self.assertEqual(d.collector_title(REQUEST),'HTKK native output collector '+REQUEST)
  self.assertIn("    if: github.ref == 'refs/heads/main'\n",workflow);self.assertIn('persist-credentials: false',workflow)
  self.assertIn('permissions:\n  contents: read\n',workflow);self.assertIn('      contents: read\n      # rerun-failed-jobs',workflow)
  self.assertEqual(re.findall(r'uses: (\S+)',workflow),['actions/checkout@11d5960a326750d5838078e36cf38b85af677262'])
  for banned in ('upload-artifact','download-artifact','actions/cache','set -x','pull_request','workflow_run'):self.assertNotIn(banned,workflow)
  inputs=re.findall(r'\n      ([a-z0-9_]+):\n        description:',workflow)
  self.assertEqual(inputs,list(d.collector_inputs({'sourceCommit':SOURCE,'requestId':REQUEST,'planSha256':None},INPUT,DISPATCHED)))
  step=workflow.split('- name: Retain collected native candidate outputs privately',1)[1]
  for line in ('SOURCE_PUBLISH_TOKEN: ${{ secrets.SOURCE_PUBLISH_TOKEN || secrets.SOURCE_READ_TOKEN }}','SOURCE_STATUS_TOKEN: ${{ secrets.SOURCE_STATUS_TOKEN || secrets.SOURCE_READ_TOKEN }}','GH_TOKEN: ${{ github.token }}','run: python3 scripts/collect-native-outputs.py'):self.assertIn(line,step)
  self.assertGreaterEqual(int(workflow.split('timeout-minutes: ',1)[1].split('\n',1)[0])*60,c.DEADLINE+15*60)
 def test_every_native_driver_has_a_collected_record_format(self):
  self.assertEqual(set(c.FORMATS),set(registry.DRIVERS))
  for case in CANDIDATES:self.assertTrue(c.branch(case).startswith(registry.CASES[case]['outputBranch']))

if __name__=='__main__':unittest.main()
