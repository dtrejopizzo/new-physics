# Design
Keep 1453 k=2. Use product quadratures to estimate a phase modulo π, fit fixed per-setting readout signs on endpoint inputs, then test uniform t. Allow bounded common phase drift after phase training and sign errors. Include all attempts. Optimize analytic tail budgets before data. Challenge the result with uniformly randomized phase and unrestricted independent-sign decoding. Calibration cannot assume a known sign on each shot.
## Record check
See [coverage](bibliography/).

Post-design selections before data: 21000 quadrature trials, 9000 polarity trials and 70000 tests. Checked total angle budgets 0.06 through 0.10 radians with sign flip probability 0.005 and exponential parameters 0.05, 0.07 and 0.09. At 0.09 radians the lower-tail exponent stayed below 5 for those choices. Use 0.08 and 0.07 respectively. This is a sufficient point only. Extend the common drift calculation to rail-dependent offsets after training.
