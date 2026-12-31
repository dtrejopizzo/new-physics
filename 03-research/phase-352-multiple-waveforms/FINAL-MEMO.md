# CLOSED · Three signals solve the line problem and escape it

## Record check

[351-1](../phase-351-decision-leakage/FINAL-MEMO.md) reopens beyond binary waveforms. [Search](bibliography/). Priority OPEN. Keep DRL1's fixed row design, truthful reward maximization, fresh open-loop white Gaussian observation and pointwise physical constraints. The line converse and orthogonal perturbation followed a search for tied settings in maximizing table pairs. The result concerns the worst classical simulator in a single history.

## MWF1 · PROVED · Exact optimum on any one-dimensional signaling architecture

Let g be the positive clipped response of CWN1 and r its norm at duration D>0. Write V(d)=2Φ(d/2)−1 for the TV distance of equal-variance unit Gaussian shifts separated by d. Maximized over feasible histories, commands with means on one affine line and arbitrary decoders, the exact reward is

    L(D) = [174 + 58 V(2r) + 56 V(r)] / 16000.

The same optimum holds if the decoder sees just one fixed unit projection, optimized over projections, even when the physical signals are not collinear. For a line the orthogonal noise has common law and supplies only private randomness. In either case the means lie in a scalar interval of length at most 2r by CWN1. Randomizing the encoder cannot improve a uniform deterministic upper bound: sample a waveform choice for each setting in advance independently of the fresh draw and average the resulting bounds.

**Upper bound.** Use DRL2 integer units including setting probabilities. At most 174 is earned by a single table, at most 260 by the better of two per setting, and at most 288 even with full setting revelation (18 times 16). These numbers are checked over the 256 tables and their pairs in the [program](checks/ternary.py). For a sharp reduction write the normal density φ(y−m) as the integral over 0<h<φ(0) of indicators that y belongs to the interval centered at m of length l(h) where φ(l/2)=h. For each h allow the decoder to know h. This only increases power to select a table. Use half-open intervals throughout, ignoring endpoints of zero measure.

Integrate y by writing y=u+j l with 0≤u<l and integer j. At each u every setting belongs to exactly one such grid point, since its interval has length l. All occupied points are in a common interval of length 2r+l. If it contains N grid points, the table reward summed over them is bounded by

    174 + 86 [N≥2] + 28 [N≥3].

Indeed even granting the best of those N tables independently per setting cannot exceed the three stated ceilings. The grid count is almost surely either the floor or ceiling of 1+2r/l under uniform u, with this mean by integration. Thus the integrated bound at that layer is

    174 l + 58 min(l,2r) + 56 min(l,r).

For l≥2r it is 174l+172r, for r≤l≤2r it is 232l+56r, and for l≤r it is 288l. Integrating in h gives the claim since ∫l dh=1 and ∫min(l,d) dh=V(d) by subtracting the overlap of intervals at separation d.

**Attainment.** Use the fastest pole, initial command zero and the three commands +min(P,St), −min(P,St), 0. Subtract common inherited response. In DRL2 order (0−,0+,1−,1+ on each arm), compare

    i=(+,+,+,− | +,+,−,+)
    j=(−,−,+,− | +,−,+,+).

Assign settings where i wins more reward than j to +g, those favoring j to −g and ties to zero. Four available decoder tables give the following grouped rewards in the order positive, negative, tie:

    i   (108,22,44)
    j   (22,108,44)
    k   (80,22,72)     k=(−,+,−,+ | −,+,+,−)
    m   (22,80,72)     m=(+,−,−,+ | −,+,+,−).

For scalar projection y along g take i above r/2, k between 0 and r/2, m between −r/2 and 0 and j below −r/2. Equivalently earn the baseline of i for positive y and j otherwise, then switch to k or m where the tie density exceeds the larger endpoint density. The baseline integrates to 174+86 V(2r). The switch adds

    56 ∫₀^(r/2) [φ(y)−φ(y−r)]dy = 56 V(r)−28 V(2r).

This yields the bound without access to h. The increment is strictly positive for r>0, so no binary waveform scheme achieves the scalar optimum, even at very short positive durations.

## MWF2 · PROVED · Two waveform directions strictly improve every line

Keep the two extreme commands and setting partition. Let K denote the zero-state two-pole map on [0,D]. It is injective by the two first-order equations. Choose the nonzero polynomial drive

    v(t)=t²−ct,    c=⟨K(t²),g⟩/⟨K(t),g⟩.

The denominator is positive by positivity of the impulse response. Scale by any positive factor at most min(P/||v||∞, S/||v′||∞). This respects the initial value zero, peak and slope. Use it instead of silence on ties. Its response f is nonzero and orthogonal to g. Put b=||f||. The projections y,z onto the two normalized directions are independent unit normals conditional on each command. Their mean pairs are (r,0),(−r,0),(0,b).

On y>0 choose the better of i and k under these densities, and on y<0 the better of j and m. Relative to i the gain density on the positive side in integer units is

    28 [φ(y)φ(z−b) − φ(y−r)φ(z)].

For each finite y>0 this changes sign with z because the likelihood ratio exp(bz−b²/2) spans all positive values. Integrating its positive part is therefore strictly better than taking the positive part after integration in z, which is exactly the line switch. The negative side is symmetric. This is an attainable strict improvement for every D>0 using three commands. It does not assume access to the setting at the decoder. Only the two noisy projections are needed.

In particular on 0<D≤2.26 the [CWN2](../phase-350-commitment-window/FINAL-MEMO.md) information-maximizing binary encoder is strictly suboptimal for the operational reward. The extra direction improves an actual decision without requiring maximal mutual information. This is a classical leakage comparison within the audit model, not a violation of a quantum preparation inequality.

## MWF3 · CONDITIONAL · Consequence for exposure

The [receipt](experiments/ternary.txt) reuses the DRL3 rational enclosures for the two normal arguments. The line optimum crosses .01161 in (4.505,4.506) by continuity and strict increase. At that crossing the explicit two-direction score is already strictly higher. It is continuous locally in D: rescale the polynomial to [0,1], use the displayed maximal positive scale, and use continuity of the convolution integrals and Gaussian densities in L¹. Hence an unrestricted encoder breaks the one-step bound even at some smaller duration. DRL3's 2.67 sufficient duration still holds. This is an obstruction to the proof condition, not a final false-positive probability.

## OPEN

Quantify the best attainable two-direction gain and bound the remaining gap to unrestricted decisions. Distinguish basis dimension from the number of codewords and from the number of trusted audit reads.
