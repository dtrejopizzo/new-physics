# CLOSED · Lossy dispersive three-port exchange

## Record check

[513-1](../phase-513-reference-calibration-rate/FINAL-MEMO.md) reopens with unknown energy-dependent response. [Search](bibliography/). Priority OPEN. The third input, phase ramp and raw-density estimator are post-design. This is a statistical theorem for independent fermionic inputs with stationary response. No interacting background or hardware realization is presumed.

## UTR1 · PROVED · What single inputs determine

Keep TPRX1 and RCR1 notation. On the source band the splitter is a pointwise unitary three by three matrix U(x) with first two columns u,v. Independent detection after scattering has unknown efficiencies η_a(x)≥η₀>0 per electron, even at equal ports. Require correct pairing, port and energy resolution, with nulls counted. Assume entries and efficiencies have bounded H¹ norms on the interval, so use continuous representatives. The independent unit phase noise on input two has the RCR1 derivative budget and kernel A with |A|≥κ>0. All calibration runs and signal runs have the same component laws.

Send h into each input separately, including the otherwise unused rail. On the band multiply each output density by γ to obtain D_aj=η_a |U_aj|². Sum over j to recover η_a by row unitarity. This step would fail with arbitrary unobserved internal loss. Put p_a=|u_a|², b_a=|v_a|², c_a=u_a conj(v_a). Then Σ c_a=0 and |c_a|²=p_a b_a. Require |J|≥j₀>0 for J=Im(conj(c₀)c₁). The sign is constant by continuity.

Set the common phase to make c₀ positive. Then Re c₁=(|c₂|²−|c₀|²−|c₁|²)/(2|c₀|), Im c₁ has the remaining length with either sign and c₂=−c₀−c₁. Write c=e^{iθ} C for the selected oriented triangle. Thus C is known up to conjugation. The multiplier e^{iθ} need not be separately estimated.

## UTR2 · PROVED · Dual weights and the missing orientation

With componentwise multiplication write a=η p, b'=η b, X=η Re C, Y=η Im C. Then

    det[a,X,Y]=J ∏_a η_a,

since Re C cross Im C is the constant vector J and Σ p_a=1. Here the factors denote actual port efficiencies. Use the bilinear dot product and choose

    w=(Y cross a − i a cross X)/(2 det[a,X,Y]).

It annihilates a and η conj C and pairs to one with η C. The [exact check](checks/triangle.py) tests the determinant and dual identities on a rational nonuniform example, six loss permutations and both orientations ([output](experiments/triangle.txt)). The proof applies across the stated continuum.

For first input density ρ and second input the faulty h, uniformly order two detected records. On the band square their unnormalized port densities are

    P_ab(x,y) = [a_a(x)b'_b(y)ρ(x,x) + b'_a(x)a_b(y)ρ(y,y)
      − 2 Re(η_a(x)c_a(x) η_b(y)conj(c_b(y)) A(x,y)ρ(x,y))]/(2γ).

This follows by expanding the two-column antisymmetric determinant before independent thinning. Weight by −2γ w_a(x)conj(w_b(y)) and sum. Each direct term contains an annihilated factor. The conjugate cross harmonic vanishes, leaving

    K=Bρ,    B(x,y)=exp(iθ(x)−iθ(y)) A(x,y).

With h as first input multiply the result by γ to obtain B. With exp(ix)h instead obtain exp(i(x−y))B. Division by B therefore identifies ρ. The wrong orientation conjugates all three recovered kernels because the port densities are real. For the correct orientation the ramp residual (second pilot minus first pilot times exp(i(x−y))) vanishes; for its conjugate the L² norm is at least √2 κ by integrating 4 sin²(x−y) against μ². This gives a separated global orientation decision, even with unknown spectral phase.

## UTR3 · NO-GO · Intensity calibration and real pilots alone

