# Submission — Erdős problem #777 (finite exact values)

Claim (partial result, exact finite computation): c(n,m), the maximum
number of comparable pairs in an m-member family of subsets of [n], is
determined exactly for n=5, every m=0..32 (values in the repository
README/data), and for n=6, m in {0,1,4,8,12,16,64} (c(6,8)=27, c(6,12)=57,
c(6,16)=95, c(6,64)=665), with explicit lower-bound families for c(6,m)
all m and c(7,m) selected m. All three questions of #777 were already
answered (Alon–Frankl 1985; Alon–Das–Glebov–Sudakov 2015); this is finite
data only.

Novelty checks (2026-12-26): OEIS (no sequence located for c(n,m)),
Zenodo/DataCite, Erdős Problem a Day December 2026 submissions — no
exact-value table located. Not a priority proof.

Tools: AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks (C branch-and-bound + independent Python verification). I authorised
this work and did not personally check the mathematics. Not peer reviewed.

Publication consent: yes.

Signed: David Balsa <davidbp87@gmail.com>
