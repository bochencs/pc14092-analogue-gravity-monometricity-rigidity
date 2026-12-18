import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Data.Matrix.Block
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Charpoly.Coeff
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Rigidity of the centered block companion by its second and fourth traces. -/
namespace ConeRigidity

open Matrix
variable {ι : Type} [Fintype ι] [DecidableEq ι]

abbrev Mat (ι : Type) := Matrix ι ι ℝ

def companion (V S : Mat ι) : Mat (ι ⊕ ι) := fromBlocks V 1 S V

omit [DecidableEq ι] in
lemma blockTrace (A B C D : Mat ι) :
    trace (fromBlocks A B C D) = trace A + trace D := by
  simp [trace, Fintype.sum_sum_type]

lemma secondTrace (V S : Mat ι) :
    trace (companion V S ^ 2) = 2 * trace (V * V + S) := by
  rw [sq, companion, fromBlocks_multiply, blockTrace, one_mul, mul_one,
      add_comm S, two_mul]

lemma fourthTrace (V S : Mat ι) :
    trace (companion V S ^ 4) =
      2 * trace ((V * V + S) * (V * V + S)) + 8 * trace (V * V * S) := by
  rw [show (4 : ℕ) = 2 * 2 from rfl, pow_mul, sq, sq, companion,
    fromBlocks_multiply, one_mul, mul_one, mul_one, one_mul, add_comm S,
    fromBlocks_multiply, blockTrace, trace_add, trace_add, trace_mul_comm (S * V + V * S)]
  rw [add_mul V V, mul_add V, trace_add, trace_add, trace_mul_cycle' V S V,
    ← Matrix.mul_assoc V V S]
  ring

lemma centeredTrace (V S : Mat ι) (a : ℝ) :
    trace (companion V S ^ 4) - 2 * a * trace (companion V S ^ 2) +
    2 * (Fintype.card ι : ℝ) * a ^ 2 =
    2 * trace ((V * V + S - a • (1 : Mat ι)) ^ 2) + 8 * trace (V * V * S) := by
  rw [fourthTrace, secondTrace, sq (V * V + S - _), sub_mul, mul_sub, mul_sub]
  simp only [Matrix.mul_smul, Matrix.smul_mul, mul_one, one_mul, trace_sub,
    trace_smul, trace_one, smul_eq_mul]
  ring

lemma squareTrace (K : Mat ι) (a : ℝ) :
    trace ((K ^ 2 - a • (1 : Mat ι)) ^ 2) =
    trace (K ^ 4) - 2 * a * trace (K ^ 2) + (Fintype.card ι : ℝ) * a ^ 2 := by
  rw [sq (K ^ 2 - _), sub_mul, mul_sub, mul_sub, ← pow_add]
  simp only [Matrix.mul_smul, Matrix.smul_mul, mul_one, one_mul, trace_sub,
    trace_smul, trace_one, smul_eq_mul]
  ring

open Polynomial

lemma vanishingTrace (K : Mat ι) (a : ℝ) (m : ℕ)
    (h : K.charpoly = (X ^ 2 - C a) ^ m) :
    trace ((K ^ 2 - a • (1 : Mat ι)) ^ 2) = 0 := by
  have hc := aeval_self_charpoly K
  rw [h, map_pow, map_sub, map_pow, aeval_X, aeval_C, Algebra.algebraMap_eq_smul_one] at hc
  have hn : IsNilpotent (K ^ 2 - a • (1 : Mat ι)) := ⟨m, hc⟩
  exact (Matrix.isNilpotent_trace_of_isNilpotent (hn.pow_of_pos (by decide : (2 : ℕ) ≠ 0))).eq_zero

lemma symmetricTrace (A : Mat ι) (hs : ∀ i j, A i j = A j i) :
    trace (A ^ 2) = ∑ i, ∑ j, A i j ^ 2 := by
  rw [sq, trace]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [diag_apply, Matrix.mul_apply]
  exact Finset.sum_congr rfl fun j _ => by rw [hs j i, sq]

lemma directionalRigidity (v : ι → ℝ) (S : Mat ι) (a : ℝ) (m : ℕ)
    (hs : ∀ i j, S i j = S j i) (hp : ∀ i, 0 < S i i)
    (h : (companion (diagonal v) S).charpoly = (X ^ 2 - C a) ^ m) :
    (∀ i, v i = 0) ∧ S = a • (1 : Mat ι) := by
  have hz := vanishingTrace _ _ _ h
  rw [squareTrace, Fintype.card_sum, Nat.cast_add,
      show ((Fintype.card ι : ℝ) + Fintype.card ι) * a ^ 2 =
        2 * (Fintype.card ι : ℝ) * a ^ 2 by ring, centeredTrace] at hz
  let A := diagonal v * diagonal v + S - a • (1 : Mat ι)
  have ha : ∀ i j, A i j = A j i := by
    intro i j
    by_cases hij : i = j
    · rw [hij]
    · simp [A, diagonal_mul_diagonal, hij,
        Ne.symm hij, hs i j]
  have ht : trace (diagonal v * diagonal v * S) = ∑ i, v i ^ 2 * S i i := by
    simp only [diagonal_mul_diagonal, trace, diag_apply, diagonal_mul, sq]
  rw [symmetricTrace A ha, ht] at hz
  have hu : ∀ i ∈ Finset.univ, 0 ≤ ∑ j, A i j ^ 2 :=
    fun i _ => Finset.sum_nonneg (fun j _ => sq_nonneg _)
  have hw : ∀ i ∈ Finset.univ, 0 ≤ v i ^ 2 * S i i :=
    fun i _ => mul_nonneg (sq_nonneg _) (hp i).le
  have h1 : ∑ i, ∑ j, A i j ^ 2 = 0 := by
    linarith only [hz, Finset.sum_nonneg hu, Finset.sum_nonneg hw]
  have h2 : ∑ i, v i ^ 2 * S i i = 0 := by
    linarith only [hz, h1]
  have hv : ∀ i, v i = 0 := by
    intro i
    have hi := (Finset.sum_eq_zero_iff_of_nonneg hw).mp h2 i (Finset.mem_univ _)
    exact sq_eq_zero_iff.mp ((mul_eq_zero.mp hi).resolve_right (hp i).ne')
  have hzA : A = 0 := by
    ext i j
    have hi := (Finset.sum_eq_zero_iff_of_nonneg hu).mp h1 i (Finset.mem_univ _)
    exact sq_eq_zero_iff.mp ((Finset.sum_eq_zero_iff_of_nonneg
      (fun k _ => sq_nonneg (A i k))).mp hi j (Finset.mem_univ _))
  refine ⟨hv, ?_⟩
  simpa [A, funext hv] using sub_eq_zero.mp hzA

#print axioms ConeRigidity.blockTrace
#print axioms ConeRigidity.secondTrace
#print axioms ConeRigidity.fourthTrace
#print axioms ConeRigidity.centeredTrace
#print axioms ConeRigidity.squareTrace
#print axioms ConeRigidity.vanishingTrace
#print axioms ConeRigidity.symmetricTrace
#print axioms ConeRigidity.directionalRigidity

end ConeRigidity
