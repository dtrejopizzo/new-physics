# CLOSED · The pair matters
## Record check
[Coverage](bibliography/). DERIVED. Keep [CA1413](../phase-1413-common-attenuation/FINAL-MEMO.md), including attenuation before selection. Allow a passive change of basis in each returned triple, then retain just two orbitals and the success flag. No readout of the discarded mode. Distinguish single-slot directional quantum Fisher information from joint finite risk.

## RP1414A · PROVED · Optimal real rotation keeping a
Write γ=0.98505, η=0.9801. Discard d=u b+w c and retain a and h=w b−u c with real u²+w²=1. Since h wedge d equals b wedge c, the one-particle sector of the retained pair collects a,h from original total charge one and a wedge d,h wedge d from charge two. These add incoherently. Other retained charges have signal-independent weights because the only signal elements connect a to b or ab,ac to bc. In the active sector the off-diagonal entry is (x−iy) times (γD u+Q w)/2 with [RS1401](../phase-1401-retained-spectator/FINAL-MEMO.md) D and Q=P+C. In fact the one-electron contribution is (P+(1−η)C)w and the two-electron contribution γD u+η C w in slope units.

The active trace is nᵀHn for n=(u,w) and

    H11=(P+2A+B+2(1−η)p₃)/2, H12=γD/2, H22=Q,
    p₃=A/8+3B/8+A/2.

Indeed total charge one contributes (P+(1−η)C)(1+w²)/2. Charge two contributes half of (A+b₀+2(1−η)p₃)u²+2γDuw+ηC(w²+1). Here p₃ counts the original ab,ac,bc successes before loss. These also prove H positive definite since P>0.

At zero the active block is diagonal. Solving the symmetric score equation gives the appropriate Pauli matrix times slope over trace. Each directional optimum separately is (nᵀg)²/(nᵀHn), g=(γD,Q). By Cauchy the maximizing line is H inverse applied to g and the value is

    Q + (γD)²/(4H11−(γD)²/Q).

It exceeds Q for γD nonzero. At r=−0.9 the original value is 0.131875, the fixed trial below gives 0.175357616 and this optimum 0.175480277 to nine decimals down. This optimizes the real family containing a, not every complex plane.

## RP1414B · PROVED · Exact simultaneous directional retention still fails
Post-design test allowing any complex discarded unit orbital d. At the null neither a single fixed pair nor an adaptive choice based solely on an independent coin can retain both separate full-triple directional Fisher optima. For a score L, the optimum over Hermitian test operators T of twice the derivative expectation minus the null second moment is the score norm squared: the deficit equals tr ρ(T−L)² by completing the square. The same formula holds on the reduced pair by solving its finite score equation (zero-zero support entries may be set to zero since positivity on both sides forces the derivative there to vanish). Equality requires a lifted pair test matching L on the support. One can take it pair-charge preserving since the reduced family is charge diagonal.

Total charge one has support span(a,b) with positive weight P+(1−η)C and scores X,Y there. The lifted test acts as a scalar on d in this sector. Projecting the required equalities onto d forces its projection on span(a,b) to be a common left eigenvector of X and Y unless that projection vanishes. Anticommutation and invertibility rule out such an eigenvector. Thus d is c up to phase. Part A then gives only Q, strictly below even the rotated trial optimum when γD≠0. Randomization with recorded settings averages nonnegative losses and cannot restore equality. This concerns separate directional optima of one marginal triple, not a uniform train risk gap.

## RP1414C · CONDITIONAL · Counterexample to extending the old floor
Use n=(√3 l,m)/k from the nominal score and measure with k times each active Pauli operator. On two electrons this is exactly the old bright plane. On one electron the input qubit weight p contributes (V,d_slope,K,z)=p((k²+m²)/2,m,k²,3l²/2) because projection multiplies its second amplitude by w. Apply this to vacuum and to the loss branch of b,c in CA1413. Combine with the two-electron rows before squaring drift as their kick frequency is now identical. The transfer and signed endpoint proofs carry over. The [check](checks/local.py) verifies the required slope mass, covariance signs and cosine floor, and matches the nominal moments from A.

With the original 1/98 coupling and divisors 3.495 and 344 the first sum ceiling was 0.000139827, inconclusive. Post-inspection use 1/84 and scan [scales](experiments/local.txt). For BP1410B the first harmonic second derivative bound becomes 22 and the squared first derivative bound is also 22 by the same conditional second moment argument. The second moment curvature costs 44, the negative square 88, the erasure term less than one and the product less than 265. Hence 430 suffices. The sine series remainders remain below one grid unit even at 2/84 by the same factorial bounds.

With divisors 4.01 and 340 the same 100000-slot record has X risk ≤0.000067965 and Y risk ≤0.000066923. The maximum and sum (≤0.000134888) both beat the original pair-only floors 0.000070044 and 0.000137192. Thus those floors cannot hold for arbitrary two-mode selection. Assume ideal fixed rotation and stronger interaction within the existing slot, without pricing extra switching. This is not an ordering against the full clock, since both sides have upper bounds. Next bound the best complex-plane train risk, testing whether correlated hidden strings defeat the one-slot obstruction. All gates OPEN.
