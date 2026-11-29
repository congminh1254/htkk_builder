"""Collected retention of the candidate native cases: dispatcher, job record, collector rounds and workflow wiring.

Offline fakes only. Each test runs the real dispatcher, callback and collector code; the web repository fake is
strict about paths, so every request the collector makes to it is named and counted.
"""
import datetime,importlib.util,json,pathlib,re,unittest,urllib.error,urllib.parse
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
  self.main=main;self.private=private;self.full_name=full_name or c.SOURCE;self.calls=[];self.git=gits.Git();self.commits={};self.tags={};self.statuses=[]
  self.branches=dict(branches) if branches is not None else {c.branch(case):'0'*40 for case in registry.CASES}|{c.INDEX_BRANCH:'0'*40}
 def __call__(self,path,token,payload=None,method=None):
  self.calls.append((path,payload,method))
  assert token=='publish-token',path
  if path=='':return {'private':self.private,'full_name':self.full_name}
  if path=='/git/trees':return self.git.tree(payload)
  if path=='/git/commits':
   sha='%040x'%(0xabc000+len(self.commits));self.commits[sha]=payload
   return {'sha':sha,'tree':{'sha':payload['tree']},'parents':[{'sha':p} for p in payload['parents']]}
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

def run_collect(web,builder,clock=None,on_poll=None,cases=None):
 clock=clock or Clock();statuses=[];reruns=[]
 def send(url,token,payload):
  if '/statuses/' in url:assert url=='https://api.github.com/repos/'+c.SOURCE+'/statuses/'+SOURCE and token=='status-token';statuses.append(payload)
  else:assert token=='actions-token';reruns.append(url)
 def sleep(seconds):
  clock.sleep(seconds)
  if on_poll:on_poll(clock.now)
 with patch.object(c,'collected_cases',lambda at:cases if cases is not None else CANDIDATES),patch('builtins.print'):
  result=c.collect(COHORT,DISPATCHED,'publish-token','status-token','actions-token',COLLECTOR_URL,get=builder,fetch=web,send=send,sleep=sleep,clock=clock,log=lambda *a,**k:None)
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
  count=d.dispatch(self.publication(),'actions-token','status-token',lambda *a:calls.append(a),now=lambda:DISPATCHED,collected=collected)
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
  self.assertEqual(collectors,[('actions-token',{'ref':'main','inputs':{'commit_sha':SOURCE,'request_id':REQUEST,'input_commit':INPUT,'plan_sha256':'f'*64,'dispatched_at':'2026-12-02T08:00:00Z'}})])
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
  with patch.object(c.preflight,'classify',lambda jobs,records,version=None:'gui-pre-export-timeout'),patch('builtins.print'):
   result=c.preflight.recover({'state':'failure','description':'input:'+INPUT,'target_url':'https://github.com/'+c.BUILDER+'/actions/runs/700'},registry.status_context(CANDIDATES[0]),SOURCE,BUILDER_SHA,INPUT,
    lambda repo,path:run if path=='actions/runs/700' else {'total_count':1,'jobs':[{'name':'readiness','id':1}]} if path.endswith('/jobs?per_page=100') else '',lambda log:[],lambda *a:sent.append(a),'actions-token',None,set(),report=False)
  self.assertIs(result,True);self.assertEqual([a[0] for a in sent],['https://api.github.com/repos/'+c.BUILDER+'/actions/runs/700/rerun-failed-jobs'])
  # Unchanged default: a status token is still required, and the per-case pending status is still posted.
  self.assertIs(c.preflight.recover({'state':'failure'},'htkk-native/x',SOURCE,BUILDER_SHA,INPUT,None,None,None,'actions-token',None,set()),False)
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
  self.assertEqual(json.loads(printed[-1]),{'format':'htkk-native-output-collection-status-v1','status':'superseded','code':'STALE_SOURCE'})
  with patch.dict('os.environ',self.env(**tokens),clear=True),patch.object(c,'release_run',side_effect=http_error(403)),patch('builtins.print',lambda *a,**k:printed.append(a[0])),self.assertRaises(SystemExit):c.main()
  self.assertEqual(json.loads(printed[-1]),{'format':'htkk-native-output-collection-status-v1','status':'rejected','code':'AUTH'})
  self.assertNotIn('SECRET',''.join(printed))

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
