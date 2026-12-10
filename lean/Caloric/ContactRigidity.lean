module
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Prod
public import Mathlib.Analysis.InnerProductSpace.Calculus
public import Mathlib.Tactic

/-! Theorem 3: rigidity of the scalar time shift in the normalized first-jet contact ansatz. -/

set_option backward.isDefEq.respectTransparency false

@[expose] public section

namespace Caloric

open Set
open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The open contact-jet coordinate after subtracting the quadratic cost. -/
noncomputable def contactHeight (a : ℝ) (z : ℝ × E) : ℝ :=
  z.1 - ⟪z.2, z.2⟫_ℝ / (2 * a)

/-- The trace coefficient and spatial cancellation, expressed as evaluations
of the actual Fréchet derivative of the time shift. -/
def ContactConditions (a : ℝ) (B : ℝ × E → ℝ) : Prop :=
  ∀ z, 0 < contactHeight a z →
    ∃ D : (ℝ × E) →L[ℝ] ℝ,
      HasFDerivAt B D z ∧
      D (1, 0) = 1 / a ∧
      ∀ h : E, D (⟪z.2, h⟫_ℝ / a, h) = 0

/-- The normalized ansatz uniquely forces the contact shift of Theorem 3.
No dimension cap is imposed on the real inner-product space. -/
theorem normalized_contact_shift_unique (a : ℝ) (B : ℝ × E → ℝ)
    (hB : ContactConditions a B) (h0 : B (0, 0) = 0)
    (hc : ContinuousAt B (0, 0)) (z : ℝ × E) (hz : 0 < contactHeight a z) :
    B z = contactHeight a z / a := by
  let w := contactHeight a z
  let p := z.2
  let Q := ⟪p, p⟫_ℝ
  let k : ℝ → ℝ × E := fun t => (w + t ^ 2 * (Q / (2 * a)), t • p)
  have hw : 0 < w := hz
  have hkheight (t : ℝ) : contactHeight a (k t) = w := by
    dsimp [contactHeight, k, Q]
    rw [real_inner_smul_left, real_inner_smul_right]
    rw [show t ^ 2 * (⟪p, p⟫_ℝ / (2 * a)) =
      (t * (t * ⟪p, p⟫_ℝ)) / (2 * a) by ring]
    ring
  have hk (t : ℝ) : HasDerivAt k (⟪(k t).2, p⟫_ℝ / a, p) t := by
    have ht := (((hasDerivAt_id t).pow 2).mul_const (Q / (2 * a))).const_add w
    have hp := (hasDerivAt_id t).smul_const p
    convert ht.prodMk hp using 1
    congr 1
    · simp [k, Q, real_inner_smul_left]
      ring
  have hd (t : ℝ) : HasDerivAt (fun s => B (k s)) 0 t := by
    obtain ⟨D, hD, _, hs⟩ := hB (k t) (by rw [hkheight t]; exact hw)
    simpa only [hs p, Function.comp_def] using hD.comp_hasDerivAt t (hk t)
  have he : B (k 1) = B (k 0) :=
    is_const_of_deriv_eq_zero (fun t => (hd t).differentiableAt)
      (fun t => (hd t).deriv) 1 0
  have hk1 : k 1 = z := by
    apply Prod.ext
    · simp [k, w, contactHeight, Q, p]
    · simp [k, p]
  have hk0 : k 0 = (w, 0) := by simp [k]
  rw [hk1, hk0] at he
  rw [he]
  let g : ℝ → ℝ := fun t => B (t, 0)
  have hg (t : ℝ) (ht : 0 < t) : HasDerivAt g (1 / a) t := by
    obtain ⟨D, hD, htr, _⟩ := hB (t, 0) (by simpa [contactHeight] using ht)
    have hline := (hasDerivAt_id t).prodMk (hasDerivAt_const t (0 : E))
    simpa only [g, htr, Function.comp_def, id_eq] using hD.comp_hasDerivAt t hline
  have hcont : ContinuousOn g (Icc 0 w) := by
    intro t ht
    rcases eq_or_lt_of_le ht.1 with rfl | hp
    · have hline : ContinuousAt (fun u : ℝ => (u, (0 : E))) 0 := by fun_prop
      have hh : ContinuousAt g 0 := hc.comp_of_eq hline rfl
      exact hh.continuousWithinAt
    · exact (hg t hp).continuousAt.continuousWithinAt
  obtain ⟨t, ht, hval⟩ := exists_deriv_eq_slope g hw hcont
    (fun t ht => (hg t ht.1).differentiableAt.differentiableWithinAt)
  rw [(hg t ht.1).deriv] at hval
  have hgw : g w = w / a := by
    have hgz : g 0 = 0 := h0
    rw [hgz, sub_zero, sub_zero, eq_div_iff hw.ne'] at hval
    rw [← hval]
    ring
  exact hgw


/-- The paper's formula in its original normalization (Theorem 3). -/
theorem theorem3_contact_rigidity (a : ℝ) (B : ℝ × E → ℝ)
    (ha : 0 < a) (hB : ContactConditions a B) (h0 : B (0, 0) = 0)
    (hc : ContinuousAt B (0, 0)) (v : ℝ) (p : E)
    (hz : 0 < v - ⟪p, p⟫_ℝ / (2 * a)) :
    B (v, p) = v / a - ⟪p, p⟫_ℝ / (2 * a ^ 2) := by
  rw [normalized_contact_shift_unique a B hB h0 hc (v, p) hz]
  unfold contactHeight
  field_simp [ha.ne']

end Caloric

#print axioms Caloric.normalized_contact_shift_unique

#print axioms Caloric.theorem3_contact_rigidity
