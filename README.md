# Erdős problem #777 — exact comparable-pairs table c(5,m), c(6,m) selected

Finite partial result only. This does not solve Erdős problem #777 and is not
prize-eligible: all three questions in the problem were already answered in
the literature (declared below).

## Problem

For a family F of m subsets of {1,...,n}, let e(F) be the number of unordered
comparable pairs {A,B} (A⊂B or B⊂A). Erdős problem #777 (Daykin–Erdős) asks
three asymptotic questions about e(F) versus m and n. Answers: Q1 yes
(Alon–Das–Glebov–Sudakov 2015, J. Combin. Theory Ser. B 115, 164–185,
Thm 1.4/Cor 1.5); Q2 no and Q3 yes (Alon–Frankl 1985, Graphs Combin. 1,
13–21). A Lean formalization of Q1 exists (plby/lean-proofs, linked from
Formal Conjectures).

## Claim (exact finite computation)

Let c(n,m) = max e(F) over m-member families F of subsets of [n].

- c(5,m) exact for every m = 0..32: 0, 0, 1, 3, 6, 10, 15, 20, 26, 32, 38, 45, 51, 57, 64, 70, 78, 85, 92, 100, 108, 117, 124, 131, 139, 148, 157, 165, 174, 183, 192, 201, 211  (m=0..32)
- c(6,m) exact for m in {0,1,4,8,12,16,64}: c(6,4)=6, c(6,8)=27,
  c(6,12)=57, c(6,16)=95, c(6,64)=665.
- Lower bounds (explicit families in data/table.json) for c(6,m), all
  m = 0..64, and c(7,m) for m in {8,16,24,32,48,64,96}. These are not
  claimed exact.

Lower bounds c(6,m) for m=0..64: 0, 0, 1, 3, 6, 10, 15, 21, 27, 34, 42, 49, 57, 66, 76, 87, 95, 103, 111, 119, 128, 137, 148, 158, 168, 178, 190, 200, 210, 221, 232, 242, 253, 265, 278, 289, 302, 315, 328, 339, 350, 359, 372, 384, 396, 409, 422, 434, 448, 462, 474, 487, 500, 513, 526, 540, 553, 567, 581, 595, 609, 623, 637, 651, 665.
Lower bounds c(7,m): c(7,8)≥28, c(7,16)≥102, c(7,24)≥201, c(7,32)≥299, c(7,48)≥538, c(7,64)≥803, c(7,96)≥1404.
Note c(6,15)≥87 (two-cube tower) and c(6,16)=95>2^6=64, consistent with
the sharpness example for Q1 at m≈2^{n/2+1}; no asymptotic content claimed.

## Method

Branch and bound in C (code/solve777.c) over the 2^n sets with bitmask
comparability adjacency. The empty set and full set are fixed in the family
by an exchange argument (each is comparable with every other set, so
replacing any member by it does not decrease e(F); applied for m>=2).
Upper bound at a node: current pairs + sum of the `slots` largest
neighbour counts into the chosen set + half the sum of the `slots` largest
undecided-degree counts (capped at slots-1). Initial lower bounds from
seeded local search (code/driver777.py); the B&B proves no family beats the
initial bound, or returns a better family. Exact c(6,20) and c(6,24) were
attempted (parallel prefix split) and did not close in the pilot budget;
they are reported as lower bounds only.

## Verification

code/verify777.py (logs/verify.log): recounts pairs for every family in
data/table.json; brute-force exact agreement for c(5,m), m<=8, by
enumerating all families (independent method); negative control: tampered
value rejected. Clean-copy test: see logs/clean_copy.log.

## Novelty checks (2026-12-26)

OEIS (no sequence located for c(5,m) or c(n,m) in topic/value searches;
b-files/Links therefore not applicable), Zenodo/DataCite (no record for
#777 located), Erdős Problem a Day December 2026 submissions (none for
#777 located), other December 2026 claims (none located). Negative searches
are not a priority proof; the exact table may exist in literature we did
not locate. Prior work declared above.

## Reproduce

    gcc -O2 -o code/solve777 code/solve777.c
    nice -n 10 python3 code/driver777.py   # writes data/table.{json,csv}
    nice -n 10 python3 code/verify777.py

## Disclosure

AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and checks.
David Balsa authorised this work and did not personally check the
mathematics. Not peer reviewed. Publication consent: yes.
Signed: David Balsa <davidbp87@gmail.com> (GitHub davidbp87-droid).
