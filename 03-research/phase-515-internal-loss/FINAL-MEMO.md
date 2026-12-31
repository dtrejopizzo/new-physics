# CLOSED · Two observed ports with hidden channels

## Record check

[514-1](../phase-514-dispersive-three-port/FINAL-MEMO.md) reopens with internal loss. [Search](bibliography/). Priority OPEN. Anchor transfer, local objective and numerical design selected after design. No claim of novelty for interference in lossy splitters. We change the accessible ports and the calibration law, keeping the TPRX1 band, measure and reference.

## ILX1 · PROVED · Direct-term subtraction

At each energy x let the two observed rows and two occupied columns form a complex contraction T=[u,v]. This describes passive number-preserving one-body scattering into observed and hidden channels with empty extra inputs. For example stack T over (I−T* T)^(1/2) and complete the isometry to a unitary pointwise. Include output thinning in T. Require bounded H¹ entries on the band. Record complete pairs with port and energy resolution including two hits in one port. Count all attempts including missing electrons. No correlated detector loss or particles entering from hidden inputs. Keep RCR1 second-rail phase noise with kernel A and |A|≥κ>0.

Put c_a=u_a conj(v_a), and form the real matrix C with rows (Re c_a, Im c_a). Assume smallest singular value at least s>0 throughout. Only this lower bound, not the response matrix, is supplied. For any first input density ρ let l_a(x)=|u_a(x)|²ρ(x,x), r_a(x)=|v_a(x)|²/γ on the band. Measure these densities by separate single-input trials. For real and ramp pilots h and exp(ix)h the first single density is the same. For the unknown signal use fresh signal-only trials.

Let P_ab be the complete pair density per attempt in uniform random ordering. Antisymmetrization as in UTR2 gives

    γ[(l_a(x)r_b(y)+r_a(x)l_b(y))/2 − P_ab(x,y)]
      = Re[c_a(x) conj(c_b(y)) A(x,y) ρ(x,y)].

Missing channels never contribute to a two-detection record. Define H(z) at each (x,y) by entries Re[c_a(x) conj(c_b(y)) A(x,y) z]. The measurements give the real matrices S=H(ρ(x,y)), D=H(1), F=H(exp(i(x−y))) after multiplying the two pilot residuals by an additional γ. We need Q=H(i).

## ILX2 · PROVED · Transfer of a missing quadrature

Let J=[[0,−1],[1,0]] and R(z)=Re(z) I+Im(z) J. Then H(z)=C(x) R(Az)^T C(y)^T by the real dot product formula. Thus D has least singular value ≥d₀=s²κ and

    Q(x,y)=L(x)D(x,y),     L(x)=C(x)(−J)C(x)^(−1).

Directly dividing F−cos(x−y)D by sin(x−y) is ill-conditioned near the diagonal. Instead average

    [(F(x,t)−cos(x−t)D(x,t))/sin(x−t)] D(x,t)^(−1)

over t with |sin(x−t)|≥1/2 using normalized uniform measure on this set. Its μ-mass is 2/3 for each x. The result equals L(x), including for recovery at target pairs where the sine vanishes. This needs no decomposition into efficiencies or unitarity triangle and no global orientation choice.

Finally S=(Re ρ)D+(Im ρ)Q. The real two-column map from z to vectorized H(z) has minimum singular value at least √2 d₀ by multiplying R(Az)^T on both sides. Real least squares recovers both quadratures uniformly.

## ILX3 · PROVED · Statistical cost and rank obstruction

Use t independent attempts in each of three single groups (h on input one, h on input two, unknown on input one) and three pair groups (real pilot, ramp pilot, unknown first input). This costs 9t electrons. The UTR4 raw-density estimates with order t^(1/3) cells give expected L² error O(t^(−1/3)). Its assumptions on the products use only smooth bounded observed entries, not column orthogonality. For singles the unknown intensity is H¹ by the TPRX1 bound and Cauchy–Schwarz on the derivative ensemble. Clip each raw estimate to its known pointwise bounds before products. Thus S,D,F have the same error order.

