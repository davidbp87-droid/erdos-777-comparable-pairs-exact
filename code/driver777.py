#!/usr/bin/env python3
"""Exact c(n,m) table: n=5 all m; n=6 m in {4,8,12,16} exact (branch and
bound, solve777.c), plus heuristic lower-bound families for n=6 all m and
n=7 selected m. c(n,m)=max comparable pairs in an m-member family of subsets
of [n]. Run under nice -n 10."""
import itertools, json, os, random, re, subprocess, time
HERE=os.path.dirname(os.path.abspath(__file__))
BIN=os.path.join(HERE,'solve777')

def pairs(F):
    F=list(F)
    return sum(1 for i,a in enumerate(F) for b in F[i+1:] if a&b==a or a&b==b)

def heuristic(n,m,iters=600,seed=7):
    rng=random.Random(seed*1000+n*100+m)
    S=list(range(1<<n))
    if m==0: return 0,[]
    # starts: dense by size, tower-ish by size descending, random
    starts=[sorted(S,key=lambda a:(bin(a).count('1'),a))[:m],
            sorted(S,key=lambda a:(-bin(a).count('1'),a))[:m]]
    # tower-of-two-cubes starts for each split n=n1+n2
    for n1 in range(1,n):
        n2=n-n1
        tower=sorted(set(list(range(1<<n1))+
                         [((1<<n1)-1)|(c<<n1) for c in range(1<<n2)]),
                     key=lambda a:(bin(a).count('1'),a))
        if len(tower)>=m: starts.append(tower[:m]); starts.append(tower[-m:])
        else:
            rest=[a for a in S if a not in tower]
            starts.append(tower+rest[:m-len(tower)])
    best=(-1,None)
    for st in starts:
        F=set(st); bv=pairs(F)
        for _ in range(iters):
            out=rng.choice(list(F))
            inn=rng.choice([a for a in S if a not in F]) if m<len(S) else None
            if inn is None: break
            G=(F-{out})|{inn}; v=pairs(G)
            if v>=bv: F,bv=G,v
        if bv>best[0]: best=(bv,sorted(F))
    return best

def exact(n,m,init):
    if m<=1: return 0,[],0
    if m==1<<n:
        return 3**n-2**n,list(range(1<<n)),0
    out=subprocess.run(['nice','-n','10',BIN,str(n),str(m),str(init)],
                       capture_output=True,text=True,check=True).stdout
    val=int(re.search(r'best=(\d+)',out).group(1))
    nodes=int(re.search(r'nodes=(\d+)',out).group(1))
    fam=[int(x) for x in out.split('family:')[1].split()]
    return val,fam,nodes

def main():
    rows=[]
    for n,ms,exact_ms in [(5,range(0,33),set(range(0,33))),
                          (6,range(0,65),{0,1,4,8,12,16,64}),
                          (7,[8,16,24,32,48,64,96],set())]:
        for m in ms:
            t=time.time()
            lb,fam=heuristic(n,m)
            row=dict(n=n,m=m,lower=lb,family=fam,exact=False)
            if m in exact_ms:
                val,fam2,nodes=exact(n,m,lb)
                assert val>=lb
                if fam2: fam=fam2
                assert pairs(fam)==val,(n,m,val,pairs(fam))
                row.update(exact=True,value=val,family=fam,nodes=nodes)
            print(f"n={n} m={m} lower={lb} exact={row['exact']} "
                  f"value={row.get('value')} time={time.time()-t:.1f}s",flush=True)
            rows.append(row)
    json.dump(rows,open(os.path.join(HERE,'..','data','table.json'),'w'),indent=1)
    with open(os.path.join(HERE,'..','data','table.csv'),'w') as fh:
        fh.write("n,m,exact,value_or_lower\n")
        for r in rows:
            fh.write(f"{r['n']},{r['m']},{r['exact']},{r.get('value',r['lower'])}\n")
if __name__=='__main__':
    main()
