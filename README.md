# Greedy bi-Lipschitz extension on balls and spheres

**Letian Cheng** · Research draft · 18 December 2026

[Read the proof](output/pdf/Ulam165.pdf) · [LaTeX](paper.tex) · [Source and scope checks](SOURCES.md) · [Arithmetic checks](check.py)

## What the example shows

[Ulam's Problem 165](https://www.osti.gov/servlets/purl/7218289#page=53) asks whether minimising the sum of the Lipschitz constants of a finite map and its inverse at every successive insertion keeps that sum bounded. Ulam allows arbitrary choices when minima tie.

The answer is negative for each closed Euclidean ball and each round sphere of dimension $d\ge1$. For the sphere the construction works with either chordal or geodesic distance. It enumerates **all** rational points without repetition. The three prescribed pairs extend to a bi-Lipschitz self-homeomorphism, yet a sequence of minimising choices gives

$$L_n+L'_n\ge c_d n^{1/\max\{2,d-1\}}\qquad(n\ge3).$$

On the closed ball the very same three pairs and the same enumeration also allow a greedy run of constant cost $254$. The distinction is in the choices among minimisers. The proof makes no claim about every possible rule for breaking ties.

A public [one-dimensional counterexample](https://github.com/chuyangchen-math/mathematical-research-notes/blob/015f4577774ee6427dc34f1962a6797c6138df29/notes/problem-165/paper.tex) predates this draft. Its last remark mentions a separate chordal construction. We have not located that construction. The [Functor Foundation catalogue](https://github.com/Functor-Foundation/scottish-book/blob/3b3f0b51282389a4199d029e2d7769605f7503fe/data/problems.json) identifies the case of dimensions at least two as unknown under its closed-ball convention. This draft focuses on the result in every dimension with extendable data and a growth estimate. We make no general priority claim.

## Checks and reproduction

Run the following commands with Python 3.10 or newer. The first needs only the standard library. The second requires pdfLaTeX, ReportLab and pypdf.

~~~sh
python check.py
python build.py
~~~

The checker tests the initial ratios, 280 mesh inequalities and 4,340 boundary vertices in four sample dimensions using rational arithmetic. It does not compute an infinite greedy run. The proof is in the paper. The build script creates the vector diagram, compiles the note twice, and adds running headers and page numbers.

This is a proposed solution. It has not been independently reviewed or verified in Lean.
