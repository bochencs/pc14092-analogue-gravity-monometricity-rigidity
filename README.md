# PC-14092: Mono-Metricity Rigidity and Microscopic Tuning Bounds for Coupled Condensate Hydrodynamics

Complete resolution of **PC-14092** (*Natural emergence of a shared metric for distinct analogue excitations*) via the broad-class negative alternative for multi-component Bose–Einstein condensates with local number-conserving one- and two-body interactions and coherent couplings.

## Main Result (`PROOF.md`)

For arbitrary $N \ge 2$ coupled potential flows in $d \ge 1$ spatial dimensions with positive densities $n_i$, positive-definite inverse mass tensors $A_i$, and positive-definite effective density Hessian $H = G + W_{nn}$ (dispersionless ideal hydrodynamic limit, excluding entrainment and density-gradient quantum pressure):

1. **Fourth-Order Trace Rigidity Theorem (§§1–2, `PC14092.lean`):** If the full eikonal Fresnel polynomial $F(\omega, k) = \det(T^2 - S)$ is an exact $N$-th power of a single Lorentzian quadratic form—without assuming distinct roots or diagonalizability—then a fourth-order companion trace collapses to a sum of nonnegative squares, forcing: (i) all background velocities coincide ($u_i = u$), (ii) all off-diagonal effective density stiffnesses vanish ($H_{ij} = 0$ for $i \ne j$), and (iii) all density-weighted inverse-mass stiffness tensors agree ($H_{ii} n_i A_i = C$).
2. **Open-Density Obstruction & Microscopic Tuning Codimension (§3):** Under arbitrary local number-conserving one- and two-body interactions (including complex one-body, pair, and density-assisted conversions), exact mono-metricity fails on every open set of densities even if couplings are tuned. At a fixed background the admissible bare contact matrices have codimension $N(N+1)/2 - 1$ whenever nonempty; for a connected graph of free complex coherent couplings, the exceptional set remains measure zero even after projecting over homogeneous rest equilibria.
3. **Stable Tuned Realization of Inequivalent Branches (§4):** Exhibits an explicit locally quadratically stable tuned point carrying both an ungapped and a gapped branch sharing the exact same leading Lorentzian cone ($\omega^2 = 2|k|^2$ and $2|k|^2 + 6\lambda$), confirming non-emptiness while proving that arbitrary-background or untuned emergence is impossible in this class.

## Contents

- `PROOF.md`: Complete, self-contained proof.
- `PC14092.lean`: Lean 4.35.0 / Mathlib v4.35.0 companion formalizing 8 core algebraic and companion-matrix rigidity lemmas with `-DwarningAsError=true`, zero `sorry`, and standard axioms `[propext, Classical.choice, Quot.sound]` only.
- `verify_pc14092.py`: Standard-library offline verifier checking 369 exact grid cases, 160 stress cases for $2..9$ species, 50 weighted trees, and controls for anisotropy, signs, gaps, and density dependence.
- `outputs/verification_output.txt`: Recorded verification transcript.
- `trace/session_trace.jsonl` & `AI_TRAJECTORY.md`: Redacted chronological UTC session trajectory.
- `SHA256SUMS.txt`: File integrity manifest.

## Reproducibility

```sh
sh check_lean.sh
python3 -I -B verify_pc14092.py
shasum -a 256 -c SHA256SUMS.txt
```
