from teaser.oracle import load_frozen
from teaser.engine import evaluate
from teaser.mutation_check import check

def test_all_frozen_cases():
    cases,expected=load_frozen()
    assert len(cases)>=8
    for case in cases:assert evaluate(case)==expected[case['id']]
def test_mutants_killed():
    assert all(check().values())
def test_order_independence():
    cases,_=load_frozen()
    for c in cases:
        assert evaluate({**c,'candidates':list(reversed(c['candidates']))})==evaluate(c)
