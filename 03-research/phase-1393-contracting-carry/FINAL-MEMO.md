# CLOSED · A local balance for imperfect quantum memory
## Record check
[Coverage](bibliography/). DERIVED. Start from [SC1391](../phase-1391-stopped-centralizer/FINAL-MEMO.md) and the no-branch example [IB1392D](../phase-1392-imperfect-boundaries/FINAL-MEMO.md). No perturbative closeness assumption.

## FC1393A · PROVED · Conditional score accounting
Use n independent copies with the two bounded noncommuting unit centralizer scores of SC1391. Divide them at arbitrary causal attempts into positive lengths T_j. Allow arbitrary collective operations inside each segment, a classical history and a finite-dimensional quantum carry of arbitrary size. At an attempt first allow any instrument and retain its classical outcomes. The entire remaining quantum carry then traverses a parameter-independent channel with no additional side output or quantum bypass. Require, conditional on each actual history, that its squared directional symmetric logarithmic derivative (SLD) norm contracts by a factor at most η<1 for both actual conditional tangents. It may depend on history. No assumption of independent attempts is needed. At the end decode to a classical record. Initial apparatus is parameter independent. Use ordinary measurable instruments with regular conditional states.

For clarity, at density ρ and tangent H the squared norm is sup over single-direction POVMs of classical Fisher information. In finite dimension solve H=(ρL+Lρ)/2 by L_ij=2H_ij/(λ_i+λ_j) in an eigenbasis with zero kernel block. That block of H vanishes by two-sided positivity. For each effect E, (Re tr ρEL)²≤tr(ρE) tr(ρLEL) by Cauchy, and spectral measurement of L attains tr ρL². These are first-order scores at the reference, without limits through changes of rank. Here the bounded centralizer input derivatives are dominated in order by a constant times the reference, as are conditional derivatives after normalization at almost every history. Thus null events contribute no first-order mass.

Fix a starting history and one direction. Write m for conditional expected length, u for incoming squared norm, F for classical Fisher information of all new segment labels including duration, v for expected outgoing squared norm before the channel, conditional on those labels. Set v=0 at final decoding and on branches reaching the horizon. Let F(a,b) use a times the fresh tangent plus b times the incoming memory tangent, with F=F(1,1). Then

Q(a,b)=a²m+b²u−F(a,b) ≥ 0,     Q(1,1) ≥ v.

Indeed one may append the optimal directional measurement of the outgoing memory to the labels. Its conditional scores are centered and add v to F at (1,1). For any such record the joint input score for length t is a W_t+b L on fresh factors and entering memory respectively. The effect Cauchy bound applies by the centralizer property on fresh factors: equivalently use the product state inner product on operators with vectors √E and √E(aW_t+bL). Summing the squared-vector terms gives a²m+b²u. For the fresh term use SC1391A with the initial memory frozen. For the memory term use completeness of the stopped effects padded to the horizon. For the cross term expand W_t into individual insertions. Summing all effects surviving to arrival i gives the survival effect on earlier copies and memory tensored with identity on i and later copies. Its pairing with W_i and L vanishes by centering of the single insertion. This also proves the bound without appending any measurement. Integration follows by finite label partitions or spectral measurement conditional on the finite output density and tangent.

## FC1393B · PROVED · Duration theorem
Let l=2n−F_X−F_Y for the full classical record. Omitting available labels can only increase l. Sum conditional quantities over both directions and all histories with their reference probabilities, padding absent segments by zero. Write U,V for total incoming and prechannel outgoing squared norms. The conditional score chain rule gives ΣQ(1,1)=l+U. Part A and contraction imply

V≤l+U,     U≤ηV,     U≤η l/(1−η).

Crucially, freezing the entering tangent costs only the seminorm triangle inequality for Q. In the direct sum over histories,

√(ΣQ(1,0)) ≤ √(l+U)+√U.

With the memory frozen at its conditional reference, each individual segment is an ordinary stopped measurement on fresh copies. Its two frozen deficits therefore sum to at least c m^(3/2)/√E[T_j²|history] by SC1391B. Jensen with weights m/n as in SC1391C now yields

l ≥ c [(1−√η)/(1+√η)] n^(3/2) / √(E Σ_j T_j²).

Thus for any fixed η<1 and l≤K√n, E max T_j ≥ n [c(1−√η)/(K(1+√η))]². A positive fraction of the horizon is free of attempts with positive probability. If every segment has length at most d, the fractional summed deficit is at least c(1−√η)/[(1+√η)√d]. Equalized deterministic batches discarding the carry attain order 1/√d by CD1368B, so the exponent is sharp for fixed contraction. The dependence on η is not claimed optimal.

## FC1393C · PROVED · Exact contraction without a complete branch
Take the amplitude damping channel of IB1392D with survival amplitude 0<s<1 and a=s². Its Bloch map is r=(x,y,z) ↦ r'=(sx,sy,az+1−a). For tangent w, put d=1−|r|², h=1−z, b=r·w. Solving the SLD equation with L=αI+β·σ gives α+r·β=0 and β+αr=w. Hence J=|w|²+b²/d for d>0. At purity b=0 and J=|w|² by taking α=0.

Direct expansion gives d'=a[d+(1−a)h²], b'=a[b+(1−a)h w_z], |w'|²=a|w|²−a(1−a)w_z². Weighted Cauchy therefore gives J'≤aJ. For d>0 the exact slack is

aJ−J' = a(1−a)(h b−d w_z)² / (d[d+(1−a)h²]).

For d=0,h>0 the second term in J' cancels the longitudinal subtraction. At the fixed pole h=0 purity forces w_z=0. A transverse tangent at the center attains the factor a. Thus the theorem applies for every fixed s<1 with coefficient (1−s)/(1+s), despite zero weight of any complete classical channel for s>0. At s=0 one recovers full replacement. At s=1 unrestricted carry can store every copy across a declared identity attempt in every gap and attain order √n by a terminal measurement, so a uniform positive coefficient through identity is impossible.

## Next dependency
A long gap between strict contractions does not bound carry dimension. An exactly preserved commutative sector can make the full contraction coefficient one even when transverse coherence decays. Test a version that credits such information to a classical record without assuming nondisturbing access to noncommuting tangents. All grand gates and priority remain open.
