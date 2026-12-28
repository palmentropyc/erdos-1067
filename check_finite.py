"""Finite tests of the combinatorial steps of PROOF.md (standard library only).

A set W of vertices is called k-connected here if |W| > k and G[W - F] is
connected for every F with fewer than k elements.  This replaces the infinite
cardinal mu by a finite number k.  The tests concern

 1. unions of k-connected sets with at least k common vertices (section 2),
 2. the set R in the proof of Lemma 6 (ii),
 3. the set R in the proof of Lemma 6 (iii),
 4. the colouring (g, e) of section 4.

They say nothing about elementary submodels or infinite cardinals, and they are
not evidence for the theorems.
"""
import itertools
import random
import sys


def connected(vertices, adj):
    vertices = set(vertices)
    if not vertices:
        return True
    start = next(iter(vertices))
    seen, stack = {start}, [start]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y in vertices and y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == len(vertices)


def k_connected(W, adj, k):
    W = frozenset(W)
    if len(W) <= k:
        return False
    return all(connected(W - set(F), adj)
               for r in range(k) for F in itertools.combinations(sorted(W, key=str), r))


def random_graph(n, p, rng):
    adj = {v: set() for v in range(n)}
    for a, b in itertools.combinations(range(n), 2):
        if rng.random() < p:
            adj[a].add(b)
            adj[b].add(a)
    return adj


def k_connected_sets(adj, k):
    vs = sorted(adj)
    return [frozenset(W) for r in range(k + 1, len(vs) + 1)
            for W in itertools.combinations(vs, r) if k_connected(W, adj, k)]


def fail(text):
    print("FAILED:", text)
    sys.exit(1)


def test_unions(rng):
    print("1. unions of k-connected sets")
    for k, n, p, rounds in ((2, 7, 0.45, 60), (3, 7, 0.6, 400)):
        good = few = broken = 0
        example = None
        for _ in range(rounds):
            adj = random_graph(n, p, rng)
            sets = k_connected_sets(adj, k)
            for A, B in itertools.combinations(sets, 2):
                if len(A & B) >= k:
                    good += 1
                    if not k_connected(A | B, adj, k):
                        fail("union with at least k common vertices")
                elif len(A & B) == k - 1:
                    few += 1
                    if not k_connected(A | B, adj, k):
                        broken += 1
                        example = example or (sorted(A), sorted(B))
        print(f"   k={k}: {good} pairs with at least k common vertices, all unions k-connected")
        print(f"   control: {broken} of {few} pairs with k-1 common vertices have a union"
              f" that is not k-connected, for example {example}")
        if not good or not broken:
            fail("test 1 is empty")


def incidence(adj, family, with_g):
    """Graph on the vertices of G and the members of the family."""
    out = {v: (set(adj[v]) if with_g else set()) for v in adj}
    for j, U in enumerate(family):
        name = ("U", j)
        out[name] = set(U)
        for x in U:
            out[x].add(name)
    return out


def test_R(rng):
    print("2. the set R of Lemma 6 (ii)")
    used = weak = control = 0
    example = None
    for _ in range(3000):
        k, n = 2, 7
        adj = random_graph(n, 0.35, rng)
        sets = [W for W in k_connected_sets(adj, k) if len(W) <= 5]
        if len(sets) < 2:
            continue
        family = rng.sample(sets, 2)
        inc = incidence(adj, family, True)
        W = set(x for x in range(n) if rng.random() < 0.6) | {("U", 0), ("U", 1)}
        R = {x for x in W if isinstance(x, int)} | set(family[0]) | set(family[1])
        if k_connected(W, inc, k):
            used += 1
            if not k_connected(R, adj, k):
                fail("R in (ii)")
        elif connected(W, inc):
            weak += 1
            if not k_connected(R, adj, k):
                control += 1
                example = example or (sorted(W, key=str), [sorted(U) for U in family])
    print(f"   {used} cases, R is k-connected in all of them")
    print(f"   control: {weak} sets W* that are connected but not k-connected, for {control} of them"
          f" R is not k-connected, for example W* and the two members {example}")
    if not used or not control:
        fail("test 2 is empty")

    print("3. the set R of Lemma 6 (iii)")
    used = control = 0
    example = None
    for _ in range(3000):
        k, n = 2, 8
        adj = random_graph(n, 0.35, rng)
        sets = [W for W in k_connected_sets(adj, k) if len(W) <= 5]
        if len(sets) < 3:
            continue
        family = rng.sample(sets, 3)
        R = frozenset().union(*family)
        inc = incidence(adj, family, False)
        names = {("U", j) for j in range(3)}

        def linked(F):
            """All members of the family in one component after deleting F."""
            seen, stack = {("U", 0)}, [("U", 0)]
            while stack:
                x = stack.pop()
                for y in inc[x]:
                    if y not in seen and y not in F:
                        seen.add(y)
                        stack.append(y)
            return names <= seen

        if all(linked(set(F)) for r in range(k) for F in itertools.combinations(range(n), r)):
            used += 1
            if not k_connected(R, adj, k):
                fail("R in (iii)")
        elif linked(set()) and not k_connected(R, adj, k):
            control += 1
            example = example or [sorted(U) for U in family]
    print(f"   {used} cases, R is k-connected in all of them")
    print(f"   control: {control} families that are linked, but not after the deletion of one vertex,"
          f" and R is not 2-connected, for example {example}")
    if not used or not control:
        fail("test 3 is empty")


