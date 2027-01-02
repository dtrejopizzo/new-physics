# Fixed adjacent blocks with destructive final readout
## Record check
[Screen](bibliography/), [triplet](../phase-2683-disk-holevo/LAW.md), [deadline](../phase-2685-memory-timeout/LAW.md), [delayed capture](../phase-2724-sector-calibration/LAW.md). Reopen 2724-5. No changes to the prior, incident family or accepted-copy budget.

## AP2725A · CONDITIONAL · Interface
Keep SC2724A–C. Pair the N=100000 independent accepted preparations in advance. Store at most one whole two-mode input until its partner arrives. Permit one arbitrary joint POVM respecting number in each input, with classical output only. No independent nondestructive herald of the selected sector required. This still assumes coherent storage and joint control. Denote by q>0.399 the probability of single occupation per input and by (x,y,z) the conditional Bloch vector. The planar bias relative to target and |z| are each bounded by r=1/15000.

## AP2725B · PROVED · Direct sum measurement
Resolve the following effects as one block diagonal POVM, including the block label. Each input decomposes into single occupation and its complement. If neither is single, return weight zero. If exactly one is single, measure X or Y there with equal probability, tensor identity on the complement, and output twice the signed axis with weight 1. Its planar mean is (x,y) and trace variance ≤4.

If both are single, use the DH2683F supplement. On the triplet take effects dφ dφ*/4 for dφ=(1,exp(iφ),exp(2iφ)) in the symmetric number-of-ones basis at four quarter turns. Add the singlet projector. Output √2(cos φ,sin φ) or zero on the singlet, always with weight 8/3. Fourier orthogonality gives completeness and the adjacent upper entries sum to (x−iy)/√2, giving mean (x,y). Singlet probability is (1−x²−y²−z²)/4 by antisymmetry. Thus trace variance is (3−x²−y²+z²)/2 ≤ (3+r²)/2. No independence of labels and state parameters is assumed.

## AP2725C · PROVED · Center information check
At the maximally mixed conditional qubit with planar Cartesian derivatives, no two-copy POVM has Fisher trace above 8/3. The singlet block has zero derivative, and the state family is swap invariant. Refine by sectors and rank one, which cannot lower information by score conditioning. A unit triplet vector (a,b,c) of effect weight t contributes t/4 times the squared planar expectation of the summed Paulis. That square is 8|conj(a)b+conj(b)c|² ≤16s(1−s) with s=|b|². Completeness gives sum t=3 and sum ts=1, so concavity yields 8/3. The four effects attain this since s=1/3 and the two terms align. This is a conditional center optimum, not global optimality of the physical receiver.

## AP2725D · PROVED · Random precision
Write W for summed weights. For W≥0.3N report the weighted average projected onto the target square, otherwise zero. Conditional on all sector labels the outputs are independent with common mean for positive weights. Thus on the good event the pre-projection risk is bounded by (4+4r²/3)/W + r². The mean μ=N(q+q²/3) is at least Nm with m=0.399+0.399²/3. Variance is at most 8N/9 by summing squared half ranges. By the centered log moment bound of SC2724D rescaled to range 8/3, the bad probability is at most exp(−9N(m−0.3)²/16)<2⁻¹⁰⁰.

Use 1/W=1/μ−(W−μ)/μ²+(W−μ)²/(Wμ²). On the omitted lower tail the linear approximation is positive. Therefore the good-event reciprocal integral times N is at most 1/m+8/(9·0.3·Nm²).

## AP2725E · PROVED · Finite minimax separation
Combining D gives scaled risk at most

    (4+4r²/3)(1/m+8/(9·0.3·Nm²))+Nr²+2N(0.15)²·2⁻¹⁰⁰ < 8.86.

This beats the [SC2724F](../phase-2724-sector-calibration/LAW.md) separate lower bound 9.35 and the thermal-only lower bound 8.88 whenever that class includes the specified 59–60 percent member. These are worst-risk comparisons. They do not imply pointwise gains or a robust hardware margin.

## AP2725F · PROVED · Control requirement
The particular joint effects cannot all be realized by local measurements and classical communication between the two inputs. Compressing any separable effect to the two single sectors preserves separability, but the conditional singlet projector has entangled one-dimensional range (no product vector). This rules out that implementation of the specified measurement, not all passive mixing between inputs. No preselection does not imply no memory.

## AP2725G · NUMERICAL · Control
[Certificate](checks/) checks scalar margins and the conditional weight identities. B–F DERIVED. Priority open.
