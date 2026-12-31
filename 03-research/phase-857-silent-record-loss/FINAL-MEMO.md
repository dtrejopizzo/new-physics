# CLOSED · What a silent reset costs

## Record check

[070](../phase-070-compact-estimation/README.md) motivates compact estimation. [848](../phase-848-collective-disk-limit/FINAL-MEMO.md) supplies the closed unit disk. [856](../phase-856-weight-syndrome/FINAL-MEMO.md) prices local jumps under a trusted envelope. Here a separate common failure replaces the entire terminal record, including classical backups available to the estimator. It is neither inferred from nor implied by that jump model. See [search limits](bibliography/). All calculations below are analytic.

## SRL1 · PROVED · Exact contraction of accessible explained variance

Let a compact Euclidean parameter have prior π, mean b and total variance V. Take a norm-continuous family of normal states on a von Neumann algebra M. Write R(A) for infimum Bayes squared error over POVMs on a unital von Neumann subalgebra A, estimates in the closed convex hull (metric projection only improves loss). Define G(A)=V−R(A). No trace or optimizer is assumed.

Replace the record independently with probability p by its prior mean state, a normal state by norm integration. This is a physical channel in the abstract model since its Heisenberg map is the convex mixture of identity and the normal unital completely positive scalar expectation times identity. Restriction commutes with this replacement. For any fixed POVM its outcome law averaged over π is unchanged. Integrating the centered parameter against any outcome event multiplies its vector measure by 1−p since the replacement contributes zero. Thus the conditional mean shifts from b+u to b+(1−p)u almost everywhere by uniqueness of Radon–Nikodym derivatives. Squared risk is minimized by that mean, with excess precisely the mean squared distance to it by conditional orthogonality. The improvement over V becomes (1−p)² times the original integral of ‖u‖². Taking suprema proves

    G_silent(A) = (1−p)² G(A).

With an accessible classical reset flag, each branch can choose its own measurement and the reset branch is independent, giving G_flag(A)=(1−p)G(A). Consequently the value of the flag is exactly p(1−p)G(A), strictly positive precisely for informative A and interior p. At p=1 or G=0 no gain remains. At R=0 silent risk is (2p−p²)V. For N contained in M the absolute restriction penalty R(N)−R(M) contracts by the same squared factor, even as both risks increase for informative records. Thus a vanishing restriction gap alone cannot certify successful reconstruction. For any parameter-independent constrained receiver class closed under classical postprocessing the same argument applies to its attainable outcome laws before decoding, provided replacement acts on the common input record. The prior is fixed throughout. No minimax identity by exchange of extrema is used.

## SRL2 · NO-GO · Distribution-free certification at the disk margin

Take uniform phase on the unit circle of the disk, hence V=1. This is a continuous subfamily. Even with a perfect clean record, p=1/40000 gives worst-case risk at least the Bayes floor 2p−p², or scaled risk at least 5−1/16000 at 100000 electrons. This defeats certification of the specific target below 3.94, without proving that every individual strategy beats the faulty receiver. The reset state is fixed independently of the actual parameter. It can be prepared by sampling a fresh uniform phase and running the clean record preparation. The obstruction requires no prior knowledge of the true phase.

Suppose an audit accepts the ideal terminal channel with probability a. Permit at most n independent uses of the suspect channel, adaptive probes, private ancillas and arbitrary final tests. Under independent mixture faults, pre-sample n reset coins including unused ones. On the all-clean event the entire protocol has the ideal law. Hence faulty acceptance is at least a(1−p)^n, tight with oracle flags by accepting with probability a only on clean histories. This applies even if the real recording step is tested with entangled inputs. It assumes the subsequent science run is independent of the audit at fixed device, with no surviving side information about its unknown parameter.

For a≥19/20 and n≤100000 this exceeds 1/20. Indeed log(1−p)≥−p/(1−p) by integration and 100000/39999 < 8/3 < 4 log 2 by strict midpoint convexity of 1/x on [1,2]. Thus acceptance exceeds 19/320. Even granting one full terminal test per electron for free cannot meet both 95 percent clean acceptance and 5 percent false certification in this model. Exact necessary test count at these levels is ceiling(log(19)/[−log(1−p)]), attainable with flags. This is a repeated-testing error guarantee, not a posterior probability.

## SRL3 · CONDITIONAL · Local budget versus global obstruction

With the conditional 856 guarantee, independent additional faults of probability q per protected pause, and worst projected loss four, a sufficient extra scaled allowance is 4·100000·25000 q by coupling up to the first fault. Thus q≤10^−12 suffices for the 0.011 margin. Certifying that conservative rate by clean-path tests alone would require at least log(19)(10^12−1) independent pause tests by the same integral inequality and continuity from above. This sufficient rate is not necessary. SRL2 concerns a different, common reset channel. Neither calculation establishes a physical fault rate.

## OPEN

Determine how much of the continuous disk score survives in an independently routed primary record when the pooled secondary memory fails. A retained record invalidates the total replacement premise. Compare conditional replacement given that record against independent backups and charge their calibration. All four gates and priority remain open.