Without a trusted complex pilot, replace U by its conjugate, all second-input phase multipliers by their conjugates and the unknown source by its conjugate in frequency coordinates. Single-input intensities and every full pair probability with a real first pilot agree by conjugating the determinant. Loss preserves equality. For example take the Fourier splitter, no phase noise and source (e₁±i e₂)/√2 for the real normalized Dirichlet sine modes of TPRX4. These sources are orthogonal with squared derivative energy 5/8. Thus for M²≥5/8 unlimited data of these kinds can miss orthogonal states. The obstruction concerns the specified pilot set, not the necessity of a particular ramp.

## UTR4 · PROVED · Paid nonparametric rate

Use l independent single electrons per input, m independent pairs per pilot type and n independent signal pairs, total 3l+4m+2n. Record all attempts and use raw frequencies of complete detections, without conditional renormalization. With fixed regularity and contrast bounds the following procedure has expected Hilbert-Schmidt loss

    O(l^(−1/3)+m^(−1/3)+n^(−1/3)).

First use equal-width single-input histograms with order l^(1/3) cells. Integrated squared variance is O(number of cells/l) by multinomial variance, squared bias O(cell width²) by the interval derivative bound. Project the nine estimates at each energy to a nearest admissible intensity vector (compact pointwise unitary image with the stated floors; resolve ties lexicographically). This increases error by at most a factor two. For each orientation the map to weights is uniformly Lipschitz there: row sums are bounded below, all |c_a|≥j₀ by the cyclic area identities, the imaginary square root in the triangle formula is bounded below by j₀, and the determinant magnitude is ≥j₀ times the efficiency floor cubed. The weights are uniformly bounded as well.

Estimate all real P_ab before applying these weights. Here is the extension of [TPRX3](../phase-512-three-port-reference/FINAL-MEMO.md) to these possibly nonpositive kernels. Each is a finite sum of ensemble products F(x)conj(G(y)) with bounded mean squared H¹ norms on both sides. For direct terms use ρ(x,x)=E|ψ(x)|² in H¹: the component derivative L² norm of |ψ|² is ≤2‖ψ‖∞‖ψ′‖₂ and its expectation is bounded by TPRX1. Products with response functions stay in H¹ by the product rule and one-dimensional Sobolev embedding. For cross terms take the independent packet and phase ensembles in ρ and A. Each factor is a packet times a unit phase times a bounded H¹ response; its mean squared derivative is bounded by the product rule, independence and the TPRX1 intensity bound. Conjugates obey the same estimates. The two pilots also satisfy these interval bounds.

Consequently a dyadic Neumann cosine block at scales r,s has nuclear norm O(1/(rs)) by the rank-one norm identity and Cauchy–Schwarz on the ensemble. Cell projection at resolution L costs O(1/L) in kernel L² and preserves these bounds through scale L by the RCR1 argument. The unsigned joint densities are bounded, so a test times a port-pair indicator has second moment bounded by a constant times the squared test L² norm. Apply the TPRX3 entry and median-net estimators to both triangular halves separately without Hermitizing these raw densities. For sample size t and L≥ceil(t^(1/3)), the same dyadic summation of min(rs/t,1/(r√(st))) for r≤s and its transpose yields O(t^(−2/3)) squared error. Use digital resolutions as above on separate trial groups.

Multiplying the raw estimates by bounded estimated weights costs the sum of these root errors and the single-input root error by expanding the difference against bounded true P_ab. Select the smaller ramp residual. On the wrong choice the sum of errors of the two pilot kernels is at least κ/√2 by UTR2, so its probability is O((l^(−1/3)+m^(−1/3))/κ) by Markov. On the correct choice apply RCR1's modulus clipping, division and physical projection. Charge at most √2 on the wrong choice after projection. This proves the rate. The construction assumes exact statistical postprocessing, without claiming numerical efficiency of the nets.

Balanced allocations preserve the cube-root exponent, optimal in total electron order by TPRX4 since source-independent calibration trials cannot improve that lower bound. This does not prove separate necessity of l at that order. At 100000 electrons an example allocation l=m=n=11111 costs 99999, but the asymptotic theorem alone gives no useful error certificate at that budget.

## OPEN

What sharp finite risk is possible with a realistic nonuniform splitter, finite energy bins and loss? Can calibration survive internal loss or crossings of zero triangle area?

