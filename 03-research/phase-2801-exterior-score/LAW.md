# A centered exchange on the actual exterior
## Record check
[Screen](bibliography/), [flagged score](../phase-2800-flagged-score/LAW.md), [access](../phase-2797-contrast-supply/LAW.md), [sharp moments](../phase-2777-source-geometry/LAW.md). Reopen 2800-7. Probe and path selected by exploration, then fixed for exact bounds. The earlier 2791 correction affects the physical derivative, not these integrals.

## EX2801A · CONDITIONAL · Interface
Take the sharp PV2778 submodel of CS2797A. Use full-line normalized source columns F=[U,W] of SG2777B and incident vectors f±=F(1,±i)ᵀ/√2. Let Q select the aperture and A be the sharp filled-sea projection, so AF=0. Time is centered as in the moment calculation. Grant any passive terminal capture with transfer R and vacuum completion, ||R(I−Q)||_HS≤l=.0000065. Only retained modes and classical records are accessible. This relaxes the static port constraint, so it includes the nominal 3.5 device. Use fresh trials with classical adaptive choices and joint retained readout. No extension to unknown nonzero temperature without the sharp endpoint in the uncertainty set is asserted.

## EX2801B · PROVED · Exterior geometry
Put L=(I−Q)F. Its Gram is G=I−F*QF. Its common sea occupation matrix is B=L*AL=F*QAQF since AF=0. Both matrices are real by conjugate reflection. Thus the lost columns need not be orthogonal, equally strong or empty. They probe the actual part outside the aperture, not all inaccessible internal ports.

Choose h=conjugate-reflection of g, where g=L(1,x+iy)ᵀ/√2 and x²+y²≤1. Here x,y are only probe coordinates. Write r=||g||²=||h||²≤1, s=g*Ag=h*Ah, P=|g*f₊|²=|h*f₋|² and N=|g*f₋|²=|h*f₊|². With a,b,c the diagonal and off-diagonal entries of G in that order,

    4P=(a+cx+by)²+(c+bx−cy)²,
    4N=(a+cx−by)²+(c+bx+cy)².

The replay uses the analogous real quadratic forms in G and B for r and s.

## EX2801C · PROVED · Centering
Write T=a†(g)a(h), with the convention 〈T〉=h*K g. For the two endpoint Slater covariances K±=A+f±f±*, the expectations coincide: in the real frame a quadratic form with the same vector on both sides of a transpose annihilates the antisymmetric difference. Put T₀=T−〈T〉I. The absolute transition amplitude between the orthogonal Slater vectors is P by the CAR. Wick contraction gives

    〈T₀T₀*〉₊=〈T₀*T₀〉₋=(s+P)(r−s−N)=D.

Indeed 〈TT*〉=〈n_g〉(r−〈n_h〉)+|〈T〉|², without orthogonality of g and h. Centering removes the last term. Thus the same denominator works for every physical mixture weight. The operator used for the purification need not be a measured effect.

## EX2801D · PROVED · Leakage
Represent the full retained rows by a coisometry after adding blank inputs. Project g and h off that row space. Each change has norm at most l because these probes have only exterior support and norm at most one. The resulting exchange with the original scalar subtraction differs from T₀ in operator norm by at most 2l by CAR norm bounds and telescoping; it acts on inaccessible slots. Its transition amplitude is at least P−2l, while each quadratic expectation is at most D+4l√D+4l²≤D+6l+4l² since D≤1. Adjust the phase to make the transition real. FS2800C's label rotation therefore bounds measured and quantum Fisher information at physical mixture coordinate y₀ by

    I(y₀) ≤ [1−(P−2l)²/(D+6l+4l²)]/(1−y₀²)

for P>2l. No assumption of a reset of the exterior sea or independence across temporal cuts enters.

## EX2801E · NUMERICAL · Probe choice
The [replay](checks/control.py) repeats SG2777C's degree-70 moment contraction for the sharp Gram and finite Hilbert form using the same π and profile remainder estimates. The full grid of exploratory coordinates in hundredths includes points outside the disk and is used only for selection (the ratio is invariant under common normalization at zero leakage). The fixed rational witness (.49,.48) is inside the disk. Using the inherited form errors below 10⁻¹⁴ per entry, r and s change by at most 2·10⁻¹⁴ each, and P,N by less than 5·10⁻¹⁴ each by contraction of G. Products in D have factors at most one before rounding. The replay subtracts 10⁻¹² from P and adds it to D before the leakage correction. The [output](experiments/control.txt) gives a factor below .100729, compared to .124072 for the unrotated probe (0,1). This is not a global optimum. Only the rational witnesses certify the inequalities.

## EX2801F · PROVED · Paid consequence
Use visibility .8 and offset −.32 times the unknown target on [−.35,.35]. Targets then have absolute slope .48, |y₀|≤.168. Standards have absolute slope .32, |y₀|≤.752. The larger squared slope divided by one minus squared coordinate bounds the path factor. The rational grid minimizes this sufficient penalty among the tested paths. With PV2778E score addition, 100000 attempts and prior information π²/.35², the worst-case risk exceeds .00040505. This is stronger than the previous .0002109 floor and remains below .002035. It is a lower bound on risk, not an increase in experimentally measured information.

## EX2801G · OPEN · Missing constraint
The two exterior probes do not use the port spectrum, the in-window modes discarded by R, or all exterior sea correlations. Test a larger lost subspace generated by alternating the sharp sea and exterior projections, with a finite residual check. A certificate for the relaxed aperture alone may be limited by achievable ideal receivers.
