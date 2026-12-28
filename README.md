# Erdős Problem 1067 when the chromatic number is at least ℵ₂

Problem 1067 (Erdős and Hajnal) asks whether every graph of chromatic number ℵ₁ contains an infinitely connected subgraph of chromatic number ℵ₁. D. Soukup answered no in ZFC in 2015. For chromatic number greater than μ⁺, where μ is a regular infinite cardinal, P. Komjáth proved a positive theorem on μ-connected subgraphs in 2018, under GCH and square principles.

Added here:

- in ZFC, every graph with at most ℵ_ω vertices and chromatic number at least ℵ₂ contains an infinitely connected subgraph of chromatic number at least ℵ₂; the same for μ-connected subgraphs, chromatic number greater than μ⁺ and at most μ^{+ω} vertices, for every infinite cardinal μ;
- for graphs of any size the same under hypotheses that are weaker than GCH and □, and that hold if 0^# does not exist;
- as a corollary on Problem 1068 (countable infinitely connected subgraphs; for chromatic number ℵ₁ the answer is no, Howe, Huffman, Kohlmeyer and Kruer 2026): in ZFC every graph with at most ℵ_ω vertices and chromatic number at least ℵ₂ contains a countable infinitely connected subgraph. Two cases of this were known, see `PROOF.md`.

Files:

- `PROOF.md`: statements, proofs, relation to earlier work, sources.
- `body.md`: short version.
- `NOTES.md`: searches for prior work and weak points.
- `check_finite.py`: tests of finite analogues of four auxiliary steps, each with a control. The main lemma is not tested. Standard library only.
- `run_all.sh`: runs the tests and writes to `logs/`. `PYTHON=...` selects the interpreter.

## Use of AI

Claude Opus 5.6 (Claude Code) wrote proof, code and text at the request of Daniel Seijo. No human mathematician has checked it. There is no Lean formalisation.
