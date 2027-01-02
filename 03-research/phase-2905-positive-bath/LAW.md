# A spectral edge removes the fixed-window floor
## Record check
[Design](DESIGN.md), [search](bibliography/), [blockade](../phase-2904-window-blockade/LAW.md), [design constants](../phase-2901-vacancy-risk/LAW.md), [earlier inversion](../phase-2634-packet-windows/LAW.md). Reopen 2904-7 with a support condition on the whole bath. Priority open.

## PB2905A · CONDITIONAL · Contract
Keep WB2904A with locked axes, fixed known input frame and reference, attempted pairs including failures, arbitrary predictable common bath drift, and known vacancy floor a>0. Change the bath: all negative-frequency modes are vacuum. This excludes a filled negative-frequency sea. Positive modes may have arbitrary correlations. Addition preserves negative vacuum. Permit one normalized smooth gate supported inside any fixed open interval I per trial, and a counter of constant efficiency η>0 without dark counts. Allow independent private label and gate choices and no bound on the gate derivative. The accessible interval is fixed even as N increases.

## PB2905B · PROVED · Dense compressed gates
Let P₊ project to positive frequencies. The image of smooth compact gates on I is dense in the positive subspace. Indeed a positive-frequency vector g orthogonal to all such projections vanishes almost everywhere on I. Its Cauchy integral ∫g(t)/(t−z) dt exists by L² duality off the real line and continues analytically through I since only the complement contributes (locally differentiate the kernel in L²). It is zero below the line and equals 2πi times the positive-frequency extension above: first integrate for smooth Fourier data supported compactly inside positive frequencies, closing the exponential contour above, then pass by L² continuity since the exponential decays at fixed positive height. The identity theorem makes it zero above too. Taking height to zero recovers g in L² by Plancherel. This proves density. The same argument applies in any smaller nonempty subinterval.

## PB2905C · PROVED · Four fixed settings
For each of the four unit incident A spinors f corresponding to ±X, ±Y, choose h_f smooth in I with ||P₊h_f−f||≤r=a/32. Put M=max(1,max_f ||h_f||). These four filters are fixed before data, using only the frame and a. Measure one h_f/||h_f|| uniformly each attempt. On click report the signed axis vector scaled by 4||h_f||², otherwise zero including failed injection. In any successful subnormalized state the expectation of the unnormalized occupation of h equals that of P₊h: the negative part annihilates the state vector in its representation by zero occupation and cross terms vanish by Cauchy. Thus the positive-frequency occupation approximation has absolute error ≤(2+r)r by CAR contraction. A click is a positive contraction scaled by η, so the score second moment is ≤16ηM²(1+r)². No joint measurement of the four gates is assumed.

## PB2905D · PROVED · Stable affine response
The ideal differences of the four input occupations have mean s_t x with s_t≥a by LC2902B. Each measured mean coordinate differs from ηs_t x_j by at most 2η(2+r)r. Affinity in x holds because the unnormalized preparation is linear. Taking opposite unit inputs shows each matrix entry differs from the ideal slope by at most the same amount. Thus the operator error is ≤4η(2+r)r<ηa/2. Every averaged slope has least singular value at least ηa/2. The error is common to standards and target at a given history. One need not send r to zero with N.

## PB2905E · PROVED · Paid uniform consistency
Use VR2901C with target probability .4 and each trine standard .2. Center the residual matrices by their predictable means. The conditional squared Frobenius norm of each centered increment in expectation is ≤K=16ηM²(1+r)²·65/6. Martingale orthogonality bounds the expected squared norm of the sum by NK. Disk minimization costs at most twice √2 times the matrix error in unnormalized residual. Dividing by Nηa/2 and squaring gives

    sup risk ≤ min(4, 6000 M²/(Nηa²)).

The supremum is over all admissible baths, histories under the common contract and disk targets, for fixed gates. This eliminates a positive minimax floor for any nonempty I. Conversely the vacuum versus full blocking family of VR2901D uses only U orbitals and is admissible. Its testing lower bound before loss still applies. Thus at fixed frame, a, I and η the order in N is exactly inverse linear. No optimal dependence on a, η or I is claimed.

## PB2905F · NUMERICAL · Checks
[Control](checks/control.py) bounds the perturbation and risk constants. [Examples](experiments/control.txt) illustrate sensitivity to hypothetical norm caps only. They do not certify any realized filter norms.

## PB2905G · PROVED · Why this does not make aperture free
For each f the approximation forces 1−r≤|〈f,h_f〉|≤||1_I f|| M. For fixed f the right factor ||1_I f|| tends to zero with the interval length. Hence M cannot be bounded uniformly for shrinking intervals. This argument bounds the cost of the supplied scheme, not the minimax cost of all receivers. A Fermi sea with occupied negative frequencies invalidates the compression step. OPEN — characterize a known filled sea plus positive excitations with unknown drift, including shot noise of the occupied modes.
