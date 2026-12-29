from .oracle import load_frozen
from .mutations import bypass_gates,reverse_tie,ignore_eligibility

def check():
    cases,expected=load_frozen();variants={'bypass_gates':bypass_gates,'reverse_tie':reverse_tie,'ignore_eligibility':ignore_eligibility}
    killed={name:[c['id'] for c in cases if f(c)!=expected[c['id']]] for name,f in variants.items()}
    print(killed)
    if any(not ids for ids in killed.values()):raise SystemExit('SURVIVING MUTANT')
    return killed
if __name__=='__main__':check()
