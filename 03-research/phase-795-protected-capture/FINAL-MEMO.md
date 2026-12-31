# CLOSED · Passive protected capture changes the comparison

## Record check

[794](../phase-794-finite-survivor-risk/FINAL-MEMO.md) FSR4 excluded access before exposure ended. Keep its field, distribution of losses on exposed modes and 100000-attempt cap. Add coherent number-preserving coupling to protected vacuum modes. Use [778](../phase-778-drift-quotient/FINAL-MEMO.md) DQ3 for readout. [Search limits](bibliography/README.md), [check](checks/memory.py), [receipt](experiments/memory.txt). Speed examples, bin count and electronics subfamily were selected during analysis. No empirical or priority claim.

## PCM1 · PROVED · A weak-access bound

Let the exposed one-particle space have uniform Markov loss γ and the protected space no loss. Both spaces may have arbitrary internal passive mixers. A classical program couples them by a time-dependent off-diagonal block of operator norm g(t). Assume integrable bounded generators, or internal unitary propagators with bounded integrable coupling in their interaction picture. Initially the protected modes are empty. Only at T may any output be measured or coupled to external memory. No shared coherent storage across attempts before each exposure finishes. Previous classical data may select programs.

In the internal interaction picture the surviving amplitudes x,y obey

    x' = −γ x/2 − i C(t) y,       y' = −i C(t)* x,       ||C(t)||=g(t).

The squared total norm decreases at rate γ||x||². For a unit exposed input put a(t)=∫₀ᵗ g. Then ||y(t)||≤a(t) and variation of constants gives ||x(T)||≤√η+a(T)²/2 by integrating g(t)a(t). Thus the surviving map K satisfies

    K* K ≤ p I,     p=min(1,(√η+a(T)²/2)²+a(T)²).

This is a sufficient bound. In particular the norm budget concerns the entire block, independently of protected dimension.

Vacuum attenuation with surviving map K is a postprocessing of uniform survival p. Indeed first use √p I then the contraction K/√p, completing each contraction V by the environmental component √(I−V*V). The resulting lost component has Gram matrix I−K*K, so agrees up to an environmental isometry with any passive vacuum dilation having the same K. Exterior powers preserve this equivalence, including the continuous loss dilation whose lost amplitude at time t is √γ x(t) by the norm identity and polarization. The p=0 case is vacuum. This simulation does not require the four output columns to be orthogonal.

At η≤.036 and a(T)≤.12 the receipt gives p<.053185. Apply FSR4 with the uniform simulator, before any electronics. Independent offset averaging leaves an informative component with weight p⁴/2. Even granting its label, arbitrary downstream operations and all 100000 attempts, minimax quotient risk exceeds .507151 by the three-field argument. Thus the FSR3 upper bound .397362 still separates the two classes under this access cap. The bound does not permit arbitrary early measurements.

## PCM2 · PROVED · Exact amplitude-only speed envelope

For constant pointwise cap g(t)≤G define θ by tan θ=||y||/||x|| in [0,π/2]. Until full transfer its derivative satisfies

    θ' ≤ G + (γ/2) sin θ cos θ.

For positive norms differentiate using the equations above. The norm flux term in y' is at most G||x||, and the opposite flux appears in x'. At zero protected norm the upper right derivative is at most G. Equivalently the inequality holds almost everywhere for the absolutely continuous angle since total norm stays above exp(−γT/2). Let θ_* solve equality starting at zero until π/2 and then remain there. Scalar comparison by the Lipschitz bound on the right-hand side gives θ≤θ_* (for G=0 both vanish). Hence

    ||K||² ≤ exp(−γ ∫₀ᵀ cos² θ_*(t) dt).

With a protected copy of every exposed mode, drive identical resonant swaps at G, switching off at the first transfer maximum if reached. The real amplitudes in the exposed and phase-adjusted protected coordinates have derivatives −γx/2−Gy and Gx until the stop. They attain equality for every input. Retaining both spaces gives a scaled isometry and thus uniform attenuation at the bound. This establishes an exact passive survival envelope for the amplitude-only model, not optimal phase risk or optimal slew-limited switching.

