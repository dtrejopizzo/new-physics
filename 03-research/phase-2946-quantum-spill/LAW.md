# Energy and coherence of auxiliary detector modes
## Record check
[Design](DESIGN.md), [screen](bibliography/), [joint labels](../phase-2945-joint-leakage/LAW.md), [monitor](../phase-298-isolation-monitor/FINAL-MEMO.md). Reopen 2945-7. Replace the classical leak by a quantum register, not both at once. Operating constants selected before data.

## QS2946A · CONDITIONAL · Interface
Use JL2945's task, command order and budget with LF2944's honest gates. At each history the immediate reader may jointly measure the captured system S and a side register E with any POVM before the deadline. Only classical records survive. No outside preshared reference carrying input information. On validation require the marginal on S to be the trusted antipodal input followed by a label-independent channel. The joint state may be correlated. On estimation assume the auxiliary state depends on the full label and past public record only, factors from the delivered system conditional on the label, and contains no direct information on the unknown parameter at fixed label. Honest readers ignore E. The thermal comparison requires the same causal interface and contraction as before, e.g. a fixed extension on prepared inputs followed by the same supply channel.

At every history average over current private labels. Require mean auxiliary energy above ground ≤eΔ for a Hamiltonian with unique vacuum and gap Δ>0. Formally H is a nonnegative self-adjoint spectral multiplier with domain of finite second spectral moment. Use its closed form on the finite first-moment domain. H≥Δ(I−|0><0|) as forms, so the mean nonvacuum weight is ≤e. This controls the sum over all accessible modes if the whole joint Hamiltonian has this gap. The numerical cap is assumed independently on each task. It is not a joule specification without Δ.

## QS2946B · PROVED · Joint POVM bound
For fixed label x=(k,ξ), fold reporting after disclosure into a signed reward operator A on S⊗E with scalar rewards a=1−c, −d=−(1+c), or zero. The underlying POVM is common before disclosure. Let D denote its reward-square operator. Then A²≤D by compressing multiplication by the reward in a measurement dilation (or by operator Cauchy–Schwarz). In a purification split the input vector into its vacuum and orthogonal parts v,w with ‖w‖²=p. For θ>0,

    ⟨A⟩ ≤ ⟨v,(A+θD)v⟩ + (1/θ+a)p.

Indeed the cross term costs at most θ‖Av‖²+p/θ. Compress A+θD to the vacuum. Its rewards are a'=a+θa² and −d'=−d+θd². For 0<a'<d', replacing the subnormalized vacuum signal block by the prescribed marginal increases the upper allowance by at most d'p, since their difference is positive of trace p. This step permits entanglement on validation. The compressed POVM on S is label-independent prior to disclosure.

Put h=(a'+d')/2. Applying [SC2943C–D](../phase-2943-spherical-challenge/LAW.md) at penalty (d'−a')/(2h) gives the mean upper bound

    b = a'²/(2h) + h ρ + (1/θ+a+d')e,

where ρ is zero for the continuous ideal sphere, or the centroid variance allowance plus .001 for the finite table. The bound is conditional on past history, not on a successful report.

## QS2946C · PROVED · Sharp small-energy orders
On the ideal continuous sphere with fixed 1/√2<c<1, write b₀=(1−c)²/2. Choosing θ=√e in B gives excess O(√e), since the rational first term has bounded derivative near zero. For a matching example let X,Y be perpendicular measurement axes and f_j(k)=(|k·j|−c)₊. Send the auxiliary state

    √(1−e)|0> + sign(f_X−f_Y)√e |1>

with a fixed tie convention and energy Δ for |1>. Measure in the balanced plus/minus basis and choose X or Y respectively, then apply the optimal omission rule after disclosure. Both measurements precede disclosure, using only the chosen axis and outcome thereafter. Conditional mean reward is (f_X+f_Y)/2+√(e(1−e))|f_X−f_Y|. The two active caps are disjoint, so integration gives b₀+2b₀√(e(1−e)). This assumes access to vacuum coherence, for example a bosonic mode and a phase reference, not a parity-forbidden fermionic superposition.

With vacuum/nonvacuum coherence removed the cross term vanishes, so B at zero quadratic penalty costs at most (a+d)e=2e. Conversely two orthogonal excited labels at energy Δ can carry ξ with probability e and otherwise send vacuum. The reader earns a on excited events and b₀ otherwise. Thus the worst excess is Θ(e) over this class and Θ(√e) with coherence. These are asymptotic orders, not optimal coefficients for a specified device.

## QS2946D · PROVED · Fisher transfer
At the [immediate hard point](../phase-2941-late-axis/LAW.md) grant survival flags. On success and at fixed label compare the side state with vacuum. Trace distance is ≤√p by vacuum projection of a purification. For the scalar coordinate the qubit density is (I+ξxσ_k)/2. Each measure derivative is dominated in absolute value by B=1/(1−R) times its probability measure. Write Fisher information as the supremum over real measurable |f|≤B of

    2∫ f dP' − ∫ f² dP,

by completing the square with the score. Replacing E by vacuum changes each integral measure in L¹ by ≤2√p: tensor the difference with either the qubit state or its derivative, both of trace norm one, and use measurement contraction. The supremum therefore changes by at most (4B+2B²)√p. Average by Jensen and use the common vacuum POVM bound in LA2941B. Failure sectors are parameter-independent under A. The conditional Fisher trace costs at most s[.5/(1−R²)+(4B+2B²)√e] per target. Energy alone would not control derivatives of parameter-dependent auxiliary encodings.

## QS2946E · NUMERICAL · Operating point
[Exact replay](checks/control.py) and [output](experiments/control.txt) take e=.000081, θ=.04 and c=.8. B gives b<.026306. The JL2945F product with stake .09 and threshold 100 then has false certification below .010009. The inverse moment bound under honest contrast .948 yields miss below .006925, including pilot and thermal allowances. The disk-prior lower risk using D exceeds .000691, and the stored risk remains below .000652. This charges 10000 pilot, 32000 target and 30500 validation shots, 290000 occupation readings plus late announcements. The conditions on side modes replace the classical budget of 2945. No joint guarantee for additional independent leaks follows.

## QS2946F · NO-GO · Energy alone
With a degenerate vacuum, encode ξ in orthogonal ground states at no cost. With continuous spectrum accumulating at zero and two orthogonal wave packets supported in (0,ε), encode ξ there with energy ≤ε. Either sign can be read before disclosure and yields a on every validation attempt. Even a gapped side register can encode the sign of x directly with probability e if parameter dependence is allowed, producing a discontinuous law at zero. These examples defeat the corresponding unrestricted inferences. A bound on occupation above a specified common vacuum would suffice for B and D even without a gap.

## QS2946G · OPEN · Monitoring
No measurement in this phase establishes the per-history nonvacuum budget. A source-side monitor may disturb precisely the coherence responsible for the square-root penalty. Test whether random diversion of actual side modes with measured losses can pay for the bound in the same fixed shot budget, without trusting fair reporting or assuming independent side emissions.
