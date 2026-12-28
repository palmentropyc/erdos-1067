# Erdős Problem 1067 when the chromatic number is at least ℵ₂ (with a corollary on Problem 1068)

## 0. What was asked, who answered it, and what is added

Erdős Problem 1067 (Erdős and Hajnal) asks whether every graph of chromatic number ℵ₁ has an infinitely connected subgraph of chromatic number ℵ₁. Problem 1068 asks whether such a graph has at least a countable infinitely connected subgraph. *Infinitely connected* means: infinite, and still connected after the deletion of any finite set of vertices.

- Both answers are no in ZFC. For 1067: P. Komjáth proved the consistency, D. Soukup [S] gave the first example in ZFC, N. Bowler and M. Pitz [BP] a simpler one. For 1068: W. Howe, G. Huffman, J. Kohlmeyer and L. Kruer [HHKK] (November 2026, with a Lean proof).
- A. Henriksson [H] (December 2026) has, for every infinite cardinal μ, a graph of chromatic number μ⁺ with 2^μ vertices in which every induced subgraph with at least μ vertices is separated by fewer than μ vertices.
- One cardinal higher there is a positive theorem. P. Komjáth [K] (2018) proved: *assume GCH and □_λ for every singular λ with cf(λ) ≤ μ, where μ ≥ ω is regular; then every graph of chromatic number greater than μ⁺ contains a μ-connected subgraph of chromatic number greater than μ⁺.* I know this paper only from its abstract.
- The public repository rjwalters/lean-genius (entry erdos-1067-oq-03, July 2026) asks whether the negative answer to Problem 1067 also holds at ℵ₂ and higher cardinals.

This note removes the hypotheses of Komjáth's theorem for graphs that are not too large, and weakens them for the others. So for graphs with at most ℵ_ω vertices and chromatic number ℵ₂, ℵ₃, … the answer to the question of Problem 1067 is yes, in ZFC (Corollary 3).

1. *In ZFC* the conclusion holds for all graphs with at most μ^{+ω} vertices, for every infinite μ (Theorem 1). For μ = ω: every graph with at most ℵ_ω vertices and chromatic number at least ℵ₂ contains an infinitely connected subgraph of chromatic number at least ℵ₂, whatever the value of 2^ℵ₀ is.
2. *For graphs of any size* GCH can be replaced by cf([ν]^μ) ≤ ν⁺ for all cardinals ν ≥ μ, and □ by weak square (Theorem 2). Both hypotheses hold if 0^# does not exist, and then 2^ℵ₀ can still be arbitrarily large.

So a graph with at most ℵ_ω vertices and uncountable chromatic number can only be without infinitely connected subgraphs if its chromatic number is ℵ₁. Under GCH and □, for regular μ, the case τ = μ⁺ is Komjáth's.

**Definitions.** Graphs are simple, V = V(G), N_G(v) is the set of neighbours of v, and G[W] is the subgraph induced on W. μ is always an infinite cardinal, and "small" means "of cardinality less than μ". A set W ⊂ V is *μ-connected* if |W| ≥ μ and G[W ∖ F] is connected for every small F ⊂ W. For μ = ω this is "infinitely connected". cf([ν]^μ) is the least size of a family 𝒞 of subsets of ν of size at most μ such that every subset of ν of size at most μ is contained in a member of 𝒞. μ^{+n} is the n-th cardinal successor of μ, and μ^{+ω} is their supremum. □*_ν (weak square) is the statement that there is a sequence (𝒞_δ), δ < ν⁺ limit, where 𝒞_δ is a non-empty set of at most ν closed unbounded subsets of δ of order type at most ν, such that C ∩ β ∈ 𝒞_β whenever C ∈ 𝒞_δ and β < δ is a limit point of C.

**Theorem 1 (ZFC).** Let μ be an infinite cardinal, τ ≥ μ⁺ a cardinal, and let G be a graph with at most μ^{+ω} vertices. If χ(G[W]) ≤ τ for every μ-connected set W, then χ(G) ≤ τ.

**Theorem 2.** Let μ be an infinite cardinal such that

(a) cf([ν]^μ) ≤ ν⁺ for every cardinal ν ≥ μ, and

(b) □*_ν holds for every singular cardinal ν > μ with cf(ν) ≤ μ.

Let τ ≥ μ⁺ be a cardinal. If G is a graph such that χ(G[W]) ≤ τ for every μ-connected set W, then χ(G) ≤ τ.

**Corollary 3.** Let G be as in Theorem 1 or, if (a) and (b) hold, any graph. Suppose that χ(G) > μ⁺. Then G has a μ-connected induced subgraph of chromatic number greater than μ⁺. If χ(G) is a successor cardinal τ⁺ > μ⁺, there is one of chromatic number exactly χ(G).

*Proof.* Apply the theorem with τ = μ⁺, and with τ. ∎

**Corollary 4 (ZFC).** Every graph with at most ℵ_ω vertices and chromatic number at least ℵ₂ contains an infinitely connected subgraph of chromatic number at least ℵ₂, and a countable infinitely connected subgraph.

The second part, on Problem 1068, was known in two cases, because a complete bipartite graph with one class countable and infinite and the other class infinite contains the countable infinitely connected graph K_{ω,ω}. Under GCH every graph with at most ℵ_ω vertices and chromatic number at least ℵ₂ contains a complete bipartite graph with classes of size ℵ₀ and ℵ₂ (Erdős and Hajnal [EH], Theorem 5.5(i)). In ZFC every graph with fewer than (2^ℵ₀)^{+ω} vertices and chromatic number greater than 2^ℵ₀ contains one with classes of size ℵ₀ and (2^ℵ₀)⁺ ([SS], Theorem 9.1 with section 8); a graph with ℵ_ω vertices is a union of countably many smaller ones, so with at most ℵ_ω vertices nothing remains open for χ(G) > 2^ℵ₀. What is new in the second part is the case ℵ₂ ≤ χ(G) ≤ 2^ℵ₀.

