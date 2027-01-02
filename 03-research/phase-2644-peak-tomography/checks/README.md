# Replay after the law
Extended 2643 control.py (SHA256 2eff923ea337b1e8bf40e9f5ccbe57d8c8b39a483a65c60d145d104b6b7adaba) with the optimal graph box, spectator reconstruction, pure probe slopes, hard direction and two calibrated designs. Padding is 4·10⁻¹². The exploratory run used 3·10⁻¹², increased after checking the sea norm bound. Development corrections included interval scalar order, a missing factor two converting half differences to success and a real minor evaluated with a complex helper. The hard direction and allocations were selected after inspecting response data. Only the final interval replay supports the claims.

Run python3 -I -S -B control.py here. Exact rational control. Compare [output](../experiments/control.txt).
