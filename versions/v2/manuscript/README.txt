A width and depth law for the deep linear intrinsic dimension predicted by Araya, Kutyniok, Li, Maly and Singh

Haobo Ma, ChronoAI Pte Ltd, Singapore
Wenlin Zhang, National University of Singapore and ChronoAI Pte Ltd, Singapore
Creative Commons Attribution 4.0 International (CC BY 4.0)

For nonzero targets and hidden widths at least D, the Gaussian affine-intersection dimension is D at even depth and one plus the narrowest odd-indexed hidden width at odd depth. The latter quantity remains a lower bound for arbitrary positive widths at odd depth. This gives 31, 20 and 31 for the three architectures of Araya et al., Figure 3, under the nonzero-target hypothesis.

The posing passage is in arXiv:2610.39674v1, Section 4.1, p. 23,
immediately after Proposition 19. Depth counts the hidden weight
matrices and excludes the output vector.

Run tectonic note.tex with Tectonic 0.17.0 or run pdflatex note.tex
twice. The bibliography is included. Run python3 verify.py using
Python 3.9 or later with assertions enabled. The JSON gives the
discriminants on the 81-point rational grid and integer matrix
product checks for zero, consecutive, alternating and coordinate
vectors in five architectures. All calculations are exact.

Theorem 1 and both corollaries have written proofs. The Lean declaration
result refutes the universal prediction using wa = 1, excluding
dimensions zero and one. Its source is
https://github.com/the-omega-institute/trureturing/blob/519026826d4cb75ff4a59e8e77cb46afce22a42a/D5/S3/QuadraticForms/DeepLinearIntrinsicDimensionRefutation.lean
