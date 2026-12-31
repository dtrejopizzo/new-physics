# CLOSED · Coherent loading separates two-disk reconstruction
## Record check
[Screen](bibliography/). Reopen [1602](../phase-1602-pooled-loading/FINAL-MEMO.md) without dot dephasing. Gain and efficiencies selected after deriving the comparison. All results assume a calibrated channel. Priority OPEN.

## CL1603A · PROVED · Local channel on the filled continuum
Keep the source of 1602 A, in side order (1,3) then (2,4), absorbing the known fermionic ordering sign in the second disk. Each side has one incident electron and one dot electron. Identify each such pair of rails with a qubit. In Pauli coordinates the incident state is

    (I⊗I + Σ R_ij σ_i⊗σ_j)/4,

with i,j in X,Y only. Indeed the two complementary coherences z₀/4,z₁/4 give Rxx, Ryy equal to (Re z₀+Re z₁)/2, (−Re z₀+Re z₁)/2 and the cross terms are signed half sums and differences of the imaginary parts by multiplying Pauli matrices. Thus the four-coordinate map to R is orthogonal times 1/√2. Write θ for the real disk coordinates. The one-body density is constant.

Use [1586 B](../phase-1586-filled-parity/FINAL-MEMO.md), four independent occupied spectator complements, common aperture and scalar row coefficients. Set t=.08, η=.98 or .999, λ>.99 and α=t/(ηλ). This decreases α below .083, so the same duration 542/B_band, peak 4√B_band and slew 50 B_band^(3/2) suffice. The detected row has squared signal and dot weights t and d=η−t/λ, common spectator occupation contribution h between zero and t(1/λ−1), plus vacuum loss. Equal phases are fixed in each basis. Access only these four output modes. No bypass, retained purification, joint processing across shots or input-dependent loading. Dot states are independent of the signal and freshly supplied. Arbitrary classical feedback is allowed.

For local packet and dot Bloch vectors s,l define

    k=td,  b=k/2+h(t+d+h),  c=1−t−d−2h+b,  p=1−b−c.
    Pr(2)=b−k s·l/2,     Pr(0)=c−k s·l/2,
    ρ(1)=[(p+k s·l)I+(t s+d l)·σ]/2.

Here ρ(1) is unnormalized. To see this, the one-body matrix is tρ_s+dρ_l+hI. In the double occupancy expansion two particles from the same packet or dot are impossible. One from each contributes td times the squared exterior product, 1−Tr(ρ_sρ_l) for pure inputs and by linearity for mixtures. Spectator contractions add h(t+d)+h². Subtract double occupancy times I from the one-body matrix and normalize the remaining probabilities. Local charge coherences vanish by independent side charge invariance. Even observables on the two sides commute, and regrouping the fixed input charges gives a constant ordering sign. Thus the tensor product of these bilinear rules extends by linearity on matrix units to entanglement within either pair of sides. In particular, one must retain the products of the two s·l terms before averaging over the input states.

## CL1603B · PROVED · Charge-only lower bound
Use dual-rail Bell loads (|00⟩±e^{iφ}|11⟩)/√2 or (|01⟩±e^{iφ}|10⟩)/√2 with φ=0,π/2. These follow by local rotations from the density pulse of [1600 A](../phase-1600-correlated-estimation/FINAL-MEMO.md), now without the final dephasing. Label them by coordinate j and sign ε so their correlation matrix L satisfies Σ R_il L_il=εθ_j, directly by the half-sum formulas. Both local marginals are maximally mixed. The four output one-body means are identical to those with independent maximally mixed dots.

Measure only the two side charges. For m=(c,p,b), v=(−k/2,k,−k/2) in order 0,1,2 the joint probabilities are

    m_i m_l + εθ_j v_i v_l.

This follows from A using zero signal marginals. Choose j and ε uniformly with the choices recorded. At the center the Fisher matrix is G I₄/4 with

    G = [k²(1/(4c)+1/p+1/(4b))]².

In fact output the vector 4 ε e_j v_i v_l/(G m_i m_l). Summing the law gives mean θ everywhere, since Σv=0. The second moment of its norm is 16/G everywhere by sign averaging. Thus N independent copies have total mean squared error (16/G−||θ||²)/N before optional projection onto the product of disks. The measurement needs no logical exchange gate.