For clarity, use a nearest projection of D to bounded matrices with minimum singular value ≥d₀. This at most doubles its error and inversion is Lipschitz there by the inverse difference identity. All finite-dimensional nearest projections here may use lexicographic ties. The anchor average is L² bounded by Cauchy–Schwarz with the uniform mass floor. Its integrand is Lipschitz on the bounded projected data. Multiplication by D is stable since the estimated L and D are uniformly bounded. Project the resulting two-column map to a bounded set with the stated singular value floor, then use its left inverse via the normal equations. The same inverse identity gives Lipschitz stability, hence expected Hilbert-Schmidt error O(t^(−1/3)) after physical projection as in RCR1. The TPRX4 lower bound still applies with the total electron budget. This proves balanced rate optimality for M>1/2, without a finite constant for the unknown apparatus.

A unitary two-port necessarily has c₀+c₁=0 and real rank at most one. For a real balanced splitter and ideal reference the exchange term sees only Re ρ. The conjugate orthogonal UTR3 states therefore agree on all signal records, including singles, with the very same apparatus. Pilot records are independent of the source. This counterexample excludes a uniform guarantee without rank control for this fixed measurement, not every alternative with multiple settings.

## ILX4 · PROVED · Sharp passive local sensitivity

Maximize σ_min(C) over all two-by-two contractions. Let r,t be the magnitudes of c₀,c₁, with relative angle φ in [0,π] up to reflection. Zero magnitudes are trivial. The smaller squared singular value is

    (r²+t²−√((r²−t²)²+4r²t² cos²φ))/2 ≤ rt(1−|cos φ|).

Indeed after division by rt the left is x−√(x²−sin²φ) with x=(r²+t²)/(2rt)≥1, decreasing in x. Also the largest eigenvalue of T* T is at least half its trace plus |c₀+c₁|. Row arithmetic-geometric means and the cosine law therefore give

    1 ≥ r+t+|c₀+c₁| ≥ 2√(rt)(1+cos(φ/2)).

Together the bounds give σ_min(C)≤√(1−|cos φ|)/(2(1+cos(φ/2))). Up to π/2 this increases as tan(φ/4)/√2, then decreases as cos(φ/2)/(√2(1+cos(φ/2))). The maximum is 1/(2+√2). Equality requires φ=π/2, r=t=1/(2+√2) and equal magnitudes within each row. Conversely these conditions give the optimum with top singular value of T equal to one. An example is

    T=√k [[1,1],[1,−i]],      k=1/(2+√2).

This optimizes a local inversion factor, not Fisher information or total throughput. Output attenuation of an already unitary two-port merely scales the collinear rows of C and cannot create this geometry. Hidden coherent paths permit it.

## ILX5 · PROVED · A finite known-device comparison

Use the displayed T at k=.29 instead of the optimum. Its largest squared singular value k(2+√2) is below one. Assume it is calibrated and constant, with ideal aligned h. On complete pairs inside the band square let s₀=1, s₁=−1 and weight the ordered event by

    Z=−γ/(2k²) [s_a s_b + i(1_{a=0,b=1}−1_{a=1,b=0})].

Use zero on all other attempts. ILX1 gives first moment density ρ, since the signed real contrast cancels direct terms and the antisymmetric contrast isolates Im ρ. The sum of both cross-port probabilities in the square is 2k²/γ. Total square probability is at most 4k²/γ: its interference subtraction is proportional to the nonnegative quadratic form of ρ on the constant band mode. Hence E|Z|²≤3γ/(2k²), including losses. Substitute this for 4γ² in TPRX2.

For M=1, 256 cells, R=11, 50000 pairs, the [rational certificate](checks/contrast.py) and [receipt](experiments/contrast.txt) give RMS Hilbert-Schmidt error below .305542. Columns are R, retained entries and upper millionths. This includes both electrons per shot and all losses, but not calibration. It is distinct from the unknown-device asymptotic theorem.

## OPEN

Can an integrated finite certificate pay for unknown internal transmission and phase alignment at 100000 electrons? The passive contraction must still be realized with physical dispersion, synchronization and detector resolution.

