# Exact cost of graded differentiation and a phase-information obstruction

## Record check
[Design](DESIGN.md), [search](bibliography/). Reopen [AQ](GRADED.md) with a changed center. Use [607 LGC1–2](../phase-607-local-gibbs-chain/FINAL-MEMO.md) for the continuous-field example. The shifted kernel construction and the sign reversal test were selected during analysis. Priority OPEN.

## AP1827AS · PROVED · Exact cost on all columns
On finite CAR let ρ be even with support S invariant under the annihilator a(f). Use norm squared Tr ρ T* T on columns S to full Fock space. Put B_f=ρ^(−1/2)a(f)ρ^(1/2) on S with inverse there only. For the graded commutator δ_f on this complex Hilbert space,

    ||δ_f||² = ||f||² + ||B_f||².

Indeed the parity and left-right calculation of AQ applies unchanged. For any square-zero operator D, DD* and D*D have orthogonal ranges, so the norm of their sum is ||D||². Both B_f and δ_f square to zero by support invariance and the graded product rule. Thus the norm of the anticommutator identity in AQ gives equality, since right multiplication by a positive matrix on all columns has its full norm and the left term is scalar. In finite dimensions a top right singular vector of δ_f attains it. This does not require attainment on Hermitian retained tests.

For unit f, the second term is equivalently the least c≥0 with

    a(f)ρa(f)* ≤ cρ.

This follows by conjugation on S. Without support invariance no finite c exists and the derivative fails to descend to columns: a test vanishing on S can act on the escaping component (take the even projection onto its complement).

## AP1827AT · PROVED · Transition bound and sharp diagonal law
In a support eigenbasis with positive weights p_j, suppose p_j/p_i ≤ C for every nonzero entry a(f)_{ij}, C>0. Then ||B_f|| ≤ √C ||f||. To prove this without assuming that entrywise domination bounds operator norms, set

    u_i = log(C p_i)/2,   v_j = log(p_j)/2.

On contributing entries the multiplier taking the compressed annihilator to B_f/√C is exp(−|u_i−v_j|). This is the inner product of the unit functions √2 exp(t−u) 1_{t≤u} at u_i and v_j in real L²(dt), by direct integration. Tensor the compressed annihilator with identity and compress between two isometries attaching the corresponding functions to output and input basis vectors. This proves contraction even when the two lists differ. If there are no transitions B_f=0.

For any occupation-diagonal law on a downward-closed support let C be the largest conditional odds p(X)/p(X without j) over supported occupied j in X, zero for vacuum alone. Then

    sup_{||f||=1} ||δ_f||² = 1+C.

The upper bound holds for every superposition by the preceding argument. A single orbital deleting a maximizing j on the maximizing word gives the reverse bound. For vacuum use AS. In particular AQ's 5 is optimal on all columns for any number of independent center copies, since pair-to-single odds are four. This explains why a smaller uniform constant in the pooling proof would require exploiting the test restrictions or particular directions.

## AP1827AU · NO-GO · The sharp cost does not fix recoverable phase
Use the full pulse train of LGC1 with |r|<1. Take the supremum over local unit pulse combinations and all local columns, allowing larger finite test intervals. For an interior occupied site the odds for fixed neighbors s,t in {−1,1} are

    [(1+rs)/(1−rs)] [(1+rt)/(1−rt)].

At a free end only one factor remains. Every neighbor pair occurs with positive probability. Therefore the exact squared cost is

    D(r) = 1 + ((1+|r|)/(1−|r|))².

The upper bound follows on every finite interval by AT. The lower bound is already attained on three consecutive pulses. Enlarging the test algebra preserves local norms by consistency. Vacuum orthogonal modes in the aperture add no occupied transitions, so the same supremum holds with arbitrary finite orthogonal vacuum extensions. For arbitrary L² directions approximate by finite expansions. On a fixed local polynomial the graded commutator converges in operator norm by CAR, giving the same bound on the column completion by density. This uses the envelope continuum of 607, without a positive-energy projection.

The cost equals five precisely at |r|=1/3 and exceeds it above this threshold by strict monotonicity. This numerical coincidence with a reconstruction threshold is not a causal derivation. At any 0<a<1 the two preparations r=±a have identical D, identical one-body covariance and identical aperture. Yet at odd separation d the phase information per attempt differs by a^d/2 by LGC2: both vacancies give a phase qubit with unit Fisher information, every other sector is insensitive. Even d gives equality. In particular for d=1 the information ratio is (1+a)/(1−a), unbounded as a increases to one while each compared pair has finite equal cost. Thus even a two-sided multiplicative estimate based solely on D and the common one-body data cannot have uniform finite distortion over this family. The interaction sign and geometry matter. This compares local estimation at a known operating phase, with the same injection and optimal readout rules.

## Scope
This removes a source of slack in understanding the derivative but does not transfer the 5/9 pooling theorem to a correlated center. Its score, orthogonal sectors and edge Gram matrices require separate analysis. The next pooling test should exploit restricted correction rows rather than a smaller unrestricted derivative constant.
