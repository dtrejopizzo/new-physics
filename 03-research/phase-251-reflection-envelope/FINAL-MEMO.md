# CLOSED · A continuous family with no earlier finite crossing

## Record check

[250-1](../phase-250-rare-effect/FINAL-MEMO.md) reopens with nonvanishing fourth effects and a movable symmetric encoder. Compare [FRO1](../phase-247-fourier-readout/FINAL-MEMO.md) and [DPH1](../phase-245-dephasing-price/FINAL-MEMO.md). [Search](bibliography/). Priority OPEN.

## RFE1 · PROVED · Uniform reflection-family onset

Keep the ideal b=1/2 trial and qutrit storage cut. Fix the square estimates ±E,±W along the input quadratures of FRO1. Allow arbitrary complex POVMs, with no reflection restriction on their effects. Encode the middle, even and imaginary odd input coordinates as

    m=(u,s/√2,s/√2), e=(−s,u/√2,u/√2), w=(0,1/√2,−1/√2),
    0≤u≤1, s=√(1−u²).

The best conditional pre-pilot score over this family equals C=3√3/8 through v₀=(√57−3)/8 and strictly exceeds it above. At v₀ only u=1/2 can attain C and the fourth effect must vanish. This family does not exhaust all encoders.

**Proof.** It suffices to majorize the four payoffs at v=v₀. Smaller visibilities are obtained by additional dephasing, absorbed into the POVM by its unital adjoint. FRO1 gives attainment and the strict improvement above. Scale payoffs by four. In the parity basis (first storage coordinate, symmetric and antisymmetric combinations of the last two), put f=us, p=1+v. Direct dephasing of meᵀ+emᵀ and mwᵀ+wmᵀ gives

    E = [[−2f, v(2u²−1)], [v(2u²−1),pf]] ⊕ [(1−v)f],
    W = [[0,0,vu],[0,0,s],[vu,s,0]].

A common majorant Y=[[L,N],[N,M]] ⊕ [y] of trace at most 3√3/2 suffices by summing against the effects. For u in [0,1/10] use (L,M,y)=(.56,1.01,1.01), N=0. For [9/10,1] use (1,1,.59), N=0. The [interval certificate](checks/reflection.py) checks both strict two-by-two determinant tests for ±E, the odd bound y>(1−v)f and y>(vu)²/L+s²/M for ±W.

In the middle set r=√3, h=u−1/2, s₀=r/2 and

    k=(1+p)/r−2v²/s₀−2(1−p/2)/r,
    L=2f+3h²/2, M=s+k h+3h², N=v/2, y=3r/2−L−M.

The certificate uses exact integer interval endpoints with outward rounding at scale 10^14. To avoid cancellation at equality the following identities specify the divided tests. For a quantity X write X=X₀+h Xhat=X₀+h X₁+h² X₂ with X₁ its derivative at the center. These are exact remainders, continuously extended there. Rationalizing the root gives

    s₁=−1/r, s₂=−(1+s₁²)/(s+s₀+s₁h),
    fhat=s₀+u shat, f₂=shat+s₂/2.

The even determinant of Y+E divided by h² is 3(M+pf)/2−4v²(u+1/2)². For Y−E write A=L+2f, B=M−pf, J=N−v(2u²−1). At the center A₀B₀=J₀² by 4v²+3v=3. The linear coefficient of AB−J² equals 4B₀/r+2s₀(k−(1+p)/r)+4v²=0. Thus the divided determinant is

    A₂ B₀ + A₀ B₂ + Ahat Bhat + 4v² − Jhat².

For ±W take the Schur complement of y. The first diagonal numerator is Ly−v²u². The second is My−s²=M(y+M−2s)−(M−s)². Since 3r/2−2f−2s vanishes to second order at the center, the latter numerator divided by h² is

    g=M(−2s₂−2f₂−3/2)−(k+3h)².

The cross numerator Ny−vf vanishes at the center. The final test is (Ly−v²u²)g−(N yhat−v fhat)²>0. The program checks these strict divided tests, the first pivots and the odd bound over the entire interval by recursive bisection, with [36 total leaves](experiments/reflection.txt) including the ends. Thus all slacks are positive definite off center and positive semidefinite there. The calculation is an enclosure on intervals, not sampling.

At the center the three active kernels are the storage coordinate lines by FRO1. The fourth kernel is the symmetric line with parity coordinates proportional to (−v/r,1,0). Its projector has nonzero off-diagonal entries in the storage basis. Equality forces every effect to be supported in its kernel, so completeness forces the fourth weight to zero. This also implies differentiability with zero right slope at onset within this family: any maximizing sequence approaching from above limits along subsequences to that coordinate strategy with constant score in visibility. Its affine slopes converge to zero, bounding the right difference quotients from above.

## OPEN

A transition before v₀ requires going beyond this family. Test phase misalignment, symmetry-breaking encoders and irreversible preprocessing. Neither a universal onset nor a device prediction follows.
