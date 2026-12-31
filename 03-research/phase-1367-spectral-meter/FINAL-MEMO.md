# CLOSED · A quadratic spectral meter for uniform collective depth

## Record check

[Coverage](bibliography/). DERIVED, priority OPEN. Retain the two directional experiments, ideal invariant instruments and entire stationary reference family of [RP1366](../phase-1366-reversed-pointer/FINAL-MEMO.md), including unknown |γ|≤1. Use ρ for the common null, S_γ for the radial score and T_z for the signed one. Keep separate local Fisher benchmarks J_γ and D x. All generators are direct sums on the domain of square-summable block images. Each operation below preserves each individual excitation label. Constants were chosen after bounding moments.

## SM1367A · PROVED · A rotation sensor with zero radial response

For a fixed unit learned direction v let T=T_v and U_φ=exp(−iφT). Use only sector h=4 for the sensor. Write P for its projector and R=PρP restricted to this sector, with endpoint eigenvalues p₄,p₀ and middle eigenvalue p₂ as in RI1362. Set

f(t)=t²−(p₀+p₄)t,   g=(p₀−p₂)(p₂−p₄)>0.

Then f(R)=−p₀p₄ I + g |m⟩⟨m| for the middle vector m. This filter is insensitive to **all endpoint rotations**, even though R itself is sensitive. In particular [f(R),S_η]=0 on the sector for every complex |η|≤1.

Write λ=‖Tm‖=(12/37)√(12|v₁|²+2|v₂|²), b=Tm/λ. Let A=i(|m⟩⟨b|−|b⟩⟨m|), extended by zero. On two copies use the self-adjoint meter

M = ( (A⊗P)F + F(A⊗P) )/4 − (p₀+p₄)(A⊗I)/2,

where F swaps the two h=4 sectors and vanishes outside P⊗P. Its norm is ≤1. For any state τ its mean on τ⊗τ is tr[A f(PτP)]/2 by contracting the swap indices. In particular for τ=U_φρU_φ* the mean is

μ(φ)=g sin(2λφ)/2,

since U_φ m=cos(λφ)m−i sin(λφ)b. On |φ|≤1/8 its derivative exceeds 1/3000 by λ<2, √2>7/5 and cos(1/2)≥7/8. The lower estimate using only √2≥1 was insufficient for this chosen constant.

Now replace ρ before the rotation by exp(−it S_η)ρ exp(it S_η). The polynomial of the compressed state before rotation stays exactly f(R). Differentiation at zero yields

tr ρ⊗² [M_φ,S_η⊗I+I⊗S_η]=0,

where M_φ is the pullback by U_φ⊗U_φ. This identity holds for every hidden angle, with no need to know η when building the meter. It kills a collective mean term left uncontrolled by the single-link meter of RP1366.

## SM1367B · PROVED · Cross correction with the full radial score

Use the RP1366 signed pointer on 4n copies with support radius d=1/8. Split into two halves of n disjoint pairs each. Ignoring the signed report gives exactly the common hidden U_φ mixture. In each half measure the sum of the n meters by a Gaussian pointer of variance n. Invert μ on the clipped average to estimate φ for the opposite half. Conditional on φ the error δ obeys

Eδ²≤2·3000²/n,   Eδ⁴≤28·3000⁴/n²

by the bounded-reading argument of RP1366A. Correct each half using the other estimate and measure the total S_η for any fixed |η|≤1.

For the residual against this same score, split the report error into half errors before squaring and bound by twice the sum of squared errors. Each half residual depends only on its marginal effects. Conditional on φ the other estimate is independent of the target half, and forgetting the local meter reading represents its channel by a common ψ of law N(0,1/(4n)). Thus the effective unitary on each pair is

W=exp(iδ T_pair) exp(−iψ M_φ),

where a pair subscript denotes the sum over two sites. With B=W* S_η,pair W−S_η,pair the conditional half residual equals n E₀ B²+n(n−1)(E₀ B)², where E₀ uses ρ⊗². This product computation applies to the marginal only.

Let H=1+max(h₁,h₂). On these blocks ‖T_pair‖≤2H and ‖S_η,pair‖≤4H² by the RP1366 polynomial bound and corner β√(h(h−1)(h−2)(h−3))≤H² where present. Interpolate both angles by the same factor from zero to one. Derivatives of the conjugated score have norms bounded by 16H³(|δ|+|ψ|) and 64H⁴(|δ|+|ψ|)² by the product rule. The first derivative of the mean vanishes globally: the T term by parity and the meter term by SM1367A. Thus

E₀ B² ≤ 512 M₆(δ²+ψ²),   |E₀ B| ≤ 64 M₄(δ²+ψ²),

where M_j=2 E(N+5)^j for geometric signal number N dominates E₀ H^j by bounding the maximum by a sum of powers. These integrable bounds justify differentiation and all direct sums. Since Eψ⁴=3/(16n²), each half costs at most

R_* =512 M₆(2·3000²+1/4)+8192 M₄²(28·3000⁴+3/16).

The full residual against S_η is at most 4R_* independently of n, v and η.

## SM1367C · PROVED · Paid calibration and matching uniform depth

Use m_z=20000k adjacent pilots as in RP1366A, with V, v, P_z=3648/m_z there. Independently spend m=10⁶k pilots at c=1 on the endpoint. The signal (4,0) matrix element is l=−√24/[2(a²−4)^(5/2)] by the [RI1362 kernel](../phase-1362-radial-information/FINAL-MEMO.md), taking the fourth-power coefficient at w=0. The h=4 joint endpoint element is lγ/32 in the upper reference convention. Randomly measure Pauli X or Y on these endpoints with probability half each, zero outside. For the upper entry multiply the X outcome by 2 or Y by −2i respectively. The mean is twice the upper entry. Hence multiply this report by 16/l and project the sample average onto the unit disk to obtain η with

E|η−γ|² ≤ (32/|l|)²/m = C/m.

Use k batches of 4n unknowns with n=10³¹k for integer k≥1. Condition on the full pilot record, so the data informations add. The signed report retains the RP1366A bound since later steps preserve its marginal. For the radial report use twice the residual against S_η plus twice the centered additive score mismatch 4n |η−γ|²(J₁−J₀). With u=(m+m_z)/(4nk), relative losses including all launches obey

signed ≤ u + P_z + π²(1+P_z)/(16d² n D),

radial ≤ u + 2R_* /(nJ₀) + 2C(J₁−J₀)/(mJ₀).

The [check](checks/local.py) evaluates the exact geometric moments and [bounds](experiments/local.txt) both losses below 1/k. The receiver is independent of the true γ and z. The DW1364B converse remains uniform by RP1366. Therefore minimum maximum coherent batch size for both losses ≤ε is Θ(1/ε) over the entire disk, even for sequences of references changing with ε but stationary within a run. Total launches are unrestricted. The guarantee is local at the common null, with refreshed signs in the radial experiment. It implies neither a finite-budget advantage nor a universal uncertainty law.

## OPEN

Determine whether a bounded-degree spectral filter works for general invariant sectors, identifying which degeneracies destroy the linear law. Seek tighter finite-resource bounds and a physically priced implementation. Priority remains open.
