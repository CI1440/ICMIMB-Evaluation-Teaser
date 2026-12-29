"""Independent comparison, actual outputs, hashes, UTC timestamps. No self-reported PASS."""
import argparse,hashlib,json,pathlib,statistics,time,datetime,platform
from .oracle import ROOT,load_frozen,canonical
from .engine import evaluate

def verify(iterations=100):
    if type(iterations) is not int or not 1<=iterations<=10000:raise ValueError('iterations must be 1..10000')
    cases,expected=load_frozen();rows=[];durations=[]
    for case in cases:
        start=time.perf_counter_ns();actual=evaluate(case);elapsed=time.perf_counter_ns()-start
        durations.append(elapsed);rows.append({'id':case['id'],'expected':expected[case['id']],'actual':actual,'verdict':'PASS' if actual==expected[case['id']] else 'FAIL','elapsed_ns':elapsed})
    for _ in range(iterations-1):
        for case in cases:
            start=time.perf_counter_ns();evaluate(case);durations.append(time.perf_counter_ns()-start)
    files=sorted(p for p in ROOT.rglob('*.py') if '__pycache__' not in str(p))
    record={'run_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'python':platform.python_version(),'platform':platform.platform(),
      'suite':'ICMIMB PUBLIC TOY TEASER, NOT PRIVATE CORE','iterations_per_case':iterations,
      'passed':sum(r['verdict']=='PASS' for r in rows),'failed':sum(r['verdict']=='FAIL' for r in rows),
      'security_disposition':'NOT_EVALUATED','operation_outcome':'NOT_INVOKED',
      'latency_ns':{'median':statistics.median(durations),'p95':sorted(durations)[int(.95*(len(durations)-1))],'max':max(durations)},
      'source_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},'cases':rows,
      'limitations':'Toy simulator and synthetic fixtures; no private BAK, no protected authority, no hardware, no field validation. Local latency is not production performance.'}
    (ROOT/'results'/'latest.json').write_text(json.dumps(record,indent=2)+'\n')
    print(f"{record['passed']} PASS, {record['failed']} FAIL; median {record['latency_ns']['median']} ns; p95 {record['latency_ns']['p95']} ns")
    return record
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--iterations',type=int,default=100);args=p.parse_args()
    raise SystemExit(1 if verify(args.iterations)['failed'] else 0)
