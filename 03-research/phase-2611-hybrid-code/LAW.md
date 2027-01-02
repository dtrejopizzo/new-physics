# Recycling a measured monitor can beat the single-cell optimum
## Record check
[Design](DESIGN.md), [screen](bibliography/), [CC2610](../phase-2610-collective-contrast/LAW.md). Reopen 2610-7 with arbitrary local instruments and a two-cell encoder. The numerical operating point was selected after deriving the code.

## HY2611A · CONDITIONAL · Resource
Keep the CC2610 score and equatorial monitors. Write t=r/2, p≥1/2 for the X probability after relabeling, and l=ν². Each cell stores one qubit through independent isotropic depolarization (Bloch contraction ν). Classical records are free. Before disclosure allow arbitrary instruments into the stated cells, without another surviving quantum register. After disclosure allow joint readout. Use information per monitor for t divided by q. Multiply by q/4 for information about r per preparation. The electronic data are fixed; this prices neither gates nor timing beyond the cell count.

## HY2611B · PROVED · Exact one-cell law
The optimum is max{p A,B}, where A=1/(1−t²), B=l/(1−lt²). Refine the instrument to single Kraus branches by recording the Kraus index, which cannot reduce information. For continuous outcomes use positive Choi matrix densities against their trace measure, splitting their square roots into columns. Factor each effect as w(I+u·σ), with Σw=1, |u|≤1. The polar unitary is irrelevant by isotropy and disclosed branch. A miss is parameter independent. Conditional on a hit the axis j and signed electronic result s give input (I+s t σ_j)/2 as in DN2609C. Normalize branch contributions by w, and put x=s u_j, D=1−|u|², h=1+tx.

Before noise the unnormalized output is (hI+v·σ)/2 with v=u+t b. Multiplying the square root filter in its eigenbasis gives b parallel component equal to that of the signed axis and perpendicular component scaled by √D. Thus |b|²=D+x², v·b=h x+tD and |v|²=h²−D(1−t²). After noise the vector is νv. Its maximal Fisher contribution, including branch mass, is

    [ l(D+x²) + ((1−l)hx−l t D)² / ((1−l)h²+l D(1−t²)) ] / h.

Indeed solving the symmetric derivative equation for scalar plus Pauli vector gives scalar (hx−l v·b)/(h²−l|v|²) and vector ν(b−scalar·v)/h. Tracing against the derivative yields the expression; Cauchy-Schwarz and spectral measurement give optimality as in DN2609B. Take l<1 first. For fixed x this is convex in D on [0,1−x²] since the squared affine term over positive affine denominator is a supremum of affine functions (y²/z=sup_a 2ay−a²z).

Average over s. At D=0 the value is x²/(1−t²x²)≤x² A. At D=1−x² the filter commutes with the signed axis. The average equals the information from a latent bit of mean t observed through two conditionally independent signs of reliabilities |x| and ν: their probabilities are [1+ij|x|ν+t(i|x|+jν)]/4 for i,j=±1, by resolving the output in the common eigenbasis and absorbing s into the readouts. Subtracting their information from A gives

    A (1−x²)(1−l) average_i h_i / [h_i²−l(t+i|x|)²],    h_i=1+i t|x|,

where the average applies to the entire fraction. This follows by summing the conditional variance of the latent score (bit−t)/(1−t²) or direct differentiation. The average is at least 1/(1−lt²): use reciprocal convexity with denominators divided by h_i, whose average is (1−l)+l(1−x²)(1−t²)/(1−t²x²)≤1−lt². Thus the parallel value is at most x² A+(1−x²)B. The convex chord yields x² A+D B throughout. Averaging axes bounds each branch by p|u|² A+(1−|u|²)B. Summing proves the claim since both endpoints are attainable. At l=1 direct ideal storage already attains the input information A.

This also bounds independent single-cell encoders with classical feed-forward before disclosure. The early branch probabilities are parameter independent on averaging the hidden signs. Conditional on previous branches the next fresh input has the same ensemble. The chain rule for the final classical labels and additivity of the conditional product-state information (sum the local symmetric derivatives, whose normalized means vanish) give the sum bound even with joint final readout.

## HY2611C · PROVED · Strict two-cell separation
Project the second monitor onto X and record the bit. Reset its cell and encode the first monitor isometrically by sending the two X eigenstates to the corresponding equal X strings of length two. This is a coherent copy of a basis, not cloning of arbitrary states. It requires a reset or outcome-dependent rotation and an entangling gate before storage. No electronic result or axis is yet available.

After storage measure the equal versus unequal X-string sectors. Equality has mass a=(1+l)/2 independent of t: the input code has XX=1 and noise multiplies this by l. An X tangent on the input maps to the difference of the two equal populations, contracted by ν because it is represented by (XI+IX)/2. A Y tangent maps to off-diagonal coherence between the two equal strings, contracted by l because it is traceless on each factor. The unequal sector has no tangent. The equal sector therefore has signed Bloch amplitude tν/a or tl/a in a known basis. Measuring that basis after disclosure gives the first monitor value

    C=a [p l/(a²−t²l)+(1−p)l²/(a²−t²l²)].

The second contributes pA, so the per-monitor value is (C+pA)/2. This also holds with misses by independence. At t=0 and l=p in (1/2,1), the excess over both endpoints is p(1−p)(2p−1)/[2(1+p)]>0. Continuity gives an open finite-contrast separation. The formula is for this construction, not an optimality certificate over block instruments.

## HY2611D · NUMERICAL · Finite point
At p=l=3/4 and t=1/8 the early and raw delayed values are 16/21 and 192/253. The code gives 2477264/3141075, a relative gain 5254/149575 over the better value. This t corresponds to r=1/4, for instance η=1, visibility squared 2/3 and sea contrast 3/4 in the ideal unit-capture limit. A strictly subunit example is η=4/5, visibility squared 4/5 and sea contrast 3/4, since r=a_source²(2p_sea−1)/[2(2−η)]. The parameter choices model a local derivative with capture held fixed.

## HY2611E · NO-GO · Balanced check
At p=1/2 and t=0 the encoded first value is l. The pair average is then (1/2+l)/2, never above both endpoints. This rules out a universal gain for this code, leaving other block encoders open. If the axis is known before encoding, immediate measurement already attains A.

## HY2611F · NUMERICAL · Replay
[Checks](checks/control.py) evaluate the two operating points and commuting-filter inequalities. [Output](experiments/control.txt). Independent priority, gate errors and physical reset costs remain open.
