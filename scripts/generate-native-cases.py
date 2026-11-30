"""Generate trusted PowerShell/workflow case metadata; no application code execution."""
import importlib.util,pathlib,re,sys
ROOT=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('case_generator_registry',ROOT/'htkk_native_cases.py');r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
text='$HtkkNativeCaseFormats=@{\n'+''.join(" '"+id+"'='"+c['format']+"'\n"for id,c in r.CASES.items())+'}\n'
# Declaration-family cases: own driver, staged XML name and leaf count (probe allowlist).
text+='$HtkkDeclarationCases=@('+','.join("'"+id+"'" for id in r.DECLARATION_CASES)+')\n'
# Declaration cases of native-case mode original-entry-export (typed into the original grid, no import).
text+='$HtkkDeclarationEntryCases=@('+','.join("'"+id+"'" for id in r.DECLARATION_ENTRY_CASES)+')\n'
# Declaration cases of native-case mode web-xml-import-tick-reexport (original import, then fixed original edits/ticks).
text+='$HtkkDeclarationTickCases=@('+','.join("'"+id+"'" for id in r.DECLARATION_TICK_CASES)+')\n'
# Expected-refusal cases of the same driver (mode period-refusal-observe): case id -> the Message.xml catalogue id the period dialog's
# message must have (9999: a literal outside the catalogue); its exact text is compiled into HtkkDeclarationCasePlans.
text+='$HtkkDeclarationRefusalCases=@{'+';'.join("'"+id+"'="+str(r.refusal.expected_message(id)[0]) for id in r.DECLARATION_REFUSAL_CASES)+'}\n'
# Kê khai bổ sung 01/NTNN and 05/KK-TNCN cases (mode declaration-amendment-khbs-inspect): own staged names (lần đầu, previous bổ sung, bổ sung).
text+='$HtkkNtnnKhbsCases=@('+','.join("'"+id+"'" for id in r.NTNN_KHBS_CASES)+')\n'
text+='$HtkkNtnnKhbsLan2Cases=@('+','.join("'"+id+"'" for id in r.NTNN_KHBS_CASES if r.CASES[id]['unit']['amendmentOrder']==2)+')\n'
# Those whose import is completed by fixed original grid edits (05/KK-TNCN 05-1/PBT: Thuế tỉnh/CCT has no XML leaf).
text+='$HtkkNtnnKhbsTickCases=@('+','.join("'"+id+"'" for id in r.NTNN_KHBS_TICK_CASES)+')\n'
# Those whose bổ sung rounds have no "Tổng hợp KHBS" (01/CNKD U5, KieuKHBS empty): step mask without 32.
text+='$HtkkNtnnKhbsNoSummaryCases=@('+','.join("'"+id+"'" for id in r.NTNN_KHBS_NO_SUMMARY_CASES)+')\n'
file=ROOT/'HtkkNativeCaseFormats.ps1';workflow=ROOT.parent/'.github/workflows/probe-htkk-windows.yml';body=workflow.read_text();updated=re.sub(r'(      web_case_id:\n.*?        options: )\[[^\n]*\]',lambda m:m[1]+'['+', '.join(r.CASES)+']',body,flags=re.S)
if '--check'in sys.argv:
 if file.read_text()!=text or body!=updated:raise SystemExit('Native case metadata stale.')
else:file.write_text(text);workflow.write_text(updated)
