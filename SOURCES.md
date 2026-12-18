# Sources and scope

Checked on 18 December 2026. The claim is a quantitative construction for each dimension, including the higher-dimensional closed-ball question. An earlier negative answer in dimension one already disproves boundedness if the question is quantified over all closed balls at once.

## Original question

- [S. M. Ulam, The Scottish Book, Los Alamos report LA-6832, 1977, printed page 47, item 165](https://www.osti.gov/servlets/purl/7218289#page=53) explicitly permits any one of several minimisers. The source points are rational. The image points need only be distinct points of the space. The text asks about the sum of the two Lipschitz constants.
- [R. D. Mauldin, ed., The Scottish Book, second edition, 2015](https://doi.org/10.1007/978-3-319-22897-6), p. 262, reproduces the question. [The history of the notebook](https://mathworld.wolfram.com/ScottishBookProblems.html) dates the original collection to 1935–1941. The entry has no individual date in the translation checked here.
- The [Functor Foundation statement](https://github.com/Functor-Foundation/scottish-book/blob/3b3f0b51282389a4199d029e2d7769605f7503fe/FormalConjectures/ScottishBook/165.lean) reads the space as a closed ball and the sequence as a listing of all its rational points. Its [problem data](https://github.com/Functor-Foundation/scottish-book/blob/3b3f0b51282389a4199d029e2d7769605f7503fe/data/problems.json) reports the higher-dimensional case as unknown. The catalogue is a status report, not a guarantee of priority.

## Earlier work

The [September 2026 note coordinated by Chuyang Chen and Chenhao Bian](https://github.com/chuyangchen-math/mathematical-research-notes/blob/015f4577774ee6427dc34f1962a6797c6138df29/notes/problem-165/paper.tex) uses the interval with the initial assignments $0\mapsto1$ and $1\mapsto0$. No continuous injection of the interval into itself can realise these data. The [Functor Foundation interval argument](https://github.com/Functor-Foundation/scottish-book/blob/3b3f0b51282389a4199d029e2d7769605f7503fe/Funktor/Open/P165/Main.lean) uses nonmonotone data. Those obstructions apply even without the greedy rule.

The last remark of the September note mentions another construction on the boundary sphere with chordal distance. We did not locate its text or determine its dimension, data or growth rate. The present paper makes no claim to the first sphere counterexample. Its initial pairs admit an extension. On the closed ball they even admit an extension with exactly the initial forward and inverse constants.

## Search limits

The search used the problem number, Ulam, the Scottish Book, greedy bi-Lipschitz extension, chordal distance and variants in public web search, GitHub, arXiv, Crossref and OpenAlex. Some of the GitHub code queries missed the known notes, so we also checked repository snapshots directly. [Snapshot list](literature/snapshots.csv) and [search expression](literature/pattern.txt) record a case-insensitive extended regular expression search of tracked nonbinary files using git grep. No matching entry turned up in the MathNotSlop or solved-conjectures snapshots. The search misses images, binary files, differently worded arguments, other branches and private work. It cannot certify novelty.

## Proof checks

1. Each inserted comparison strictly between the reciprocal inverse constant and the forward constant keeps both constants unchanged. This certifies global minimality at all specially selected steps.
2. An arbitrary new input can add at most one tight comparison at the chosen free pair. Equal small displacements of its two coordinates produce another admissible pair. The shorter of the two old distances can be increased, including on a sphere.
3. The image path in the proof is a polygonal interpolation of a finite list of coordinates. No continuity of the eventual greedy map is assumed.
4. The first insertion exceeding the threshold may leave the chosen patch. The proof reserves the one-insertion argument precisely for this possibility.
5. One missing rational point is included at every stage. The enumeration is obtained recursively with a particular run and can then be held fixed for the bounded comparison run on the ball.
6. The accompanying checks use exact rational distances in coordinates and squared chordal distances. They do not verify the entire theorem or the geodesic estimates by machine.
