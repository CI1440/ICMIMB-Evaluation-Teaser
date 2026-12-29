"""Reads independently frozen expected values, never calls the engine."""
import json,hashlib,pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
def canonical(obj):return json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def load_frozen():
    p=ROOT/'fixtures'/'cases.json'; expected=ROOT/'fixtures'/'expected.json'; lock=ROOT/'fixtures'/'SHA256SUMS.json'
    hashes=json.loads(lock.read_text())
    for f in (p,expected):
        if hashlib.sha256(f.read_bytes()).hexdigest()!=hashes[f.name]:raise ValueError('Fixture hash mismatch: '+f.name)
    cases=json.loads(p.read_text()); answers=json.loads(expected.read_text())
    if {x['id'] for x in cases}!={x['id'] for x in answers}:raise ValueError('Case IDs mismatch')
    return cases,{x['id']:x['expected'] for x in answers}