def greedy(items, avoid):
    value = {}
    for a in items:
        taken = {value[b] for b in avoid[a] if b in value}
        c = 0
        while c in taken:
            c += 1
        value[a] = c
    return value


def proper_colouring(adj, order):
    value = {}
    for v in order:
        taken = {value[w] for w in adj[v] if w in value}
        c = 0
        while c in taken:
            c += 1
        value[v] = c
    return value


def test_colouring(rng):
    print("4. the colouring (g, e) of section 4")
    edges = heavy = 0
    bad_h = bad_e = 0
    ex_h = ex_e = None
    for _ in range(400):
        n, m = 14, 6
        adj = random_graph(n, 0.4, rng)
        family = [frozenset(rng.sample(range(n), rng.randint(4, 8))) for _ in range(m)]
        points = [("v", v) for v in range(n)] + [("U", j) for j in range(m)]
        block = {s: rng.randrange(8) for s in points}
        iv = {v: block["v", v] for v in range(n)}
        iu = {j: block["U", j] for j in range(m)}
        earlier = {v: {j for j in range(m) if v in family[j] and iu[j] < iv[v]} for v in range(n)}
        clash = {j: {l for l in range(m) if l != j and iu[l] <= iu[j]
                     and any(iv[x] > iu[j] for x in family[j] & family[l])} for j in range(m)}
        same_u = {j: clash[j] | {l for l in range(m) if l != j and iu[l] == iu[j]} for j in range(m)}
        h = greedy(sorted(range(m), key=lambda j: iu[j]), same_u)
        light = {v: {x for x in adj[v] if iv[x] <= iv[v] and not earlier[x] & earlier[v]} for v in range(n)}
        same_v = {v: light[v] | {x for x in range(n) if x != v and iv[x] == iv[v]} for v in range(n)}
        g = greedy(sorted(range(n), key=lambda v: iv[v]), same_v)
        c = []
        for U in family:
            order = sorted(U)
            rng.shuffle(order)
            c.append(proper_colouring({v: adj[v] & U for v in U}, order))
        for v in range(n):
            if len({h[j] for j in earlier[v]}) != len(earlier[v]):
                fail("h is not injective on the set of earlier members at v")
        e = {v: frozenset((h[j], c[j][v]) for j in earlier[v]) for v in range(n)}
        e0 = {v: frozenset((0, c[j][v]) for j in earlier[v]) for v in range(n)}
        for v in range(n):
            for x in adj[v]:
                if x < v:
                    edges += 1
                    heavy += bool(earlier[x] & earlier[v])
                    if (g[v], e[v]) == (g[x], e[x]):
                        fail("the colouring is not proper")
                    if (g[v], e0[v]) == (g[x], e0[x]):
                        bad_h += 1
                        ex_h = ex_h or (x, v)
                    if g[v] == g[x]:
                        bad_e += 1
                        ex_e = ex_e or (x, v)
    print(f"   {edges} edges, {heavy} of them inside a member earlier than both ends: always proper")
    print(f"   control: with h constant {bad_h} edges are monochromatic, first {ex_h}")
    print(f"   control: with g alone {bad_e} edges are monochromatic, first {ex_e}")
    if not bad_h or not bad_e:
        fail("a control of test 4 shows nothing")


def main():
    rng = random.Random(1068)
    test_unions(rng)
    test_R(rng)
    test_colouring(rng)
    print("all tests passed")


if __name__ == "__main__":
    main()
