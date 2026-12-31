# CLOSED · Cost of an internal phase reference

## Record check

Reopen [1154-2](../phase-1154-relative-disk-reference/FINAL-MEMO.md) with upstream phase-defined mixing. Unlike [426](../phase-426-internal-reference/FINAL-MEMO.md) and [1085](../phase-1085-schmidt-register-law/FINAL-MEMO.md), price universal synthesis of the calibration direction. [Checks](checks/) and [screen](bibliography/).

## IRC1155A · PROVED · Joint population conversion

Use [1153](../phase-1153-calibrated-disk-aperture/FINAL-MEMO.md) collection, unknown fixed downstream response and unsigned [FTS5](../phase-1084-flat-tail-separation/FINAL-MEMO.md) input. Write H for head 3 inclusion and V for tail 2 isometry, each from the D-dimensional register. Define

    X=VH*/D,    Lξ=ξX+conj(ξ)X*,    |ξ|=1.

The surviving derivative for x=ξ versus zero is t Lξ/3 before the common collector, since the other coupling has an unobserved tail. Write T for the linear map to the two mean scores, including the sea. Thus Aξ=T(Lξ)/3 in real coordinates. Obtain the zero mean b (the mean at x=0) by randomizing the sign of all tail modes equally. This destroys both couplings and preserves all diagonal blocks.

On these randomized copies mix H and V by the unitary sending H to (H+ξV)/√2 and V to (V−conj(ξ)H)/√2, fixing the complement. Subtract the state produced with −ξ. The result is (a−b_V)Lξ/3 by direct multiplication since the two diagonal weights before division by 3D are a=3/4 and b_V=q+τ(1−1/M)≤1/4+1/256. Thus subtracting means and dividing by the known gap gives Aξ. Use ξ=1,i. This consumes no external pilot state. It assumes an entangling two-bank unitary before collection and a known population gap.

## IRC1155B · PROVED · Separable synthesis price

Define cost as the infimum sum of absolute real coefficients representing Lξ by normalized product density operators across the two banks (equivalently separable mixtures). For M=D² the cost lies in [2√D,4√D].

Indeed put w_rs=√D (I tensor ⟨r|)V|s⟩ on Alice's tail. These form an orthonormal basis since the D² Weyl matrices divided by √D form an orthonormal matrix basis, so their vectorized rows are orthonormal too. Hence

    X = Σ_rs |w_rs⟩⟨h| tensor |r⟩⟨s| /(D√D),

where h is Alice's head 3. On any unit Bob vector y the compressed V has tail vector Σ_rs conj(y_r)y_s w_rs/√D of norm 1/√D. Thus the absolute product expectation of Lξ is ≤1/√D by its two-dimensional off-diagonal form. Pair a synthesis with Lξ itself and use Tr Lξ²=2 for the lower bound.

For the upper bound take C=ξ|w_rs⟩⟨h| and B=|r⟩⟨s|. For r≠s expand

    C⊗B + C*⊗B* = [(C+C*)⊗(B+B*) − i(C−C*)⊗i(B−B*)]/2.

Each local Hermitian factor has eigenvalues ±1 on its pair, hence cost at most four per summand pair after both halves. For r=s use (C+C*)⊗B of cost two. Sum with the displayed normalization. The lower bound prices exact channel-independent linear synthesis, not arbitrary calibration protocols or sample complexity.

These products can be sourced internally under additional ideal controls. Filter Alice onto h by counting all other source modes, retaining the no-click branch of probability a/3. Bob is then maximally mixed. Route Bob's electron into the desired pure state by a reset channel, e.g. coherently swap its mode index into a fresh blank D-level memory, then rotate locally. Rotate h locally as prescribed. This assumes memory initialization and upstream access to all source modes. Failures score zero and consume a shot. No claim of free reset or passive implementation of that swap is made.

## IRC1155C · PROVED · Counted risk and residual symmetry

For separable calibration sample a product term with probability proportional to its absolute coefficient, multiplying the readout by its sign and the total cost divided by a (success probability a/3 and target division by three). This estimates each scalar A entry with magnitude ≤4√D/a. For joint mixing randomize the ± branch and multiply by signed 2/(a−b_V), bounded by 5.

Allocate n=floor(N/8) independent trials each to four scalar entries and two settings each for b and the unmodified signal mean y. With common magnitude bound B for the entries, E||Â−A||²≤4B²/n and E||ŷ−b̂−tAx||²≤8/n. Minimize ||ŷ−b̂−tÂv|| over the disk. By minimality and σ_min(A)≥s, ts||v−x|| is at most twice the sum of the latter noise norm and t||Â−A||. Risk is ≤8(8+4t²B²)/(nt²s²), capped at one by switching to zero. For N<8 use zero. Thus joint mixing matches [1152](../phase-1152-continuous-coherence-budget/FINAL-MEMO.md) uniformly, and separate synthesis suffices when Dt² stays bounded. Neither bound certifies useful accuracy at 100000 trials.

If the common phase convention of every upstream operation is unknown, conjugate all operations by the same tail rotation, rotate the input accordingly and undo the rotation before collection. Intermediate rotations cancel exactly, including along each instrument branch. Hence the apparatus still supplies the phase convention. Diagonal population alone cannot fix it.

## Next decision · OPEN

Can a number-preserving passive instrument replace the clean register reset or entangling mixer without losing the uniform statistical rate? Price the control and memory resources. Priority and device realization remain open.
