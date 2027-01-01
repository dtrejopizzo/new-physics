# Blind recovery from a prompt edge with erased late records
## Record check
[Design](DESIGN.md), [screen](bibliography/), [exponential lower submodel](../phase-2258-exponential-timestamp/LAW.md). Post-design improvement: differentiating a pilot density to estimate the response pointwise imposed excess smoothness near low flux. Instead control only the cumulative response and transfer all bin errors together. A separate worst-case error bound for each bin loses a factor K.

## BR2259A · CONDITIONAL · Erasure contract
Use ET2258A with fixed three coarse sectors, gain c_j≥.63, physical density f=2 sin²(πx), cumulative F and local quantile u=3F(x)−j+1. The response is an unknown common independent nonnegative lag with density k. Write a=F⁻¹(2/3), l=1−a. This is the largest sector length by reflection and monotonicity toward the center (F(1/3)<1/3). On [0,l] require 0≤k≤B, Lipschitz constant ≤B and k(0)≥κ>0. Take B≥4, κ≤1, including all mixtures of exponential rates in [1,2]. Longer lags need no smoothness. Erase timestamp and parity when Y>1. Count all attempts. We use only on-time outcomes whose physical timestamp belongs to the same sector as the independently supplied coarse label. No access to unblurred fine time. The signed parity vector of ET2258B is generated before fine reporting. No external calibration source.

## BR2259B · PROVED · Internal calibration
For the last sector shift time by a. The on-time density per surviving last-sector input is the subdensity
    p(t)=∫₀ᵗ r(t−s)k(s) ds,   r(t)=3f(a+t),   0≤t≤l.
Do not condition on successful reporting. The leading edge r(0)>0 is essential. With m pilot attempts, form the empirical density estimate at t using weights (3/q) h⁻¹ (4−6v) for on-time last-sector hits with v=(Y−a−t)/h in [0,1] on the left half. On the right half reverse the sign of v in its definition. Average over all m, with zeros otherwise. Take h=min(l/2,m^(−1/5)). The kernel has mass one and first moment zero. Since p'=r(0)k+r'*k is uniformly Lipschitz, squared bias is O(h⁴) by Taylor's inequality. The second moment per attempt is O(1/h) by bounded density. Thus expected squared L² error is O(m^(−4/5)), endpoints included.

## BR2259C · PROVED · Stable quantity
Fit k̂ by least squared L² discrepancy of r*k̂ to the pilot density over the compact class on [0,l] in A, ignoring the tail. For measurability choose the first element of a fixed countable dense subset within m⁻¹ of the infimum in L² norm. Equivalently a finite uniform net of mesh m⁻¹ suffices by convolution continuity. By comparison with truth, E||r*(k̂−k)||₂²=O(m^(−4/5)). Put D(t)=∫₀ᵗ(k̂−k). Integration by parts gives
    r*(k̂−k)=r(0)D+r'*D.
For any Volterra convolution with bounded kernel M in absolute value on length l, its nth power has L² operator norm ≤(Ml)^n/n! by simplex integration and Young's inequality. Hence the inverse exists by Neumann series with norm ≤exp(l||r'||∞/r(0))/r(0) after scaling. Consequently E||D||₂²=O(m^(−4/5)). No derivative estimate of the pilot is required.

## BR2259D · PROVED · Joint transfer to the field
Work within each sector [s,s+d] in shifted physical coordinates, d≤l. Set w(x)=3f(s+x) z_j(u(s+x)), extended by zero. Its total variation is ≤18 as in ET2258C. The complex parity subdensity divided by c_j is k*w on [0,d]. Therefore
    ||(k−k̂)*w||₂ ≤ 18 ||D||₂
by integration by parts as convolution with the signed derivative measure of w, including endpoint jumps. Only lag arguments in [0,d] are used.

Partition u into K equal bins. Let b_i(u) be the triangular bump of height 4K supported on the central half of bin i, with unit integral. Put ψ_i(x)=b_i(u(s+x)). Solve
    ∫ₓᵈ k̂(y−x) W_i(y) dy = ψ_i(x).
Both sides vanish at d. Differentiation reduces this to k̂(0) W_i(x)+∫ₓᵈ k̂'(y−x)W_i(y)dy=−ψ_i'(x). The same Neumann estimate after reversal gives W_i=A ψ_i' for one common linear operator of norm ≤exp(B l/κ)/κ. Absolute continuity gives the original identity back. By change of variables, ||ψ_i'||₂²≤6∫|b_i'|²du=768 K³. These derivatives have disjoint supports. For any input error e, Bessel's inequality therefore gives
    Σ_i |〈W_i,e〉|² ≤768 K³ ||A||² ||e||₂².
This simultaneous estimate avoids division by the vanishing endpoint density.

## BR2259E · PROVED · Risk with no response oracle
Use n=N−m fresh attempts. For bin i average the signed two-coordinate parity vector times (3/q) W_i(Y−s) on matching sector reports with Y in [s,s+d], zero otherwise. The conditional mean divided by c_j is the b_i-weighted phase average plus the pairing of W_i with (k−k̂)*w. The latter contributes O(K² m^(−4/5)) to expected mean squared error averaged over bins by C–D. Each variance after division is O(K³/n) by bounded report density and D. The bump average differs from every phase vector in its bin by at most 1/K by the Lipschitz condition. Normalize each estimated vector directly, choosing a unit fallback at zero. This removes the unknown positive gain and increases squared distance to the true unit vector by at most factor four. Summing yields
    R ≤ C [K^(−2)+K³/n+K² m^(−4/5)].
Choose m near N/2 and K near N^(1/5). All constants are independent of the particular lag density in A. The pilot uses unknown signals only.

## BR2259F · PROVED · Sharp order
The worst integrated squared chord risk is of order N^(−2/5). For the lower bound choose rate-one exponential lag and reveal the kernel, every late report and parity. ET2258E at b=1 bounds even this stronger experiment below by a constant times N^(−2/5) using middle-sector sign tents. Erasure is a parameter-independent degradation. This matches E without implying equal constants. Only the early part of the response needs estimation for this task. Its unrestricted tail is not generally identifiable, for example two densities agreeing through lag one with the same remaining mass can redistribute it beyond one.

## BR2259G · NO-GO · Dead time
Remove prompt positivity and allow a density identically zero through lag δ>0, for example a triangular density of base length two starting at δ. Even retaining an overflow flag does not help on the terminal interval x>max(a,1−δ). There choose opposite signed double tents in local quantile, zero elsewhere. No timestamp there is ever kept. Erased reports have identical laws under both phases, and even a retained coarse parity would average to the same complex mean by symmetry. Equal-prior risk is bounded below by one quarter the positive integrated squared chord separation. Thus a fixed blind delay can destroy consistency. This does not classify kernels vanishing only at zero.

## BR2259H · NUMERICAL · Algebra checks
[Exact replay](checks/control.py) checks boundary kernel moments, triangle derivative scaling and powers of N in the [output](experiments/control.txt). The scale test does not implement the nonparametric fit or certify a finite hardware advantage. The Volterra norm estimate may be large. Independent priority, analog coarse routing and physical realization remain open.
