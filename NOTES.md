# Notes on Problem 1067 (and 1068) for chromatic number at least ℵ₂

## Prior work (searches of 28 December 2026)

Read:

- Howe, Huffman, Kohlmeyer, Kruer (text; Lean file not compiled).
- Henriksson, Zenodo 24971330, a record with the title "1068" and no description. For every infinite κ a graph of chromatic number κ⁺ in which every induced subgraph on at least κ vertices is separated by fewer than κ vertices. Nothing on positive results for larger chromatic number.
- Bowler and Pitz arXiv:2402.05984; D. T. Soukup arXiv:1409.2922 (introduction); Soukup and Soukup arXiv:1705.06195, sections 7 to 9 and the statement of Theorem 14.2. Theorem 9.1 with section 8: in ZFC a graph with χ > 2^ℵ₀ and fewer than (2^ℵ₀)^{+ω} vertices contains K_{ℵ₀,(2^ℵ₀)⁺}. Corollary 9.2: from a supercompact cardinal, GCH and a graph on ℵ_{ω+1} vertices with χ = ℵ₂ and without K_{ℵ₀,ℵ₂}.
- The working report on Problem 1068 at erdosproblemaday.com and the pages of both problems there.
- lean4human (repository on infinitely connected countable subgraphs, 16 December 2026): the statement of Problem 1068, no proof found in it.
- rjwalters/lean-genius, entry erdos-1067-oq-03 (9 July 2026): asks whether the negative answer to Problem 1067 also holds at ℵ₂ and higher cardinals, and expects yes. No result in it. Corollary 3 gives the opposite answer for successor cardinals from ℵ₂ on and graphs with at most ℵ_ω vertices.

Read only in a summary (wiki plasma-ai/erdos): Erdős and Hajnal 1966, Theorem 5.5. Case (i): under GCH every graph with at most ℵ_ω vertices and colouring number greater than ℵ₁ contains K_{ω,ω₂}. So under GCH the countable half of Corollary 4 was known.

Read only in the abstract: Fuchino and L. Soukup, arXiv:math/9605208 (a very weak square principle characterised by sequences of elementary submodels).

Known by abstract only: Komjáth, On the connectivity of infinite graphs, Acta Math. Hungar. 154 (2018), 215–222. The abstract states the theorem for chromatic number greater than μ⁺ under GCH and □_λ for singular λ with cf(λ) ≤ μ, μ regular. Whether the paper says something about graphs with fewer than μ^{+ω} vertices in ZFC could not be checked. OpenAlex counts one paper that cites it: Bergfalk, Hrušák and Shelah, Ramsey theory for highly connected monochromatic subgraphs (doi 10.1007/s10474-020-01058-x); not opened.

Searched without result for a version without GCH: GitHub (repository names "infinitely connected subgraph", "infinitely connected chromatic", "highly connected chromatic infinite", "connectivity uncountable chromatic", "erdos 1067", "erdos 1068"; file lists of the collections of Erdős problems), Zenodo titles "1067" and "1068", DataCite (arXiv and Zenodo descriptions with "infinitely connected", "highly connected", "connected subgraph" together with "chromatic number", "colouring number", "uncountable"), five web searches. The site erdosproblems.com was not read.

Not opened: Komjáth 1986, 1987 (The colouring number), 1988, 2013, Hajnal, Juhász and Shelah 1986, the surveys of 2011 and 2025, Thomassen 2017, Erdős and Hajnal 1966 (the paper itself) and 1985.

## Does the result follow from what was known?

- From Komjáth's theorem: only under its hypotheses. If 2^μ > μ⁺, GCH fails, and no way was found to deduce the ZFC statement for small graphs from it (forcing GCH by collapsing 2^μ can lower the chromatic number).
- The countable infinitely connected subgraph for chromatic number at least ℵ₂ follows from the first part of Corollary 4.
- Corollary 4 for all chromatic numbers from ℵ₂ on is Theorem 1 with μ = ω and τ = ℵ₁. It was not deduced from the case of chromatic number exactly ℵ₂: a graph of larger chromatic number need not have a subgraph of chromatic number exactly ℵ₂ in every model.

## Consistency with known examples

- Henriksson's graph for κ = ℵ₁ has chromatic number ℵ₂. Two vertices (a, f), (a, g) that agree on the first ω coordinates have ω common neighbours. So it contains a complete bipartite graph with classes of size ℵ₀ and 2^ℵ₁, and so a countable infinitely connected subgraph. This agrees with Corollary 4, which applies if 2^ℵ₁ ≤ ℵ_ω.
- The graph of Bowler and Pitz with κ in place of the set of natural numbers, κ = ℵ₁: the separating sets A_s can be infinite countable sets. No contradiction.
- In the graph of Howe, Huffman, Kohlmeyer and Kruer every vertex has only countably many neighbours at higher nodes. The main lemma needs uncountably many neighbours in a model, so it does not apply for chromatic number ℵ₁.
- Shift graphs of pairs: the whole graph is infinitely connected.

## Weak points for a referee

1. Lemma 5. The sets Q_ξ, W_ξ are defined with a parameter s ∈ X; the point is that all but at most μ elements s give the same sequences (statements (2), (5), (7)). An element s can behave exceptionally for q only if s is in a separating set that belongs to N.
2. Statement (6): the least ζ at which two elements of N are separated is in N, although ξ need not be.
3. Lemma 6 (iii): the connecting vertices ℓ are outside N, and they are different for different U'. This uses that two different maximal sets in N meet inside N.
4. (D3) and (D4) in Lemma 7: models N for a part T_α may contain elements outside T_α.
5. Lemma 8, Case C: the set Z, which is in M_α because C ∩ β is.
6. Statement (15) and the end of section 4: finitely many earlier maximal sets for each vertex, and h is injective on them.
7. Novelty with respect to the full text of Komjáth's paper of 2018.

## Checks

- check_finite.py: finite analogues, with a number k in place of μ, of the union of μ-connected sets, of the sets R in Lemma 6 (ii) and (iii), and of the colouring in section 4. Lemma 5, richness and Lemmas 7 and 8 are not tested. Controls: unions with only k−1 common vertices, for Lemma 6 (ii) sets W* that are connected but not k-connected, families that are not linked after a deletion, a constant function h, and the coordinate g alone. Each control shows an explicit failure.

## Review before publication

A second instance of Claude Opus 5.6 that had not written the text rederived every step of sections 1 to 4, found no gap, tested the theorems against the known examples and asked for the citations and wording changes that are now in the text. Two passages were added after that review and were checked only by the instance that coordinated the work: the example with ℵ₂ Cohen reals in section 5, and the sentence on graphs with exactly ℵ_ω vertices after Corollary 4. No human mathematician has checked the text.
