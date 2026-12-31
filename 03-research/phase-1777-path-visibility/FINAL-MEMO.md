# CLOSED · The readable path and the inaccessible environment
## Record check
[Screen](bibliography/). Change [1776](../phase-1776-radial-erasure/FINAL-MEMO.md) by measuring the trit instead of reversing the sorter. Matrix optimization, support formula and grid added during analysis. Priority OPEN.

## PV1777A · PROVED · Sharp conditional law
Fix a correctly labeled center n. Retain the radial transformations of 1776 and only the B equal angular sectors after independent additive angular jitter ξ. Each path j=0,−,+ (center, lower, upper) carries a pure tag in readable K times inaccessible E, written as a coefficient matrix C_j from E to K with squared Hilbert–Schmidt norm one. Take finite tag dimensions. The readable path trit itself remains orthogonal. All other records are discarded. Allow any joint POVM on trit and K conditional on sector. Omit the absent lower leg at zero. Set
    S=C_0 C_0*, T_j=C_0 C_j*, h=sinc(π/B)|E exp(iξ)|,
    a_−=h√(n/2) A_n,n−1, a_+=h√((n+1)/2) A_n,n+1
using the radial overlaps of 1776 B. For report modulus ≤R the minimum error is 2n+1 minus
    max_{0≤M≤R²I} [2 Σ_j a_j ‖√M T_j‖₁ − Tr(SM)].
Here and below sums over j denote the two legs. This optimizes the conditional loss, not a global alias prior.

Indeed sector probability on each individual mode is 1/B. Integrating the adjacent products over each blurred sector multiplies them by h/B and opposite phases (the first Fourier coefficient times the midpoint phase). Absorb those phases by rephasing the two path blocks separately. Thus all sectors give the same optimization in the [1770 A identity](../phase-1770-orbital-parity/FINAL-MEMO.md). Dilate a sector POVM with mutually orthogonal isometries V_0,V_−,V_+ from the input blocks and multiplication report Z. The second moment costs Tr(SM) for M=V_0*|Z|²V_0. The gains involve Re Tr(V_j* Z_j V_0 T_j) where Z_−=Z and Z_+=Z*. Both Z_j V_0 have Gram M, so contraction against V_j bounds each trace by ‖√M T_j‖₁ by singular value decomposition.

Attain both bounds together. Copy the center vector equally into three output blocks l=0,1,2. Put Z_l=ω^l√M with ω a primitive cube root. Copy the lower and upper vectors with factors ω^l and ω^(−l) respectively and independently chosen unitaries U_j on K. The three isometries are orthogonal by root sums, and V_j* Z_j V_0=U_j*√M. Choose the polar unitaries of √M T_j extended on kernels. Measure the spectral resolution of Z, which is normal. Compactness gives attainment. No separate incompatible optimization of neighbors is needed.

## PV1777B · PROVED · Support law and counterexample
Without a radius cap the gain simplifies to
    Σ_j a_j² Tr(C_j P C_j*) + 2a_−a_+ ‖C_− P C_+*‖₁,
    P=C_0* S^† C_0,
where † denotes the Moore–Penrose inverse here. P projects onto the row support of the center. To see this replace √M by an arbitrary matrix Y using polar decomposition, since both norms and the cost depend only on Y*Y. Dualizing each trace norm yields the maximum over two unitaries of
    2 Re Tr(Y D) − Tr(Y S Y*),   D=Σ_j a_j T_j U_j*.
Since ran D lies in ran S, completion of the square gives Y=D* S^† and value Tr(D* S^† D). The relative unitary maximizes the cross term by the trace norm. Unbounded reports cannot improve this finite optimum since radial clipping converges in the center second moment and hence in both cross terms. For a finite cap the uncapped value survives exactly when some maximizing unitary pair has ‖D* S^†‖≤R by restriction to the support of S.

Fixed radius r instead gives gain 2r Σ a_j ‖T_j‖₁−r². For pure inaccessible tags (scalar K), optimizing r already attains the unrestricted result. For mixed leakage even identical adjacent trace norms can hide different performance. Take C_0=diag(√p,√(1−p)), C_−=C_+=diag(1,0), 0<p<1. Each trace norm is √p but unrestricted gain is (a_−+a_+)², versus p times that for optimized constant radius or pure tags of overlap √p. The required peak is (a_−+a_+)/√p. At p=0 the gain vanishes. Thus recovery by rare large reports is singular and a finite cap matters. A separate irreversible copy of each path in orthogonal environmental sectors kills both T_j.

## PV1777C · CONDITIONAL · Finite receiver
For scalar K assume known aligned positive overlaps ≥v and independent symmetric jitter with second moment ≤σ² radians squared. Then h≥sinc(π/B)(1−σ²/2) by the cosine bound. The root measurement in A uses a single Fourier mixer on the trit and classical phase correction from sector and mixer port. All three ports count. Relative to 1776 replace three inverse-sorter slots by one mixer, leaving ten slots plus readout and latency. This keeps the existing branch dilation and exact sorter assumptions. For each label through 11 take the rounded lower radius in the replay. Charge labels 12–15 and aliases as before. The 1776 log-scale error transfer is unchanged because tags have norm one and the angular channel is a fixed postprocessing. Add .005 for log-scale error ≤1/4000 and .0056 for independent whole-run faults ≤10⁻⁴ with capped reports. Unknown phase offsets are not covered.

## PV1777D · NUMERICAL · Decision
[Rational replay](experiments/local.txt) uses the 1776 lower overlap and sinc methods. With v=.999 and σ=.03, 64 sectors give ≤.374436 and 128 give ≤.372845 versus .75. The .998 row is inconclusive. These are sufficient budgets, not measured tolerances. OPEN — calibrate the tag support and phase without assuming an oracle, price rare outcomes and test a physical conditional dilation. No full pillar closure.