*Proof.* The first part is Corollary 3 with μ = ω. For the second part let G[W] be infinitely connected, let W₀ ⊂ W be countable and infinite, and let W_{n+1} be a countable subset of W that contains W_n and, for every finite F ⊂ W_n and all x, y ∈ W_n ∖ F, a path from x to y in G[W ∖ F]. The union of the W_n is countable and infinitely connected. ∎

*Remarks.* (1) For graphs of arbitrary size, and for graphs with at most μ^{+ω} vertices if 2^μ ≤ μ^{+ω}, "greater than μ⁺" cannot be replaced by "at least μ⁺". By [H] there is for every μ a graph of chromatic number μ⁺, with 2^μ vertices, that has no μ-connected set at all (for μ = ω this is in [HHKK]).

(2) If 0^# does not exist, then (a) and (b) hold for all μ, by Jensen's covering theorem and Jensen's theorem on □ in L [J1, J2]. (Covering sets have size μ + ℵ₁; for μ = ω use also cf([ω₁]^ω) = ω₁.) Set forcing does not add 0^#. So (a) and (b) hold in every set forcing extension of L, where the value of 2^ℵ₀ can be any cardinal of uncountable cofinality.

(3) Under GCH every graph of chromatic number greater than μ⁺ with fewer than μ^{+ω} vertices contains even a complete bipartite graph with classes of size μ and μ⁺. This is due to Erdős and Hajnal ([EH], Theorem 5.5), who get classes of size μ and μ⁺⁺. In the language used here it is a standard argument with elementary submodels closed under μ-sequences: if v is outside such a model N and A ⊂ N is a set of μ neighbours of v, then A ∈ N, and by elementarity the set of common neighbours of A has more than |N| elements. Without GCH there may be no closed models of the necessary size. The main lemma below replaces closure by a recursion.

**Plan.** Section 1 finds a μ-connected set from one vertex outside an elementary submodel with many neighbours inside. Section 2 studies the maximal μ-connected sets. Section 3 decomposes the graph into blocks of size at most μ. Section 4 constructs the colouring.

The general strategy is not new. For finite n, Komjáth proved in 1986 that uncountably chromatic graphs contain uncountably chromatic n-connected subgraphs, and D. T. Soukup and L. Soukup [SS, section 7] gave a proof with elementary submodels: consider the maximal n-connected sets, order them with the help of a tree of elementary submodels, and combine colourings of them. The facts on unions at the beginning of section 2 are the versions for infinite μ of facts used there. For finite n a vertex outside a countable model N with n neighbours in N gives a complete bipartite graph with classes of size n and ℵ₁, by elementarity. This step is not available for infinite μ, because a set of μ neighbours need not be an element of the model. Lemma 5 replaces it; it is the main new step.

Chains of elementary submodels under a weak square principle and a covering hypothesis, as in section 3, also have precedents: the high Davies-trees of [SS, Theorems 8.1 and 14.2], which are built from countably closed models, and the characterisation of a very weak square principle by sequences of elementary submodels in S. Fuchino and L. Soukup [FS] (only the abstract read). Lemma 8 needs less than closed models, namely models that are rich in the sense of section 2.

**Elementary submodels.** H(θ) is the set of all sets whose transitive closure has fewer than θ elements, and N ≺ H(θ) means that N is an elementary submodel. θ is a fixed regular cardinal, so large that all objects below are in H(θ). We use the following standard facts. If a set is definable in H(θ) from elements of N, it is an element of N. If μ ⊂ N, μ ∈ N, D ∈ N and |D| ≤ μ, then D ⊂ N.

## 1. The main lemma

Let Γ be a graph whose vertex set is the disjoint union of two sets A and L. For W ⊂ A and x, y ∈ A we write x ≈_W y if x, y ∈ W and there is no small F ⊂ (W ∪ L) ∖ {x, y} such that x and y are in different components of Γ[(W ∪ L) ∖ F]. In other words: x, y ∈ W, and for every small F ⊂ W ∪ L that does not contain x or y there is a path from x to y in Γ[(W ∪ L) ∖ F].

