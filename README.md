# A width and depth law for the deep linear intrinsic dimension predicted by Araya, Kutyniok, Li, Maly and Singh

**Authors:** Haobo Ma, Wenlin Zhang

We refute the width-independent prediction of Araya, Kutyniok, Li, Maly and Singh (arXiv:2610.39674v1, Section 4.1, p. 23, after Proposition 19) by constructing affine planes that miss a deep linear fiber with positive probability. For a nonzero target and hidden widths at least the input dimension D, the intrinsic dimension is D at even depth and one more than the smallest odd-indexed hidden width at odd depth. The upper bound comes from an odd map on a sphere, applied at a suitable layer of the matrix product.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25554611](https://doi.org/10.5281/zenodo.25554611)
- Concept DOI: [https://doi.org/10.5281/zenodo.25554610](https://doi.org/10.5281/zenodo.25554610)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [araya-kutyniok-li-maly-singh-intrinsic-dimension](https://mathesis-omega-research.apps.chrono-ai.fun/papers/araya-kutyniok-li-maly-singh-intrinsic-dimension?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A width and depth law for the deep linear intrinsic dimension predicted by Araya, Kutyniok, Li, Maly and Singh. Mathesis, version 2. https://doi.org/10.5281/zenodo.25554611

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/519026826d4cb75ff4a59e8e77cb46afce22a42a/D5/S3/QuadraticForms/DeepLinearIntrinsicDimensionRefutation.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/519026826d4cb75ff4a59e8e77cb46afce22a42a/D5/S3/QuadraticForms/DeepLinearIntrinsicDimensionRefutation.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/519026826d4cb75ff4a59e8e77cb46afce22a42a/D5/S3/QuadraticForms/DeepLinearIntrinsicDimensionRefutation.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
