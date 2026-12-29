"""Deliberately defective toy variants, checked against frozen expected values."""
from .engine import evaluate

def bypass_gates(case):
    case={**case,'gates':{k:'PASS' for k in case['required']}}
    return evaluate(case)
def reverse_tie(case):
    r=evaluate(case)
    if r['decision']=='PROPOSE':
        valid=[c for c in case['candidates'] if c['eligible']]
        if valid:r['selected']=max(valid,key=lambda c:(c['score'],c['id']))['id']
    return r
def ignore_eligibility(case):
    case={**case,'candidates':[{**c,'eligible':True} for c in case['candidates']]}
    return evaluate(case)
