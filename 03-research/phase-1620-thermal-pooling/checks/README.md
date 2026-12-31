# Local CAR check
Read local.py after the proof. Original rational Fock calculation with four source and four bath modes. From the phase run python3 -I -S -B checks/local.py and compare [output](../experiments/local.txt).
The first run failed because int.bit_count was unavailable. Replaced it with binary string counting.
