# CLOSED · Occupation audits for a pre-capture witness

## Record check

[Coverage](bibliography/). CP1295D allowed a false witness because encoder labels were untested. Replace the pointwise encoder tolerance with a statistical audit. All results DERIVED. Allocation and thresholds selected during analysis. This test addresses a resource witness, without the calibrated complex tomography of CP1295C.

## PA1296A · PROVED · Transfer from diagonal probes to arbitrary inputs

Use the six-mode register, A,B, Q and pointer of CP1295A. Given all history require one common channel from the register into pointer and remaining systems, including any initial pointer error, encoder, storage and register measurement. It may vary arbitrarily between runs. The pointer is a trusted seven-path output with exactly one particle, or a trusted erasure flag scored zero. Assume an isolated trusted choice of direct path or Fourier readout after the channel. No route information other than the input state reaches the channel. The binary register score is committed before revealing the readout choice. These conditions allow a fresh-environment dilation conditional on the past, including quantum memory uncorrelated with the fresh preparation.

Write its isometry as Σ_j |j⟩ V_j (with extra flags if necessary), where each V_j is a contraction. The binary score is a contraction O on the remaining system. Directly test a uniform occupation word x among all 64. Flag error if path +3 occurs for x≠A or path −3 for x≠B. Let p be its conditional probability. For U=V_{+3}, W=V_{−3}, define U₀=U|A⟩⟨A| and W₀=W|B⟩⟨B|. Then

‖U−U₀‖²_HS + ‖W−W₀‖²_HS = 64p.

The Fourier score X=2Y exp(−6it) of CP1295B has mean 2 Tr(O WρU*) by discrete orthogonality even for this unknown isometry. Replacing U,W by U₀,W₀ yields g z with z=2ρ_BA and |g|=|⟨UA,O WB⟩|≤1. The notation UA denotes U applied to A. For any density, including leakage, the absolute difference is bounded by

f(p)=2√(64p)+64p.

Indeed apply Hilbert–Schmidt Cauchy–Schwarz to the two cross terms after inserting √ρ. Their combined modulus before the factor two is ≤√(64p) since the squared norms of U₀√ρ and W₀√ρ sum to at most ρ_AA+ρ_BB≤1. Twice the remaining product is at most 64p. The leading constant is sharp at zero. Replace only the A pointer label by √(1−ε)|+3⟩+√ε|−3⟩, keeping the register word and other labels. At Slater input A and O=I the spurious mean is 2√(ε(1−ε)), while p=ε/64. Perfectly dark audits need not imply good power since sending all inputs to path zero always passes.

## PA1296B · PROVED · A 50000-shot decision with adaptive encoder errors

For each of N=50000 shots independently choose audit with probability h=.6, otherwise science. The input switch prepares the chosen occupancy standard or delivers the captured state on the same modes with no other accessible differences. The channel may try to discriminate those quantum states. Require no side channels. Stop without rejection on the first flagged audit. Otherwise form S as the average over all N of X times the science indicator divided by .4. Reject the Gaussian-mixture null when |S|>.84.

By PR1294A, survival with mean predictable audit risk above 6/(hN) costs at most exp(−6). On the complementary survival event concavity gives average f(p_i)≤f(.0002)<.24. For the null each fresh conditional register density is convex Gaussian, hence |z_i|≤.5 by DC1290C. The predictable mean of S has modulus below .74 even if the densities and responses drift. Each increment before averaging has modulus ≤5. Eight fixed projections control the centered complex deviation at radius .10 with probability of failure ≤8 exp(−N·.85·.10²/50), since cos²(π/8)>.85 and the projected interval has length ten. This uses the conditional Hoeffding argument in MS1292C. The sum is below .005. The process can be extended after a stop for this analysis. No conditioning on survival or fixed number of test trials is required.

For power suppose conditional p_i≤10^(−7) and the actual conditional science means have projection ≥.95 along one common fixed direction, unknown to the test. The probability of a flag is ≤.003 by summing conditional hazards. A one-sided shortfall .11 costs at most exp(−N·.11²/50), giving total miss below .01. The assumption on a common direction is essential for this power calculation. No phase reference is required by the final modulus threshold. Under arbitrary phase scrambling the protocol may be inconclusive.

Each shot prepares one register and one pointer electron. Thus 100000 subsystem preparations suffice, including all audits, with 30000 expected standards if continued through the horizon. This counts a multielectron register as one preparation. It excludes independent validation of the standard source, switching isolation and pointer optics. No calibration of the full channel or gain is inferred.

## PA1296C · PROVED · Before the aperture

Suppose conditional on each history the incoming state on the field CAR algebra is a mixture of even quasifree states. Couple to independent even quasifree environments by a linear canonical transformation, then restrict to the six captured modes without postselection. Each component stays quasifree: the joint product has block covariance and Wick factorization by even independence, and substituting the transformed linear fields in every Wick pairing preserves the formula. Restriction just selects the measured linear fields. The argument needs only finite lists of smeared fields and covers continuum inputs, pairing and thermal bath modes. Convex mixtures therefore satisfy B at the register. Under this capture model rejection tests the pre-capture null with the same false rejection bound. It does not localize the origin of correlations within the incident field.

For a quantitative power point use six identical independent AT1284B attenuators on matched FC1287C profiles with squared transfer s>1−1/70000. The matrix unit |A⟩⟨B| is up to ordering sign the product of three creations on A and three annihilations on B, since the strings are complementary. In its pullback every residual term vanishes by independent centered baths, each appearing only once. Hence z_out=s³ z_in up to a fixed channel phase. A unit-coherence input with ideal encoding, register Pauli product and fixed shared-field cancellation gives science mean modulus s³>.95 and zero flags for exact standards. Even with gain .999 and fixed differential overlap ≥.955 from CP1295B the product exceeds .95. This is an existence point under the specified model, not a measured power estimate.

## PA1296D · NO-GO · Attribution without a capture assumption

A capture channel that discards the field and prepares the same coherent register as the design point gives identical records on a Gaussian incident field. Standards inserted afterwards cannot distinguish this from faithful capture. Even a number-conserving unitary on the three-electron sector can rotate the Slater word A to (A+B)/√2 by a two-dimensional rotation extended by identity. Thus number conservation alone cannot transfer the witness upstream. A separate failure occurs if audit labels reach the encoder: use correct paths on audits and the CP1295D false encoder on science. No audit flags occur.

## OPEN

Bound interacting capture contamination and trusted readout errors. Determine how much phase information can be calibrated under the same budget beyond the one-sided witness. No experimental or priority claim.
