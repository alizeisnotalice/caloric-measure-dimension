module
public import Mathlib.Analysis.SpecialFunctions.Exponential
public import Mathlib.Tactic

/-! Scalar determinant and tangent estimates from the time-regular argument. -/

@[expose] public section

namespace Caloric

open scoped BigOperators

/-- After removing the smallest Jacobian factor, use the exponential bound
on the remaining nonnegative factors, whose deviations from one are x. -/
theorem jacobian_factor_envelope {ι : Type*} (s : Finset ι) (x : ι → ℝ) (r f : ℝ)
    (hr : r ≤ 1) (hx : ∀ i ∈ s, 0 ≤ 1 + x i)
    (hs : ∑ i ∈ s, x i = r - f) :
    (1 - r) * (∏ i ∈ s, (1 + x i)) ≤ (1 - r) * Real.exp (r - f) := by
  apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr hr)
  rw [← hs, Real.exp_sum]
  exact Finset.prod_le_prod₀ hx (fun i _ => by simpa [add_comm] using Real.add_one_le_exp (x i))

/-- The tangent lower bound for the evaluated aperture functional in Theorem 4. -/
theorem aperture_tangent (L lam u : ℝ) (hL : 0 < L) :
    (Real.exp u - 1) * lam + (1 - u) * Real.exp u * L ≤
      L * Real.exp (lam / L) - lam := by
  have h := Real.add_one_le_exp (lam / L - u)
  have hh := mul_le_mul_of_nonneg_left h (show 0 ≤ L * Real.exp u by positivity)
  have hmul : L * Real.exp u * Real.exp (lam / L - u) = L * Real.exp (lam / L) := by
    rw [mul_assoc, ← Real.exp_add, show u + (lam / L - u) = lam / L by ring]
  rw [hmul] at hh
  have hlin : L * Real.exp u * (lam / L - u + 1) =
      (Real.exp u - 1) * lam + (1 - u) * Real.exp u * L + lam := by
    field_simp [hL.ne']; ring
  have hmain : L * Real.exp u * (lam / L - u + 1) ≤ L * Real.exp (lam / L) := by
    simpa only [add_comm (lam / L - u) 1] using hh
  rw [hlin] at hmain
  linarith

end Caloric

#print axioms Caloric.jacobian_factor_envelope
#print axioms Caloric.aperture_tangent