*Monotonicity.* If W ⊂ W' ⊂ A and x ≈_W y, then x ≈_{W'} y, because Γ[(W ∪ L) ∖ F] is a subgraph of Γ[(W' ∪ L) ∖ F].

**Lemma 5.** Let N ≺ H(θ) with Γ, A, L, μ ∈ N and μ ⊂ N. Let v ∈ A ∖ N, and let X ⊂ A ∩ N with |X| ≥ μ⁺. Suppose that for every x ∈ X

- x is adjacent to v; in this case put ℓ(x) = ∅; or
- there is ℓ_x ∈ L ∖ N adjacent to x and to v; in this case put ℓ(x) = {ℓ_x};

and that the sets ℓ(x), x ∈ X, are pairwise disjoint. Suppose that there is D ∈ N with |D| ≤ μ and |D ∩ X| ≥ μ. Then there is a set W ∈ N with v ∈ W, X ⊂ W ⊂ A and the following property: for every small F ⊂ W ∪ L all elements of W ∖ F are in the same component of Γ[(W ∪ L) ∖ F].

In our applications L = ∅, except for one.

*Proof.* For x ∈ X let π(x) be the path from v to x through ℓ(x). We say that a small set F *misses* x ∈ X if x ∉ F and F ∩ ℓ(x) = ∅. As the ℓ(x) are disjoint, a small set F misses all but fewer than μ elements of X. We also note:

(1) If F ∈ N is small, then F ⊂ N. So v ∉ F, F ∩ ℓ(x) = ∅ for all x ∈ X, and F misses every x ∈ X ∖ F.

Let Y = X ∩ D. Then |Y| = μ, and Y ⊂ D ⊂ N.

For s ∈ X we define by recursion on ξ decreasing sequences of sets Q^s_ξ and W^s_ξ: Q^s_0 = A ∩ D, W^s_0 = A,

  Q^s_{ξ+1} = {q ∈ Q^s_ξ : q ≈ s with respect to W^s_ξ},
  W^s_{ξ+1} = {x ∈ W^s_ξ : x ≈ q with respect to W^s_ξ, for all q ∈ Q^s_{ξ+1}},

and at limits we take intersections. These sequences are definable from Γ, A, L, D, μ and s, which are elements of N. So for ζ ∈ N the sets Q^s_ζ and W^s_ζ are in N.

*Claim.* There are sets Q_ξ, W_ξ and E_ξ for all ordinals ξ, where the sets E_ξ ⊂ X are increasing in ξ and have size at most μ, such that

(2) Q^s_ξ = Q_ξ and W^s_ξ = W_ξ for all s ∈ X ∖ E_ξ;
(3) v ∈ W_ξ, X ⊂ W_ξ and Y ⊂ Q_ξ;
(4) if ξ = η + 1, then p ≈ p' with respect to W_η for all p, p' ∈ Q_ξ.

*Proof of the claim.* By induction on ξ. We put E_0 = ∅ and for each ξ

(5) E_ξ is the union of sets e(q) of size less than μ, one for each q ∈ Q_0 ∖ Q_ξ.

As |Q_0| ≤ μ, this gives |E_ξ| ≤ μ. At limit steps we take intersections of the Q_ζ and of the W_ζ and the union of the E_ζ, and (2), (3) and (5) are preserved. Suppose that everything is done up to ξ. We first show:

(6) Let p, p' ∈ W_ξ ∩ N, and suppose that p ≈ p' fails with respect to W_ξ. Then there are ζ ≤ ξ and a small F ∈ N, F ⊂ W_ζ ∪ L, with p, p' ∉ F such that p and p' are in different components of Γ[(W_ζ ∪ L) ∖ F].

Choose s ∈ X ∖ E_ξ. For ζ ≤ ξ we have s ∉ E_ζ, so W^s_ζ = W_ζ. Let ζ be the least ordinal such that p ≈ p' fails with respect to W^s_ζ. Then ζ ≤ ξ, and ζ is definable from elements of N. So ζ ∈ N and W_ζ = W^s_ζ ∈ N, and by elementarity a separating set F can be found in N.

*Definition of Q_{ξ+1} and E_{ξ+1}.* Let q ∈ Q_ξ. We keep q in Q_{ξ+1} if q ≈ s with respect to W_ξ for all s ∈ X ∖ E_ξ. Otherwise we drop q. If q is dropped because q ∉ W_ξ, let e(q) = ∅. If q is dropped and q ∈ W_ξ, there is x₀ ∈ X ∖ E_ξ such that q ≈ x₀ fails with respect to W_ξ. We have q ∈ D ⊂ N. Let ζ and F be as in (6) for the pair q, x₀, and put e(q) = X ∩ (F ∪ {q}). This set is small. Let x ∈ X ∖ e(q). By (1) the paths π(x) and π(x₀) avoid F, and they lie in W_ζ ∪ L by (3), since W_ξ ⊂ W_ζ. So x is in the component of x₀ in Γ[(W_ζ ∪ L) ∖ F], and not in that of q. Hence q ≈ x fails with respect to W_ζ, and by monotonicity with respect to W_ξ. So

(7) if q is dropped at this step, then q ≈ s with respect to W_ξ fails for all s ∈ X ∖ e(q).

Let E_{ξ+1} be the union of E_ξ and the sets e(q) for the q dropped at this step, and let W_{ξ+1} be the set of all x ∈ W_ξ with x ≈ q with respect to W_ξ for all q ∈ Q_{ξ+1}. By (7), (2) holds for ξ + 1. As every q is dropped only once, (5) holds.

*Proof of (4) for ξ + 1.* Let p, p' ∈ Q_{ξ+1} and let F ⊂ W_ξ ∪ L be small with p, p' ∉ F. Choose s ∈ X ∖ (E_ξ ∪ F). Then p ≈ s and p' ≈ s with respect to W_ξ. So p and p' are both joined to s in Γ[(W_ξ ∪ L) ∖ F].

*Proof of (3) for ξ + 1.* First let y ∈ Y and s ∈ X ∖ E_ξ. If y ≈ s failed with respect to W_ξ, then by (6) some small F ∈ N would separate y and s in some W_ζ ∪ L with ζ ≤ ξ. But by (1) the paths π(y) and π(s) avoid F, and they connect y and s through v. So y ≈ s, and Y ⊂ Q_{ξ+1}.

Next let q ∈ Q_{ξ+1}. We show v ≈ q with respect to W_ξ. Let F ⊂ W_ξ ∪ L be small with v, q ∉ F. As |Y| = μ, there is y ∈ Y that is missed by F. The path π(y) joins v to y and avoids F, and y is joined to q in Γ[(W_ξ ∪ L) ∖ F], since y ≈ q with respect to W_ξ by (4). So v ∈ W_{ξ+1}.

Finally let x ∈ X and q ∈ Q_{ξ+1}. If x ≈ q failed with respect to W_ξ, let ζ and F ∈ N be as in (6). By (1) the path π(x) avoids F. By monotonicity v ≈ q with respect to W_ζ, and v, q ∉ F. So x is joined to v and v to q in Γ[(W_ζ ∪ L) ∖ F], a contradiction. So X ⊂ W_{ξ+1}. This proves the claim.

*End of the proof.* The sequences are decreasing. So there is an ordinal η with Q_η = Q_{η+1} and W_η = W_{η+1}. Let s ∈ X ∖ E_{η+1}, and let η be chosen least with Q^s_η = Q^s_{η+1} and W^s_η = W^s_{η+1}; this is not larger than the first choice, so (2) still applies to it. Now η is definable from elements of N, so W = W^s_η = W_η is in N. By (3), v ∈ W and X ⊂ W. Let Q = Q_η. Since W_{η+1} = W_η and Q_{η+1} = Q_η, we have Q ⊂ W and x ≈ q with respect to W for all x ∈ W and q ∈ Q. Let F ⊂ W ∪ L be small. As |Q| ≥ |Y| = μ, there is q ∈ Q ∖ F, and every x ∈ W ∖ F is joined to q in Γ[(W ∪ L) ∖ F]. ∎

## 2. Maximal μ-connected sets

Fix the graph G. If 𝒵 is a non-empty family of μ-connected sets whose common intersection has at least μ elements, then the union of 𝒵 is μ-connected: a small set F does not contain the common intersection, and a common element outside F is joined in G[Z ∖ F] to all elements of Z ∖ F, for each Z ∈ 𝒵. It follows that every μ-connected set is contained in exactly one maximal μ-connected set, and that two different maximal μ-connected sets have fewer than μ common elements.

Let 𝒲 be the set of all maximal μ-connected sets with at least μ⁺ elements. We regard V and 𝒲 as disjoint sets.

From now on *model* means a set N ≺ H(θ) with G, μ ∈ N and μ ⊂ N. Then 𝒲 ∈ N. We say that a model N is *rich on* a set T if for every X ⊂ N ∩ T with |X| ≥ μ⁺ there is D ∈ N with |D| ≤ μ and |D ∩ X| ≥ μ. We shall use:

(8) If U, U' ∈ 𝒲 ∩ N are different, then U ∩ U' ⊂ N.

In fact U ∩ U' is an element of N of size less than μ.

**Lemma 6.** Let N be a model that is rich on T.

(i) Let v ∈ V ∖ N and |N_G(v) ∩ N ∩ T| ≥ μ⁺. Then there is U ∈ 𝒲 ∩ N with v ∈ U and N_G(v) ∩ N ⊂ U.

(ii) Let U ∈ 𝒲 and |U ∩ N ∩ T| ≥ μ⁺. Then U ∈ N.

(iii) Let U ∈ 𝒲 ∖ N. Then there are at most μ sets U' ∈ 𝒲 ∩ N ∩ T such that (U ∩ U') ∖ N ≠ ∅.

*Proof.* (i) Apply Lemma 5 to Γ = G, A = V, L = ∅ and X = N_G(v) ∩ N. A suitable D exists because N is rich on T. The set W given by the lemma is μ-connected and has at least μ⁺ elements. It is contained in exactly one U ∈ 𝒲, which is definable from W and G and so is in N.

(ii) Suppose U ∉ N. Let Γ be the graph with vertex set A = V ∪ 𝒲 whose edges are those of G and all pairs {U', x} with x ∈ U' ∈ 𝒲, and let L = ∅. Apply Lemma 5 with the vertex U in the place of v and with X = U ∩ N. We get a set W* ∈ N, μ-connected in Γ, with U ∈ W* and |W*| ≥ μ⁺. Let R be the union of W* ∩ V and of all U' ∈ W* ∩ 𝒲. Then R ∈ N and U ⊂ R ⊂ V. We show that R is μ-connected in G. By the maximality of U this gives R = U, so U ∈ N, a contradiction.

Let U' ∈ W* ∩ 𝒲. The neighbours of U' in Γ[W*] are the elements of U' ∩ W*. If there were fewer than μ of them, their deletion would isolate U' in Γ[W*], although other elements of W* remain. So |U' ∩ W*| ≥ μ. Now let F ⊂ R be small and a, b ∈ R ∖ F. If a ∉ W*, then a ∈ U' for some U' ∈ W* ∩ 𝒲. There is a' ∈ (U' ∩ W*) ∖ F, and a and a' are joined in G[U' ∖ F], as U' is μ-connected. So we may suppose that a ∈ W*, and in the same way b ∈ W*. There is a path from a to b in Γ[W* ∖ F]. If it passes through a vertex U' ∈ 𝒲, the vertices before and after U' are in U' ∖ F, and so they are joined in G[U' ∖ F]. So a and b are joined in G[R ∖ F].

(iii) Suppose that the set X of all these U' has at least μ⁺ elements. For U' ∈ X choose an element ℓ_{U'} of (U ∩ U') ∖ N. If U', U'' ∈ X are different, then ℓ_{U'} ≠ ℓ_{U''} by (8). Let Γ be the bipartite graph with classes A = 𝒲 and L = V in which x ∈ V is adjacent to U' ∈ 𝒲 if x ∈ U'. Apply Lemma 5 with the vertex U in the place of v. We get W* ∈ N with U ∈ W* and X ⊂ W* ⊂ 𝒲 such that for every small F ⊂ V all elements of W* are in the same component of Γ[(W* ∪ V) ∖ F]. Let R be the union of all sets in W*, let F ⊂ R be small and a, b ∈ R ∖ F, say a ∈ U_a ∈ W* and b ∈ U_b ∈ W*. There is a path U_a = U_0, x_1, U_1, x_2, …, x_n, U_n = U_b with U_j ∈ W* and x_j ∈ (U_{j−1} ∩ U_j) ∖ F. As all graphs G[U_j ∖ F] are connected, a and b are joined in G[R ∖ F]. So R is μ-connected. It contains U and a different maximal μ-connected set U' ∈ X, which contradicts the maximality of U. ∎

## 3. Decomposition into blocks

Let S ⊂ V ∪ 𝒲. A *decomposition* of S consists of a partition of S into sets S_i of size at most μ, indexed by a well-ordered set I, and for every i ∈ I a finite set 𝒩_i of pairs (N, T) with the following properties. We write P_i for the union of the S_j with j < i. For all i ∈ I and (N, T) ∈ 𝒩_i:

(D1) N is a model, T ⊂ S, and N is rich on T.

(D2) S_i ∩ N = ∅. Every element of P_i is in N' ∩ T' for some (N', T') ∈ 𝒩_i.

(D3) If U ∈ S ∩ 𝒲 ∩ N and |U ∩ N ∩ T| ≥ μ⁺, then U ∈ P_i.

(D4) If U ∈ S_i ∩ 𝒲 and U' ∈ N ∩ T ∩ 𝒲, then U ∩ U' ∩ N ∩ S ⊂ P_i.

A set of size at most μ has a decomposition with a single block S_i = S and 𝒩_i = ∅.

**Lemma 7.** Let S ⊂ V ∪ 𝒲, let δ be a limit ordinal and let (M_α), α < δ, be an increasing sequence of models that are rich on S, with S ⊂ ⋃ M_α and M_α = ⋃_{β<α} M_β for limit α. Let T_{−1} = S ∩ M_0 and T_α = S ∩ (M_{α+1} ∖ M_α) for α < δ. If every set T_α, −1 ≤ α < δ, has a decomposition, then S has a decomposition.

*Proof.* The sets T_α form a partition of S. Let (S^α_i), i ∈ I_α, and 𝒩^α_i be a decomposition of T_α. The blocks for S are all S^α_i, ordered lexicographically by (α, i). Let 𝒩_{(α,i)} = 𝒩^α_i ∪ {(M_α, S)} for α ≥ 0, and 𝒩_{(−1,i)} = 𝒩^{−1}_i. Write P^α_i for the union of the S^α_j, j < i. Then P_{(α,i)} = (S ∩ M_α) ∪ P^α_i, where S ∩ M_{−1} is read as ∅.

(D1) and (D2) are clear. (D3) for the pair (M_α, S): if U ∈ S ∩ M_α, then U ∈ P_{(α,i)}. (D3) for a pair (N, T) ∈ 𝒩^α_i: let U ∈ S ∩ 𝒲 ∩ N and |U ∩ N ∩ T| ≥ μ⁺. As T ⊂ T_α ⊂ S ∩ M_{α+1} and M_{α+1} is rich on S, Lemma 6 (ii) gives U ∈ M_{α+1}. If α ≥ 0 and U ∈ M_α, then U ∈ P_{(α,i)}. Otherwise U ∈ T_α, and (D3) for the decomposition of T_α gives U ∈ P^α_i.

(D4) for the pair (M_α, S) is clear, since S ∩ M_α ⊂ P_{(α,i)}. For a pair (N, T) ∈ 𝒩^α_i let U ∈ S^α_i ∩ 𝒲, U' ∈ N ∩ T ∩ 𝒲 and x ∈ U ∩ U' ∩ N ∩ S. By (D2) U ∉ N, so U ≠ U'. Both are in T_α ⊂ M_{α+1}, so x ∈ M_{α+1} by (8). If α ≥ 0 and x ∈ M_α, then x ∈ P_{(α,i)}. Otherwise x ∈ T_α, and (D4) for T_α gives x ∈ P^α_i. ∎

**Lemma 8.** Suppose that |S| ≤ μ^{+ω}, or that (a) and (b) of Theorem 2 hold. Then S ⊂ V ∪ 𝒲 has a decomposition.

*Proof.* By induction on λ = |S|. The case λ ≤ μ is done. Let λ > μ and let b : S → λ be a bijection. By Lemma 7 and the induction hypothesis it is enough to find a sequence of models as in Lemma 7 with |T_α| < λ for all α. We note that, by (a),

(9) cf([ν⁺]^μ) ≤ ν⁺ for every cardinal ν ≥ μ, and cf([ν]^μ) ≤ ν if ν > μ and cf(ν) > μ.

Indeed, every subset of ν⁺ of size at most μ is bounded in ν⁺, and in the second case the same is true for ν. So it is enough to take cofinal families for all ordinals β below ν⁺, or below ν, and by (a) they can be chosen of size at most ν⁺, or at most ν. For ν = μ^{+n}, n ≥ 1, the inequality cf([ν]^μ) ≤ ν holds in ZFC, by the same argument and induction on n, beginning with cf([μ]^μ) = 1.

*Case A: λ is regular, and cf([ν]^μ) < λ for all cardinals ν < λ.* In ZFC this includes λ = μ^{+n}, n ≥ 1. Let (M_α), α < λ, be a continuous increasing sequence of models of size less than λ with S, b ∈ M_0, α ⊂ M_α and M_α ∩ λ ∈ λ. Then S ⊂ ⋃ M_α and |T_α| < λ. We show that M_α is rich on S. Let X ⊂ S ∩ M_α with |X| ≥ μ⁺. The order type of b[X] is at least μ⁺. So there is x ∈ X such that the set A of all y ∈ X with b(y) < b(x) has order type μ. We have b(x) ∈ M_α, so M_α contains a family 𝒞 of fewer than λ subsets of b(x) of size at most μ such that each subset of b(x) of size at most μ is contained in one of them. |𝒞| ∈ M_α ∩ λ, and M_α ∩ λ is an ordinal, so 𝒞 ⊂ M_α. Let C ∈ 𝒞 contain b[A], and D = b⁻¹[C]. Then D ∈ M_α, |D| ≤ μ and A ⊂ D ∩ X.

*Case B: λ is singular.* In ZFC this includes λ = μ^{+ω}. Let κ = cf(λ), and let (λ_i), i < κ, be an increasing continuous sequence of cardinals with supremum λ, with λ_0 > μ, λ_0 ≥ κ and cf([λ_i]^μ) ≤ λ_i if i is 0 or a successor ordinal. For λ = μ^{+ω} we can take λ_i = μ^{+(i+1)}; in the other case (9) shows that we can take successor cardinals λ_i for these i. We construct an increasing continuous sequence of models M_i, i < κ, with |M_i| = λ_i and b⁻¹[λ_i] ⊂ M_i. If i = 0 or i = j + 1, let M_i be the union of an increasing sequence of models M^k, k < μ⁺, with |M^k| = λ_i, λ_i ∪ b⁻¹[λ_i] ⊂ M^0, M_j ⊂ M^0 if i = j + 1, and M^k ∈ M^{k+1}. We show for these i:

(10) every Y ⊂ M_i with |Y| ≤ μ is contained in some D ∈ M_i with |D| ≤ μ.

As μ⁺ is regular, Y ⊂ M^k for some k. M^{k+1} contains a family of at most λ_i subsets of M^k of size at most μ such that each subset of M^k of size at most μ is contained in one of them. As λ_i ⊂ M^{k+1}, this family is a subset of M^{k+1}. This proves (10).

All M_i are rich on S, and on every set. For i = 0 and for successors this follows from (10). Let i be a limit and X ⊂ M_i with |X| ≥ μ⁺. If cf(i) ≤ μ, then |X ∩ M_j| ≥ μ⁺ for some successor j < i, and M_j is rich. If cf(i) > μ, then a subset of X of size μ is contained in M_j for some successor j < i, and we use (10) for M_j. Finally |T_i| ≤ λ_{i+1} < λ.

*Case C: the remaining case.* By (a), λ is a successor ν⁺, because a regular limit cardinal belongs to Case A. Furthermore cf([ν]^μ) = ν⁺, because otherwise we would be in Case A again. So ν > μ and, by (9), cf(ν) ≤ μ. So ν is singular and □*_ν holds. Let (𝒞_δ) be a sequence as in the definition of □*_ν, let i_y : y → ν be injective for every y < ν⁺, and let (ν_j), j < cf(ν), be increasing cardinals with supremum ν. Let (M_α), α < λ, be as in Case A, and let these sequences and all elements of ν + 1 be in M_0. We show that M_α is rich on S. Let δ_α = M_α ∩ λ. To simplify the notation we identify S and λ by b. Let X ⊂ M_α ∩ λ = δ_α be a set of size at least μ⁺. We may suppose that its order type is μ⁺. Let δ be its supremum.

We shall find Z ∈ M_α with |Z| < ν and a set A ⊂ X ∩ Z of size μ. This is enough: by (a) cf([Z]^μ) ≤ (|Z| + μ)⁺ < ν, so M_α contains a family of fewer than ν subsets of Z of size at most μ such that every subset of Z of size at most μ is contained in one of them. As ν ⊂ M_α, this family is a subset of M_α, and one of its members contains A.

First let δ < δ_α. Then δ ∈ M_α. As cf(ν) ≤ μ, there is j such that μ⁺ many x ∈ X satisfy i_δ(x) < ν_j. Let Z = {y < δ : i_δ(y) < ν_j}.

Now let δ = δ_α. Then cf(δ) = μ⁺. Let C ∈ 𝒞_δ. The order type of C has cofinality μ⁺ and is at most ν. It is less than ν, because cf(ν) ≤ μ. For x < δ let c(x) be the least element of C greater than x. As before there is j such that the set X' of all x ∈ X with i_{c(x)}(x) < ν_j has size μ⁺. Let A be the set of the first μ elements of X'. As cf(δ) = μ⁺, there is a limit point β < δ of C with A ⊂ β. Then C ∩ β ∈ 𝒞_β. We have 𝒞_β ∈ M_α and |𝒞_β| ≤ ν, so 𝒞_β ⊂ M_α and C ∩ β ∈ M_α. Let

  Z = {y < β : i_{c'(y)}(y) < ν_j}, where c'(y) is the least element of C ∩ β greater than y.

For y < β we have c'(y) = c(y). So Z ∈ M_α, A ⊂ Z, and |Z| ≤ |C| · ν_j < ν. ∎

## 4. The colouring

*Proof of Theorems 1 and 2.* Let G and τ be as in one of the theorems, and λ = |V|. If λ ≤ μ⁺, then χ(G) ≤ μ⁺ ≤ τ. Let λ > μ⁺.

*There is one model of size λ that contains every element of 𝒲, so |𝒲| ≤ λ.* We find a model N of size λ with V ⊂ N that is rich on V. Then U ∈ N for all U ∈ 𝒲 by Lemma 6 (ii). Let V = λ. There is a family 𝒟 of at most λ subsets of λ of size at most μ such that every X ⊂ λ of size at least μ⁺ meets some D ∈ 𝒟 in at least μ points. If cf([λ]^μ) ≤ λ, this is clear. Otherwise λ = μ^{+ω}, or (a) holds and cf(λ) ≤ μ by (9). In both cases λ > μ has cofinality at most μ and is the supremum of at most μ cardinals ρ with cf([ρ]^μ) ≤ ρ, by (9). Take the union of cofinal families for these ρ; every X of size at least μ⁺ has μ⁺ elements in one of these ρ. Now any model N of size λ with λ ∪ {𝒟} ⊂ N contains 𝒟 as a subset and is rich on V.

So S = V ∪ 𝒲 has size λ. By Lemma 8 it has a decomposition (S_i), (𝒩_i), i ∈ I. For s ∈ S let i(s) be the index of the block that contains s.

(11) For v ∈ V the set 𝒰(v) = {U ∈ 𝒲 : v ∈ U and i(U) < i(v)} is finite.

Let i = i(v). By (D2) every U ∈ 𝒰(v) is in N for one of the finitely many pairs (N, T) ∈ 𝒩_i, and v ∉ N. By (8) each N contains at most one U ∈ 𝒲 with v ∈ U.

(12) For U ∈ 𝒲 the set f(U) = {x ∈ U : i(x) ≤ i(U)} has size at most μ.

Let i = i(U). At most μ elements of U are in S_i. If (N, T) ∈ 𝒩_i, then U ∉ N by (D2), so |U ∩ N ∩ T| ≤ μ by Lemma 6 (ii). Now use (D2).

(13) For U ∈ 𝒲 the set 𝒱(U) of all U' ∈ 𝒲, U' ≠ U, with i(U') ≤ i(U) for which there is x ∈ U ∩ U' with i(x) > i(U) has size at most μ.

Let i = i(U). At most μ of these U' are in S_i. The others are in P_i. Let (N, T) ∈ 𝒩_i, U' ∈ 𝒱(U) ∩ N ∩ T, and let x ∈ V be as in the definition of 𝒱(U). As x ∉ P_i, (D4) gives x ∉ N. So (U ∩ U') ∖ N ≠ ∅. By Lemma 6 (iii) there are at most μ such U' for each of the finitely many pairs (N, T).

By (13) there is a function h : 𝒲 → μ⁺ with h(U) ≠ h(U') for all U' ∈ 𝒱(U) and all U ∈ 𝒲: define h block by block, injective on 𝒲 ∩ S_i. We claim

(14) h is injective on 𝒰(v) for every v ∈ V.

Let U, U' ∈ 𝒰(v) be different and i(U') ≤ i(U). Then i(U) < i(v) and v ∈ U ∩ U', so U' ∈ 𝒱(U).

(15) For v ∈ V the set L(v) of all neighbours x of v with i(x) ≤ i(v) and 𝒰(x) ∩ 𝒰(v) = ∅ has size at most μ.

Let i = i(v). At most μ elements of L(v) are in S_i. The others are in P_i. Let (N, T) ∈ 𝒩_i. If |N_G(v) ∩ N ∩ T| ≤ μ, there is nothing to show for this pair. Otherwise, as v ∉ N, Lemma 6 (i) gives U ∈ 𝒲 ∩ N with v ∈ U and N_G(v) ∩ N ⊂ U. So |U ∩ N ∩ T| ≥ μ⁺, and U ∈ P_i by (D3). So U ∈ 𝒰(v). Let x ∈ L(v) ∩ N ∩ T. Then x ∈ U and U ∉ 𝒰(x), so i(x) ≤ i(U) and x ∈ f(U). By (12) there are at most μ such x.

By (15) there is a function g : V → μ⁺ with g(v) ≠ g(x) for all v ∈ V and x ∈ L(v): define g block by block, injective on V ∩ S_i.

By assumption there is for every U ∈ 𝒲 a proper colouring c_U : U → τ of G[U]. For v ∈ V let

  e(v) = {(h(U), c_U(v)) : U ∈ 𝒰(v)}, and colour v by (g(v), e(v)).

By (11), e(v) is a finite subset of μ⁺ × τ. So there are at most τ colours. The colouring is proper: let v and x be adjacent and i(x) ≤ i(v). If x ∈ L(v), then g(v) ≠ g(x). Otherwise there is U ∈ 𝒰(x) ∩ 𝒰(v). Then c_U(v) ≠ c_U(x). Suppose that e(v) = e(x). Then (h(U), c_U(v)) ∈ e(x), so there is U' ∈ 𝒰(x) with h(U') = h(U) and c_{U'}(x) = c_U(v). By (14) U' = U, so c_U(x) = c_U(v), a contradiction. ∎

## 5. What is not proved

- In ZFC alone nothing is proved for graphs with more than μ^{+ω} vertices. Whether Corollary 4 holds in ZFC for graphs of all sizes is left open here. The first case that is not covered is a graph with ℵ_{ω+1} vertices. For complete bipartite subgraphs the bound ℵ_ω is essential even under GCH: it is consistent, relative to a supercompact cardinal, that GCH holds and some graph with ℵ_{ω+1} vertices and chromatic number ℵ₂ contains no complete bipartite graph with classes of size ℵ₀ and ℵ₂ (Hajnal, Juhász and Shelah, cited from [SS, Corollary 9.2]). We do not know whether that graph has infinitely connected subgraphs of chromatic number ℵ₂.
- Nothing is said about graphs of chromatic number exactly μ⁺; there the examples of [HHKK] and [H] apply (they have 2^μ vertices).
- The theorem gives a μ-connected subgraph of large chromatic number, not a particular subgraph. Under GCH, graphs with fewer than μ^{+ω} vertices even contain a complete bipartite graph with classes of size μ and μ⁺ (Remark (3)). ZFC does not prove this. For example, add ℵ₂ Cohen reals in the form of a generic function c from the pairs of elements of ω₂ to {0, 1}, with finite conditions, and join α and β if c({α, β}) = 1. This graph has ℵ₂ vertices and chromatic number ℵ₂, and it contains no complete bipartite graph with classes A and B of size ℵ₀ and ℵ₁. *Proof.* (i) Let A be countable and infinite. Then A belongs to the extension by the restriction of c to some countable set P of pairs, P in the ground model. If β is in no pair of P, the values c({α, β}), α ∈ A, are generic over that extension, so one of them is 0. So only countably many β are joined to all elements of A. (ii) Suppose that a condition p forces that the set I is independent and uncountable. Take conditions p_ξ ≤ p and different β_ξ, ξ < ω₁, such that p_ξ forces β_ξ ∈ I. By a Δ-system argument we may suppose that the p_ξ are pairwise compatible, and there are ξ ≠ η such that β_η occurs in no pair of the domain of p_ξ and β_ξ in none of the domain of p_η. Then p_ξ ∪ p_η can be extended by the value 1 at {β_ξ, β_η}, a contradiction. So independent sets are countable, and the chromatic number is ℵ₂. ∎
- If χ(G) is a limit cardinal, the theorem gives μ-connected subgraphs whose chromatic numbers have supremum χ(G), if χ(G) > μ⁺. It does not give one of chromatic number χ(G).

## 6. Sources

- [K] P. Komjáth, On the connectivity of infinite graphs, Acta Math. Hungar. 154 (2018), 215–222, doi 10.1007/s10474-017-0752-0. Only the abstract was available to me.
- [HHKK] W. Howe, G. Huffman, J. Kohlmeyer, L. Kruer, a counterexample to Erdős Problem 1068, November 2026, https://github.com/Ghuffy1/erdos1068-jsp-submission (text and Lean proof). Text read.
- [H] A. Henriksson, Independent separators at successor chromatic numbers, 8 December 2026, Zenodo record with the title "1068", https://doi.org/10.5281/zenodo.24971330 (described there as an AI-generated draft that requires further verification). Read, proof followed.
- [S] D. T. Soukup, Trees, ladders and graphs, J. Combin. Theory Ser. B 115 (2015), 96–116; arXiv:1409.2922. Introduction read. It gives the history of the problem, including Komjáth's papers of 1986 (every uncountably chromatic graph contains, for each finite n, an n-connected uncountably chromatic subgraph), 1988 and 2013 (consistent counterexamples; under PFA the answer to 1067 is yes for graphs of size ℵ₁).
- [BP] N. Bowler, M. Pitz, A note on uncountably chromatic graphs, Electron. J. Combin. 32 (2025), P1.23; arXiv:2402.05984. Read.
- [SS] D. T. Soukup, L. Soukup, Infinite combinatorics plain and simple, J. Symb. Logic 83 (2018); arXiv:1705.06195. Sections 7 to 9 and the statement of Theorem 14.2 read. (They note that a stronger form of their Theorem 9.1 under GCH and a square principle is in P. Komjáth, The colouring number, Proc. London Math. Soc. 54 (1987), 1–14, which I have not opened.)
- [EH] P. Erdős, A. Hajnal, On chromatic number of graphs and set-systems, Acta Math. Acad. Sci. Hungar. 17 (1966), 61–99. Theorem 5.5 was read only in the summary of the wiki plasma-ai/erdos.
- [FS] S. Fuchino, L. Soukup, More set-theory around the weak Freese-Nation property, Fund. Math. 154 (1997), 159–176; arXiv:math/9605208. Only the abstract read.
- A. Hajnal, I. Juhász, S. Shelah, Splitting strongly almost disjoint families, Trans. Amer. Math. Soc. 295 (1986), 369–387. Not opened; cited from [SS].
- rjwalters/lean-genius, https://github.com/rjwalters/lean-genius, folder research/problems/erdos-1067-oq-03. Read; it contains the question, no result.
- P. Komjáth, Connectivity and chromatic number of infinite graphs, Israel J. Math. 56 (1986), 257–266. Not opened; cited as in [SS] and [S].
- C. Thomassen, Infinitely connected subgraphs in graphs of uncountable chromatic number, Combinatorica 37 (2017), 785–793: the version for edge-connectivity has a positive answer already for ℵ₁. Not opened; cited from the report on Problem 1068 at https://erdosproblemaday.com/report/1068.
- [J1] K. Devlin, R. Jensen, Marginalia to a theorem of Silver, Lecture Notes in Math. 499 (1975): the covering theorem. [J2] R. Jensen, The fine structure of the constructible hierarchy, Ann. Math. Logic 4 (1972): □ in L. Standard; not opened.
- P. Erdős, A. Hajnal, Chromatic number of finite and infinite graphs and hypergraphs, Discrete Math. 53 (1985). Not opened.

The proof was written by Claude Opus 5.6 and has not been checked by a mathematician.
