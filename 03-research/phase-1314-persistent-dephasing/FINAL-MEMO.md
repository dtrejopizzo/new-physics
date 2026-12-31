# CLOSED · Exact binary simulation distance under persistent dephasing

## Record check

[Coverage](bibliography/). MC1313D separated ideal records at unit retention. DPC1 used diagonal memory for a different estimation problem. Here a rotation of the protected axis saturates a classical constraint at zero retention. Example chosen during analysis. DERIVED, priority OPEN.

## PD1314A · PROVED · Four settings suffice for the classical constraint

Use MC1313C's path of independent SI1300A inputs, 0<r<1. Let X be the mean event probability at θ=0,π and Y the mean at θ=π/2,3π/2. Write h=1−r². Every classical inter-copy protocol with two uses satisfies

X ≥ h Y.

Indeed for a single branch the two response factors are a(1+r u·n) and b(1+r v·n), where n=(cos θ,sin θ), a,b≥0 and both real vectors have norm at most one by MC1313C. A zero factor contributes nothing. The second vector may depend on the first outcome, fixed on this branch. Then X−hY=ab r²(1+u₁v₁−h u₂v₂)≥0 by contraction of diag(1,−h). Integration over histories proves the claim. This includes arbitrary individual-copy POVMs and shared classical randomness, with settings hidden from the receiver. Conditioning the test on successful filtering instead would change the experiment.

## PD1314B · PROVED · Exact distance for an ideal two-use event

On the two stored modes let Δ be full occupation dephasing in a fixed basis and let the channel be λ id+(1−λ)Δ with 0≤λ≤1. No channel flag is supplied. Rotate into the X Pauli basis before storage and undo the rotation afterwards, using passive mixers. On the one-particle qubit this preserves the x component and multiplies y by λ. Use exactly MC1313D's unconditional event, counting filter failure as zero. Its projected effect is half the projector onto (|00〉−|11〉)/√2 in dual-rail notation. On that vector the XX and YY expectations are −1 and +1 and the mixed terms vanish. The two filter probabilities are each 1/10. Consequently

p(θ)=(1−r² cos² θ+λ r² sin² θ)/800.

Let d be the infimum over two-use classical protocols of the supremum over θ of binary total variation from p. Then

d = λ r² h / [800(1+h)].

Indeed X=h/800 and Y=(1+λr²)/800. An approximation of error ε can correct hY−X by at most (1+h)ε. For attainment take q(θ)=a(1−r² cos² θ) with a=(1+λr²/(1+h))/800. Filter each copy as before and measure its own first pair in the X basis. Accept the ordered signs plus then minus with independent thinning probability 400a≤1. Before thinning the event probability is (1−r² cos² θ)/400. The errors q−p at the X and Y axes are d and −d. They interpolate affinely in cos² θ. This proves optimality even on the four settings alone.

At zero retention every ideal passive protocol with this only memory is classically refinable by MC1313A. For every positive retention this one binary record is not. This is an existence threshold. The distance is for the specified event and path, not the optimum over all witnesses. For an implementation uniformly within TV η of this event the distance is at least d−η by the triangle inequality. No experimental precision is assumed.

## PD1314C · PROVED · A receiver using memory after every admission

Allow adaptive encoding and decoding by passive operations and exactly this storage channel independently at every boundary. There is no other deliberate quantum link. Use MA1312's physical field and fixed clock contract. First apply its uniform TV comparison δ≤50·10^(−9) with the register retained. In the fresh comparison expose independent Bernoulli channel flags for an upper information bound. They can be sampled before any data. At failed boundaries refine Δ by its occupation outcome as in MC1313A. At successful boundaries grant unrestricted within-block measurements for the upper bound on nonsingletons. This reasoning permits data-dependent decisions to leave memory empty, since potential successes are scheduled independently.

For N≥2 admissions the expected number belonging to nonsingletons is

B=2λ+(N−2)(2λ−λ²).

Each endpoint needs its one link and each interior vertex needs at least one adjacent success. Condition on all flags and exogenous noise. MC1313B gives trace at most r²[cN+(1−c)b] with b the actual number of nonsingleton vertices. Flags are parameter independent, so average this bound before periodic integration. Padding with ignored copies is allowed. Thus for N=98667, m=10, c=1/4 and r=.3 the physical worst mean squared chord risk is at least

1/[1+r²(cN+(1−c)B)/m]−4δ.

For 0≤λ≤1/400 monotonicity and the [exact check](checks/local.py) give a floor above .004418, exceeding MA1312C's .004415 upper bound. This conclusion also holds for ideal passive ports with δ=0. At λ=1 the estimate falls back to the unrestricted information bound.

## PD1314D · NO-GO · Record separation does not imply risk parity

Choose λ=1/400 and ideal passive ports. The binary distance equals 819/6112000000, strictly positive. Yet even using storage on every boundary this class cannot attain the interacting protocol's ten-phase risk under the admission contract. Thus failure of classical record simulation alone is insufficient for that precision target. This does not exclude smaller improvements over a passive receiver without memory. The ideal two-use witness is not a device-level demonstration on the noisy ports.

## OPEN

Control conditional information in long coherent blocks at high retention. In particular the flagged upper bound discards qubit dimension and gives no exclusion for perfect two-mode storage. Experimental detection of the small distance at weak retention is unverified.
