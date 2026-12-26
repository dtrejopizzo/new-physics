# Aperture checks

Both local programs are deterministic and use only the CPython 3.9.6 standard library. Run from the phase directory. No random seed or external data. Read the linked arguments first and compare with [the receipts](../experiments/).

1. [resolution.py](resolution.py) checks the [arithmetic construction](../TWIST-PRICE.md) with fractions. It also screens the Gaussian folded density on 2,048 and 8,192 midpoints using 21 real images and 24 positive Fourier modes, and checks the circular trials by 512 midpoint samples. Two floating representations must agree at the nodes within 1e-12 and the TV estimates within 1e-6. These are diagnostics without a certified quadrature error. The quarter lower certificate uses 3.1415 < π < 3.1416 as checked by the Machin calculation in the other program. Energy cells use exact SI values of h and e.
2. [cell.py](cell.py) encloses [ET3](../ELECTRON-TEST.md) by outward arithmetic and checks the occupied half-line independently in frequency. Error controls and provisional estimates are in the memo.

~~~sh
python3 -I -S -B -W error checks/resolution.py
python3 -I -S -B -W error checks/cell.py
~~~