## PCM3 · CONDITIONAL · A slew-limited counterprotocol

Use eight initially empty protected modes, one per exposed mode. Swap all eight in parallel using identical trapezoids of peak 17.5/T, ramp time 1/(4 peak) and total area π/2. The duration D=(π/2+1/4)/peak is below T. Sum of individual peak angular norms is 140/T, equal to the FSR1 parallel peak allowance. Sum of slope limits is 8·4 peak², below 8·70²/T². These comparisons count generator norms and slopes. They do not price eight additional lossless storage paths. Keep only the protected outputs after the pulse and hold them to T.

For one swap, remove the ideal swap evolution. The surviving vector obeys v'=−(γ/2)P(t)v with P the ideal interaction-picture exposed projection and v(0)=u the exposed basis vector. Put w=v−u. Then

    (||w||²)' = −γ⟨w,Pw⟩−γ Re⟨w,Pu⟩.

Integration implies ∫ Re⟨u,Pw⟩≤0. Thus Re⟨u,v(D)⟩≥1−(γ/2)∫⟨u,Pu⟩. The last integral is D/2 since the symmetric pulse has cumulative angles satisfying F(D−t)=π/2−F(t). Undoing the frame, the ideal target is entirely protected. Each mode therefore transfers with survival at least (1−γD/4)²>.826151 using γT<3.5. The map to the retained space is a common scalar times the ideal transfer. Write A for the probability all four arrive, so A>.465841.

Impose the FSR1 false-mask assumptions and the additional condition that the probability of any reset is ≤.10. This subfamily satisfies FSR1's good-pair promise. Use the same electronics after storage and before a lossless passive analyzer. Assume exact reference phase settings. Twirl the common logical phase uniformly (three equally spaced phases suffice) by a diagonal one-particle phase on one chosen rail-one mode per packet before capture. This removes coherences between different logical totals. Use DQ3 passive port mixing with output Z equal to the parity sign on the one-per-label event and zero otherwise, including incomplete inputs. Each mixed port pair contributes one detected electron on this event. Diagonal occupation inputs have zero signed mean because a balanced mixer then produces fair independent choices on those four distinct labels.

A loss, mixed fill or nonempty reset destroys the complementary coherence. Thus with r₀ the probability of no reset,

    E Z = A r₀ cos(Δ+φ)/2,      E Z² ≤ .55 A + .002.

Indeed on full survival and no reset the active weight is 1/2. With a reset bound it by one. Without full survival every missing position must be falsely filled to activate, which costs at most .002 conditional on the missing set by independence. No independence among false positions is required.

Choose a fair cosine or sine setting and return Z or iZ respectively. Its mean is A r₀ exp(iΔ)/4. In analysis divide by that positive gain to give unit mean direction and variance at most

    V = 16(.55+.002/A)/(.9² A)−1.

No rate calibration is needed for the estimator. Use 30 equal bins with 3333 attempts each against setting zero, project each average to the unit circle and keep it constant on the bin. Before projection the normalized mean is unbiased at the center, so integrated risk relative to the anchored field is at most V/3333+40/(12·30²). Nearest-unit projection costs at most four. The receipt gives quotient risk below .041822 using 99990 attempts. Post-exposure analyzer time and accuracy are assumed, as in the downstream oracle comparison.

## PCM4 · NO-GO · Failure of an access-independent ranking

For the single allowed field exp(2πit), any output constant on each of the eight equal FSR3 bins has squared quotient loss at least

    2−2 sin(π/8)/(π/8) > .050956.

Indeed each interval integral has magnitude sin(π/8)/π. Triangle inequality bounds overlap even after optimizing the global origin. The receipt uses the alternating sine bound through fifth degree and π>3.14. Thus PCM3 beats the actual eight-bin estimator on worst-case risk in the stated subfamily. It also refutes extending the .774036 passive lower bound to unrestricted protected access. This does not rank optimized interacting devices with the same memory. The separation at small access and reversal at fast access bracket two resource regimes, not a unique transition speed.

Next compare strategies with identical protected capacity and coupling limits, allowing both to refine their spatial grid. The memory lifetime and readout controls need device validation.