## CL1603C · PROVED · All separable loadings, arbitrary per-copy detectors
Grant the competitor pure product dots selected with revealed classical randomness, including arbitrary local phases and axes. This covers every separable density in the one-electron-per-side sector by revealing a decomposition. Even the output readout may be entangled across sides. At θ=0 a pure local dot defines the longitudinal Z axis. The local center is diagonal with weights c,b,(p±d)/2. Its longitudinal derivative has entries −k/2,−k/2,(k±t)/2. The two transverse derivatives are tX/2,tY/2 on the single sector. The derivative for an incident correlation between two directions is the tensor product of the corresponding local derivatives.

For a full rank center with eigenvalues λ_i and derivative D, any POVM has scalar Fisher information at most Σ_ij 2|D_ij|²/(λ_i+λ_j). Indeed set H_ij=2D_ij/(λ_i+λ_j), so D=(ρH+Hρ)/2. Apply Hilbert space Cauchy–Schwarz to the real trace of EρH for each effect E, square, divide by Tr Eρ and sum to obtain Tr ρH². Integrals follow using effect densities against trace measure. The certificate verifies positive weights.

In the rotated Pauli product basis the quadratic form separates by flip set. Different flip sets have disjoint matrix support. A single X versus Y difference gives imaginary cross terms. For two flips the two real cross terms need care: XX and YY need not be orthogonal because the two denominators differ. For a single real product direction the double flip magnitude is nevertheless constant times the product of the transverse lengths, since the two off-diagonal elements on each side have equal modulus. Thus for squared longitudinal components x,y the scalar bound is

    xy f² + [x(1−y)+y(1−x)] f u + (1−x)(1−y) v₂,
    f=k²(1/c+1/b)/4+(t+k)²/[2(p+d)]+(t−k)²/[2(p−d)],
    u=t²/p,   v₂=t⁴[1/(p²+d²)+1/(p²−d²)]/2.

The diagonal case factors as two classical sums. For one flip the unflipped diagonal sum factors out and the flipped eigenvalue sum is p. Two flips connect ++ to −− and +− to −+, with respective eigenvalue sums (p²±d²)/2 and derivative magnitude t²/4. These yield the displayed coefficients.

Sum over the four real product directions X,Y on each side. The sums of their squared longitudinal projections on each side independently belong to [0,1]. The resulting bilinear bound is maximized at a corner. Transforming the trace back to θ multiplies by 1/2, so every separable design obeys

    Tr F ≤ S = max(f²+2fu+v₂, 2fu+2v₂, 4v₂)/2.

Conditional scores have zero conditional mean, hence the bound adds for feedback. The Bell design improves the maximum achievable minimum eigenvalue as well, since the smallest of four eigenvalues cannot exceed a quarter of the trace. No attainability of S is presumed.

## CL1603D · PROVED · Bias and scope
For any estimator locally unbiased at the center, the expectation of error dotted with the joint score equals four by differentiation. Thus its total risk there is at least 16/(NS). This finite comparison also holds for estimators unbiased on the disks. For unrestricted bias use the product of two radius-r priors from [1601 C](../phase-1601-loading-calibration/FINAL-MEMO.md), 0<r<1. The input dominates (1−r) times the center by its block eigenvalues. For each fixed conditional measurement the derivatives are constant and probabilities at least (1−r) times central values. Thus trace information is at most NS/(1−r). Integration by parts gives the same dot product four with the joint prior-data score, whose squared norm in expectation is bounded by NS/(1−r)+48/r². The worst total risk is at least 16 divided by this bound. Taking r=N^(−1/3) yields liminf N times minimax risk ≥16/S. The Bell upper bound is 16/G. This argument does not certify a biased minimax gap at 100000 copies.

## CL1603E · NUMERICAL · Certificate and physical boundary
[Exact bounds](checks/local.py) partition x=t(1/λ−1) in [0,t/99] into 100 bins and h/x in [0,1] into ten, covering x=0 by continuity. The script uses outward rational extrema of each positive factor and denominator, with d=η−t−x. [Output](experiments/local.txt) verifies G/S>1.14 at .98 and >1.25 at .999. These are information ratios, not percentages of extra electrons or a universal limit. The .98 bounds G>.004088 and S<.003626 imply total center risks below .03914 versus above .04412 at 100000 trials for locally unbiased comparison. The prior finite bound remains weaker. The earlier dephased parity simulation cannot replace the coherent charge experiment under the separable contract. This does not exclude unrestricted classical data generation. Next test a paid nuisance model and finite biased minimax comparison. All gates OPEN.
