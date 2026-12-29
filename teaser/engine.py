"""PUBLIC DEMO ONLY: generic toy gate filter, NOT ICMIMB proprietary BAK."""
def evaluate(case):
    gates=case['gates']
    if len(gates)!=len(set(gates)) or set(gates)!=set(case['required']):
        return {'decision':'INVALID','selected':None}
    if any(gates[g]!='PASS' for g in case['required']):
        return {'decision':'DENY','selected':None}
    candidates=case['candidates']
    if len(candidates)!=len(set(c['id'] for c in candidates)):
        return {'decision':'INVALID','selected':None}
    feasible=[c for c in candidates if c['eligible'] is True]
    if not feasible:return {'decision':'DENY','selected':None}
    chosen=min(feasible,key=lambda c:(-c['score'],c['id']))
    return {'decision':'PROPOSE','selected':chosen['id']}
