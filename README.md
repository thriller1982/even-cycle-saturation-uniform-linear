# Linear Excess in Complete Bipartite Even-Cycle Saturation

[Qingyong Liu](https://orcid.org/0009-0005-9968-512X) · Preprint v1.0.0 · 23 December 2026

[Paper](paper.pdf) · [Offline HTML](main.html) · [LaTeX](paper.tex) · [Citation](CITATION.cff)

For every even q ≥ 8 and a, b ≥ q/2 + 2, we construct a C_q-saturated spanning subgraph of K_{a,b} with at most a + b + q − 4 edges, or a + b + q − 5 if q ≡ 2 (mod 4). For q ≥ 12 and min(a,b) = q/2 + 2, the excess over a + b is at least ⌈(q − 1)/20⌉. Together these bounds determine the order of the worst-case excess over all admissible host sizes.

A saturated graph avoids the specified cycle, but every missing edge of the bipartite host creates one when added. The two constructions start at the smallest allowed host. Adding a leaf costs one edge, so the excess stays fixed as either part grows.

| Cycle length | New upper bound on excess | [Earlier fixed-length bound](https://doi.org/10.5281/zenodo.24894222) |
| --- | ---: | ---: |
| 8 | 4 | 3 |
| 10 | 5 | 7 |
| Even q ≥ 12 | q − 4, or q − 5 for q ≡ 2 (mod 4) | — |

The upper bounds contradict the proposed equality in [Xu, He and Lu, Conjecture 6.2, arXiv v2](https://arxiv.org/html/2410.11194v2#S6) for every admissible length. The lower bound concerns hosts with one minimum-size part. The exact saturation numbers remain undetermined here.

## Reproduction

Use Python 3.10 or later with the standard library. Run these commands from the extracted directory.

```sh
python verify.py
python verify.py 8 10 12 14 --add-a 2 --add-b 3
```

Compare the output with [verification.txt](verification.txt). For each vertex on the first side the checker computes the endpoints of all simple paths of length q − 1. Equality with the non-neighbor set verifies cycle avoidance and saturation simultaneously. It also checks the two support conditions for adding leaves. The 12 finite tests supplement the general proof.

Run pdflatex paper.tex twice to rebuild the PDF. Download and open main.html locally to read the paper offline.

AI systems assisted with the mathematical arguments, writing and checks. This preprint has not been peer reviewed or formally verified. No claim of priority is made.

The paper and documentation use [CC BY 4.0](LICENSE-DOCS.md). The checker uses [MIT](LICENSE).
