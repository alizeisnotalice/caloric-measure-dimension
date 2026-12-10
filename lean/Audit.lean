import Caloric

/-! Independent type transcription of the manuscript's Theorem 3. -/

open scoped InnerProductSpace

section
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

example (α : ℝ) (B : ℝ × E → ℝ) (hα : 0 < α)
    (htrace : ∀ (z : ℝ × E), ⟪z.2, z.2⟫_ℝ / (2 * α) < z.1 →
      ∃ B' : (ℝ × E) →L[ℝ] ℝ,
        HasFDerivAt B B' z ∧ B' (1, 0) = 1 / α ∧
          ∀ h : E, B' (⟪z.2, h⟫_ℝ / α, h) = 0)
    (hnorm : B (0, 0) = 0) (hcont : ContinuousAt B (0, 0))
    (v : ℝ) (p : E) (hinside : ⟪p, p⟫_ℝ / (2 * α) < v) :
    B (v, p) = v / α - ⟪p, p⟫_ℝ / (2 * α ^ 2) := by
  apply Caloric.theorem3_contact_rigidity α B hα _ hnorm hcont v p (sub_pos.mpr hinside)
  intro z hz
  exact htrace z (sub_pos.mp hz)

end

#print axioms Caloric.theorem3_contact_rigidity
#print axioms Caloric.normalized_contact_shift_unique
#print axioms Caloric.contact_jacobian
#print axioms Caloric.contact_block_jacobian
#print axioms Caloric.deficit_of_basic_entropy
#print axioms Caloric.fixedPole_excess
#print axioms Caloric.regularDomain_excess
#print axioms Caloric.existsUnique_opening
#print axioms Caloric.lambert_root_of_opening
#print axioms Caloric.deficit_of_tangent_entropy
#print axioms Caloric.jacobian_factor_envelope
#print axioms Caloric.aperture_tangent
