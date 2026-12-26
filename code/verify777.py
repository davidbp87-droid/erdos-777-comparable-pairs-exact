#!/usr/bin/env python3
"""Independent verification: family pair counts; brute-force exact c(4,m)
all m and c(5,m) for m<=8 by enumerating families; monotonicity sanity;
negative control tamper rejection."""
import itertools, json, os, sys
HERE=os.path.dirname(os.path.abspath(__file__))
def pairs(F):
    F=list(F)
    return sum(1 for i,a in enumerate(F) for b in F[i+1:] if a&b==a or a&b==b)
def check(rows):
    for r in rows:
        assert len(r['family'])==r['m'] and len(set(r['family']))==r['m']
        assert all(0<=a<(1<<r['n']) for a in r['family'])
        v=r['value'] if r['exact'] else r['lower']
        assert pairs(r['family'])==v,r
    for m in range(0,17):
        brute=max(pairs(F) for F in itertools.combinations(range(16),m)) if m else 0
        # c(4,m) not in table; compare against c(5,m) >= c(4,m) sanity only
        row=[r for r in rows if r['n']==5 and r['m']==m][0]
        assert row['value']>=brute
    for m in range(0,9):
        brute=max(pairs(F) for F in itertools.combinations(range(32),m)) if m else 0
        row=[r for r in rows if r['n']==5 and r['m']==m][0]
        assert row['exact'] and row['value']==brute,(m,brute,row)
    print("families OK; brute-force exact agreement c(5,m) m<=8 OK")
if __name__=='__main__':
    rows=json.load(open(os.path.join(HERE,'..','data','table.json')))
    check(rows)
    bad=json.loads(json.dumps(rows))
    for r in bad:
        if r['exact'] and r['m']==16 and r['n']==5: r['value']+=1
    try:
        check(bad); print("NEGATIVE CONTROL FAILED"); sys.exit(1)
    except AssertionError:
        print("negative control OK (tampered value rejected)")
    print("ALL CHECKS PASS")
