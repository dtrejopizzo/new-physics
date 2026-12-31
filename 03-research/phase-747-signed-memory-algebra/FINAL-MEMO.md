# CLOSED · What the signed memory measurement calibrates

## Record check

[746-1](../phase-746-sea-calibrated-buffer/FINAL-MEMO.md) uses a known complex change of basis followed by unknown storage. [598](../phase-598-blind-port-twirl/FINAL-MEMO.md) averages detector labels for a different, diagonal target. We act before an unknown measurement and keep a signed Fourier component of the data. [Search limits](bibliography/README.md), [exact check](checks/algebra.py), [receipt](experiments/algebra.txt). The initial all-matrix-unit test failed on odd coherences. The statement and check below require parity, which holds on number-conserving inputs. This does not certify arbitrary states with parity coherence. Priority OPEN.

## SMA1 · PROVED · Exact response of an unknown measurement

The basis is vacuum, first orbital, second orbital, doubly occupied pair. Use covariance K_ij=〈a_j†a_i〉, so K₁₂ equals the one-particle block entry ρ₁₂. Put D=Im K₁₂ and let Y have one-particle block [[0,i],[−i,0]] and be zero elsewhere. For real rail swap X and sign flip Z=diag(1,−1), apply V=X^i Z^j, i,j in {0,1}, to the write vector before the unknown operation. By [CMB1](../phase-744-coherent-mode-buffer/FINAL-MEMO.md) this just rotates the captured state with Fock action Γ(V)=diag(1,V,det V) and preserves the actuator bounds, since the common known poles commute with V. The apparatus after this stage must be independent of the chosen setting and of whether the source is enabled. It may include any fixed quantum channel, ancillary preparation and measurement with finite outcomes, including pairing and non-Gaussian processing. Denote the resulting input effects by E_o. There is no shared quantum memory across trials.

For every number-conserving two-mode state,

    (1/4) Σ_ij (−1)^(i+j) Γ(V)ρΓ(V)† = D Y.

Indeed Z differencing removes the diagonal, and subtracting the swapped block keeps precisely half the antisymmetric off-diagonal difference. The vacuum and pair probabilities cancel separately. This requires no factorization of occupations. Thus the vector of signed outcome probabilities is D times the fixed real vector L_o=tr(E_o Y). No controlled complex analyzer is required after the permutations, but the unknown measurement must respond to Y.

For SCB2 the two values of D entering this identity are κD_b and κ(D_b+s y) because the empty write modes attenuate by κ. The sea-only vector is nonzero exactly when L is nonzero. In that case the vector ratio (signal dotted with background divided by squared background norm) is 1+s y/D_b. This identifies y globally on the disk without knowing x or any individual effect. It calibrates this component, not the full apparatus. If L vanishes, all signed contrasts vanish. An apparatus with constant effects shows that no unrestricted guarantee is possible. The vector ratio is a population identity, not an unbiased finite-sample ratio.

## SMA2 · NO-GO and repair for paired states

For a parity-preserving input with anomalous entry ρ₀₃, the same signed sum also retains ρ₀₃|0〉〈3| and its adjoint. For any real orthogonal two-mode control these two coherences and Y all transform by the determinant. Consequently no linear averaging of real orthogonal conjugations alone can keep Y while deleting both even coherences for all inputs. For example take I/4 plus εY or I/4 plus ε(|0〉〈3|+|3〉〈0|), 0<ε<1/4. The binary effect (I+Y+|0〉〈3|+|3〉〈0|)/2 is a projection and gives identical probabilities on these states after every such real control. Only the first state has nonzero D.

**SMA3 · PROVED.** Average each setting with iV (here i is the imaginary unit). The pair gains a minus sign relative to vacuum while the one-particle block is unchanged. The signed identity is restored for every parity-preserving state. The required common quarter-turn of both write couplings presupposes phase control relative to the anomalous sector. It is an extra resource. Eight settings per source use sixteen blocks, 94000·22+15·60·21=2086900 time units, inside the same 2100000. Both shot allocations divide by eight. These algebraic results apply to paired states without assuming that the SCB2 sea and signal slopes survive an interacting preparation.

## SMA4 · PROVED · Local robustness and its cost

Keep the actual SCB2 source, including its known write templates. Use the paired half-difference h(o)=(Y₁−Y₂)/2 multiplied by the setting sign. Write B=κΣ_o h(o)L_o. The block means are B(D_b+s y) and BD_b. With the exact SCB3 allocation and tangent convention, suppose

    |B| ≥ .98 η q₀ · .90,

and the mean single-shot second moments over settings in each block are at most 1.02ηm and 1.02ηm_b respectively, with m,m_b defined in SCB3 at the same q₀. These are explicit instrument conditions, not consequences of stationarity. The post-write analyzer may be completely unidentified. For example the original imaginary analyzer followed by a memory retaining .90 signed population contrast meets the undegraded conditions. Inserting independent phase rotations before that analyzer multiplies its signed response by the mean cosine when the analyzer is otherwise ideal and symmetric, with no increase in the trace-based second-moment bound.

The frozen statistic of SCB3 still has vanishing derivative in every nuisance direction, including arbitrary fixed changes of the effective channel: its expected value is B times a factor vanishing at the operating point. Its target derivative is Bs. The two independent sample variances are bounded by the stated second moments divided by the sample counts. Thus efficient information exceeds 1680η·.98²/1.02>1579η. This comparison is conditional on the stated response and noise, with unknown downstream operations. It is not an experimental certificate that any particular device satisfies them. The original source needs just the four real settings and eight blocks.

## SMA5 · NO-GO · A phase error before the signed operations

Move a fixed relative phase θ to the input side of all real controls so K₁₂ becomes exp(iθ)K₁₂. Then the measured imaginary component is D cos θ+R sin θ, R=Re K₁₂. On SCB2 signals R=R₀+r x with r>.247: its untapered coefficient is the same as s before taper, with error bounded by E from SCB2. D=D_b+s y. Choose a fixed θ with sin θ cos θ nonzero, arbitrarily small. Take the allowed binary measurement (I+Y)/2. Its complete law after any real orthogonal control depends only on the rotated imaginary component and the determinant sign. An interior point and its displacement ε(s cos θ,−r sin θ) have identical probabilities yet different y for sufficiently small nonzero ε. Sea-only records are identical as well. Induction preserves equality with adaptive choices, even if θ is disclosed. This counterexample concerns a particular measurement and the real control family. A richer detector can reveal the missing real component.

## Next dependency

Test whether a second independently calibrated quadrature or a known relative phase shift before the uncertain operation restores identifiability at a paid information advantage. A common phase on both ports as in SMA3 does not rotate K₁₂. Internal phase errors in the waveform itself, actuator pole uncertainty and unknown sea temperature remain open.
