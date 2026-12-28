**Statement.** Erdős Problem 1067 (Erdős and Hajnal): must every graph of chromatic number ℵ₁ contain an infinitely connected subgraph of chromatic number ℵ₁? D. Soukup (2015) answered no in ZFC. This text is about chromatic number at least ℵ₂. There Komjáth (2018) has a positive theorem under GCH and square principles. I prove it in ZFC for graphs with at most ℵ_ω vertices, and under weaker hypotheses for the others. A corollary concerns Problem 1068 (countable infinitely connected subgraphs; answered no for ℵ₁ by Howe, Huffman, Kohlmeyer and Kruer, 2026).

**Known.**

- Komjáth, Acta Math. Hungar. 154 (2018), 215–222 (I know only the abstract): let μ ≥ ω be regular, and assume GCH and □_λ for every singular λ with cf(λ) ≤ μ. Then every graph of chromatic number greater than μ⁺ contains a μ-connected subgraph of chromatic number greater than μ⁺.
- Henriksson (2026, doi 10.5281/zenodo.24971330): for every infinite μ this fails for chromatic number equal to μ⁺.
- On countable subgraphs: under GCH, graphs with at most ℵ_ω vertices and chromatic number at least ℵ₂ contain K_{ω,ω₂} (Erdős and Hajnal 1966). In ZFC, graphs with χ > 2^ℵ₀ and fewer than (2^ℵ₀)^{+ω} vertices contain K_{ℵ₀,(2^ℵ₀)⁺} (D. T. Soukup and L. Soukup, arXiv:1705.06195).

A set W of vertices is μ-connected if |W| ≥ μ and W induces a connected graph after the deletion of any set of fewer than μ vertices. For μ = ω this means infinitely connected.

**Theorem 1 (ZFC).** Let μ be an infinite cardinal, τ ≥ μ⁺, and let G be a graph with at most μ^{+ω} vertices. If χ(G[W]) ≤ τ for every μ-connected set W, then χ(G) ≤ τ.

**Corollary (ZFC).** Every graph with at most ℵ_ω vertices and chromatic number at least ℵ₂ contains an infinitely connected subgraph of chromatic number at least ℵ₂, and a countable infinitely connected subgraph.

There is no assumption on 2^ℵ₀.

**Theorem 2.** The conclusion of Theorem 1 holds for graphs of any size if (a) cf([ν]^μ) ≤ ν⁺ for every cardinal ν ≥ μ and (b) weak square holds at every singular ν > μ with cf(ν) ≤ μ. This is the case if 0^# does not exist, and then 2^ℵ₀ can still be large.

**Method.** Under GCH one can use elementary submodels closed under μ-sequences. The new step replaces them.

1. *Main lemma.* Let N be an elementary submodel that contains G, μ and all elements of μ, let v be a vertex outside N, and X the set of its neighbours in N, with |X| ≥ μ⁺. Suppose that a set D ∈ N of size μ contains μ elements of X. Then there is a μ-connected W ∈ N that contains v and X. Proof: choose s ∈ X and define, by a transfinite recursion with parameters s and D, decreasing sets Q ⊂ D and W: keep in Q the elements that no set of fewer than μ vertices separates from s inside W; keep in W the vertices that are not separated from any element of Q. A separating set in N cannot contain v, and v is adjacent to all of X. It follows that all but at most μ choices of s give the same sequences, and that v and X are never removed. The final W is μ-connected.
2. Two different maximal μ-connected sets have fewer than μ common vertices. The lemma is applied to graphs with a new vertex for every maximal set with more than μ elements.
3. The vertices and these maximal sets are divided into well-ordered blocks of size at most μ, where the earlier blocks are covered by finitely many models. Then every vertex v is in only finitely many earlier maximal sets U. The colour of v records, for each of these U, a label of U and the colour of v in U, and one more coordinate for the at most μ remaining earlier neighbours.

**How to check.** Read PROOF.md; section 1 is the main step. `./run_all.sh` (Python 3, three seconds) tests finite analogues of four auxiliary steps, each with a control. It does not test the main lemma and is not evidence for the theorems.

**What is not ours.** The questions; the theorem under GCH and □ (Komjáth); maximal n-connected sets ordered by elementary submodels, for finite n (Komjáth; Soukup and Soukup); chains of models under weak square principles (Fuchino and L. Soukup; Soukup and Soukup). New: the main lemma, its use for infinite μ, and Theorems 1 and 2.

**Limits.** In ZFC nothing is proved for more than μ^{+ω} vertices. The full text of Komjáth's paper of 2018 was not available to me, so I cannot say whether it contains remarks on small graphs in ZFC.

**Status.** Proved by hand by Claude Opus 5.6 (Claude Code) at the request of Daniel Seijo. No human mathematician has checked it. No Lean formalisation.
