"""Offline audit. Python 3.9+ and C11 with __int128 for phases 029, 035, 036 and 039."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
META = ROOT / "05-meta-and-planning"
PHASES = ROOT / "03-research"
PAPERS = ROOT / "04-papers"
REFERENCES = ROOT / "00-references"
IGNORE = {".git", ".venv", "venv", ".vscode", ".idea", "__pycache__",
          ".pytest_cache", ".mypy_cache", ".ruff_cache", ".cache", ".ipynb_checkpoints"}
LABELS = {"PROVED", "CITED", "CONDITIONAL", "ARGUED", "NUMERICAL", "NO-GO", "OPEN", "RETRACTED"}
# Explicitly reviewed, self-contained local code only. Never auto-discover executables.
REPLAYS = {
    "03-research/phase-3034-global-record/checks/control.py": ("4023ff18e4c8ad416a8bd220b650152159857ce063bf7b3c9a12c34822b8d1b7", "03-research/phase-3034-global-record/experiments/control.txt"),
    "03-research/phase-3033-passive-reset/checks/control.py": ("964ef58328f5067309de824928d5d9a783a1ddb44fd4da75975c7c064e0442ed", "03-research/phase-3033-passive-reset/experiments/control.txt"),
    "03-research/phase-3032-charge-motion/checks/control.py": ("ad06dcfb4ad4e5523093df3cd9d59a08ed0870acdddb745053badc978134af30", "03-research/phase-3032-charge-motion/experiments/control.txt"),
    "03-research/phase-3031-harmonic-loading/checks/control.py": ("9bd12b64a8f56b1fc049895ed01d61a39f4b853d02ae99d6e4e70c564e985e39", "03-research/phase-3031-harmonic-loading/experiments/control.txt"),
    "03-research/phase-3030-floating-network/checks/control.py": ("21d2660ad88c999f5952f9b471b5278284c7bc93166e9b1728cad451dba98a69", "03-research/phase-3030-floating-network/experiments/control.txt"),
    "03-research/phase-3029-clock-area/checks/control.py": ("74785a5b8ca3bbf2e8b0ed325a5bd867bfe8febdc515fb9e2e49eddad554302a", "03-research/phase-3029-clock-area/experiments/control.txt"),
    "03-research/phase-3028-screened-field/checks/control.py": ("c36e11db757523fd39285fde58cb150a910cc8c53b8e4af10877943543ba6537", "03-research/phase-3028-screened-field/experiments/control.txt"),
    "03-research/phase-3027-finite-probe/checks/control.py": ("3a8651317d45c3a63dcd07b45d6c74c4d95f260d29b15f5db59268b555d0ed14", "03-research/phase-3027-finite-probe/experiments/control.txt"),
    "03-research/phase-3026-thermal-parity/checks/control.py": ("fc4e8e330829b7b4855c8f350e00ff7feb687ccb73fd293d5a47555494e0ce3e", "03-research/phase-3026-thermal-parity/experiments/control.txt"),
    "03-research/phase-3025-free-width/checks/control.py": ("6829efd876759b5a1136ca34fa688b1b7b4eb62b242d3b5dcfc1007feb2ef33b", "03-research/phase-3025-free-width/experiments/control.txt"),
    "03-research/phase-3024-scale-frontier/checks/control.py": ("a580d26ab3689ef793a34e46935149ac4e795cc6efd346d53c742bff672d5d46", "03-research/phase-3024-scale-frontier/experiments/control.txt"),
    "03-research/phase-3023-raw-likelihood/checks/control.py": ("61f390cd8e55b1e5d940e441ba851eb55227a239a02b7c26e0417602e2ae045c", "03-research/phase-3023-raw-likelihood/experiments/control.txt"),
    "03-research/phase-3022-thermal-scale/checks/control.py": ("cfafbd3009f6934bbe95d1524fad88e281439e6c8951708785d351b1e34dc9e0", "03-research/phase-3022-thermal-scale/experiments/control.txt"),
    "03-research/phase-3021-parallel-transit/checks/control.py": ("c79ccb86be47100f7e72517d51e534493e3665869c62cb9ef038bbbaba9f9c5c", "03-research/phase-3021-parallel-transit/experiments/control.txt"),
    "03-research/phase-3020-delay-covariance/checks/control.py": ("7adc7da22da6ef4c06c675fbcea8b37e7413b41d843ab06abf148689414233cc", "03-research/phase-3020-delay-covariance/experiments/control.txt"),
    "03-research/phase-3019-local-transit-ports/checks/control.py": ("3c563ef8ad1363ae90def06f1c607332e43521c4d0aedf7e9cf254d331c544c9", "03-research/phase-3019-local-transit-ports/experiments/control.txt"),
    "03-research/phase-3018-failure-register/checks/control.py": ("f90c33486fabca613bec058f8ddd6aa0bb84b120c118a2fa3ae700fe8d50ba03", "03-research/phase-3018-failure-register/experiments/control.txt"),
    "03-research/phase-3017-waiting-identifiability/checks/control.py": ("d2d704677c3ee21286dbc396f2fdab37cf10047020c52fd61553a6a54a715dea", "03-research/phase-3017-waiting-identifiability/experiments/control.txt"),
    "03-research/phase-3016-symmetric-wrappers/checks/control.py": ("1c95138c2565c28d9e908b759bf2a4367d4cb52fa5c590598fa73db69a055e0d", "03-research/phase-3016-symmetric-wrappers/experiments/control.txt"),
    "03-research/phase-3015-exchange-randomization/checks/control.py": ("42237ef05d340c29822a409a57c5b0d9ac4e0110c6b9382fd19c56f6ce639258", "03-research/phase-3015-exchange-randomization/experiments/control.txt"),
    "03-research/phase-3014-exchange-fold/checks/control.py": ("bda3611c4cd62d543177b84e2e5319f3d755627abddc01e3fd7fc57be938599d", "03-research/phase-3014-exchange-fold/experiments/control.txt"),
    "03-research/phase-3013-timed-register/checks/control.py": ("b8e3ff160033853c290ff3cd91e5869ac769839ec9879079d0fa343b8b8ae738", "03-research/phase-3013-timed-register/experiments/control.txt"),
    "03-research/phase-3012-rail-compression/checks/control.py": ("11a5bd470ff26017fcbbe4b0ab6c190c179f55d59ecfaa844613902ec54a1639", "03-research/phase-3012-rail-compression/experiments/control.txt"),
    "03-research/phase-3011-reference-drift/checks/control.py": ("85331a4aef89bb86aa28178363b4fd4e341c0bf4ba6b1c5a3a9f1c80b00f1564", "03-research/phase-3011-reference-drift/experiments/control.txt"),
    "03-research/phase-3010-distributed-reference/checks/control.py": ("e4d1a573988365b51ca78cbc16386d3766434cf029483d63f0f3b1ca201e8149", "03-research/phase-3010-distributed-reference/experiments/control.txt"),
    "03-research/phase-3009-collective-offset/checks/control.py": ("ce410af88895f3049f34f1f54ad41839a826219c9fa3f3b7b2ce9107988f47f9", "03-research/phase-3009-collective-offset/experiments/control.txt"),
    "03-research/phase-3008-analyzer-symmetry/checks/control.py": ("f90efb6b33a84deffa4ad5623c9341c9e03221e044ada391c2c2e514220414de", "03-research/phase-3008-analyzer-symmetry/experiments/control.txt"),
    "03-research/phase-3007-setting-audit/checks/control.py": ("daa034df798c615c894a93198f6ae6dcfa7df676f1d7a1da55479e3ceff87f2d", "03-research/phase-3007-setting-audit/experiments/control.txt"),
    "03-research/phase-3006-issuance-power/checks/control.py": ("a14eaa399aa4fe64f9866a0cfc3d4b26ba7a04498256009d13c8386b6b5c0faf", "03-research/phase-3006-issuance-power/experiments/control.txt"),
    "03-research/phase-3005-observable-gain/checks/control.py": ("cdb57cb4cb4e291a082cde84077cfc8ae58468d00c5a36d5de8a5af0ca51317d", "03-research/phase-3005-observable-gain/experiments/control.txt"),
    "03-research/phase-3004-unknown-gain/checks/control.py": ("4bc3eb065fa627f8eea7ec77f9ed134e0d43ab7b6e5830380409e4e7e753ca14", "03-research/phase-3004-unknown-gain/experiments/control.txt"),
    "03-research/phase-3003-signed-start/checks/control.py": ("a5ebb2ddad0f1c17f5a2aa4ee814f2b30638252cf64653899f4c699a0fa445f0", "03-research/phase-3003-signed-start/experiments/control.txt"),
    "03-research/phase-3002-paid-frontier/checks/control.py": ("4e07406d78be91cd6869e2c655f58022371dbd647044aa0304a73f96fead2261", "03-research/phase-3002-paid-frontier/experiments/control.txt"),
    "03-research/phase-3001-global-design/checks/control.py": ("44bf66de951c004ef2c763dc393d6a1b2eae55b0b880e7dbf6201a819a9d4120", "03-research/phase-3001-global-design/experiments/control.txt"),
    "03-research/phase-3000-information-frontier/checks/control.py": ("407f5cc83e0a55543ed94e1b308799bee4d260339455d777735fc3ffddd7e379", "03-research/phase-3000-information-frontier/experiments/control.txt"),
    "03-research/phase-2999-online-angles/checks/control.py": ("42fcc472b247bb5c5b13d2a71f6a41840f14701693c7ca52583938ec80dad40a", "03-research/phase-2999-online-angles/experiments/control.txt"),
    "03-research/phase-2998-private-bins/checks/control.py": ("8b46901bdde31ddd65c643a5fefca3c7ec88f6c9133d52eddffa5879c61ac80a", "03-research/phase-2998-private-bins/experiments/control.txt"),
    "03-research/phase-2997-threshold-fanout/checks/control.py": ("6d425776a2faa69deff4b4c43d73b3a00369b9882f886a42d481b017ead5fcf1", "03-research/phase-2997-threshold-fanout/experiments/control.txt"),
    "03-research/phase-2996-hidden-modes/checks/control.py": ("5e2b3eb083b503eb56ba2b36fa411ede0736989c8fb2f6a87e3d103b8fd5e8c1", "03-research/phase-2996-hidden-modes/experiments/control.txt"),
    "03-research/phase-2995-relational-sorter/checks/control.py": ("12faf7ca0acf82747aa9857aab954053bdeb5ad61a478496f8cedc436de39025", "03-research/phase-2995-relational-sorter/experiments/control.txt"),
    "03-research/phase-2994-sector-confusion/checks/control.py": ("042a2d31805e1976c685c7a373e1e9aff96c61df0db2e0d1f4aeed47c5ff4dfd", "03-research/phase-2994-sector-confusion/experiments/control.txt"),
    "03-research/phase-2993-matched-sectors/checks/control.py": ("b68f24cfa5c1a0915355c3c25ce530adf8ca8282accea17e4f115dd9fd6dc494", "03-research/phase-2993-matched-sectors/experiments/control.txt"),
    "03-research/phase-2992-partial-heralds/checks/control.py": ("4b85302fc6e0f23b66343060834dcddd9912e8c76ee2e92e7317a45a3d9a6b7a", "03-research/phase-2992-partial-heralds/experiments/control.txt"),
    "03-research/phase-2991-transit-energy/checks/control.py": ("361381b5a07613146d9fd0f498a6ae7fe8d17c1db5a63a15efc08d1c92776be0", "03-research/phase-2991-transit-energy/experiments/control.txt"),
    "03-research/phase-2990-static-transit/checks/control.py": ("afaf7f66d368d50e039bed127f802233da708f890629f7297a9e5af6a4f8f288", "03-research/phase-2990-static-transit/experiments/control.txt"),
    "03-research/phase-2989-joint-budget/checks/control.py": ("970bdb433ec73910214db412843c353cb7d24996c5c90601a3a7a12bae963730", "03-research/phase-2989-joint-budget/experiments/control.txt"),
    "03-research/phase-2988-overlapping-array/checks/control.py": ("5017048abe2f54b0efbe0a0086558df5766002a4adb5ae45f514100823288e3a", "03-research/phase-2988-overlapping-array/experiments/control.txt"),
    "03-research/phase-2987-spatial-array/checks/control.py": ("c533595948bee52545556a1f92b7504c5ca3c4a6c9c3f893eef67612889419f5", "03-research/phase-2987-spatial-array/experiments/control.txt"),
    "03-research/phase-2986-oracle-gap/checks/control.py": ("a6d7afcbb6dcb2cfa2c95dfff6d52e2995a9b3a9a7e604f17f02b59965d25d0a", "03-research/phase-2986-oracle-gap/experiments/control.txt"),
    "03-research/phase-2985-learned-parity/checks/control.py": ("ede67f017edff43a8cf2da9f565dd74323bd493b2cf513bd03bc47b4add8742a", "03-research/phase-2985-learned-parity/experiments/control.txt"),
    "03-research/phase-2984-parity-minor/checks/control.py": ("5a3a42fefa72326c44201d92bebf5065551e6e4e3da399a9481a4069b4842cc0", "03-research/phase-2984-parity-minor/experiments/control.txt"),
    "03-research/phase-2983-overlap-speed/checks/control.py": ("1d2f5ae5da75aa433aa285d7accd93e0dff419ad86ffa300488236a61abdc2d8", "03-research/phase-2983-overlap-speed/experiments/control.txt"),
    "03-research/phase-2982-kinetic-pulse/checks/control.py": ("d2d99fec5f2754f1b32bffe4d77cd343ae5af6d2edcb744b5e5b1f98e78bafc5", "03-research/phase-2982-kinetic-pulse/experiments/control.txt"),
    "03-research/phase-2981-operating-box/checks/control.py": ("7c3bd969891208892ba0aef0254b70d96a3482acc39de5d2e3ea59c5eb997542", "03-research/phase-2981-operating-box/experiments/control.txt"),
    "03-research/phase-2980-positive-zero/checks/control.py": ("8bc13b11149d285001fb5d971480eae51bc6370dbb5d1cc20b1b6dfc63ca43e2", "03-research/phase-2980-positive-zero/experiments/control.txt"),
    "03-research/phase-2979-smooth-zero/checks/control.py": ("fcbe3d51d81e66db8826300af0d30c16d6c919e206d0585c441b95cd45bb143e", "03-research/phase-2979-smooth-zero/experiments/control.txt"),
    "03-research/phase-2978-local-parity/checks/control.py": ("83f346c344268ecdb2404b5d7c16eba65bc10849348c2b272f91de8c7c9e4539", "03-research/phase-2978-local-parity/experiments/control.txt"),
    "03-research/phase-2977-equilibrium-counter/checks/control.py": ("9018bcf376152e450a0e46a53c477d275a943bdd28102de817cae8cd05f23cde", "03-research/phase-2977-equilibrium-counter/experiments/control.txt"),
    "03-research/phase-2976-hidden-counter/checks/control.py": ("b848bbdde9c8b22471165e35aea846e07d2fe8d260f4bfa9d92772f59a05c83a", "03-research/phase-2976-hidden-counter/experiments/control.txt"),
    "03-research/phase-2975-direct-comparison/checks/control.py": ("c8785356b880e91170a34ffe6e9eab744d45ab2e0cac0058227efd3560bb0f62", "03-research/phase-2975-direct-comparison/experiments/control.txt"),
    "03-research/phase-2974-fixed-trine/checks/control.py": ("9dd255ed62a21b5fd5801171056c1d97ba75b13e38c3dcb1d4a4d536d99d079e", "03-research/phase-2974-fixed-trine/experiments/control.txt"),
    "03-research/phase-2973-tunnel-control/checks/control.py": ("cce94f17fb877dcc7428337bfd47f272c0fbd43deba30a3b7dc898f33dba0865", "03-research/phase-2973-tunnel-control/experiments/control.txt"),
    "03-research/phase-2972-coulomb-boxes/checks/control.py": ("131a007eee38438a6f274c14e896309c813ba3dfdcec7561d1ff7fc8c99a7f23", "03-research/phase-2972-coulomb-boxes/experiments/control.txt"),
    "03-research/phase-2971-repulsive-encoder/checks/control.py": ("c45810fc3c41f5bb01c1c8c72292ab629f8c4c5addcc51d24d7312ae3196cfe0", "03-research/phase-2971-repulsive-encoder/experiments/control.txt"),
    "03-research/phase-2970-signed-frame/checks/control.py": ("a7cdf88fe4c689301c56c75de780b4efcdd642d6102a22619e96c4d6dd9efa9b", "03-research/phase-2970-signed-frame/experiments/control.txt"),
    "03-research/phase-2969-delayed-return/checks/control.py": ("61042c342e829a9ab3a45380db65f37b0e74a065265303adb81c98621e3211fc", "03-research/phase-2969-delayed-return/experiments/control.txt"),
    "03-research/phase-2968-temporal-dual/checks/control.py": ("7b43cc1843e4c65675862a2a3d94efd9bb5b7a394da1e144650f2b5bb38946f0", "03-research/phase-2968-temporal-dual/experiments/control.txt"),
    "03-research/phase-2967-joint-control/checks/control.py": ("f6e5c029aab642baff037a9e908a5086def8b3d73e81a9b83c093f1d6e4905ff", "03-research/phase-2967-joint-control/experiments/control.txt"),
    "03-research/phase-2966-aperture-action/checks/control.py": ("8dd6f95561bf2602b684889d66c982d39e3c34d848739a05cb62c855d5846b07", "03-research/phase-2966-aperture-action/experiments/control.txt"),
    "03-research/phase-2965-aperture-cost/checks/control.py": ("652b34584af0aaaaa89814ca847ab7e5adecc78aee95f7757e8c0113dedc3eae", "03-research/phase-2965-aperture-cost/experiments/control.txt"),
    "03-research/phase-2964-drain-access/checks/control.py": ("ce6492140a755df524f5068284d2117de7bed9c5a7d4772e1b95795a827981f8", "03-research/phase-2964-drain-access/experiments/control.txt"),
    "03-research/phase-2963-vacancy-ceiling/checks/control.py": ("9ed2ede18d36a79ffd8ad7dc2a2e6bf92b5fe8ddfaf9147796ec8b94269a338c", "03-research/phase-2963-vacancy-ceiling/experiments/control.txt"),
    "03-research/phase-2962-sector-power/checks/control.py": ("d99af413e5a2af6ff0ad0086ad1b35ee02dc6f753359daa13e8e116192b1525a", "03-research/phase-2962-sector-power/experiments/control.txt"),
    "03-research/phase-2961-rank-power/checks/control.py": ("3cb9bfbb85ac6f107247f3876b7f672d48d6bbee89cd016e6cad59fcc785d205", "03-research/phase-2961-rank-power/experiments/control.txt"),
    "03-research/phase-2960-noisy-tangents/checks/control.py": ("19555799372cd1a8ea80a3820efdb94bad92f7659ad8bb20d1397ceca6f198a8", "03-research/phase-2960-noisy-tangents/experiments/control.txt"),
    "03-research/phase-2959-herald-tangents/checks/control.py": ("0e827ee6f29aebe180bbb852fa407353a6251c8a9634d01a06bf62844a0dbe15", "03-research/phase-2959-herald-tangents/experiments/control.txt"),
    "03-research/phase-2958-matched-witness/checks/control.py": ("8799f281b29ea2d52a5eb700dfd9802be10621e8aafa7f6e6cb154873862ee5d", "03-research/phase-2958-matched-witness/experiments/control.txt"),
    "03-research/phase-2957-attempted-records/checks/control.py": ("2f19037f22386a9b4413129e81b31d0e993c581a9c0b9dcc22b1eb3bd7b5d181", "03-research/phase-2957-attempted-records/experiments/control.txt"),
    "03-research/phase-2956-frame-link/checks/control.py": ("a2a34d11423f8a68c6bd7b8041424fdd55f2debf3405925aeda5aee11c9e794c", "03-research/phase-2956-frame-link/experiments/control.txt"),
    "03-research/phase-2955-aligned-eraser/checks/control.py": ("cd191254b135ae6f1b73d971deb9264c06cafa076b21b725b2d45d3d07f4588a", "03-research/phase-2955-aligned-eraser/experiments/control.txt"),
    "03-research/phase-2954-drift-eraser/checks/control.py": ("d3505b7bb1829b0a3ee156b9b35ab58eb5d252c01b8311e102b7b1f0a14ef6bc", "03-research/phase-2954-drift-eraser/experiments/control.txt"),
    "03-research/phase-2953-capacitive-spill/checks/control.py": ("dbab6fe2ee5a0a82fa309b3664ca94658aed2d772d94a21210ce42225bab615d", "03-research/phase-2953-capacitive-spill/experiments/control.txt"),
    "03-research/phase-2952-correlated-tap/checks/control.py": ("6b152830cbfee380fdebcb465bf0a4f8fd71bb12c4433c30bca9b79015f5c44f", "03-research/phase-2952-correlated-tap/experiments/control.txt"),
    "03-research/phase-2951-static-tap/checks/control.py": ("3e0971779f81b023f9a55dd5fa0fc5bdeffbc5bf95002723d9a96186fcb0b0fe", "03-research/phase-2951-static-tap/experiments/control.txt"),
    "03-research/phase-2950-cell-capture/checks/control.py": ("54f4a96a51ef136740e4dc9d9fd0865683c90c01baa91f090193c031912aaffd", "03-research/phase-2950-cell-capture/experiments/control.txt"),
    "03-research/phase-2949-causal-spill/checks/control.py": ("43c870987b3bff9a002611cbad0be8947df184c7cb6fbfff4f46994f4df16af2", "03-research/phase-2949-causal-spill/experiments/control.txt"),
    "03-research/phase-2948-filtered-spill/checks/control.py": ("2006ca0126586417fd843ee333a7683ae1b7bd72f7dc35e9f511be231be0080c", "03-research/phase-2948-filtered-spill/experiments/control.txt"),
    "03-research/phase-2947-diverted-spill/checks/control.py": ("1bad250dbe85ab690d5628f7e86c947787d27568128f4f0796676a860c311626", "03-research/phase-2947-diverted-spill/experiments/control.txt"),
    "03-research/phase-2946-quantum-spill/checks/control.py": ("208beb7f6337fb3bffeb61e62cfb71bc170e7060fbd9c7f7586a066054f9c3a2", "03-research/phase-2946-quantum-spill/experiments/control.txt"),
    "03-research/phase-2945-joint-leakage/checks/control.py": ("9b9bdb27b26670db7abc0276d09a50a54fc2093c951bd1c6497348bad0335dff", "03-research/phase-2945-joint-leakage/experiments/control.txt"),
    "03-research/phase-2944-leakage-frontier/checks/control.py": ("9d686dc33581400604fd688071ec37f22ec359e03fd42800d0643482d7ef7469", "03-research/phase-2944-leakage-frontier/experiments/control.txt"),
    "03-research/phase-2943-spherical-challenge/checks/control.py": ("10b911ca85f2785a7987ed4f5227a7d5492c6dac7723630ea560fc9f1f24598c", "03-research/phase-2943-spherical-challenge/experiments/control.txt"),
    "03-research/phase-2942-untrusted-flags/checks/control.py": ("368126628b3f4c6ea99a4e43fdbad1658c1139fa911a4e4a34d58d063598663a", "03-research/phase-2942-untrusted-flags/experiments/control.txt"),
    "03-research/phase-2941-late-axis/checks/control.py": ("a554d0dff22ab37fa16af73c710d4f3dc9a6846fc35ce235de4bea38b59eadb2", "03-research/phase-2941-late-axis/experiments/control.txt"),
    "03-research/phase-2940-compressed-context/checks/control.py": ("0707351908eb77b5c1fc0ddca34510059e90400491ea3e5aad590ff080fc9765", "03-research/phase-2940-compressed-context/experiments/control.txt"),
    "03-research/phase-2939-memory-witness/checks/control.py": ("19c822c806b1ae8ff67d4667b46d336594d563a9d3a58f4ef998d2f2c1163be7", "03-research/phase-2939-memory-witness/experiments/control.txt"),
    "03-research/phase-2938-transition-law/checks/control.py": ("bf6a10d1881fb5e032e45c4aa14c83c44e403e615ed1d922d0e13ed7efc77d98", "03-research/phase-2938-transition-law/experiments/control.txt"),
    "03-research/phase-2937-memory-rate/checks/control.py": ("4c8a0d8ecdf514638ad1859de6970813ffaf395e35d21637904b012819cf79c8", "03-research/phase-2937-memory-rate/experiments/control.txt"),
    "03-research/phase-2936-online-routing/checks/control.py": ("802f0333f7f2968dde73b9d8dd4ed46b9613486053a01c1e453f73bacf80c133", "03-research/phase-2936-online-routing/experiments/control.txt"),
    "03-research/phase-2935-visible-response/checks/control.py": ("da38064082902f794ea44e519744c6493f96650805b27fee447431edee67faf6", "03-research/phase-2935-visible-response/experiments/control.txt"),
    "03-research/phase-2934-paid-routing/checks/control.py": ("ca81e1bd7d3f058771d3f71da5ae7432480dd04858e56026fc31d2f4664709bd", "03-research/phase-2934-paid-routing/experiments/control.txt"),
    "03-research/phase-2933-parity-spectrum/checks/control.py": ("22c4fa5e64f61d921be26231dfcf84951b28939e0467d862dede2c884ccf0811", "03-research/phase-2933-parity-spectrum/experiments/control.txt"),
    "03-research/phase-2932-direct-twirl/checks/control.py": ("83fbc98f68e9b41244f3c7316b101373ad05d8e95346ae0710ee8819b84262a6", "03-research/phase-2932-direct-twirl/experiments/control.txt"),
    "03-research/phase-2931-probe-drift/checks/control.py": ("1aa97bb277ee4a4ace88379259f2da344013484dd980da7cb413387efe97678e", "03-research/phase-2931-probe-drift/experiments/control.txt"),
    "03-research/phase-2930-masked-probes/checks/control.py": ("c52b44781f7a2db509ebd936f5ad8cdfe2d42bdb62bffd4ee28188e4991e1a05", "03-research/phase-2930-masked-probes/experiments/control.txt"),
    "03-research/phase-2929-flagged-record/checks/control.py": ("a6a36f080f3d2a2b0c7a7a43fb678531a25c3c733b80c1fb03b50d33a6a98142", "03-research/phase-2929-flagged-record/experiments/control.txt"),
    "03-research/phase-2928-robust-readout/checks/control.py": ("9d16e6e550a01bf185880a0be4965606de320e443161352190bfa9c58608034c", "03-research/phase-2928-robust-readout/experiments/control.txt"),
    "03-research/phase-2927-charge-loader/checks/control.py": ("8e1cefa3b1b7b03b936649d75376b5ad2b36534b0ec2e31cd0aaf6db669471be", "03-research/phase-2927-charge-loader/experiments/control.txt"),
    "03-research/phase-2926-joint-witness/checks/control.py": ("46a126230d7f04278ef8176f78abd2d5cca4b1201ed056459c104008ba7ebce7", "03-research/phase-2926-joint-witness/experiments/control.txt"),
    "03-research/phase-2925-thermal-emitter/checks/control.py": ("1f317b2568cb829d51a02989ea65e95541e5cf906fea2616720f9ba95be0f88d", "03-research/phase-2925-thermal-emitter/experiments/control.txt"),
    "03-research/phase-2924-readout-budget/checks/control.py": ("b7fdac6cc385eeeadedd6a33057641850ab1aa689275cc208d68c7254a073c3f", "03-research/phase-2924-readout-budget/experiments/control.txt"),
    "03-research/phase-2923-sequential-counts/checks/control.py": ("0bedfcab8f756080b0fc2a23fbebbf4e0096152339a4d5e2db5f36363d93724b", "03-research/phase-2923-sequential-counts/experiments/control.txt"),
    "03-research/phase-2922-partial-port/checks/control.py": ("d9606981a70edb082bd382fafaad41343c74c579c5c3f81f2e8750cf315a5e86", "03-research/phase-2922-partial-port/experiments/control.txt"),
    "03-research/phase-2921-phase-budget/checks/control.py": ("d55767598b8cd5bf2c444db3641ec0cd051dc8741809bbd210af63ec16cdd1a7", "03-research/phase-2921-phase-budget/experiments/control.txt"),
    "03-research/phase-2920-adaptive-triple/checks/control.py": ("ab167b3666cfb7be2c8e97f5581e6c7a5ee55ab2dd6664a6a1d9a143ba32c3eb", "03-research/phase-2920-adaptive-triple/experiments/control.txt"),
    "03-research/phase-2919-finite-pair-risk/checks/control.py": ("b0057cdfbf32a7e352256aebd5f3fe82720c6d851826311110f2e2f69a147f2e", "03-research/phase-2919-finite-pair-risk/experiments/control.txt"),
    "03-research/phase-2918-single-pair-frontier/checks/control.py": ("24ce2be2e406a32b28a464df9b7406158de9c30860bdb32a867eacefeafca864", "03-research/phase-2918-single-pair-frontier/experiments/control.txt"),
    "03-research/phase-2917-finite-order/checks/control.py": ("94e3a3e88cb9fa741a0ce5821401c322ad78069b7a9608b5f3280a04fbce6852", "03-research/phase-2917-finite-order/experiments/control.txt"),
    "03-research/phase-2916-joint-trace/checks/control.py": ("0537eb51c20277426965479f552e2d4c8bcbd8b5cea031910670e263a1268efa", "03-research/phase-2916-joint-trace/experiments/control.txt"),
    "03-research/phase-2915-plane-ceiling/checks/control.py": ("4e60c193dc4d212a2d63c7781913dc76619ef30671b8cc4b667e26adac8ce240", "03-research/phase-2915-plane-ceiling/experiments/control.txt"),
    "03-research/phase-2914-retained-ports/checks/control.py": ("5fe8cab9672d1429ebf8ef909905a89dc8c5b7c368171cce0e747f46ad1a8b06", "03-research/phase-2914-retained-ports/experiments/control.txt"),
    "03-research/phase-2913-addition-audit/checks/control.py": ("17201817b8eb92688266eff1677df0de227997acf87b574b0e2fa471c57bbe7d", "03-research/phase-2913-addition-audit/experiments/control.txt"),
    "03-research/phase-2912-shared-witness/checks/control.py": ("1d4ee56058d5e0cab6d2a7c9d8aa5dd1ac615bb8e4dd71d5e3e4a9a6ce89a909", "03-research/phase-2912-shared-witness/experiments/control.txt"),
    "03-research/phase-2911-stationary-pairs/checks/control.py": ("80c345591d8360afb72eaa1c3401c467a5f37ed432f83f5d626d5d36f151894d", "03-research/phase-2911-stationary-pairs/experiments/control.txt"),
    "03-research/phase-2910-translated-spin/checks/control.py": ("cfc1b63c6f51108d0762decd089cda6b3ab3d289cd6c22b3860e2e2845bab1d5", "03-research/phase-2910-translated-spin/experiments/control.txt"),
    "03-research/phase-2909-stationary-contrast/checks/control.py": ("70a8ace3a109edc6e4355ef1b8a4e38c1f1805adf0437fa677f5332993a006fa", "03-research/phase-2909-stationary-contrast/experiments/control.txt"),
    "03-research/phase-2908-exterior-holes/checks/control.py": ("a84697097d9dabc20a4b65ab4b29395c443b57f054ad18061246f75e40b16ef3", "03-research/phase-2908-exterior-holes/experiments/control.txt"),
    "03-research/phase-2907-thermal-gates/checks/control.py": ("b2bc57a7d32f51f19a5220ee5a54e955a571514d2e6d18978762d73519b1adb4", "03-research/phase-2907-thermal-gates/experiments/control.txt"),
    "03-research/phase-2906-filled-filters/checks/control.py": ("fe96fb23566fcab1d77514b73120085c5870cfd5a754c03b003b7368d7961108", "03-research/phase-2906-filled-filters/experiments/control.txt"),
    "03-research/phase-2905-positive-bath/checks/control.py": ("118ed69463b0773d45228093ac8d2104e7df9f379604ede6d193ae8b3573226c", "03-research/phase-2905-positive-bath/experiments/control.txt"),
    "03-research/phase-2904-window-blockade/checks/control.py": ("436728ea6fa9f823e310becf4a4679f69f3ed37df33e7070105e22d292284ac4", "03-research/phase-2904-window-blockade/experiments/control.txt"),
    "03-research/phase-2903-aperture-price/checks/control.py": ("d611897304883e1a861f34f441f6141528eb0cf5e9598ebfd7d4f4cab64e75f7", "03-research/phase-2903-aperture-price/experiments/control.txt"),
    "03-research/phase-2902-loss-crossover/checks/control.py": ("515bf5d39d3a29c81fac39f8c403dc1649bf17359992e6f4bb00155c48f77a20", "03-research/phase-2902-loss-crossover/experiments/control.txt"),
    "03-research/phase-2901-vacancy-risk/checks/control.py": ("8e172ec0b3717b247c1ee0af43262c92f668b702df38dee37c94ff17c27b1ac4", "03-research/phase-2901-vacancy-risk/experiments/control.txt"),
    "03-research/phase-2900-attempt-frame/checks/control.py": ("5a680ee528d2f173dceb38c87763c03a5bb3c14d212eb7b6006cd294f1709452", "03-research/phase-2900-attempt-frame/experiments/control.txt"),
    "03-research/phase-2899-unsigned-pilot/checks/control.py": ("6cca170dc2df902e8b6d0e38cbe4aa215576fe61b7c5e450138b189aebc5c00b", "03-research/phase-2899-unsigned-pilot/experiments/control.txt"),
    "03-research/phase-2898-port-randomization/checks/control.py": ("0e0cf6f267bc6556e1e7d7ca81889562aa8bd1831a480a280fb7705eb974f429", "03-research/phase-2898-port-randomization/experiments/control.txt"),
    "03-research/phase-2897-hidden-phases/checks/control.py": ("a6eec796bfd055c650201a2b8ca8f38f4602ff728361a884d7eb6e61227f3df1", "03-research/phase-2897-hidden-phases/experiments/control.txt"),
    "03-research/phase-2896-shared-pilots/checks/control.py": ("ace6cd7398c2491e0b5a3941d4fd0ff753c9b057fb15932094ab87fc3616a63e", "03-research/phase-2896-shared-pilots/experiments/control.txt"),
    "03-research/phase-2895-binary-ceiling/checks/control.py": ("828bdcc772888627ef6e2bb282d3897077d18f99912b2d97d654cae529532838", "03-research/phase-2895-binary-ceiling/experiments/control.txt"),
    "03-research/phase-2894-adaptive-affinity/checks/control.py": ("da61bdc4c60a90538501186f477b04d113a322d1a20814da1055e50c23a4b728", "03-research/phase-2894-adaptive-affinity/experiments/control.txt"),
    "03-research/phase-2893-frozen-calibration/checks/control.py": ("7e2dfdd3f825e5113efa1bb3ce993cfc87e7e0d51b681aa9102cfe08d4301088", "03-research/phase-2893-frozen-calibration/experiments/control.txt"),
    "03-research/phase-2892-phase-scan/checks/control.py": ("f60ee2042b0712364e1e6c1d6a85ab878f571f6c6decc448a0420fb9e6e8f902", "03-research/phase-2892-phase-scan/experiments/control.txt"),
    "03-research/phase-2891-weak-pilots/checks/control.py": ("e61ca72e1a64788abecacce130f50c6f056d0369f93ee91ed306dba6e3d2dc16", "03-research/phase-2891-weak-pilots/experiments/control.txt"),
    "03-research/phase-2890-pooled-calibration/checks/control.py": ("c83051127417e8a038ca24a2f14b9372a3c7d8b68d685a65f45005496962f07c", "03-research/phase-2890-pooled-calibration/experiments/control.txt"),
    "03-research/phase-2889-ordinary-counts/checks/control.py": ("3b6b039587248f6a8a444e44acaccf38bf7f1de1415b7bca7492821ea0471b81", "03-research/phase-2889-ordinary-counts/experiments/control.txt"),
    "03-research/phase-2888-two-settings/checks/control.py": ("fe38f2d079168acd2edb3e45ec81a4b76cf08f9d9d66e39508d3f1cf7868f892", "03-research/phase-2888-two-settings/experiments/control.txt"),
    "03-research/phase-2887-null-routing/checks/control.py": ("ed190c497679fb16ef54174f90e85bb8f18ab9772f01a184bbbf574652f3977d", "03-research/phase-2887-null-routing/experiments/control.txt"),
    "03-research/phase-2886-capture-reallocation/checks/control.py": ("e579bd710d56b18c972ee4b8357d30a2e5c8a3d61679134a34eafe9855e70d98", "03-research/phase-2886-capture-reallocation/experiments/control.txt"),
    "03-research/phase-2885-contrast-circle/checks/control.py": ("d91b7aece46d22a956084571a372a56f213daad1e27434f167864f640c97ee26", "03-research/phase-2885-contrast-circle/experiments/control.txt"),
    "03-research/phase-2884-filtered-counts/checks/control.py": ("95b9650ec63465f37a02a9b404caace8547d069bf751dbff7d6035cd0efc2917", "03-research/phase-2884-filtered-counts/experiments/control.txt"),
    "03-research/phase-2883-povm-frontier/checks/control.py": ("9c58c65df9204bdf8d4c04bef161f7a13e5626058021c3ac5ef6ba92c3108365", "03-research/phase-2883-povm-frontier/experiments/control.txt"),
    "03-research/phase-2882-uniform-design/checks/opposite.py": ("496de596985cf074541d81faf1a49dfd0c25656633ce65fea167ab7c5bb9c5d8", "03-research/phase-2882-uniform-design/experiments/opposite.txt"),
    "03-research/phase-2882-uniform-design/checks/offset.py": ("8c45fccf1a2719653075e32d1414e9bfa0c8d5384fd1c60cf8c6fcdf2c8d9543", "03-research/phase-2882-uniform-design/experiments/offset.txt"),
    "03-research/phase-2882-uniform-design/checks/tilt.py": ("dd7dc280d9742a7ca5adfcace8f02cfe1e215345f4df4f290729f38aa3740702", "03-research/phase-2882-uniform-design/experiments/tilt.txt"),
    "03-research/phase-2882-uniform-design/checks/control.py": ("a573f4c7925c33a37f3e73c3ff6e287f1236c0ed98f320c47a73e3cc9acda5d1", "03-research/phase-2882-uniform-design/experiments/control.txt"),
    "03-research/phase-2881-interior-order/checks/control.py": ("eb72bb730d26ac341f18021866dcc52b75eb99313e338c5d3067fbea4f40af28", "03-research/phase-2881-interior-order/experiments/control.txt"),
    "03-research/phase-2880-shared-matrix/checks/control.py": ("f09b6aa49e9c28749ef0f2dd7ce60059be8ad9bc7e953f36d9d7acca0000c77b", "03-research/phase-2880-shared-matrix/experiments/control.txt"),
    "03-research/phase-2879-ball-capture/checks/control.py": ("bfc43a0120c235585195e0d3a1349dd7c0cd4281109dc2f479932a74932d4736", "03-research/phase-2879-ball-capture/experiments/control.txt"),
    "03-research/phase-2878-pilot-axis/checks/control.py": ("1be5e30b9eba6f26276d2548be3524b717a042c52c4ddbc6e929c6a381ab9cc4", "03-research/phase-2878-pilot-axis/experiments/control.txt"),
    "03-research/phase-2877-drive-symmetry/checks/control.py": ("83c6a9f799b4898f8449b6537d056520e6be30e7dac8db9087ae30b4f0e39860", "03-research/phase-2877-drive-symmetry/experiments/control.txt"),
    "03-research/phase-2876-coincidence/checks/control.py": ("45d50a359f82f4644aac3d0107d914b0c3e1f284f0ee34efd18fcafa4afcfa6b", "03-research/phase-2876-coincidence/experiments/control.txt"),
    "03-research/phase-2875-short-sea/checks/control.py": ("c98c891254ff5b634cadc6257fc890eaebdfffb780a23ea355b9712991c55dd6", "03-research/phase-2875-short-sea/experiments/control.txt"),
    "03-research/phase-2874-matched-sea/checks/control.py": ("374b10573d308e5aba60c71bf0143108c62c556121011735dde9359da250921c", "03-research/phase-2874-matched-sea/experiments/control.txt"),
    "03-research/phase-2873-directional-loss/checks/control.py": ("97ccdab5ff29b2ba39f629e0160717c13144eb4e6445b7c910b55c2977aeaa2c", "03-research/phase-2873-directional-loss/experiments/control.txt"),
    "03-research/phase-2872-loss-envelope/checks/control.py": ("145243963e5997ba46dbfa3700d3ecb853033d3291ccaca5bf4252e6bdda4f2e", "03-research/phase-2872-loss-envelope/experiments/control.txt"),
    "03-research/phase-2871-burst-contrast/checks/control.py": ("4736ab35c2393fbe82ba644bac2c7ce538f63dade1bcf81382acbede77be403f", "03-research/phase-2871-burst-contrast/experiments/control.txt"),
    "03-research/phase-2870-vacancy-price/checks/control.py": ("a90130b578e070f294c17322061a9a88fdb26e594a2a84324c64fa0cb0eeaa3c", "03-research/phase-2870-vacancy-price/experiments/control.txt"),
    "03-research/phase-2869-score-envelope/checks/control.py": ("86de80df0fcab7bccf8ebd19cb701d970ece776552b8fa9004938859dee96a8a", "03-research/phase-2869-score-envelope/experiments/control.txt"),
    "03-research/phase-2868-signal-price/checks/control.py": ("653757d6c14bcc8d7750ed5c3e6ba8a17022fde818643da4d49f9a5561b8a80f", "03-research/phase-2868-signal-price/experiments/control.txt"),
    "03-research/phase-2867-spectral-budget/checks/control.py": ("d4b78a4d959b307dac7bf2c55713e6121bab21125d73265b0d38bd66edf37bb1", "03-research/phase-2867-spectral-budget/experiments/control.txt"),
    "03-research/phase-2866-late-energy/checks/control.py": ("3f87a69d4c003ff7a75bec6eaab3cc30f5742c3caa1db72b191cc9e7400f73a9", "03-research/phase-2866-late-energy/experiments/control.txt"),
    "03-research/phase-2865-volume-gap/checks/control.py": ("2d62e54053784c8d45f3fe57eda9c3ba3e16c7989ddf9d0042fc22d79e942d65", "03-research/phase-2865-volume-gap/experiments/control.txt"),
    "03-research/phase-2864-two-guards/checks/control.py": ("a6ea675896a484cdeabc83e6fcecf24bba950688b57e5f815ec7cb68975624ee", "03-research/phase-2864-two-guards/experiments/control.txt"),
    "03-research/phase-2863-guard-spectrum/checks/control.py": ("4b8d66dbf8224e89ee98792ce4ffffc9a63e53d5a0383b94a034bebdf725de96", "03-research/phase-2863-guard-spectrum/experiments/control.txt"),
    "03-research/phase-2862-pilot-rank/checks/control.py": ("44245609109d91142b4415aef0e58ce64e58326eaec0bf057ae41603ec3acb88", "03-research/phase-2862-pilot-rank/experiments/control.txt"),
    "03-research/phase-2861-band-removal/checks/control.py": ("9f63b5bb1b99baed1faa62a55d3f2c4562596c2652490da34705722d8525de02", "03-research/phase-2861-band-removal/experiments/control.txt"),
    "03-research/phase-2860-count-fibres/checks/control.py": ("be2fa650a03404d1a13c6a2ec1b224605255a46144d630a5b3dfed5c004f4acf", "03-research/phase-2860-count-fibres/experiments/control.txt"),
    "03-research/phase-2859-row-inverse/checks/control.py": ("97d1a06f9f9031a609efb97bf81bf03205822b2631c522dd2cc23e6412aef0b3", "03-research/phase-2859-row-inverse/experiments/control.txt"),
    "03-research/phase-2858-filtered-floor/checks/control.py": ("34187e910d1c5210e35d2a44b74c3a61b1855ef83d2791c31ee93f0c5ecc99a5", "03-research/phase-2858-filtered-floor/experiments/control.txt"),
    "03-research/phase-2857-clock-floor/checks/control.py": ("648b285f7e737eca10eb10b24c02c77109785cf7218a42320dc9c598e8f551c3", "03-research/phase-2857-clock-floor/experiments/control.txt"),
    "03-research/phase-2856-autonomous-bank/checks/control.py": ("3d37249e65cff168fd367dabf592023f572fd0e3e1450c464fd7d7b6abe8a0e6", "03-research/phase-2856-autonomous-bank/experiments/control.txt"),
    "03-research/phase-2855-thermal-clock/checks/control.py": ("0602b11627ac46d82baa8c2092809f6e6208b0bec0536e0f9433afdf6d0ddd42", "03-research/phase-2855-thermal-clock/experiments/control.txt"),
    "03-research/phase-2854-uniform-clock/checks/control.py": ("d0746e2d628ffff1eef55a5955b9c20baa9c08a0440ecd7f2cc624eda7ec4873", "03-research/phase-2854-uniform-clock/experiments/control.txt"),
    "03-research/phase-2853-sampled-command/checks/control.py": ("3d3f70631b4f39b8ed4b1129735e65b366bf183f09d7e2fa72553915cf428162", "03-research/phase-2853-sampled-command/experiments/control.txt"),
    "03-research/phase-2852-balanced-ramp/checks/control.py": ("41d7f36991a636816b82fb82aaeac39198cce791a2ad61189b3f97a758585f0b", "03-research/phase-2852-balanced-ramp/experiments/control.txt"),
    "03-research/phase-2851-filtered-drive/checks/control.py": ("b36c0b700a18625f393ca60fd5ea0cf44750da0ddce2edb4239c75ae9828522c", "03-research/phase-2851-filtered-drive/experiments/control.txt"),
    "03-research/phase-2850-cubic-drive/checks/control.py": ("625c7b71ab7e20ec5490b645d19eb7d8cd671f00a93149d73eb2be77f25331a6", "03-research/phase-2850-cubic-drive/experiments/control.txt"),
    "03-research/phase-2849-driven-compression/checks/control.py": ("ed448c514b7f2ac5c7dc765c5060e2bf021100ac691cb21d0fbf45ac85446bc0", "03-research/phase-2849-driven-compression/experiments/control.txt"),
    "03-research/phase-2848-coupled-slopes/checks/control.py": ("cd32830cf6ecdca3fb9e986491542192c9d30e8ecff2874b6f7348794a0ebd7a", "03-research/phase-2848-coupled-slopes/experiments/control.txt"),
    "03-research/phase-2847-leakage-risk/checks/control.py": ("b8b5ee7b0f1ffdfd56a075a5196a7c060cdc39dc918c2a079807e309f02292f2", "03-research/phase-2847-leakage-risk/experiments/control.txt"),
    "03-research/phase-2846-lossy-probes/checks/control.py": ("de217cb1abc99d6862874f20e48c71117d62f9e06e61cc333f67120280916ed8", "03-research/phase-2846-lossy-probes/experiments/control.txt"),
    "03-research/phase-2845-routing-ambiguity/checks/control.py": ("b105fd31bc7996ea1eaae2dab75686c61dd705082260ef658ccebb7f14aba727", "03-research/phase-2845-routing-ambiguity/experiments/control.txt"),
    "03-research/phase-2844-guard-clock/checks/control.py": ("cd8d0e006e5b46474b548fc3ed5c631e17b48443b084fe05b8a0ea59b7664470", "03-research/phase-2844-guard-clock/experiments/control.txt"),
    "03-research/phase-2843-guarded-comparison/checks/control.py": ("407f0ee7aee0c6e51f3bf95c2d24c39c4973a06b3ede3582d6eb5855cc46caa8", "03-research/phase-2843-guarded-comparison/experiments/control.txt"),
    "03-research/phase-2842-polynomial-gain/checks/control.py": ("a7e363896adf1347b63c51670774dae33af72d241191cd0f959b7a4fcea01741", "03-research/phase-2842-polynomial-gain/experiments/control.txt"),
    "03-research/phase-2841-mass-control/checks/control.py": ("65afd323f0da0334bd7c27f14c66ca4284f2a301cf4e19b550a0f9b64f8ab6f8", "03-research/phase-2841-mass-control/experiments/control.txt"),
    "03-research/phase-2840-pilot-exchange/checks/control.py": ("474b24eb25f2cd044c57865f1661f6fa91b64ceefe56737fb64967845dd391ca", "03-research/phase-2840-pilot-exchange/experiments/control.txt"),
    "03-research/phase-2839-weighted-denominator/checks/control.py": ("219d3b5a253648b5bc22d15a1695a68d9cd99acb072a2fda2fbe05226a689d6c", "03-research/phase-2839-weighted-denominator/experiments/control.txt"),
    "03-research/phase-2838-certificate-floor/checks/control.py": ("5e4f749c6352ab888f4f8fa4fab28fc4157a13151c5eebb9c126e28d01b1c6d1", "03-research/phase-2838-certificate-floor/experiments/control.txt"),
    "03-research/phase-2837-common-occupation/checks/control.py": ("57e69207ef950186fb34324915cdb4efe90ace85da8ccf9090e0d0029ad1b850", "03-research/phase-2837-common-occupation/experiments/control.txt"),
    "03-research/phase-2836-signed-sectors/checks/control.py": ("ba62883d901657ad488654da09bc6ffeb82c888451c9bb451b638aaf06f7a292", "03-research/phase-2836-signed-sectors/experiments/control.txt"),
    "03-research/phase-2835-complex-parity/checks/control.py": ("925b3f247887ca0983d504ac904f821265c13698759eba7b403ccd3c46b9cb7a", "03-research/phase-2835-complex-parity/experiments/control.txt"),
    "03-research/phase-2834-guard-transfer/checks/control.py": ("d0ac24bf252141f10f5639be8eed95e390bf06f59e236bbf2eaecd243125af77", "03-research/phase-2834-guard-transfer/experiments/control.txt"),
    "03-research/phase-2833-sobolev-ceiling/checks/control.py": ("0362e6e4799cb921c6e8c30661e349e5c99637979e28abec76237288f71fabca", "03-research/phase-2833-sobolev-ceiling/experiments/control.txt"),
    "03-research/phase-2832-exterior-relaxation/checks/control.py": ("94faa6f5ec2dda390092cdf21e9ede89039358f256db9b4fa55ec8c81c63f239", "03-research/phase-2832-exterior-relaxation/experiments/control.txt"),
    "03-research/phase-2831-loss-planes/checks/control.py": ("5adaf9205c73411f8d93ea30f1300dd61019611e1eb4b8d2f530cbe3a059a6cf", "03-research/phase-2831-loss-planes/experiments/control.txt"),
    "03-research/phase-2831-loss-planes/checks/search.py": ("0b4c522a109c7a86e92d253065886d5d38870c355d9328db76d67b6949d27761", "03-research/phase-2831-loss-planes/experiments/search.txt"),
    "03-research/phase-2830-loss-readout/checks/control.py": ("5e966aed66c15a491e54edef4f6d58d3e5f4f6ab15affa00135f9788b724bbc7", "03-research/phase-2830-loss-readout/experiments/control.txt"),
    "03-research/phase-2829-terminal-loss/checks/control.py": ("7492daa67c2d70fe0af22f6a9e693a42092f54940df8c2835eadf3516e10c643", "03-research/phase-2829-terminal-loss/experiments/control.txt"),
    "03-research/phase-2828-hidden-storage/checks/control.py": ("17ac45ead873ba7c732971752ae8cc8c1e21f3cf0af7794396aaae98c540b617", "03-research/phase-2828-hidden-storage/experiments/control.txt"),
    "03-research/phase-2827-held-shutter/checks/control.py": ("535364c6a0bb1b2f6ff40bb0ae81b110ee42f8940502a2b67800c166377d73f0", "03-research/phase-2827-held-shutter/experiments/control.txt"),
    "03-research/phase-2826-clock-offsets/checks/control.py": ("65f635040dbfd065a6408f28f986f79f18458fc3efa16d013da6122102ec8deb", "03-research/phase-2826-clock-offsets/experiments/control.txt"),
    "03-research/phase-2825-guard-rigidity/checks/control.py": ("2695e1a8fb532557afe64fc47e62349c5aa59eb1f4fa5d3cc2e1fa9815a98111", "03-research/phase-2825-guard-rigidity/experiments/control.txt"),
    "03-research/phase-2824-ray-counts/checks/control.py": ("b2a7bec7f1ec9227a3af080b76755806c1fcb5903f20e802b910142f6f88fb6d", "03-research/phase-2824-ray-counts/experiments/control.txt"),
    "03-research/phase-2823-command-clock/checks/control.py": ("7ba3344019eee2a4c6f84628fea2da7aa537ee02c1b0577c0d1c5b1d83ee6a91", "03-research/phase-2823-command-clock/experiments/control.txt"),
    "03-research/phase-2822-soft-opening/checks/control.py": ("d9b14964c59b8ca40d7c2a18f0b0fc3246edc6d353e05df1da55f9f5f68ea604", "03-research/phase-2822-soft-opening/experiments/control.txt"),
    "03-research/phase-2821-slow-gate/checks/control.py": ("f390557612bb0258313712a0764cdc58605092668501b6305e03ac0bc3ee6705", "03-research/phase-2821-slow-gate/experiments/control.txt"),
    "03-research/phase-2820-exterior-ramps/checks/control.py": ("2cc8518e6dc56c67926a0e7931cbc9f6fbe063449d14d1f092d72d69ce691bc5", "03-research/phase-2820-exterior-ramps/experiments/control.txt"),
    "03-research/phase-2819-port-shutter/checks/control.py": ("ef13afecbdfbbfb30d4f512eaf18a6a223650dda706dabfde33da1121991c294", "03-research/phase-2819-port-shutter/experiments/control.txt"),
    "03-research/phase-2818-gain-gauge/checks/control.py": ("00191e84477fc35147915484656d74f0fe51751fa0bae544c01dcd224406173b", "03-research/phase-2818-gain-gauge/experiments/control.txt"),
    "03-research/phase-2817-pole-leakage/checks/control.py": ("f5311b9b33761a2e5ccefd5881eec2dc75cbf08e46631622b15a26aa4d918d47", "03-research/phase-2817-pole-leakage/experiments/control.txt"),
    "03-research/phase-2816-actuator-frontier/checks/control.py": ("bcf53c1d32cd4a9c492668d382d484bf848c3d1c38e5536077f67fee24bb6a94", "03-research/phase-2816-actuator-frontier/experiments/control.txt"),
    "03-research/phase-2815-drive-table/checks/control.py": ("459f105319319564177f6ec658bf79a6698b540332bf8692c22e2f811d973809", "03-research/phase-2815-drive-table/experiments/control.txt"),
    "03-research/phase-2814-polynomial-drive/checks/control.py": ("2fd50451471fa15ef4e8d4b3f8b1bf64376a3d3ac6204580c1a73480623b589b", "03-research/phase-2814-polynomial-drive/experiments/control.txt"),
    "03-research/phase-2813-driven-slew/checks/control.py": ("62c4f44dc1119f2ebfa27cea54b0df1691b70dc9702127877ebcdc6f0341455a", "03-research/phase-2813-driven-slew/experiments/control.txt"),
    "03-research/phase-2812-tail-design/checks/control.py": ("2f24aab5325506f2b0339f4c8caf21122d383db7c9c9a55ce5be7531c3b2b753", "03-research/phase-2812-tail-design/experiments/control.txt"),
    "03-research/phase-2811-clamped-storage/checks/control.py": ("22be6d8aac02cf59b3f145345ab2e5b6c05972f03014a8fab0632672e6d01511", "03-research/phase-2811-clamped-storage/experiments/control.txt"),
    "03-research/phase-2810-selective-storage/checks/control.py": ("df7391b5ecb4ddf4ced81927f1869eadb345a164132f75d25b812cf04a85775b", "03-research/phase-2810-selective-storage/experiments/control.txt"),
    "03-research/phase-2809-plane-deformation/checks/control.py": ("fc560f2891a2e450b59a8987279b6d801a592c5be6eb3bb3afbebfc0853fb6ca", "03-research/phase-2809-plane-deformation/experiments/control.txt"),
    "03-research/phase-2808-sine-allocation/checks/control.py": ("a7d2ba081169c5ad4b79f054f00a902e8d0f3b71ccce1153abdbfbd1f488b943", "03-research/phase-2808-sine-allocation/experiments/control.txt"),
    "03-research/phase-2807-sine-quantum/checks/control.py": ("928cd7005fabd73dfa97c8d52f293e26368747ce8278d28758ed7f081b15f638", "03-research/phase-2807-sine-quantum/experiments/control.txt"),
    "03-research/phase-2806-sine-sea/checks/control.py": ("95176700c465302505d3e5ff41e240fdcb3433e760868c75ae8bbc682fed7fc8", "03-research/phase-2806-sine-sea/experiments/control.txt"),
    "03-research/phase-2805-carrier-envelope/checks/control.py": ("7044308b8cbeb1eede499f40c7a6b129e1ca24c8298532b48537fa1c11ea2fb0", "03-research/phase-2805-carrier-envelope/experiments/control.txt"),
    "03-research/phase-2804-lorentzian-bank/checks/control.py": ("b40b9fca31eb3295d370f257af96959159e0c93a9928a728d90dd28fa020232c", "03-research/phase-2804-lorentzian-bank/experiments/control.txt"),
    "03-research/phase-2803-interior-score/checks/control.py": ("5ebc7fac8a81b6c0f0b9caf777363c21e64cfead5b4ff7c752ea42f58ce2297c", "03-research/phase-2803-interior-score/experiments/control.txt"),
    "03-research/phase-2802-exterior-resolvent/checks/control.py": ("050c956811629ce42fed5d7543c7c92b141f7a35e166424c144a6b5df3927f97", "03-research/phase-2802-exterior-resolvent/experiments/control.txt"),
    "03-research/phase-2801-exterior-score/checks/control.py": ("47ef23d3509b598b54cf196918d9b70b3c2e877c258c4e5a731dc527e358d4b1", "03-research/phase-2801-exterior-score/experiments/control.txt"),
    "03-research/phase-2800-flagged-score/checks/control.py": ("89160991cba501069884dabb9af902f59e3d2be0c0e24bfee20e25cc81c04016", "03-research/phase-2800-flagged-score/experiments/control.txt"),
    "03-research/phase-2799-spectator-envelope/checks/control.py": ("e4c991d712d731a0dce9f24ef7d1fab88cfcd59257912a0fb0fc6c5e77517841", "03-research/phase-2799-spectator-envelope/experiments/control.txt"),
    "03-research/phase-2798-signed-vacuum/checks/control.py": ("000d4d6ef343e5b66813ffbfd2d8737951e5a7d5a40a679da25a8f2cc1074db4", "03-research/phase-2798-signed-vacuum/experiments/control.txt"),
    "03-research/phase-2797-contrast-supply/checks/control.py": ("6dd1e3d8ac75203ebe8e815eb341561c9aa5859f82977009bf15944f73bdec69", "03-research/phase-2797-contrast-supply/experiments/control.txt"),
    "03-research/phase-2796-port-supply/checks/control.py": ("127e05d8056d2abae7ad9d67efbf4812e5e34629419ffce3d54b91c04f3ce99f", "03-research/phase-2796-port-supply/experiments/control.txt"),
    "03-research/phase-2795-folded-delay/checks/control.py": ("7fd7062c5346a7ee9ffaba1765e6ca6d1ff8a2feb1bc2303cd7782a2c073eee8", "03-research/phase-2795-folded-delay/experiments/control.txt"),
    "03-research/phase-2794-guard-recurrence/checks/control.py": ("5ad2e351765c5c06fa296aa5cc87e04bae0f2bc0ee2ce4b149b855aad5c89caf", "03-research/phase-2794-guard-recurrence/experiments/control.txt"),
    "03-research/phase-2793-static-port/checks/control.py": ("5c397ea36e57ffbe3792d49d2970ee26e9c939c2de277d6d75a0a56b080b1353", "03-research/phase-2793-static-port/experiments/control.txt"),
    "03-research/phase-2792-clamped-plane/checks/search.py": ("ab20f3e6a206bf038fb9bfa2b6f367cde533cd6167a2fec25bbffdc892b661f6", "03-research/phase-2792-clamped-plane/experiments/search.txt"),
    "03-research/phase-2792-clamped-plane/checks/control.py": ("81bed34219d270a5574da72a14e7674bbe9332b41b3e1f1f7af8ef59aa42fd0d", "03-research/phase-2792-clamped-plane/experiments/control.txt"),
    "03-research/phase-2791-priced-response/checks/control.py": ("71f267bc4804ba7f3aa5a57374bb47cd2585686af0431db17586c9b54152c643", "03-research/phase-2791-priced-response/experiments/control.txt"),
    "03-research/phase-2790-covariant-capture/checks/control.py": ("e8ab27a2054f329cc729b22fdd87b1caab6c734a31078fcdea44967b8d0e0ded", "03-research/phase-2790-covariant-capture/experiments/control.txt"),
    "03-research/phase-2789-prebiased-routing/checks/control.py": ("6ac27bc6bfdce4c334b7c2496e883614aa31fd4f3a5987b978416fc06d72c99c", "03-research/phase-2789-prebiased-routing/experiments/control.txt"),
    "03-research/phase-2788-capture-action/checks/control.py": ("2282ebfe2901f78aa7a38f8d29af16a40f535a0ca36ca8e4db7cf700f0583584", "03-research/phase-2788-capture-action/experiments/control.txt"),
    "03-research/phase-2787-weak-tails/checks/control.py": ("a0e54719b1ce5ad097b84c05209a8ca342af0e3dbf4672c404f264117a99fd38", "03-research/phase-2787-weak-tails/experiments/control.txt"),
    "03-research/phase-2786-thermal-clock/checks/control.py": ("9140d2069d00ab179d7cdc136d5da3d0b9191c3c734a78048144ecd4a1be9d1c", "03-research/phase-2786-thermal-clock/experiments/control.txt"),
    "03-research/phase-2785-early-exchange/checks/control.py": ("d8db5a87f69ec5347a5ade685ebcec6630364cccca9ccde59dda7181a7050568", "03-research/phase-2785-early-exchange/experiments/control.txt"),
    "03-research/phase-2784-dark-transfer/checks/control.py": ("846efbda44890139ac0775f9f7c77fe53aba1fe1f6169d5a9c562d690fd4b98a", "03-research/phase-2784-dark-transfer/experiments/control.txt"),
    "03-research/phase-2783-guard-clock/checks/control.py": ("2cca33b47d61da80b2142df7a7c1512fc591c7c5c522ba2c58573e6c69b4661b", "03-research/phase-2783-guard-clock/experiments/control.txt"),
    "03-research/phase-2782-pole-tails/checks/control.py": ("cc7036a33ba779d9d29168900d9e14da8ced4f1494e5b6d672557c4eed56279b", "03-research/phase-2782-pole-tails/experiments/control.txt"),
    "03-research/phase-2781-transfer-budget/checks/control.py": ("5f8f9929573b85b9da9bc18ad320a871303a51d2405f74f8a5a01acca55f4380", "03-research/phase-2781-transfer-budget/experiments/control.txt"),
    "03-research/phase-2780-local-coincidences/checks/control.py": ("f7adb5471b03a623bc084b7df9657149dd8b08308dba5745367f854c67ca93b9", "03-research/phase-2780-local-coincidences/experiments/control.txt"),
    "03-research/phase-2779-thermal-marginals/checks/control.py": ("2cb47f9603104c825a2467ad35764fc80acfdde19c21112e8966a895e3678b4d", "03-research/phase-2779-thermal-marginals/experiments/control.txt"),
    "03-research/phase-2778-paid-visibility/checks/control.py": ("18757b10e86a50e48a88075231d9ed733a756060ffc3d92c36f2228aa36a5a22", "03-research/phase-2778-paid-visibility/experiments/control.txt"),
    "03-research/phase-2777-source-geometry/checks/search.py": ("60e36559e4c574edf53db3ff03ed62b85829362e09fc959add15e62448bf530a", "03-research/phase-2777-source-geometry/experiments/search.txt"),
    "03-research/phase-2777-source-geometry/checks/control.py": ("a9ceb1fe9d8354afadbdfdbab4214cec5b9582c9477b1914a3e95dc0b55fbff0", "03-research/phase-2777-source-geometry/experiments/control.txt"),
    "03-research/phase-2776-filled-loss/checks/control.py": ("fd20cc6866e90d91374666e965177f1b9a58e008f05ff7c4f344053b07f74a93", "03-research/phase-2776-filled-loss/experiments/control.txt"),
    "03-research/phase-2775-vacancy-envelope/checks/control.py": ("7181b89d0913021cfd138b4a398d2b3982797e59b7f8f8cbc08d3c2c36448f74", "03-research/phase-2775-vacancy-envelope/experiments/control.txt"),
    "03-research/phase-2774-fisher-planes/checks/search.py": ("820b0531ceeec842ec2812d5c42792cd1ebc9872f70a4ecee93b197304a3b00d", "03-research/phase-2774-fisher-planes/experiments/search.txt"),
    "03-research/phase-2774-fisher-planes/checks/control.py": ("54f2e5250a404e778b9f0cf87bc603451a09510c78c0699d96b299c6b2b2f218", "03-research/phase-2774-fisher-planes/experiments/control.txt"),
    "03-research/phase-2773-coherence-price/checks/control.py": ("43b2a8a3e923062fa28d79c700073dae45f90ed502213c404f3111ebf8667679", "03-research/phase-2773-coherence-price/experiments/control.txt"),
    "03-research/phase-2772-thermal-retention/checks/control.py": ("4b6f40ee07c915648c81b6d6b11b3e4eba71ff8dde08f98571e4d6fa7ff12491", "03-research/phase-2772-thermal-retention/experiments/control.txt"),
    "03-research/phase-2771-linear-capture/checks/control.py": ("a1d3d49e06406752d1e3a8291c5f3ac9d2e042948a7d532ab35c9904ec8757d1", "03-research/phase-2771-linear-capture/experiments/control.txt"),
    "03-research/phase-2770-coupling-price/checks/control.py": ("e0762968e441581bf71d2b74d77e5757b2aa800bd94a873390ee93f0deb6e31c", "03-research/phase-2770-coupling-price/experiments/control.txt"),
    "03-research/phase-2769-edge-rank/checks/control.py": ("1d9b568d50ec2ea8d549139fe8123c0e5151ba446ee0a5f935439632f8aa8ca9", "03-research/phase-2769-edge-rank/experiments/control.txt"),
    "03-research/phase-2768-edge-slew/checks/control.py": ("7d8bda6c70ef05ae1e8dbb26d0f8f303a0098b2b34e0b040c65e86213784b133", "03-research/phase-2768-edge-slew/experiments/control.txt"),
    "03-research/phase-2767-weighted-nulls/checks/control.py": ("b320b889cb942628ecab7185851a6945adcaec8736a969f72c48828b2c945a2c", "03-research/phase-2767-weighted-nulls/experiments/control.txt"),
    "03-research/phase-2766-before-drift/checks/control.py": ("52674a31b8a05f2793f0020c17c4a8e57adabeaab7d63d01ef13e89f92561357", "03-research/phase-2766-before-drift/experiments/control.txt"),
    "03-research/phase-2765-interacting-drift/checks/control.py": ("5b720ec4b4712f6457962730ab0dfb0f2d7fd357fdf4c5489b0bbffb59075bd2", "03-research/phase-2765-interacting-drift/experiments/control.txt"),
    "03-research/phase-2764-sector-frame/checks/control.py": ("6e28628fd52ab595e8d5cb406c046b09f96c87241e92908d69579023b0438597", "03-research/phase-2764-sector-frame/experiments/control.txt"),
    "03-research/phase-2763-shared-tangents/checks/control.py": ("fa8af957f322a14abcc0cbd83140d052c198432f809a67187edf8f0365632416", "03-research/phase-2763-shared-tangents/experiments/control.txt"),
    "03-research/phase-2762-quadrature-gate/checks/control.py": ("97a4d42a2a42ff36c6a29f288da5dc10bf22947d65f380830ed09dc417e3220d", "03-research/phase-2762-quadrature-gate/experiments/control.txt"),
    "03-research/phase-2761-packet-wall/checks/control.py": ("3d38a17ed50e3c78e132defa9fcfff6cf350d3a3e669da861cdd31847ad37f44", "03-research/phase-2761-packet-wall/experiments/control.txt"),
    "03-research/phase-2760-word-contrast/checks/control.py": ("6fe7fa8c8a132ef4909b34be144278ff74d4c8aba51e63166d04b412b5cfdbb5", "03-research/phase-2760-word-contrast/experiments/control.txt"),
    "03-research/phase-2759-even-wall/checks/control.py": ("440252bc2f851e44a6ef7d6ebbbd23cd9b40c37912df8ea41ec2c5c9ceec8631", "03-research/phase-2759-even-wall/experiments/control.txt"),
    "03-research/phase-2758-dark-node/checks/control.py": ("f4501d40582ad8c45f5cec56d429cfacdc7f65ee318212d93ba934600f11acc2", "03-research/phase-2758-dark-node/experiments/control.txt"),
    "03-research/phase-2757-energy-wall/checks/control.py": ("d2fd57df8e772675ecf6a8b88e0134734cea4a6ec97b7817bf86ecf03e3c3454", "03-research/phase-2757-energy-wall/experiments/control.txt"),
    "03-research/phase-2756-hole-port/checks/control.py": ("9fcdeb44aeccefecec3711d0abe2100968043b646354736891e0d70947a94d86", "03-research/phase-2756-hole-port/experiments/control.txt"),
    "03-research/phase-2755-exterior-strength/checks/control.py": ("fc2396cfae94c1de524eedbae37c6b68fcd40ba86556c82085ecf824a1b92e66", "03-research/phase-2755-exterior-strength/experiments/control.txt"),
    "03-research/phase-2754-matched-holes/checks/control.py": ("ccd6354cf93082c34b45c262f5a34a31abf630cbb15b23889b4b88d87b68cbb2", "03-research/phase-2754-matched-holes/experiments/control.txt"),
    "03-research/phase-2753-common-pair/checks/control.py": ("e586a4616dbd31082cf1e25b729ccdaa7fe88b8da15d64c97a72338065bab19a", "03-research/phase-2753-common-pair/experiments/control.txt"),
    "03-research/phase-2752-sector-gap/checks/control.py": ("0b29f3c7ed14182f17f0e35d713bebc822be52982ad87c301011d262bc3fb53f", "03-research/phase-2752-sector-gap/experiments/control.txt"),
    "03-research/phase-2751-gram-defect/checks/control.py": ("ee70708ddac72217f3aa387f05ad2df04b0c93519fe36397319b42f3b9863dbd", "03-research/phase-2751-gram-defect/experiments/control.txt"),
    "03-research/phase-2750-coupled-cost/checks/control.py": ("4e14594a7403612c2373d7f78e4edb4bd5b8ef3e8e674c0d6481e5529a91a7ae", "03-research/phase-2750-coupled-cost/experiments/control.txt"),
    "03-research/phase-2749-sea-response/checks/control.py": ("0a7aeb2a10c761a6fba269f8c5fea8b33588feca2ee3b5ae97b0dab99b10993f", "03-research/phase-2749-sea-response/experiments/control.txt"),
    "03-research/phase-2748-charge-test/checks/control.py": ("30b07008f1196a6799bfd6dca7de4692c04e3fb4473caeff367c7089db4487d5", "03-research/phase-2748-charge-test/experiments/control.txt"),
    "03-research/phase-2747-tight-frames/checks/control.py": ("6f10c5a1fc70618c76af3b3f4f9583105e366a042040fd0b58369e0a0435272d", "03-research/phase-2747-tight-frames/experiments/control.txt"),
    "03-research/phase-2746-parity-cap/checks/control.py": ("b1ccfebc9bb380f481309cd6783caf03bea119cc78a8b250861823bf0b535527", "03-research/phase-2746-parity-cap/experiments/control.txt"),
    "03-research/phase-2745-real-graph/checks/control.py": ("dcc7c741beb280a8d39a2232b1bfefdeb2464bf846acdb761baf0cf6911e2ddf", "03-research/phase-2745-real-graph/experiments/control.txt"),
    "03-research/phase-2744-edge-refill/checks/control.py": ("67b8e4b6d6dde49e711ab10929cf3d5118c858d7154d218b9e72ecb0fc187b64", "03-research/phase-2744-edge-refill/experiments/control.txt"),
    "03-research/phase-2743-reduced-loss/checks/control.py": ("ec59ee3ae6ec902bc00322ddaf127ad98ae5cdab0d0f405a426914fe00c132c8", "03-research/phase-2743-reduced-loss/experiments/control.txt"),
    "03-research/phase-2742-lossy-release/checks/control.py": ("aef2b1b53a55c9e03eb227527bf404fa33b82305268393f7bee37e231547d615", "03-research/phase-2742-lossy-release/experiments/control.txt"),
    "03-research/phase-2741-storage-frontier/checks/control.py": ("993466fa23cc957ac34d7ceea9e5f8cde467ea3755e4e812f0abd898304ffeb8", "03-research/phase-2741-storage-frontier/experiments/control.txt"),
    "03-research/phase-2740-causal-memory/checks/control.py": ("aac34e9c8e3f1b98a4962a900b6f5a8c24bc5f087ae251e56d2d06c4553a9bdc", "03-research/phase-2740-causal-memory/experiments/control.txt"),
    "03-research/phase-2739-local-transfer/checks/control.py": ("43e0852dcbefc7a4c1bcae8dd07fdd8ad4f9c6c14dbdc6be0b37a6f531082223", "03-research/phase-2739-local-transfer/experiments/control.txt"),
    "03-research/phase-2738-local-collisions/checks/control.py": ("2c585a063665741875809acdd54959f76d3376f02ad5f4a5e2a99a249926b018", "03-research/phase-2738-local-collisions/experiments/control.txt"),
    "03-research/phase-2737-parity-source/checks/control.py": ("883ca89b88790614b169c8ef7df8844fb159ffd9e025bc428981bcd665408085", "03-research/phase-2737-parity-source/experiments/control.txt"),
    "03-research/phase-2736-thermal-exterior/checks/control.py": ("5df1ff91a442ad16a994f298623c617e0025454dd5643423136a3e559037ecb2", "03-research/phase-2736-thermal-exterior/experiments/control.txt"),
    "03-research/phase-2735-parity-information/checks/control.py": ("ac93582f2569b58dd477575de164327674b74eea47c2bd8bccbd0fcbdbdab5df", "03-research/phase-2735-parity-information/experiments/control.txt"),
    "03-research/phase-2734-shared-sea/checks/control.py": ("dcb42d9743509aff97d65d5e0700548c284fe8a96ac471932d8d5addf855cb2a", "03-research/phase-2734-shared-sea/experiments/control.txt"),
    "03-research/phase-2733-relative-reference/checks/control.py": ("f8e688d66c5a8e1b1ba66c8e5f3dd570cef4b6f971acb38059b51f819a00a13a", "03-research/phase-2733-relative-reference/experiments/control.txt"),
    "03-research/phase-2732-moving-bath/checks/control.py": ("fb3b69ef706467c7a822bf9bca4cdaa814ef5c5738962a24eaa5800ecf4ac7df", "03-research/phase-2732-moving-bath/experiments/control.txt"),
    "03-research/phase-2731-labelled-drift/checks/control.py": ("581efb6ec45a28e260a499142ec71cb40efeebbeb301d0a94866e68d90b0740d", "03-research/phase-2731-labelled-drift/experiments/control.txt"),
    "03-research/phase-2730-count-deficit/checks/control.py": ("ffbd86f8e95857f351106bda11a6203b4d76edd6eca8168fa6c2019b6fbea2a7", "03-research/phase-2730-count-deficit/experiments/control.txt"),
    "03-research/phase-2729-projective-counts/checks/control.py": ("b0ae837f901da6cd9812348457016aaf7e730555e86df96743ac04f1b2641b44", "03-research/phase-2729-projective-counts/experiments/control.txt"),
    "03-research/phase-2728-blind-counts/checks/control.py": ("ab2874b6cbb9bc1d7cf93877a26d33c85824ac106b19296ab37de7d375cc0206", "03-research/phase-2728-blind-counts/experiments/control.txt"),
    "03-research/phase-2727-thinned-pairs/checks/control.py": ("b359e51f5daabe22b28d5919684b652966b487db28890b962caa3b48622e09e9", "03-research/phase-2727-thinned-pairs/experiments/control.txt"),
    "03-research/phase-2726-passive-pairs/checks/control.py": ("678862658d72d94df3870077ff56e9ec479af1b4f108ae8ba4601668cd5cbfc0", "03-research/phase-2726-passive-pairs/experiments/control.txt"),
    "03-research/phase-2725-adjacent-pairs/checks/control.py": ("934f7aef032fc365d1f6a0298c8a92b062fec5bef22a1ff72803e2efef3e8ea2", "03-research/phase-2725-adjacent-pairs/experiments/control.txt"),
    "03-research/phase-2724-sector-calibration/checks/control.py": ("1ab51f8f4f6bb5824b120c532aa553df54041ac189a0ec27fc6a7c1fe031bf2a", "03-research/phase-2724-sector-calibration/experiments/control.txt"),
    "03-research/phase-2723-blind-edge/checks/control.py": ("e7bb90aa640de8743bee424896960d1ba4bd8c38f3d1a4549b799d3811602f2e", "03-research/phase-2723-blind-edge/experiments/control.txt"),
    "03-research/phase-2722-edge-erasure/checks/control.py": ("edf4aadb0ff4303f139d7e5c69e141804c0afc68c6b5688ca1e774f461e1a81e", "03-research/phase-2722-edge-erasure/experiments/control.txt"),
    "03-research/phase-2721-thermal-carrier/checks/control.py": ("fe4545afc7c01824c767ebc5aa8fa6b48b781762c85dd07ce9860f3e542c3f78", "03-research/phase-2721-thermal-carrier/experiments/control.txt"),
    "03-research/phase-2720-stationary-replicas/checks/control.py": ("172a640d10a126c84c19a1e96dbb89f2c9f9e60cf7b14473d6b8da2b162ae905", "03-research/phase-2720-stationary-replicas/experiments/control.txt"),
    "03-research/phase-2719-aperture-gap/checks/control.py": ("a76cd9d843bb85c02f3854995cd97696722c295607f729e5e2323d488edff4a4", "03-research/phase-2719-aperture-gap/experiments/control.txt"),
    "03-research/phase-2718-matched-packets/checks/control.py": ("024a01eb1e382941779bf98dacb81f99ee235057db3b4b9b79d5915f36d60f33", "03-research/phase-2718-matched-packets/experiments/control.txt"),
    "03-research/phase-2717-private-placement/checks/control.py": ("4f12dbcb2c3bbf1040d89a3fc0f4173a7e8ee7adcfa5e375e15704624ab7d6ae", "03-research/phase-2717-private-placement/experiments/control.txt"),
    "03-research/phase-2716-fault-localization/checks/control.py": ("3273335e47e8da638473eb02d043b85105bc97d66af83ec77bb6b227ab3095ae", "03-research/phase-2716-fault-localization/experiments/control.txt"),
    "03-research/phase-2715-idle-port/checks/control.py": ("830f7e0de560f8d88762ba66d52eaf6be0eaba60b851af1bd3581089f20e3734", "03-research/phase-2715-idle-port/experiments/control.txt"),
    "03-research/phase-2714-conversion-dephasing/checks/control.py": ("d530b8acaec3308054d87bcbf419e7532b6330499d8534c084acee0854e03d88", "03-research/phase-2714-conversion-dephasing/experiments/control.txt"),
    "03-research/phase-2713-early-conversion/checks/control.py": ("ba597eadd9c84b3c82afb55e82c18320f2a97309562e4034e8db8803af8aaa7c", "03-research/phase-2713-early-conversion/experiments/control.txt"),
    "03-research/phase-2712-noisy-reallocation/checks/control.py": ("5ecc27981179caaccd7d6b63c1939b9d29e4730a1102ef4335c56e755cc3dc03", "03-research/phase-2712-noisy-reallocation/experiments/control.txt"),
    "03-research/phase-2711-crossed-allocation/checks/control.py": ("f4832c85c2d112aece8b8704d204f456ee124b42172e25175b59c5979dc21cad", "03-research/phase-2711-crossed-allocation/experiments/control.txt"),
    "03-research/phase-2710-adaptive-product/checks/control.py": ("cec2e2122ec8de4a1f771f658d793fe8694b786bb1b82d5461eefd613b3cef49", "03-research/phase-2710-adaptive-product/experiments/control.txt"),
    "03-research/phase-2709-feedback-envelope/checks/control.py": ("1a805877830bfcf1fb7434c1786ac8581f5ae24c5822bc2ea0cccab5f50d1a4b", "03-research/phase-2709-feedback-envelope/experiments/control.txt"),
    "03-research/phase-2708-tagged-record-limit/checks/control.py": ("6c88176ef9e08a43c9c8fb284a7fb30793553fe80ba661aa44268c5095233228", "03-research/phase-2708-tagged-record-limit/experiments/control.txt"),
    "03-research/phase-2707-tag-asymmetry/checks/control.py": ("dff6e4773de746d06caa4e3e3b3211049d1e5f8f13301e9b739c68e48ac55573", "03-research/phase-2707-tag-asymmetry/experiments/control.txt"),
    "03-research/phase-2706-loss-tags/checks/control.py": ("52c592ddf333beff12fac9cf9c8b865129f04d014adff30a455423a3966b338b", "03-research/phase-2706-loss-tags/experiments/control.txt"),
    "03-research/phase-2705-thinned-oracle/checks/control.py": ("a93cb20e7259f755ed09df29cb2f7b2358067e56032577343ce3249630e1075f", "03-research/phase-2705-thinned-oracle/experiments/control.txt"),
    "03-research/phase-2704-matched-reference/checks/control.py": ("d7be7f81646da0f893f45f656fb1880532648f35ae5deb7d64e57cafacccb24d", "03-research/phase-2704-matched-reference/experiments/control.txt"),
    "03-research/phase-2703-hidden-calibration/checks/control.py": ("fedea196fdb4cab6e9fcb849cafcb9fc0d79b97332f3ae322c8ff2f97dde2ef2", "03-research/phase-2703-hidden-calibration/experiments/control.txt"),
    "03-research/phase-2702-private-bases/checks/control.py": ("584dbddd396fe432d29fcccd6878e5e7cbac9d4206a6e98fcdd572c42baff3cb", "03-research/phase-2702-private-bases/experiments/control.txt"),
    "03-research/phase-2701-protected-basis/checks/control.py": ("643ad2de1ae9aaf5468bed4f909138617988e384f7e60a51634c958d67ddded7", "03-research/phase-2701-protected-basis/experiments/control.txt"),
    "03-research/phase-2700-loader-stability/checks/control.py": ("b621f987009575cb080f01b993f32019b329ef6e32b43ed77dbf2758ba3f5361", "03-research/phase-2700-loader-stability/experiments/control.txt"),
    "03-research/phase-2699-priced-loader/checks/control.py": ("a9150db8a5bd6f116002a89bacc1c4e98f5dfb077a37046b22f599aff33a49e7", "03-research/phase-2699-priced-loader/experiments/control.txt"),
    "03-research/phase-2698-eight-phases/checks/control.py": ("8daef8358d2f4aecf1252392283b9c5ac43ae03ac76986caaa10e2797b48100f", "03-research/phase-2698-eight-phases/experiments/control.txt"),
    "03-research/phase-2697-finite-click-gap/checks/control.py": ("0067114bba29d354ec16c3fe93f0288dc32905009cd3f8f7b18aeb16bebb1d07", "03-research/phase-2697-finite-click-gap/experiments/control.txt"),
    "03-research/phase-2696-click-orders/checks/control.py": ("70aff298261e39a90b573284f4a00db886221620a512704f0e126482da7947b0", "03-research/phase-2696-click-orders/experiments/control.txt"),
    "03-research/phase-2695-drifting-inverse/checks/control.py": ("0e5ba6c81973728c3684ab4c058c815cc423424e0e3cfc228b7e8a025745f763", "03-research/phase-2695-drifting-inverse/experiments/control.txt"),
    "03-research/phase-2694-lossy-trine/checks/control.py": ("f0151df071d25727f1e44fec821fa827ac7f05fa7ffaca391bbdc5ca25854ad4", "03-research/phase-2694-lossy-trine/experiments/control.txt"),
    "03-research/phase-2693-quadratic-boundary/checks/control.py": ("fd2605edc77576d481a2af6fd5c7c7f6a197357a3fd91b56a0c6022ef3ce16ac", "03-research/phase-2693-quadratic-boundary/experiments/control.txt"),
    "03-research/phase-2692-complement-rotations/checks/control.py": ("ae41e6bc01a4e37f5900108d31a7a379eca5208270662e40775b201a9686922e", "03-research/phase-2692-complement-rotations/experiments/control.txt"),
    "03-research/phase-2691-passive-simulation/checks/control.py": ("f175096f39457b30120e5ad4fcad34cbd5d439c92a9eb8de8529c343151611ae", "03-research/phase-2691-passive-simulation/experiments/control.txt"),
    "03-research/phase-2690-finite-carriers/checks/control.py": ("743e871f0715213a02fff659888defaa0fbff4cee2733bb46978c27d61cb65c5", "03-research/phase-2690-finite-carriers/experiments/control.txt"),
    "03-research/phase-2689-interacting-counters/checks/control.py": ("fb5a11d02b753f6fc8fd4485bd97614b039b7adfd8d03134bb65075410c29f72", "03-research/phase-2689-interacting-counters/experiments/control.txt"),
    "03-research/phase-2688-passive-trine/checks/control.py": ("163f1ae9d29735bc9d11b4d7ea03b0afaedb136628b0ae325d0b1f50a9f23b3b", "03-research/phase-2688-passive-trine/experiments/control.txt"),
    "03-research/phase-2687-relative-control/checks/control.py": ("cb368525ed04a224644cd7419d94a691564bfd329bee1de09934d8a777dfdc0c", "03-research/phase-2687-relative-control/experiments/control.txt"),
    "03-research/phase-2686-twirled-memory/checks/control.py": ("d08650b41e596a832e626a0ada723efe077ca58de97443e08be0a6611aa5a805", "03-research/phase-2686-twirled-memory/experiments/control.txt"),
    "03-research/phase-2685-memory-timeout/checks/control.py": ("a4831532190fd942f5ac60ac4e9e4220eaf189006988e4d34096f0e1bc58cfad", "03-research/phase-2685-memory-timeout/experiments/control.txt"),
    "03-research/phase-2684-heralded-pairs/checks/control.py": ("792fe15e285ce441b2c0e1fdfe316b747eb706fb7027efc533cc5d5bc1bf5287", "03-research/phase-2684-heralded-pairs/experiments/control.txt"),
    "03-research/phase-2683-disk-holevo/checks/control.py": ("f41c05b4b25184c243012e3faa585902601da8647f57f13ac47042d82a84815c", "03-research/phase-2683-disk-holevo/experiments/control.txt"),
    "03-research/phase-2682-orbital-attenuation/checks/control.py": ("eb85504352a0eb5fa018fc4985937525f2a791d162a6816fc8506ff4cb1079a8", "03-research/phase-2682-orbital-attenuation/experiments/control.txt"),
    "03-research/phase-2681-loss-order/checks/control.py": ("107c92edceeb2baee4dd6a57d3972068d7d353b51f8facd1eca1c32d9eece07d", "03-research/phase-2681-loss-order/experiments/control.txt"),
    "03-research/phase-2680-lossy-disk/checks/control.py": ("f05aaed14b82b45328952cbddad99eee47eef168e5a7dc681d10c58aeeb76c4c", "03-research/phase-2680-lossy-disk/experiments/control.txt"),
    "03-research/phase-2679-rotation-calibration/checks/control.py": ("82ae442e0bce0351f6218ab8f05c3ae0b7e469cbc19a29b88da6c8a71d7bcc6a", "03-research/phase-2679-rotation-calibration/experiments/control.txt"),
    "03-research/phase-2678-complement-disk/checks/control.py": ("7430ba8b8155dd14d71b49d8bb080fd95f3b6aaf34e60a45cae13a1291155510", "03-research/phase-2678-complement-disk/experiments/control.txt"),
    "03-research/phase-2677-charge-paths/checks/control.py": ("ddd57241deca4514d11e0ab854cb0273fec83ec2af574ef7decf62dc15319319", "03-research/phase-2677-charge-paths/experiments/control.txt"),
    "03-research/phase-2676-counter-pencil/checks/control.py": ("6a7b18e9350d0b4d1418ba7ea5f5de0c765fad0d20cdd0d56d15f2695c804b2e", "03-research/phase-2676-counter-pencil/experiments/control.txt"),
    "03-research/phase-2675-phase-budget/checks/control.py": ("cf9b915abc9d0acdb52665515fbf4a8a670f7ef2e6c062c2a3c5a948ed7dfb2a", "03-research/phase-2675-phase-budget/experiments/control.txt"),
    "03-research/phase-2674-tunnel-phase/checks/control.py": ("898b993669ec3f523ce5da0b778a4e4576e0d8b63b2dcbb95c92767062948b61", "03-research/phase-2674-tunnel-phase/experiments/control.txt"),
    "03-research/phase-2673-cascade-budget/checks/control.py": ("5eb481d90a01ae26f4e2ec08898ec4537b5d5f2424db45b54e93ac1f2a48eaef", "03-research/phase-2673-cascade-budget/experiments/control.txt"),
    "03-research/phase-2672-action-information/checks/control.py": ("c833248c7b573be7ce1f6199a21dced8a6da507e1cf80a91b7e50d3c6d2a9499", "03-research/phase-2672-action-information/experiments/control.txt"),
    "03-research/phase-2671-overlap-exchange/checks/control.py": ("1db2ddf80c46308a9ad6f93b933f7a68faf886d85178554ae13db35297b3c4f2", "03-research/phase-2671-overlap-exchange/experiments/control.txt"),
    "03-research/phase-2670-exchange-budget/checks/control.py": ("171913f609aabfe4128f080d4c87a8ca287f417067a4a31d7dcb7f35078b470d", "03-research/phase-2670-exchange-budget/experiments/control.txt"),
    "03-research/phase-2669-complex-rival/checks/control.py": ("3b68d5dbc3e4ea85555da7f4450a4ad0bece646f7a06afe079984ebe165f74de", "03-research/phase-2669-complex-rival/experiments/control.txt"),
    "03-research/phase-2668-sea-quadrature/checks/control.py": ("e32ff2db96c4ef102c1868c83262c00937e6589d6b3a70264939b8d0356867fc", "03-research/phase-2668-sea-quadrature/experiments/control.txt"),
    "03-research/phase-2667-absolute-risk/checks/control.py": ("015b438888d14996878cee63edc78ed70b4bac8d55b5913ea0f262cd26a71421", "03-research/phase-2667-absolute-risk/experiments/control.txt"),
    "03-research/phase-2666-alternating-line/checks/control.py": ("3cef6173efc90cb9cb99e58abcda377666bc516fd82bec47d15b1be2dad6da8b", "03-research/phase-2666-alternating-line/experiments/control.txt"),
    "03-research/phase-2665-periodic-line/checks/control.py": ("b43de3c7980fc58219e5e71ee2e7e591b22e8edcf99a3ef85d492f4b5d10f6fa", "03-research/phase-2665-periodic-line/experiments/control.txt"),
    "03-research/phase-2664-residual-frontier/checks/control.py": ("68fccbfe16d498bab249a00f5c4661d6406ebf2696bf58be104cd6ee5a3d2778", "03-research/phase-2664-residual-frontier/experiments/control.txt"),
    "03-research/phase-2663-dark-reset/checks/control.py": ("b44fc4cc6c5e01d45b9a39bf53b822763d96ea7801f9730e9e8906c07ef01f88", "03-research/phase-2663-dark-reset/experiments/control.txt"),
    "03-research/phase-2662-phase-speed/checks/control.py": ("80aea996edbc5ef62cc405c0dc6cb6da04bcd8bb443fcd80d66fad44800c3b7e", "03-research/phase-2662-phase-speed/experiments/control.txt"),
    "03-research/phase-2661-slew-aperture/checks/control.py": ("c2d8b7cdf9fbaacc02d87a1958687ee54a568c07e59c1c268c3562c644e7d0a3", "03-research/phase-2661-slew-aperture/experiments/control.txt"),
    "03-research/phase-2660-screened-diameter/checks/control.py": ("1d0d9ddbf40f614ffaf9445b8bd400271f0c4dd8886b4f5e8ae8d5011955fe19", "03-research/phase-2660-screened-diameter/experiments/control.txt"),
    "03-research/phase-2659-hidden-diameter/checks/control.py": ("3783689070fccee1d6a81c7516a38dc52297ffb09fd506f87d0b177ec7198e56", "03-research/phase-2659-hidden-diameter/experiments/control.txt"),
    "03-research/phase-2658-passive-contrast/checks/control.py": ("9e2a2178bcf30ea76729dabe9d8f421d8b3b41df92d5c744060f36f217647344", "03-research/phase-2658-passive-contrast/experiments/control.txt"),
    "03-research/phase-2657-offset-stability/checks/control.py": ("16c0d922bad85f2697595ed20b3e5cc2e93534d0ace459da2d6da49361c5f19d", "03-research/phase-2657-offset-stability/experiments/control.txt"),
    "03-research/phase-2656-drift-contrast/checks/control.py": ("dc5533d1fdbc3b57f16116ad4ddb9d0d026b06820134fa0de64dd7537dfaf00a", "03-research/phase-2656-drift-contrast/experiments/control.txt"),
    "03-research/phase-2655-four-mode-cost/checks/control.py": ("84e0e1047c0cc0b57484b6b8e8c7a7bd9174a239c0ab6e073cb64308a72bfce3", "03-research/phase-2655-four-mode-cost/experiments/control.txt"),
    "03-research/phase-2654-joint-holevo/checks/control.py": ("26a0cc05ed4e5415d583117f3fd00d4e69286f09cf8fd8a201b90a6a4371b9eb", "03-research/phase-2654-joint-holevo/experiments/control.txt"),
    "03-research/phase-2653-quadratic-conversion/checks/control.py": ("0d9356c9a786c19b78033f5a4284faa01193de73b235958f046c8d7cb815955d", "03-research/phase-2653-quadratic-conversion/experiments/control.txt"),
    "03-research/phase-2652-essential-frames/checks/control.py": ("01fbb561a38542a9b21b31b4aceb39aaf72b80803872cc94eb9ed22ffee94d70", "03-research/phase-2652-essential-frames/experiments/control.txt"),
    "03-research/phase-2651-balanced-repair/checks/control.py": ("6aa193c78aaa90992e872d11ae9f33d5b79d0a767ba111c0025b0b111e4f85fe", "03-research/phase-2651-balanced-repair/experiments/control.txt"),
    "03-research/phase-2650-joint-scores/checks/control.py": ("de32647c310d444424400e38a177f9ada9d71edfeff3dbbf6bd1079761e69a64", "03-research/phase-2650-joint-scores/experiments/control.txt"),
    "03-research/phase-2649-score-compression/checks/control.py": ("8288c91b1e44ff317bac730ed32523904907217a6669abd4a1f54d7e25e7af8b", "03-research/phase-2649-score-compression/experiments/control.txt"),
    "03-research/phase-2648-sector-ceiling/checks/control.py": ("57dafaf09f24192c247a41b1e2350fc9acea8e02059b99ca4766df17ff4f86dd", "03-research/phase-2648-sector-ceiling/experiments/control.txt"),
    "03-research/phase-2647-sector-design/checks/control.py": ("977de3c8f46da0384b1661666bc14045dcee583086765933eb3a90a112580287", "03-research/phase-2647-sector-design/experiments/control.txt"),
    "03-research/phase-2646-passive-tilt/checks/control.py": ("939bda421ddb574c8ef9a067a912f034e505a69b303c18dec18ad6c518580a14", "03-research/phase-2646-passive-tilt/experiments/control.txt"),
    "03-research/phase-2645-precision-ellipsoid/checks/control.py": ("a4d67bcbae4053ac248e0a11dc3cd2c614866f05cc0419b7d3f2c8f942a268b5", "03-research/phase-2645-precision-ellipsoid/experiments/control.txt"),
    "03-research/phase-2644-peak-tomography/checks/control.py": ("48b7a318bec68d97c257c1fee2e34c3da805b9296d755278b86f95bbe48767d6", "03-research/phase-2644-peak-tomography/experiments/control.txt"),
    "03-research/phase-2643-four-words/checks/control.py": ("2eff923ea337b1e8bf40e9f5ccbe57d8c8b39a483a65c60d145d104b6b7adaba", "03-research/phase-2643-four-words/experiments/control.txt"),
    "03-research/phase-2642-third-certificate/checks/control.py": ("2988f4e0e5545e3116e7cf6fa77b2a7489126a2992d753c74f150554e1be8928", "03-research/phase-2642-third-certificate/experiments/control.txt"),
    "03-research/phase-2641-third-mode/checks/control.py": ("83ff1c62c010bc450562be665d0ea12ff9728e4faa951fb8eeb625430af76609", "03-research/phase-2641-third-mode/experiments/control.txt"),
    "03-research/phase-2640-neutral-exchange/checks/control.py": ("af9c1a3fd8c4e01517967f67ac7e03ee8c96d00fa5f0d53dfe435705fa161706", "03-research/phase-2640-neutral-exchange/experiments/control.txt"),
    "03-research/phase-2639-pair-reference/checks/control.py": ("4c07b7f183617c5cbbcee78f170a2cfb16d98cac293a048aa1f99222e5097f16", "03-research/phase-2639-pair-reference/experiments/control.txt"),
    "03-research/phase-2638-packet-tangents/checks/control.py": ("4c75d4492a48525f6f694adc46882e3188df922e4c98a31ec388e9fc0084b866", "03-research/phase-2638-packet-tangents/experiments/control.txt"),
    "03-research/phase-2637-blind-blocking/checks/control.py": ("414ebeeff7dd8cedfcd5c44af3eb3604a01837acb5f96b7b213a992cc3e57fd1", "03-research/phase-2637-blind-blocking/experiments/control.txt"),
    "03-research/phase-2636-source-calibration/checks/control.py": ("59a3a370ea583b69531ced5cede5fe16b1992fd047f49db937bdc4c0b717ca06", "03-research/phase-2636-source-calibration/experiments/control.txt"),
    "03-research/phase-2635-dressed-inversion/checks/control.py": ("67ed5e6ccb391923e3da7c2b2eda63c4e7dd27943f0a4f38e326c95b5d9ae043", "03-research/phase-2635-dressed-inversion/experiments/control.txt"),
    "03-research/phase-2634-packet-windows/checks/control.py": ("e3958c3d86dbc0a0769b122daf5729ab325593a694bf0756bc7d561cf0e02444", "03-research/phase-2634-packet-windows/experiments/control.txt"),
    "03-research/phase-2633-repulsive-witness/checks/control.py": ("5babbb7d124d5c25fc9f9ec086ab31bd2e21f917c455c11c318fe5ad307a6735", "03-research/phase-2633-repulsive-witness/experiments/control.txt"),
    "03-research/phase-2632-sea-frontier/checks/control.py": ("1110196631cf4354041ee4cdcddc050091e3c09550ea414524e0339e27eb06eb", "03-research/phase-2632-sea-frontier/experiments/control.txt"),
    "03-research/phase-2631-paired-optimum/checks/control.py": ("4295f7805a816386b22e53af8a9257595a75731e116c1286845afef4322d1d87", "03-research/phase-2631-paired-optimum/experiments/control.txt"),
    "03-research/phase-2630-capture-support/checks/control.py": ("7a5a9390e1fcfd05aebf9e8d1a866e47b99e17a8cc1af36731ab3215bdc9806a", "03-research/phase-2630-capture-support/experiments/control.txt"),
    "03-research/phase-2629-mediated-record/checks/control.py": ("9682870dc3d6cf9ef873f123c87e6b0f04922dff2fa82d63d5ebc2b214100de0", "03-research/phase-2629-mediated-record/experiments/control.txt"),
    "03-research/phase-2628-invisible-phases/checks/control.py": ("87d6084485b42dd01c1da05a39bcbeee1068008fe045f05e7836687b97062d9a", "03-research/phase-2628-invisible-phases/experiments/control.txt"),
    "03-research/phase-2627-loop-calibration/checks/control.py": ("8edb62d733c2b4a08dfea321f3d528b174eb02b60426c2a3f99bd335732cac82", "03-research/phase-2627-loop-calibration/experiments/control.txt"),
    "03-research/phase-2626-finite-torus/checks/control.py": ("8b71a3780fa50d95c00ebd3f00acad2481a4a6f868d9338592d7ebdf684e1a0a", "03-research/phase-2626-finite-torus/experiments/control.txt"),
    "03-research/phase-2625-passive-routing/checks/control.py": ("843fe25e22aca99db4f165e489a60dcac6701260bafd45a74d041bba187aa459", "03-research/phase-2625-passive-routing/experiments/control.txt"),
    "03-research/phase-2624-calibrated-separation/checks/control.py": ("f063f299ade4ceac67f58b57cefd107d056bd1c853483af058dd0148e8a58521", "03-research/phase-2624-calibrated-separation/experiments/control.txt"),
    "03-research/phase-2623-sequential-loss/checks/control.py": ("e30a10b0e9ccd79aac8ef3203d14fcfb0253349bec8b2c366a94b44f2feae89c", "03-research/phase-2623-sequential-loss/experiments/control.txt"),
    "03-research/phase-2622-joint-localization/checks/control.py": ("4b195424bfaf0ed570642f400321ff99803eb7ade8ecb4e697f83c4db76b7c45", "03-research/phase-2622-joint-localization/experiments/control.txt"),
    "03-research/phase-2621-feedback-envelope/checks/control.py": ("d3cbd2070aa755ac4ff6b9008abeb36d81cffa734b033d1674e287cfb62a367c", "03-research/phase-2621-feedback-envelope/experiments/control.txt"),
    "03-research/phase-2620-terminal-steering/checks/control.py": ("7f0b691322569c5b19a1f0bf0bc6248a275c9b19952b6ccb59512f3d82582be2", "03-research/phase-2620-terminal-steering/experiments/control.txt"),
    "03-research/phase-2619-finite-alignment/checks/control.py": ("07342e6cf9e0c92cef0db5b4340dea7ef19ef38cba5539e81eb685616c4fd49f", "03-research/phase-2619-finite-alignment/experiments/control.txt"),
    "03-research/phase-2618-five-use/checks/control.py": ("a1f8950e5eeb8f9ba327f1b900c342a8126fa45fccec5816273ca321fda64c94", "03-research/phase-2618-five-use/experiments/control.txt"),
    "03-research/phase-2617-coherence-window/checks/control.py": ("7806fe039d0a38622cbfac6dfe46c037c10d4e0fbbda2adc01363ee407f34258", "03-research/phase-2617-coherence-window/experiments/control.txt"),
    "03-research/phase-2616-reversal-price/checks/control.py": ("b9a1437fc9c9c69f0f619bf092ee0d55c8b85967d34f05f8445bc45a519b4da1", "03-research/phase-2616-reversal-price/experiments/control.txt"),
    "03-research/phase-2615-direct-phase/checks/control.py": ("4cb34164e0fd062795ad252999701ff9c561a8913219dbc2e0026ef1c71d069c", "03-research/phase-2615-direct-phase/experiments/control.txt"),
    "03-research/phase-2614-calibrated-torus/checks/control.py": ("1403431499216a44727fd4747a0ae7b567765d98ceb958403cd7a0425279ecc1", "03-research/phase-2614-calibrated-torus/experiments/control.txt"),
    "03-research/phase-2613-phase-risk/checks/control.py": ("6816f88fd616ca2675c88f60db0d2fce65c6478a1ec29251a20a34f747944b34", "03-research/phase-2613-phase-risk/experiments/control.txt"),
    "03-research/phase-2612-balanced-coding/checks/control.py": ("37edb577806b0c2248b7e1375961f57fbb479911918ea46999d195927108e385", "03-research/phase-2612-balanced-coding/experiments/control.txt"),
    "03-research/phase-2611-hybrid-code/checks/control.py": ("f5f020f9b675536910f901019538867eba97f3af39982830bb3ac8c48ff9648b", "03-research/phase-2611-hybrid-code/experiments/control.txt"),
    "03-research/phase-2610-collective-contrast/checks/control.py": ("b1a7aa494c9eca4b145630932d5e8c7ae6baf2e3bf549650e60a16046e26cbce", "03-research/phase-2610-collective-contrast/experiments/control.txt"),
    "03-research/phase-2609-delayed-noise/checks/control.py": ("56801e2503f10943149148b0518990601650519aec757e2c52d515871cbf38bc", "03-research/phase-2609-delayed-noise/experiments/control.txt"),
    "03-research/phase-2608-flagged-transfer/checks/control.py": ("76c4d5bc01c75c2f86bcb0f1e5eb07a4738c39919985dba5a3d4faf1018ad8e3", "03-research/phase-2608-flagged-transfer/experiments/control.txt"),
    "03-research/phase-2607-pilot-frontier/checks/control.py": ("80d37ec34dfecab1f80d8d066e1fe8800bec1b066e762b04525595eb5e820b88", "03-research/phase-2607-pilot-frontier/experiments/control.txt"),
    "03-research/phase-2606-weak-reference/checks/control.py": ("1d0ce6267f26dbd55e34f00657f9d0131c443082b48140952b63f8c79889fe43", "03-research/phase-2606-weak-reference/experiments/control.txt"),
    "03-research/phase-2605-unequal-transfer/checks/control.py": ("4f24b1fb1c1703e381cc3a8d819c9012fbfa457090b57c31548993d181d28dbc", "03-research/phase-2605-unequal-transfer/experiments/control.txt"),
    "03-research/phase-2604-self-calibration/checks/control.py": ("803d2f855e6145ba8d2cbf71c8e2958b48786ea14e9ef8046c96412c1723220e", "03-research/phase-2604-self-calibration/experiments/control.txt"),
    "03-research/phase-2603-blind-stopping/checks/control.py": ("5be35e8522e025e7583ccc701114ab621a089d18d6899ee8ceec546424f8f6ab", "03-research/phase-2603-blind-stopping/experiments/control.txt"),
    "03-research/phase-2602-geometric-memory/checks/control.py": ("54c7ce65d0d919671ad0f1c6a3eda12b636be18e04fd49795df32b9eeffa34c3", "03-research/phase-2602-geometric-memory/experiments/control.txt"),
    "03-research/phase-2601-recurrence-memory/checks/control.py": ("0938cc375ec24b0b51e76b36523d7bf00d8776a59b972325b8cce82ed29a7e4e", "03-research/phase-2601-recurrence-memory/experiments/control.txt"),
    "03-research/phase-2600-hidden-coherence/checks/control.py": ("ab2784c253c097a56a8950781316ace2c4301c32897b93ed4e68a1f81eb26174", "03-research/phase-2600-hidden-coherence/experiments/control.txt"),
    "03-research/phase-2599-sparse-standards/checks/control.py": ("e6833ef92e5863c8e7438641113a5942ab04365efdc728f87f80086fe24b8fb9", "03-research/phase-2599-sparse-standards/experiments/control.txt"),
    "03-research/phase-2598-shared-reset/checks/control.py": ("f174260fe271bc0b6f36a2db28b5963a10d0106f62091eb4ca7b6ccbb4917010", "03-research/phase-2598-shared-reset/experiments/control.txt"),
    "03-research/phase-2597-full-reset/checks/control.py": ("0f15e9bedf38f7c916408f9bc2447b3a4cd8fd286fc2f5f07861b3c373c3b96c", "03-research/phase-2597-full-reset/experiments/control.txt"),
    "03-research/phase-2596-coherence-price/checks/control.py": ("d63f7af6ef8ff6ce8f6781359dbd6df2e4fe98ea5ac5a6fae9de3dd0bedf4fae", "03-research/phase-2596-coherence-price/experiments/control.txt"),
    "03-research/phase-2595-mismatch/checks/control.py": ("b81512497ce2e7bf39f2ff4da306376065d4a9eba7c3873acbe9642eacda5d52", "03-research/phase-2595-mismatch/experiments/control.txt"),
    "03-research/phase-2594-bank-exchange/checks/control.py": ("a5bb07a2f9b25b0735b7b63e40413a811817db13e3362f429977dc3bcef3af6e", "03-research/phase-2594-bank-exchange/experiments/control.txt"),
    "03-research/phase-2593-rotated-control/checks/control.py": ("9d9c989ac04ddcc88ce6cd42ed3997fff45dd381e3b74c4a75ef80784c6dca8e", "03-research/phase-2593-rotated-control/experiments/control.txt"),
    "03-research/phase-2592-order-dominance/checks/control.py": ("25063ebd19da6bb86623a99b53c90804235fc4064c7ba42faf2d6480047bb87f", "03-research/phase-2592-order-dominance/experiments/control.txt"),
    "03-research/phase-2591-full-capture/checks/control.py": ("bac14fd135243001845f832c432e964e2d25008774f61c1bd5cc55a45512eae1", "03-research/phase-2591-full-capture/experiments/control.txt"),
    "03-research/phase-2590-triple-price/checks/control.py": ("3a60e1ca957d2ee924fd445f82b636c0ac9785143902e122a1ed9a40c3a300ba", "03-research/phase-2590-triple-price/experiments/control.txt"),
    "03-research/phase-2589-sea-triangle/checks/control.py": ("c97b0a9e15f113179acb0ebc0e6767417e24c52d5bf30edfadff14968008477b", "03-research/phase-2589-sea-triangle/experiments/control.txt"),
    "03-research/phase-2588-calibrated-triangle/checks/control.py": ("f329c1e17f4d59ecb6a13c5c4f5fb4bf2927396f59d51f1f0ca52610037d9cd2", "03-research/phase-2588-calibrated-triangle/experiments/control.txt"),
    "03-research/phase-2587-phase-triangle/checks/control.py": ("7e2e2f5b14852985433af914c883d176c31e4bbe50c2c82593ccd536d1def50c", "03-research/phase-2587-phase-triangle/experiments/control.txt"),
    "03-research/phase-2586-origin-disclosure/checks/control.py": ("63ff01e44ae2c69a4edd47e8802cf9ea3513d7d826fc3fe5001505739974f87a", "03-research/phase-2586-origin-disclosure/experiments/control.txt"),
    "03-research/phase-2585-intrablock-reference/checks/control.py": ("1bb5cfceb8e0026dde95c8350c4a67b768296ae523e63e11cb04ff1a0cd67304", "03-research/phase-2585-intrablock-reference/experiments/control.txt"),
    "03-research/phase-2584-random-order/checks/control.py": ("2831f5819b8a4b82922137eb8c0c5d800a216b496358c89783aef1adff1208f9", "03-research/phase-2584-random-order/experiments/control.txt"),
    "03-research/phase-2583-parity-drift/checks/control.py": ("616069fc3f0f8c3a50549fabc097503b4b90612d1fe8ba0fceb0c2de6983dc57", "03-research/phase-2583-parity-drift/experiments/control.txt"),
    "03-research/phase-2582-both-slots/checks/control.py": ("121db73bf2f3e0970345ddb05151ed893271d4a68ee59443b793968ed00d22b6", "03-research/phase-2582-both-slots/experiments/control.txt"),
    "03-research/phase-2581-signed-risk/checks/control.py": ("29addece84e92119e09a482975810d18698d6cbc291d0bf9673ddf65d6e260a2", "03-research/phase-2581-signed-risk/experiments/control.txt"),
    "03-research/phase-2580-public-history/checks/control.py": ("0600754cf409d8f9fa24a293042d105cad93866d914b2a55616b3cbdcac030d2", "03-research/phase-2580-public-history/experiments/control.txt"),
    "03-research/phase-2579-shared-bath/checks/control.py": ("d60213e5b24fa3195f72e5ea4bdb60428621a13a16e53298fe47cca6bc5a044a", "03-research/phase-2579-shared-bath/experiments/control.txt"),
    "03-research/phase-2578-coherent-bath/checks/control.py": ("0bbfc1ae805433597244951613ecadbd04659af5a988d3fc585fad102c9b3b25", "03-research/phase-2578-coherent-bath/experiments/control.txt"),
    "03-research/phase-2577-frequency-memory/checks/control.py": ("e16a117017a3fb6d0edccee0b79a45a464a3ac596665e659fcc49aeb900cd1e5", "03-research/phase-2577-frequency-memory/experiments/control.txt"),
    "03-research/phase-2576-arbitrary-flags/checks/control.py": ("04771a24b6700d6c83a86d79850971db4c496343a38da15c1d8d21f79e649f34", "03-research/phase-2576-arbitrary-flags/experiments/control.txt"),
    "03-research/phase-2575-leaked-exchange/checks/control.py": ("632a6d641eec91134f325525d2b8335fc69831e4899987f5e1c4261d05fba78e", "03-research/phase-2575-leaked-exchange/experiments/control.txt"),
    "03-research/phase-2574-hidden-exchange/checks/control.py": ("67dcb0b7b329f0dd7c547621e5e44fad2511a62224bb703c0314cf2c9239acb9", "03-research/phase-2574-hidden-exchange/experiments/control.txt"),
    "03-research/phase-2573-separable-source/checks/control.py": ("e85aa5594d0e7635e0ab0ccfcb198a9f5db378c894b66510b2ccd0ed04bbdafa", "03-research/phase-2573-separable-source/experiments/control.txt"),
    "03-research/phase-2572-paid-exchange/checks/control.py": ("15072c47897ec39d3f6572d4990986d474610e8ed18150cfee5eccb1b9168fe9", "03-research/phase-2572-paid-exchange/experiments/control.txt"),
    "03-research/phase-2571-rail-audit/checks/control.py": ("78d5429825f9edecfae7076bfef3d250d0367d69b47560c982da1d23d472e318", "03-research/phase-2571-rail-audit/experiments/control.txt"),
    "03-research/phase-2570-overlap-cost/checks/control.py": ("bf88c828384df85692e72b9be3ce1ff7ad3401ddc2be9fdce04c5d1919316989", "03-research/phase-2570-overlap-cost/experiments/control.txt"),
    "03-research/phase-2569-pair-information/checks/control.py": ("91b680199350c6140d620c6ca966905698dcf35987e34d325e9ff5075e43b515", "03-research/phase-2569-pair-information/experiments/control.txt"),
    "03-research/phase-2568-pair-twirl/checks/control.py": ("a0ba7614a2c5466af987ca2a7af53c4bc518b0ea6dd2a3aeb2c766f14b79fe07", "03-research/phase-2568-pair-twirl/experiments/control.txt"),
    "03-research/phase-2567-adjoint-grid/checks/control.py": ("8441398c45475699ef6a43bf17d6f043e61b1c468564d803ede0de0f509f0547", "03-research/phase-2567-adjoint-grid/experiments/control.txt"),
    "03-research/phase-2566-resolved-grid/checks/control.py": ("586976a58376de1237671cee4a11ef183545d2f1d9e6c0c28c63437569520687", "03-research/phase-2566-resolved-grid/experiments/control.txt"),
    "03-research/phase-2565-shared-grid/checks/control.py": ("2fa04cb826671731ff1a04c2a072cb63a6e7c842de590d2a672a8bbfd7774150", "03-research/phase-2565-shared-grid/experiments/control.txt"),
    "03-research/phase-2564-grid-cost/checks/control.py": ("29d41b32b2a755c586bb159a40f91e5948f74d925cd086175fc21d27e72c23ce", "03-research/phase-2564-grid-cost/experiments/control.txt"),
    "03-research/phase-2563-loop-dimension/checks/control.py": ("f7f85f66c2aec2025e79c701b4fb8aeaa746914a3f0dffff7f014ac966d24f22", "03-research/phase-2563-loop-dimension/experiments/control.txt"),
    "03-research/phase-2562-signed-loop/checks/control.py": ("c39fe622b37dd510f158d7f6824d51eee62667761a5b885816d7c148c06ecf19", "03-research/phase-2562-signed-loop/experiments/control.txt"),
    "03-research/phase-2561-local-current/checks/control.py": ("0f84b681c17df8d944ce597851a5a051579820c9c4c6776c6e103119c55ad391", "03-research/phase-2561-local-current/experiments/control.txt"),
    "03-research/phase-2560-current-loop/checks/control.py": ("967f57fa4f60a81696fa9e6242b8090ae8321da5a01f7596ce8715d073ad614d", "03-research/phase-2560-current-loop/experiments/control.txt"),
    "03-research/phase-2559-smooth-current/checks/control.py": ("742adafa96744c46bc3e176da9d2fb116a433a7731f1eeb117fe22a1e9a8299e", "03-research/phase-2559-smooth-current/experiments/control.txt"),
    "03-research/phase-2558-filled-crossing/checks/control.py": ("a2415a4ab31efba39d1530844568aff0a04b8d05a8771cb06d213fc001002124", "03-research/phase-2558-filled-crossing/experiments/control.txt"),
    "03-research/phase-2557-chiral-crossing/checks/control.py": ("81f277d404840e8e7e9fb344c6b58e8ea8a052a27344c348ea7fa8d84631ea1c", "03-research/phase-2557-chiral-crossing/experiments/control.txt"),
    "03-research/phase-2556-sea-mask/checks/control.py": ("39b9103a9d5f7d6bc1d736d818792022864c1f40999874bba0299e390fd7c7f4", "03-research/phase-2556-sea-mask/experiments/control.txt"),
    "03-research/phase-2555-direct-control/checks/control.py": ("3d5cc5b32874575826a34554cbc59ec043b74bc53a0442b9968fbfcb0195bdf4", "03-research/phase-2555-direct-control/experiments/control.txt"),
    "03-research/phase-2554-collective-checks/checks/control.py": ("af19aa33cb2bfc95a25828be089d6e29e41157ce7786023663c633be8d0f8fb6", "03-research/phase-2554-collective-checks/experiments/control.txt"),
    "03-research/phase-2553-repeated-meters/checks/control.py": ("e336e1028236a62a9b02123b439faa6bdc62843d78eaea6f32f1af64fe2a0284", "03-research/phase-2553-repeated-meters/experiments/control.txt"),
    "03-research/phase-2552-charge-eraser/checks/control.py": ("24684cca89c512b8b1b020e3d58055715f79a5efeba883432df877da32de511c", "03-research/phase-2552-charge-eraser/experiments/control.txt"),
    "03-research/phase-2551-coherent-decoder/checks/control.py": ("41b94c3ba4b25b6d0e8e0b250baa509499d492d9a87618197b677b4744e362bb", "03-research/phase-2551-coherent-decoder/experiments/control.txt"),
    "03-research/phase-2550-shared-bell-record/checks/control.py": ("222d4ac2db2f0e7164f5c7cf79c99e88a47b54ad8f306dcf5f87a3b0d9754504", "03-research/phase-2550-shared-bell-record/experiments/control.txt"),
    "03-research/phase-2549-coherent-eraser/checks/control.py": ("22f2f1b8237cad8697be30381a3d8b47ae0773c744ab685492a28944a885e2a4", "03-research/phase-2549-coherent-eraser/experiments/control.txt"),
    "03-research/phase-2548-delayed-basis/checks/control.py": ("b7857340f982b2b3036cb82aa07ae265c4066c5335966f855d2334ab5f9af473", "03-research/phase-2548-delayed-basis/experiments/control.txt"),
    "03-research/phase-2547-spectator-degree/checks/control.py": ("7da4d1199acf8cb00a04169c26d462c1522fbc3bc4feae8bb92711f487332440", "03-research/phase-2547-spectator-degree/experiments/control.txt"),
    "03-research/phase-2546-three-kick-memory/checks/control.py": ("1b163a9a3638775c6411c8366e71fa70185a906e5705197c7c04a85744c85a43", "03-research/phase-2546-three-kick-memory/experiments/control.txt"),
    "03-research/phase-2545-interacting-echo/checks/control.py": ("ef66fe7c31f0c9f848a096aabfd5baf6c1f1baaad1169d5e222b1bbe9fccbdbe", "03-research/phase-2545-interacting-echo/experiments/control.txt"),
    "03-research/phase-2544-binomial-reconstruction/checks/control.py": ("c10f975aa35436d98dc624ea5b0fd4dc45ed259ad948d2c5138e0e257760d760", "03-research/phase-2544-binomial-reconstruction/experiments/control.txt"),
    "03-research/phase-2543-two-axis-fibres/checks/control.py": ("8624734e3b3255e887bba928a9556589fbdf9ec85a950d0de184aa0f1b1b1203", "03-research/phase-2543-two-axis-fibres/experiments/control.txt"),
    "03-research/phase-2542-three-setting-fibres/checks/control.py": ("ed4feadfee648c8cf52c438ace1243a484519a3283614bfcec8f7bdc5b5a2680", "03-research/phase-2542-three-setting-fibres/experiments/control.txt"),
    "03-research/phase-2541-relative-quadrature/checks/control.py": ("bfe4af74175b7fa5b8f82209bf94c56b3e9ed27d64309e3a1242467e83013152", "03-research/phase-2541-relative-quadrature/experiments/control.txt"),
    "03-research/phase-2540-pooled-information/checks/control.py": ("c00392880ee2e1e22faa387498b813aed99a92ae2aa548d41b190b53258f279b", "03-research/phase-2540-pooled-information/experiments/control.txt"),
    "03-research/phase-2539-aggregate-calibration/checks/control.py": ("87cc27ce2680d64c4e62c75865d0daa6e8f471075bec439a56c5cc45eea08d21", "03-research/phase-2539-aggregate-calibration/experiments/control.txt"),
    "03-research/phase-2538-translation-price/checks/control.py": ("10e703ed7c179b8d17559b21a18130e990bad92812f82bea07fcfa3a5ffd14c5", "03-research/phase-2538-translation-price/experiments/control.txt"),
    "03-research/phase-2537-leakage-clock/checks/control.py": ("830020004e6f170794d33fde0d2bd90c290fd80bc897a8ec3230490eef4e0b04", "03-research/phase-2537-leakage-clock/experiments/control.txt"),
    "03-research/phase-2536-clock-crossover/checks/control.py": ("a7068199d810ad22b12a300612e4a6bd80c9d910ae898f83a6fc646b29a8bbaa", "03-research/phase-2536-clock-crossover/experiments/control.txt"),
    "03-research/phase-2535-passive-walsh/checks/control.py": ("abd5b887b44d01fbac047b6f3dcb201fc97c0609d7aa5aea1ebaad0d791827bb", "03-research/phase-2535-passive-walsh/experiments/control.txt"),
    "03-research/phase-2534-clocked-advantage/checks/control.py": ("3c2b073ec40515e0dde32c8ebf7a9e01eb11dbb3962ff8528fb264607dee0585", "03-research/phase-2534-clocked-advantage/experiments/control.txt"),
    "03-research/phase-2533-matching-frontier/checks/control.py": ("8c6452e5d86a7f934406a7b37a283371c6942ed60c4e3e7a15f767520938df97", "03-research/phase-2533-matching-frontier/experiments/control.txt"),
    "03-research/phase-2532-parity-compiler/checks/control.py": ("e89261e8c97caf8deb7a3c80cc98e49890efe9808d1191550243cf6d2eea280d", "03-research/phase-2532-parity-compiler/experiments/control.txt"),
    "03-research/phase-2531-joint-budget/checks/control.py": ("e1f22a3f694fd22a8d4a840912c860af8132a06eab1a06bf31a9b223759d7223", "03-research/phase-2531-joint-budget/experiments/control.txt"),
    "03-research/phase-2530-pilot-yield/checks/control.py": ("5a4fd4878ecacfb7df381e8c56671fa48f3427ee6ee8e003e2d4a5ffe9784469", "03-research/phase-2530-pilot-yield/experiments/control.txt"),
    "03-research/phase-2529-paid-scores/checks/control.py": ("7bdd4ab965457693f390c6fc390f399d9d4f58037a0b3018449ffd51d8970eaa", "03-research/phase-2529-paid-scores/experiments/control.txt"),
    "03-research/phase-2528-direct-scores/checks/control.py": ("466690408acc214b766454cf0860fed2c110f8d781c577e2614addd547d4d5cb", "03-research/phase-2528-direct-scores/experiments/control.txt"),
    "03-research/phase-2527-critical-batches/checks/control.py": ("8f7e9fbfe27d5fde018b23e93c1dc5a801dba0b752bbdf9b12af26c00d708758", "03-research/phase-2527-critical-batches/experiments/control.txt"),
    "03-research/phase-2526-sparse-batches/checks/control.py": ("97af9fd2b859384d75d6a1ac00ffca552db6db571df62cc85f22e21d44c12560", "03-research/phase-2526-sparse-batches/experiments/control.txt"),
    "03-research/phase-2525-universal-herald/checks/control.py": ("599674c6b5513d28275f684dc09052154d339f061d8711c9c737ba86f57524cd", "03-research/phase-2525-universal-herald/experiments/control.txt"),
    "03-research/phase-2524-heralded-pair/checks/control.py": ("b1692ac75e7e06e1d2855cbbcbb77020e648c50e7da7575703cba7afdf197e5c", "03-research/phase-2524-heralded-pair/experiments/control.txt"),
    "03-research/phase-2523-batch-depth/checks/control.py": ("49f6bd69f57a24238fa2dba5a4a7d93860415acf6bca74ee762d94eb140eaafe", "03-research/phase-2523-batch-depth/experiments/control.txt"),
    "03-research/phase-2522-ancilla-bound/checks/control.py": ("7abe209336ac037680c49364041dd2ea3995f76a0e6adc462627e2d21c3d63e8", "03-research/phase-2522-ancilla-bound/experiments/control.txt"),
    "03-research/phase-2521-passive-gap/checks/control.py": ("fee0611d3ed269347cb6b27901f5bb424a8215188742ac1fa3a86edb1b1289f9", "03-research/phase-2521-passive-gap/experiments/control.txt"),
    "03-research/phase-2520-joint-angles/checks/control.py": ("2b7945f617319c8817cdbe53f9374a7a252fea5ccc97fcff300830d7c1e4d327", "03-research/phase-2520-joint-angles/experiments/control.txt"),
    "03-research/phase-2519-monitor-mismatch/checks/control.py": ("b7acf07706102815c9cc66d08e5823a4b4af03ba8ca386eefddbe79808777365", "03-research/phase-2519-monitor-mismatch/experiments/control.txt"),
    "03-research/phase-2518-electronic-monitor/checks/control.py": ("66ef6b6c233030c9f8ee0c8b04cee4afb53be5eae97c2ae3e55d61a459743ef1", "03-research/phase-2518-electronic-monitor/experiments/control.txt"),
    "03-research/phase-2517-monitor-price/checks/control.py": ("2380f07539db48b7a5592698b0c6bad2f07cb6f5c3587b136023f67062d7e479", "03-research/phase-2517-monitor-price/experiments/control.txt"),
    "03-research/phase-2516-width-adaptation/checks/control.py": ("af6741b2444aee5f750d11a5798d124f9c979c9e3ba749e44b60f9f3610f34fb", "03-research/phase-2516-width-adaptation/experiments/control.txt"),
    "03-research/phase-2515-arc-skew/checks/control.py": ("8c6439d7191ea18be0ac877c9892db1432d6b55ad231babd5e1d05f44a0ef130", "03-research/phase-2515-arc-skew/experiments/control.txt"),
    "03-research/phase-2514-drifting-reference/checks/control.py": ("c365b9a61aaa6950fecc24bb9a3352b762d8af2fb41fd157e3a6a3ac40cab27b", "03-research/phase-2514-drifting-reference/experiments/control.txt"),
    "03-research/phase-2513-locking-frontier/checks/control.py": ("451f78320c92d7327d1c6a9e64c09d20bbfeedae4d6c0ffc8486eeb99d4d5bbc", "03-research/phase-2513-locking-frontier/experiments/control.txt"),
    "03-research/phase-2512-shared-standard/checks/control.py": ("5d6afd6e5f4647111581cffc187debd03a35785aef158330e8925b2f630a479e", "03-research/phase-2512-shared-standard/experiments/control.txt"),
    "03-research/phase-2511-sharp-reference/checks/control.py": ("870dace174b2f61b27927590e501cc71bda786271f47944e2f38a83cf5c1f8a8", "03-research/phase-2511-sharp-reference/experiments/control.txt"),
    "03-research/phase-2510-common-angle/checks/control.py": ("cd3bd29f3e7e8b010c9b48fdf76d2ff76b50b38cee2cf288d605b48ea6f9759e", "03-research/phase-2510-common-angle/experiments/control.txt"),
    "03-research/phase-2509-phase-frontier/checks/control.py": ("6a644e97e303f86eeec35bc985c61fb3a3008bb7d9b4d1f466b9a3dffe0d0b78", "03-research/phase-2509-phase-frontier/experiments/control.txt"),
    "03-research/phase-2508-unoriented-probes/checks/control.py": ("ec093db3c3771d6a09690a6883a7d81c7ebe4123de43079c5236052548a1b09b", "03-research/phase-2508-unoriented-probes/experiments/control.txt"),
    "03-research/phase-2507-twirled-drive/checks/control.py": ("415f25814f4a3af07fd2ecddb93fdfca86e5103d96b170eae40f57b023c26268", "03-research/phase-2507-twirled-drive/experiments/control.txt"),
    "03-research/phase-2506-active-monitor/checks/control.py": ("a4fb259a0d6b04cde7f36dc1441e13bd8c07e4dd2c01ec71f94074bdf8c0c06f", "03-research/phase-2506-active-monitor/experiments/control.txt"),
    "03-research/phase-2505-joint-monitor/checks/control.py": ("e0de88b64db1f1d0fe3dd2c0f327bd7064d1912f325eab724b7362165995d68b", "03-research/phase-2505-joint-monitor/experiments/control.txt"),
    "03-research/phase-2504-paid-readout/checks/control.py": ("f7866cfa0657a60d94b503a147875fab521c347f16d4fee0f39703e427c60c32", "03-research/phase-2504-paid-readout/experiments/control.txt"),
    "03-research/phase-2503-local-readout/checks/control.py": ("a9a6a933d1637f1ddd57600755c4847439b0431df271d19bdbefd2ad5daf89cb", "03-research/phase-2503-local-readout/experiments/control.txt"),
    "03-research/phase-2502-response-budget/checks/control.py": ("5b7313e0d0e9de57324e555f32362fadf9514f2a5fc52ba9b747607ef999d972", "03-research/phase-2502-response-budget/experiments/control.txt"),
    "03-research/phase-2501-passive-decoder/checks/control.py": ("cd1b7ed2f5d9cada457becf741ad252535cf15b1d38e2426d798ce46e5ff520b", "03-research/phase-2501-passive-decoder/experiments/control.txt"),
    "03-research/phase-2500-coherent-threshold/checks/control.py": ("fb6f4cec378fcdb2a0ce25cbd04759671014e4146d5c7cc4c4ad67013391742c", "03-research/phase-2500-coherent-threshold/experiments/control.txt"),
    "03-research/phase-2499-pooled-phase-limit/checks/control.py": ("0ee34297fc68e2129a310ed6e10a0141039cdb4e23defa87ebc1e4e16c4b8da2", "03-research/phase-2499-pooled-phase-limit/experiments/control.txt"),
    "03-research/phase-2498-calibrated-histories/checks/control.py": ("101644693e80d622ba46c0a5a1dfdcf9610a7674700791d75749fc863848d335", "03-research/phase-2498-calibrated-histories/experiments/control.txt"),
    "03-research/phase-2497-phase-mixtures/checks/control.py": ("9bda3ca2039f17aa115eb91ded2eb5e60e26d7be39e04c78c6df3e9c36d6ae44", "03-research/phase-2497-phase-mixtures/experiments/control.txt"),
    "03-research/phase-2496-sea-memory/checks/control.py": ("1520d20597dd5663dfce91f0cb675a51f5824b7f63660419f088bc1d33a5c126", "03-research/phase-2496-sea-memory/experiments/control.txt"),
    "03-research/phase-2495-full-counting/checks/control.py": ("d81f13230306d4a2ea73022ef7cf54d5c53f08ad3a36be83cbafb75c05414b53", "03-research/phase-2495-full-counting/experiments/control.txt"),
    "03-research/phase-2494-counter-budget/checks/control.py": ("2025bbc08e8ba9693b3c70fa6bd5925657b8e46e1c7839be09b99a052a900dfc", "03-research/phase-2494-counter-budget/experiments/control.txt"),
    "03-research/phase-2493-bundle-gap/checks/control.py": ("cbdf2b7c567f547ff98abb8e8d2066ec69548358e5acb148bfc5c886de646c61", "03-research/phase-2493-bundle-gap/experiments/control.txt"),
    "03-research/phase-2492-shared-phase/checks/control.py": ("14afd2eb10132ac9c93ac15df86bcc5157b394b790e12b5fb5de2769b19c4f86", "03-research/phase-2492-shared-phase/experiments/control.txt"),
    "03-research/phase-2491-critical-visibility/checks/control.py": ("bd5c16a3313cbcdd93ce32f37be5cc07eb8a6a6beed1367f1415649f0ed4b365", "03-research/phase-2491-critical-visibility/experiments/control.txt"),
    "03-research/phase-2490-charge-relations/checks/control.py": ("14850817a45bdb4279f8635238886e262db312bdd4cbfd2efce464d0943d3018", "03-research/phase-2490-charge-relations/experiments/control.txt"),
    "03-research/phase-2489-noisy-standards/checks/control.py": ("1afac81aaaf99f7eea13e679f2846d6370701e929b8cb136fe5fe0a2c8689ff6", "03-research/phase-2489-noisy-standards/experiments/control.txt"),
    "03-research/phase-2488-orbital-standards/checks/control.py": ("7976c1f9024ce4cb55b26a7c70e8793bc07379b4f3645a23a1d48b08964c1d6d", "03-research/phase-2488-orbital-standards/experiments/control.txt"),
    "03-research/phase-2487-correlated-ports/checks/control.py": ("13de6afcca2b3a06a42ae3a98f8926d84d7c7931ee8ba3878c7eb44fbbbcbbe0", "03-research/phase-2487-correlated-ports/experiments/control.txt"),
    "03-research/phase-2486-paid-loss/checks/control.py": ("c92c9aeba51796ff688600aea2092f8243107894c3e2739f568834dbabfff279", "03-research/phase-2486-paid-loss/experiments/control.txt"),
    "03-research/phase-2485-dense-pairs/checks/control.py": ("3eddb01b119c4291bc1ea658bd1983a23eb879679b4b732365042476f30d8c3a", "03-research/phase-2485-dense-pairs/experiments/control.txt"),
    "03-research/phase-2484-distinct-trials/checks/control.py": ("ccec776c61ba1c7836c9d78547c40dbf93c53c224c0b1d0682f7142ae01ef975", "03-research/phase-2484-distinct-trials/experiments/control.txt"),
    "03-research/phase-2483-directional-ridge/checks/control.py": ("0621e68f949b7c02baa6e24eb0e3a8897a63cf905adc6a21521d39c3dcf7cfaf", "03-research/phase-2483-directional-ridge/experiments/control.txt"),
    "03-research/phase-2482-recursive-variance/checks/control.py": ("4197cd052697ac9a5c5d3b0c51339f1c9e33a3dab677fbc0f662b0bce30c86b0", "03-research/phase-2482-recursive-variance/experiments/control.txt"),
    "03-research/phase-2481-two-marginals/checks/control.py": ("6d96a23ed3d855343d94768a9adb223e267ae2de325f597c23dc56070b2a880b", "03-research/phase-2481-two-marginals/experiments/control.txt"),
    "03-research/phase-2480-gaussian-contraction/checks/control.py": ("71fa3097751a7c959a24a06789509d2463edbeb74906dc6584c2714d226ac20f", "03-research/phase-2480-gaussian-contraction/experiments/control.txt"),
    "03-research/phase-2479-blind-exchange/checks/control.py": ("aa00d986c4e04be0a651fee5ab72026b3a50ba6c7a8b27d0c99a132227e2496e", "03-research/phase-2479-blind-exchange/experiments/control.txt"),
    "03-research/phase-2478-diffuse-calibration/checks/control.py": ("c99a7315358b5023297adf32c88654213c307d56f7770c06343cd73ca284d192", "03-research/phase-2478-diffuse-calibration/experiments/control.txt"),
    "03-research/phase-2477-occupation-blocks/checks/control.py": ("70c3ed636234c4eff474dad2cb9c471db578cfc668675c28254a9744455b4edc", "03-research/phase-2477-occupation-blocks/experiments/control.txt"),
    "03-research/phase-2476-stacked-contractions/checks/control.py": ("37eb948dcd0d30b44e67985d7d33fb381eaf626ed2f67898c968d0a88b4605e9", "03-research/phase-2476-stacked-contractions/experiments/control.txt"),
    "03-research/phase-2475-contraction-area/checks/control.py": ("8f793f1c24c7f2290edf5b721b9c6c6cc99234483cccb02d5d52ee7918d01c75", "03-research/phase-2475-contraction-area/experiments/control.txt"),
    "03-research/phase-2474-asymmetric-exchange/checks/control.py": ("e063f7bdf59e458db32d424cbcd2a511a9be389feb705fdd0d6e1a9d62a8745c", "03-research/phase-2474-asymmetric-exchange/experiments/control.txt"),
    "03-research/phase-2473-reference-frames/checks/control.py": ("c01edcc2e30673fd53a7dd6d27866174e6bdb629d6f1f2760db2772b87e33f7a", "03-research/phase-2473-reference-frames/experiments/control.txt"),
    "03-research/phase-2472-complement-fit/checks/control.py": ("1e582b7a5a4fd9a71399cf02c4cd52fe04e45fb4f575654863e49a4322aee4c6", "03-research/phase-2472-complement-fit/experiments/control.txt"),
    "03-research/phase-2471-diagonal-screen/checks/control.py": ("6badddae03391c02bebc06255f913a06ab0ae6fa30251eaf1ba399682ad2dd5f", "03-research/phase-2471-diagonal-screen/experiments/control.txt"),
    "03-research/phase-2470-spectral-capture/checks/control.py": ("3393aea27fa2074e5cc49aed3fc194f6df6ad47e98da62b3f4328f53ac21c8ed", "03-research/phase-2470-spectral-capture/experiments/control.txt"),
    "03-research/phase-2469-neutral-pairs/checks/control.py": ("fab1ad9a0242289c8387c1d021e82db9028fdc74f3d73401ee0e3187e407b232", "03-research/phase-2469-neutral-pairs/experiments/control.txt"),
    "03-research/phase-2468-band-training/checks/control.py": ("ca58e4f841c11c7f8994d656dc3da92b3b9690d2204fd546b74dc89f81e0e60b", "03-research/phase-2468-band-training/experiments/control.txt"),
    "03-research/phase-2467-scale-balance/checks/control.py": ("ba920f4f6e412d5287aff6ef5d5829ed4880a3be9ad23a45abf5635363985476", "03-research/phase-2467-scale-balance/experiments/control.txt"),
    "03-research/phase-2466-orbital-bands/checks/control.py": ("60f67dc1e7565d80e2b622de706ea6409758fe97d898b02d8a1f4df8faad7c36", "03-research/phase-2466-orbital-bands/experiments/control.txt"),
    "03-research/phase-2465-random-rows/checks/control.py": ("f1ecec2bd07632976be4f5efc6d4f3a846a788c4b6b59dca778108cfc4bf9911", "03-research/phase-2465-random-rows/experiments/control.txt"),
    "03-research/phase-2464-regularized-lift/checks/control.py": ("cb35e17df9b1fe7a30bed109337bbfbe0589f65d7e059e3a93ca9c2c5d2678a5", "03-research/phase-2464-regularized-lift/experiments/control.txt"),
    "03-research/phase-2463-spike-subspace/checks/control.py": ("731951bf6bf981ce765d6cb3f016da21b12e7ab456252c6d188d35488ab4ff96", "03-research/phase-2463-spike-subspace/experiments/control.txt"),
    "03-research/phase-2462-aligned-occupation/checks/control.py": ("25f196e1b99b748a219efb3f7a97ae59d78a0bcc18a1c23ca2ab65deeb8c0bb0", "03-research/phase-2462-aligned-occupation/experiments/control.txt"),
    "03-research/phase-2461-growing-anchor/checks/control.py": ("1d5e20b72f9e8c3165e451000128a29d9b0f29b76396a37d8b3f48662f30c3ed", "03-research/phase-2461-growing-anchor/experiments/control.txt"),
    "03-research/phase-2460-feedback-depth/checks/control.py": ("3869aea2eb059a901c7e433930030904dc0819dbca96df8e42b85f099f049982", "03-research/phase-2460-feedback-depth/experiments/control.txt"),
    "03-research/phase-2459-adaptive-wedges/checks/control.py": ("dc2373cb21e243ac36b38095cd5f71007a62a5cc5ccc03dbbddfb05a06a49147", "03-research/phase-2459-adaptive-wedges/experiments/control.txt"),
    "03-research/phase-2458-adaptation-price/checks/control.py": ("36bcdd812d6f3722f91746331a2d1cbb836696675715215632bcebd975e7945d", "03-research/phase-2458-adaptation-price/experiments/control.txt"),
    "03-research/phase-2457-replica-floor/checks/control.py": ("e8b67aef7b53bad1cd98896faeaa57b552e5fc157fef4b01d7025b6f301c7d1b", "03-research/phase-2457-replica-floor/experiments/control.txt"),
    "03-research/phase-2456-blind-rate/checks/control.py": ("cf562d95c474d9fe67a5e30a2e2d7fe58b516587d62ddd5cc1c62c2ba045427d", "03-research/phase-2456-blind-rate/experiments/control.txt"),
    "03-research/phase-2455-blind-shift/checks/control.py": ("5fa879029d9f6dc6d5280dab4d3af06dcf10542e96bfb3ed28a40cdd6bef5b56", "03-research/phase-2455-blind-shift/experiments/control.txt"),
    "03-research/phase-2454-product-shift/checks/control.py": ("1420d98b76ba671070f276a55cd499f8053da7976b793037ec9f54d64dc4d2f6", "03-research/phase-2454-product-shift/experiments/control.txt"),
    "03-research/phase-2453-shift-information/checks/control.py": ("9242111e32c70a5dac41bd399cb0d43b1bf08fae2faba034c8bd7401a26b1960", "03-research/phase-2453-shift-information/experiments/control.txt"),
    "03-research/phase-2452-shift-test/checks/control.py": ("a7ac472f51ef48ad2d4a67b3da2dd82d83378c8f61eb20631fe474211646fa3a", "03-research/phase-2452-shift-test/experiments/control.txt"),
    "03-research/phase-2451-lossy-counts/checks/control.py": ("4741d1c70040d92b01a006d8ac5a7be03a62bdbe3d1a66e8cfae5fe38218098a", "03-research/phase-2451-lossy-counts/experiments/control.txt"),
    "03-research/phase-2450-source-calibration/checks/control.py": ("af0b5a1e0bc3466ee3a2e39ee988f4efb985553e4cd802a25fd73892ec34989a", "03-research/phase-2450-source-calibration/experiments/control.txt"),
    "03-research/phase-2449-channel-calibration/checks/control.py": ("584de839ed00858710bcef136c00c1398571f7069c63036b647389a737409620", "03-research/phase-2449-channel-calibration/experiments/control.txt"),
    "03-research/phase-2448-determinant-price/checks/control.py": ("fdd4a8bdb6522aedca4e9e2cf24b140cb23d517dab4d91aa8c89c12e5c2ba322", "03-research/phase-2448-determinant-price/experiments/control.txt"),
    "03-research/phase-2447-weighted-transfer/checks/control.py": ("5a674ef9f3786d17ee2847ddad496d419784b4740e850eef5fe6124b6a6a7d8c", "03-research/phase-2447-weighted-transfer/experiments/control.txt"),
    "03-research/phase-2446-channel-envelope/checks/control.py": ("2b1823fc5c42079c18ad75b38a14001a5393589c0f057cf343d20c54b934cca7", "03-research/phase-2446-channel-envelope/experiments/control.txt"),
    "03-research/phase-2445-thermal-control/checks/control.py": ("f554dfda821068577935b714ecf09e34f4fdbb38ba7d1175c0103119af169772", "03-research/phase-2445-thermal-control/experiments/control.txt"),
    "03-research/phase-2444-control-dephasing/checks/control.py": ("4407202acef14540049cfcb8fe741b6d4f24beb7a52ec8713ba1bc2224610127", "03-research/phase-2444-control-dephasing/experiments/control.txt"),
    "03-research/phase-2443-coherent-control/checks/control.py": ("01306b06e05c7e5cd2dbbb06f4fd055372d29ef9e91a279d187a28f5b21ab1a4", "03-research/phase-2443-coherent-control/experiments/control.txt"),
    "03-research/phase-2442-quantum-flags/checks/control.py": ("4042d1363784a87c4ec97e977b0f4245224bb4c1959b2d350f0117f486498b4f", "03-research/phase-2442-quantum-flags/experiments/control.txt"),
    "03-research/phase-2441-partial-flags/checks/control.py": ("312eef2c5a8e8ab62bd9b703b6562bd5940e4d42d8df2c04e676131ca3bd9286", "03-research/phase-2441-partial-flags/experiments/control.txt"),
    "03-research/phase-2440-singular-mixtures/checks/control.py": ("3f3869b162ed9b09c220923b03d92a59669fb17bf1aa3da6ed85a455222c0e69", "03-research/phase-2440-singular-mixtures/experiments/control.txt"),
    "03-research/phase-2439-adaptive-frames/checks/control.py": ("0aea893a358f59244d3d106d5a1f6c49588abf9d82a799378a8c36e82a0d4f43", "03-research/phase-2439-adaptive-frames/experiments/control.txt"),
    "03-research/phase-2438-uniform-adaptation/checks/control.py": ("a6b11b9c08521b5839d22a5279e15764d28b978f5c01606d9ee18c598ee19a1c", "03-research/phase-2438-uniform-adaptation/experiments/control.txt"),
    "03-research/phase-2437-learned-frame/checks/control.py": ("9e3b0c13f4542309d33bde1278b7c1a46a083869e1753b501129fe2d5b39f18f", "03-research/phase-2437-learned-frame/experiments/control.txt"),
    "03-research/phase-2436-phase-dichotomy/checks/control.py": ("f8eed662d2801f9cf8055202618d816c449472da742dbc2f6c4a122fb9a58b65", "03-research/phase-2436-phase-dichotomy/experiments/control.txt"),
    "03-research/phase-2435-phase-criterion/checks/control.py": ("9d1c39e074d0e72dd11949db81a06043f2984f1fc567925efd2e07dfa22e83ab", "03-research/phase-2435-phase-criterion/experiments/control.txt"),
    "03-research/phase-2434-differential-bypass/checks/control.py": ("75b1b00801646fd3648a79cba7d640db4d21534d513cd01051d70fdd0ea5ff7f", "03-research/phase-2434-differential-bypass/experiments/control.txt"),
    "03-research/phase-2433-site-bypass/checks/control.py": ("4251ebc7a2875bb5a275021dae4ba3b28190d7a5678157e2c8f4e33c9759529f", "03-research/phase-2433-site-bypass/experiments/control.txt"),
    "03-research/phase-2432-imbalance-control/checks/control.py": ("e86d18774a21731c1cf5b2364a0af57cbc290f1ff7653eabe8ba8377c23b8e4e", "03-research/phase-2432-imbalance-control/experiments/control.txt"),
    "03-research/phase-2431-dark-exchange/checks/control.py": ("926630f8c36b3157bcc6a96b391af72d77f267a83f80b18a5f428ca71cb68711", "03-research/phase-2431-dark-exchange/experiments/control.txt"),
    "03-research/phase-2430-spectral-readout/checks/control.py": ("c39cf56215cd98d98832fa46c9cb523b9fe17802083f319212a21c821026b56f", "03-research/phase-2430-spectral-readout/experiments/control.txt"),
    "03-research/phase-2429-jitter-law/checks/control.py": ("cab73d69f546223b5813409529613d43f5c445e4ede1e26a395fc8d77748ee25", "03-research/phase-2429-jitter-law/experiments/control.txt"),
    "03-research/phase-2428-jitter-pencil/checks/control.py": ("a9058a1817e70886d4a1c38340b59824a87f13666712d230065f5836149fbf05", "03-research/phase-2428-jitter-pencil/experiments/control.txt"),
    "03-research/phase-2427-jitter-price/checks/control.py": ("b5bbb5cc429e45debaf4d964f2437f49b4d57b1304a862f222f328f8a62795a3", "03-research/phase-2427-jitter-price/experiments/control.txt"),
    "03-research/phase-2426-composite-revival/checks/control.py": ("1f7d0ab6c1117be9b612a80215fbf5a0e92321c9c855f5a09e2468dce492905a", "03-research/phase-2426-composite-revival/experiments/control.txt"),
    "03-research/phase-2425-sector-noise/checks/control.py": ("8e6c12acc95c1500f6950d1df590db0a135058b3f902b555e3954a1bafff7f80", "03-research/phase-2425-sector-noise/experiments/control.txt"),
    "03-research/phase-2424-four-mode-threshold/checks/control.py": ("367bdd8ac1b1a344907ea2a257566c5d89575e0f939d20e9782ae290b9e09d80", "03-research/phase-2424-four-mode-threshold/experiments/control.txt"),
    "03-research/phase-2423-alignment-price/checks/control.py": ("645b3fb4229f96d52f117b76ace9a146964a41e164f4be33098d262c7b99f325", "03-research/phase-2423-alignment-price/experiments/control.txt"),
    "03-research/phase-2422-hidden-subspace/checks/control.py": ("d66cba64c3f4ea98ed773ebdd4ddb48082e85540401eb298947c25df0d06702a", "03-research/phase-2422-hidden-subspace/experiments/control.txt"),
    "03-research/phase-2421-rough-pairing/checks/control.py": ("5a0529df93d541e477a00a83890bfd9ac9187de56aab905272efeb8128393601", "03-research/phase-2421-rough-pairing/experiments/control.txt"),
    "03-research/phase-2420-pair-alignment/checks/control.py": ("7b8ce39f4f793727cdff3f888db34930dadd5ea1bafa909d490b77b953b74e81", "03-research/phase-2420-pair-alignment/experiments/control.txt"),
    "03-research/phase-2419-capped-pairing/checks/control.py": ("71076764221297583243afe8b97748874f04be304aaafd95ff981f42014466d6", "03-research/phase-2419-capped-pairing/experiments/control.txt"),
    "03-research/phase-2418-aperture-rate/checks/control.py": ("ff791b6bfe1f00f16f1fadd77004434fe6463e4f828a3fd396fa826cdd832b5b", "03-research/phase-2418-aperture-rate/experiments/control.txt"),
    "03-research/phase-2417-replica-drift/checks/control.py": ("8e3c963fa39b8be3fc0e6e9e2dc0c344b8775eba2a1a8af2ebc76cc05881f765", "03-research/phase-2417-replica-drift/experiments/control.txt"),
    "03-research/phase-2416-replica-pairing/checks/control.py": ("ec43937273fbcc59bf7ace1466878f6cca131e7de64012f3cbd442982b4939d8", "03-research/phase-2416-replica-pairing/experiments/control.txt"),
    "03-research/phase-2415-tagged-walk/checks/control.py": ("1ca4687aaa83eb5a7048497c8375914a57625c13d979f9706a91164d23ddaca1", "03-research/phase-2415-tagged-walk/experiments/control.txt"),
    "03-research/phase-2414-thermal-router/checks/control.py": ("e252eeff9cb9f1f4a867d643bd6f82b1ba1a806575cb389eafad39e3e1bd94a0", "03-research/phase-2414-thermal-router/experiments/control.txt"),
    "03-research/phase-2413-local-equalization/checks/control.py": ("cb424157fa98fdff221020900a689d2c03bd0501d27f823b672e393f8f2a39e5", "03-research/phase-2413-local-equalization/experiments/control.txt"),
    "03-research/phase-2412-grouped-capture/checks/control.py": ("360844339aa36880c762bb91e5e9e365f91bd0eaabdaa594287d5f6d5580ce92", "03-research/phase-2412-grouped-capture/experiments/control.txt"),
    "03-research/phase-2411-local-bins/checks/control.py": ("f928aee852ba54ce1e47fed2d521e217575d91037c9b9cad051f58f0349122d0", "03-research/phase-2411-local-bins/experiments/control.txt"),
    "03-research/phase-2410-weighted-tolerance/checks/control.py": ("9175c5fa6ea837b0e65ccc5e2251522139acde7a13dcd7b81af91205b252bbf2", "03-research/phase-2410-weighted-tolerance/experiments/control.txt"),
    "03-research/phase-2409-mixed-pinching/checks/control.py": ("5b94bce6a7f1ad8844b42df1994a9cfb7a11e0218c072fd182ac5fbe0672195a", "03-research/phase-2409-mixed-pinching/experiments/control.txt"),
    "03-research/phase-2408-monitored-mixing/checks/control.py": ("b90ee052649553daefdecdcce563215932e2602e8c131115dd20d0ae90a6085e", "03-research/phase-2408-monitored-mixing/experiments/control.txt"),
    "03-research/phase-2407-repulsive-revival/checks/control.py": ("d95183222910ff6487aaeb9500507688cf8a0dbc66249b684af43ed10c37675c", "03-research/phase-2407-repulsive-revival/experiments/control.txt"),
    "03-research/phase-2406-counterflow/checks/control.py": ("94c7c93504fec9df57c01e0da78cc92da8e1bb28e1d21a11303bcf4425e58be0", "03-research/phase-2406-counterflow/experiments/control.txt"),
    "03-research/phase-2405-dephasing-cone/checks/control.py": ("34bb53a8c373b919554e9d64b5e8eb697a9766ddfcf09c77631eb0a0ede37c85", "03-research/phase-2405-dephasing-cone/experiments/control.txt"),
    "03-research/phase-2404-slow-routing/checks/control.py": ("1def7fc23d6905952b96dc17ef8d6f8fabcba72a52cdb4751e27e0e15ee02a90", "03-research/phase-2404-slow-routing/experiments/control.txt"),
    "03-research/phase-2403-local-routing/checks/control.py": ("e1ea2a70eda49165abcd5d355e727b6718bbff2bff7e810667e21bb4d363f3cd", "03-research/phase-2403-local-routing/experiments/control.txt"),
    "03-research/phase-2402-guide-geometry/checks/control.py": ("0fca20edf10ccd46a4134d581eebf19943cdf3efc6a2ce5acbf75303a60528dd", "03-research/phase-2402-guide-geometry/experiments/control.txt"),
    "03-research/phase-2401-fixed-coupler/checks/control.py": ("f11e410379f961e0cadf5d2c023ecd642fd9e043d839184ba4d0efa9a6603fc1", "03-research/phase-2401-fixed-coupler/experiments/control.txt"),
    "03-research/phase-2400-screened-decoder/checks/control.py": ("d545fb278019f033c228fad8ed7af320515ba2dc9dd1ed35aa7275b0d3154083", "03-research/phase-2400-screened-decoder/experiments/control.txt"),
    "03-research/phase-2399-local-decoder/checks/control.py": ("290cd5f0d92b43888da067d645e7fa201be34e54389bd2a5c7e0ed84a8a54a82", "03-research/phase-2399-local-decoder/experiments/control.txt"),
    "03-research/phase-2398-redundant-readout/checks/control.py": ("2b380416d0af3200abcb90b85c6b9866b3780a03e0e64b9513ea4c90fe4f744f", "03-research/phase-2398-redundant-readout/experiments/control.txt"),
    "03-research/phase-2397-thermal-register/checks/control.py": ("5eb14d93a14b9575a0d68030ed4bcddb168d83acf31e5c6418a595ada0bc09ab", "03-research/phase-2397-thermal-register/experiments/control.txt"),
    "03-research/phase-2396-slew-capture/checks/control.py": ("55cbc170e66d51334a98c83e427c0e125b673afbbddd6e86758f43ec66e29e78", "03-research/phase-2396-slew-capture/experiments/control.txt"),
    "03-research/phase-2395-aperture-transfer/checks/control.py": ("a94d20d23537ef603b707e79608b182d39d6907985abc4af88124641ac0f1c4a", "03-research/phase-2395-aperture-transfer/experiments/control.txt"),
    "03-research/phase-2394-affine-probe-calibration/checks/control.py": ("e9068395243307d5aef51da1ca11102b596f06292331e895bf14b851bce33f5e", "03-research/phase-2394-affine-probe-calibration/experiments/control.txt"),
    "03-research/phase-2393-protected-probes/checks/control.py": ("3ad1d87cdf39d0e62ce01f00c0eb2c74ea1998b94fbddaa90bbaf77643b4ffb1", "03-research/phase-2393-protected-probes/experiments/control.txt"),
    "03-research/phase-2392-collision-exchange/checks/control.py": ("e587b5b87b4ee2fc80ec9404c70911b96eaa1e8a6c847313ca2b71ca82dba500", "03-research/phase-2392-collision-exchange/experiments/control.txt"),
    "03-research/phase-2391-port-exchange/checks/control.py": ("769b630695e144bce053d04d15f8d611d4f897938714aa7aea0359fe7a935e07", "03-research/phase-2391-port-exchange/experiments/control.txt"),
    "03-research/phase-2390-switched-reference/checks/control.py": ("1215039931c59557e79850fc0487ce6fdb7b41438ba13a0c573ace674bc890d8", "03-research/phase-2390-switched-reference/experiments/control.txt"),
    "03-research/phase-2389-memory-control/checks/control.py": ("9a4dcc352bd3c78d194f01dd6b80c0ba14811e7c66f64835c600540b47345233", "03-research/phase-2389-memory-control/experiments/control.txt"),
    "03-research/phase-2388-parallel-dephasing/checks/control.py": ("2a54508ba9c9c5476011b1c96f9ba197823e8fceb9ece32803ce6dcc0de06452", "03-research/phase-2388-parallel-dephasing/experiments/control.txt"),
    "03-research/phase-2387-resolution-crossover/checks/control.py": ("09a8db4a0b689e61e2c4e1ba9b858d455df46bb777eb0eec531618758738938f", "03-research/phase-2387-resolution-crossover/experiments/control.txt"),
    "03-research/phase-2386-moving-resolution/checks/control.py": ("64b29a23d727cbcc9b7f8ee41d53672693b0be34d94740f11a79023a6412fdc2", "03-research/phase-2386-moving-resolution/experiments/control.txt"),
    "03-research/phase-2385-phase-confidence/checks/control.py": ("24382bdcc47f5ea8ec2ad40f8d5daa4687c80df70886c35a273796261a818b89", "03-research/phase-2385-phase-confidence/experiments/control.txt"),
    "03-research/phase-2384-overlap-audit/checks/control.py": ("29b62a33a16b18cf107f169ebe47691e35339a401271b1c1937c42f87a62691c", "03-research/phase-2384-overlap-audit/experiments/control.txt"),
    "03-research/phase-2383-visibility-overlap/checks/control.py": ("e8459ac75c1c601728c0801e8ba7169bce4c3d60d6afdc56b4f6ae5c08525b13", "03-research/phase-2383-visibility-overlap/experiments/control.txt"),
    "03-research/phase-2382-lane-products/checks/control.py": ("477431e9592764e7c87b2962e4c4366458d27c6bb9fa224222becb8fceaca835", "03-research/phase-2382-lane-products/experiments/control.txt"),
    "03-research/phase-2381-bank-calibration/checks/control.py": ("07cf5025afb364bb6fef2fee19c426a5e6d670b18912edc305f7cd3e1803e568", "03-research/phase-2381-bank-calibration/experiments/control.txt"),
    "03-research/phase-2380-sliding-cycle/checks/control.py": ("38b24ac454d65af78c364adb310802df383c0e006406b283626111f7d2ad5184", "03-research/phase-2380-sliding-cycle/experiments/control.txt"),
    "03-research/phase-2379-half-cycle/checks/control.py": ("4e2fe9d5fcee2183ad64d875e07851eb72655d62554f8f4f61f23b18aa043b3c", "03-research/phase-2379-half-cycle/experiments/control.txt"),
    "03-research/phase-2378-slew-ambiguity/checks/control.py": ("43808931cb0431612c26e55b78265b6fd9e71ad83565eb38211961b95403d1db", "03-research/phase-2378-slew-ambiguity/experiments/control.txt"),
    "03-research/phase-2377-cycle-coherence/checks/control.py": ("8b321a8244c07171d2cf5edfd1c6b753cf0d3a1be0770f866c3cfdcb51cd3949", "03-research/phase-2377-cycle-coherence/experiments/control.txt"),
    "03-research/phase-2376-cycle-phases/checks/control.py": ("179d67b43dce793a857e07759c30a6876cae0283e51e163d4b9ec921613f7b2f", "03-research/phase-2376-cycle-phases/experiments/control.txt"),
    "03-research/phase-2375-private-cycle/checks/control.py": ("8bb20c42d07ef2dad93ee7deead5b1173840a2c2c8a288037b8e9e5f583eb8cb", "03-research/phase-2375-private-cycle/experiments/control.txt"),
    "03-research/phase-2374-vacancy-probe/checks/control.py": ("1dd4970ed18b7fe20656b840a29575e831ca63f13081cdefbf0835b6e7e12cde", "03-research/phase-2374-vacancy-probe/experiments/control.txt"),
    "03-research/phase-2373-unshifted-counts/checks/control.py": ("49417a07a9907aa5a3b672a2e759f0ea8a9f980485f3b6fa7ee027e2f5084bed", "03-research/phase-2373-unshifted-counts/experiments/control.txt"),
    "03-research/phase-2372-shot-latency/checks/control.py": ("d3fa18abb32a52ce6580c02d06e10e1050e8cb9fb44b811b5bb96e123ed99c36", "03-research/phase-2372-shot-latency/experiments/control.txt"),
    "03-research/phase-2371-band-latency/checks/control.py": ("b3c81846e8538e0a935235f79cc3fc9e12c69e1b8bb418295e4ab61d44b06f8e", "03-research/phase-2371-band-latency/experiments/control.txt"),
    "03-research/phase-2370-pair-latency/checks/control.py": ("9d03e41054e9e0f4d668211f8cb3dca5c2ccc52beacf1f8efc4cac5e7921c229", "03-research/phase-2370-pair-latency/experiments/control.txt"),
    "03-research/phase-2369-bandwidth-law/checks/control.py": ("0c336a35be8a1681de5c78ca4f78f75d7ebd4ea3ff8bf6c26c197506e978ed9d", "03-research/phase-2369-bandwidth-law/experiments/control.txt"),
    "03-research/phase-2368-log-law/checks/control.py": ("01c9a5f94bf7be8b65e769f523e8f69a7b80a57710e0df742f5a4eac76ae4011", "03-research/phase-2368-log-law/experiments/control.txt"),
    "03-research/phase-2367-local-car/checks/control.py": ("c02c9f5b7f28005ae96b32bd9f63775f94c98e37ff2ed64adc89d0794ee6fa21", "03-research/phase-2367-local-car/experiments/control.txt"),
    "03-research/phase-2366-discarded-control/checks/control.py": ("3ac3e5b224be7b4c258a9197c89f290ac5e2fab1141de33cee4b590ab609dbef", "03-research/phase-2366-discarded-control/experiments/control.txt"),
    "03-research/phase-2365-local-emission/checks/control.py": ("a52b0cff8c299b7eff660a90367043421ece70e07de13192d168bad0ee93519b", "03-research/phase-2365-local-emission/experiments/control.txt"),
    "03-research/phase-2364-deadline-gate/checks/control.py": ("d32faa78ba30564d63e5440130ffe71e58c6f1524c7690bf3a0eaaa940d72774", "03-research/phase-2364-deadline-gate/experiments/control.txt"),
    "03-research/phase-2363-field-isolation/checks/control.py": ("29bfb838f075271a7978f0c70bd0032c9fa7077d1ce6be4701a303b62d99f0b4", "03-research/phase-2363-field-isolation/experiments/control.txt"),
    "03-research/phase-2362-pilot-leakage/checks/control.py": ("35dc87bc6c11f85368a604b59e7d8a3ea58e01f6e608f7591040e3ad474550f8", "03-research/phase-2362-pilot-leakage/experiments/control.txt"),
    "03-research/phase-2361-hidden-pilots/checks/control.py": ("004e980fc8929d655a9ff42ae391cd1c039736277fbc59d4905030e2009343c8", "03-research/phase-2361-hidden-pilots/experiments/control.txt"),
    "03-research/phase-2360-local-calibration/checks/control.py": ("05f32096e9e16cf1075187fefade0b40b030ab5d1d5045d21ad8845a868e6f8b", "03-research/phase-2360-local-calibration/experiments/control.txt"),
    "03-research/phase-2359-shuffled-loss/checks/control.py": ("66b0ee1e70d902b473b44d87c79c06edf901aed98dc23aa5c1948a2ca97879f6", "03-research/phase-2359-shuffled-loss/experiments/control.txt"),
    "03-research/phase-2358-open-transport/checks/control.py": ("3e99a80b7953c801a2b8fba120113e411521a060767680ace68d6db6c72b1df3", "03-research/phase-2358-open-transport/experiments/control.txt"),
    "03-research/phase-2357-charge-transport/checks/control.py": ("accfa37a68c1e1bba32b4586d4323fdfa961df92768636d2f296b9d8ec3567e5", "03-research/phase-2357-charge-transport/experiments/control.txt"),
    "03-research/phase-2356-collective-drive/checks/control.py": ("5b710bf56c76e370354ecf342903cc25c5d063a9c0f90f9451bd7d1abe485577", "03-research/phase-2356-collective-drive/experiments/control.txt"),
    "03-research/phase-2355-partial-swaps/checks/control.py": ("06fc72d6c14cae14f0be5875396f3bb1a38875ca56f0e4bc5af55638a9073b4b", "03-research/phase-2355-partial-swaps/experiments/control.txt"),
    "03-research/phase-2354-branch-twirl/checks/control.py": ("02b1ffe974e0e78a11bc3f56e6947d348e81a6587b091a038ff908c5b93b86de", "03-research/phase-2354-branch-twirl/experiments/control.txt"),
    "03-research/phase-2353-emitter-memory/checks/control.py": ("419896ae30fdf57ed435d3194032b2ebda31c95f4af7ab11fa7c3baba4a8e7b6", "03-research/phase-2353-emitter-memory/experiments/control.txt"),
    "03-research/phase-2352-shared-lead/checks/control.py": ("f8eb7968408f4704273332778fa6173423a32544a7c426ff089a15e5c8df5ad4", "03-research/phase-2352-shared-lead/experiments/control.txt"),
    "03-research/phase-2351-causal-combiner/checks/control.py": ("723140f0510a0643f13c1bfbeda3f59480ee52b0a3c52025aaf1274679d45bb5", "03-research/phase-2351-causal-combiner/experiments/control.txt"),
    "03-research/phase-2350-delay-reset/checks/control.py": ("8186274742bae99eeeda5750fe94cc1ffbfb3c1ac55476fce632580f8f90e5c0", "03-research/phase-2350-delay-reset/experiments/control.txt"),
    "03-research/phase-2349-dispersive-tag/checks/control.py": ("387b0ab5b6df1c83bf9b2bcb50c349d79306c4eedd298e2a5db30dc9d1fc2d47", "03-research/phase-2349-dispersive-tag/experiments/control.txt"),
    "03-research/phase-2348-branch-recovery/checks/control.py": ("07593c932e113e6126986da3b5416997affec08997e74506d71d3cb33d139b05", "03-research/phase-2348-branch-recovery/experiments/control.txt"),
    "03-research/phase-2347-coherent-drift/checks/control.py": ("e9e3878d5d241073cd76e63fefdf609d6c13d42c82aad36c7b5cc69ffde5abf6", "03-research/phase-2347-coherent-drift/experiments/control.txt"),
    "03-research/phase-2346-fixed-band/checks/control.py": ("d947ec001727162b7ccb6f181450d2fc73ba986000daff31d52fbb9ee04080c2", "03-research/phase-2346-fixed-band/experiments/control.txt"),
    "03-research/phase-2345-diffuse-lock/checks/control.py": ("de979e22d091b8b76402e00cc2a4f8625035b014ce0eee41ca4d32f528469883", "03-research/phase-2345-diffuse-lock/experiments/control.txt"),
    "03-research/phase-2344-random-lock/checks/control.py": ("88cc039438c2a3453856888de87a1d1dc66647c9234b37ac89d51fcb7c05a3bb", "03-research/phase-2344-random-lock/experiments/control.txt"),
    "03-research/phase-2343-finite-comparison/checks/control.py": ("928c84cd847ae92fad1ce13d6b7ff62aa7ab5b9f2bdb7ae31ec49ad15f4894b8", "03-research/phase-2343-finite-comparison/experiments/control.txt"),
    "03-research/phase-2342-shared-tilts/checks/control.py": ("6df6c2a29c057da0c95d83e4e5491ce42fea230b5bb6458e050da39cfc65f49b", "03-research/phase-2342-shared-tilts/experiments/control.txt"),
    "03-research/phase-2341-switching-rank/checks/control.py": ("0b2dd04870d1f0e169b892228a482bf30d18f15367bbdc20d11c377984df487c", "03-research/phase-2341-switching-rank/experiments/control.txt"),
    "03-research/phase-2340-fixed-rank/checks/control.py": ("c0640ea76bcf765d4f5980c5564ac2cb30a27b5487d32a8fb6095ecb4f8c6564", "03-research/phase-2340-fixed-rank/experiments/control.txt"),
    "03-research/phase-2339-occupied-aperture/checks/control.py": ("d58faa8ed863b48f2b57409b2992f4433d905e9dbea0e14193227be95f968c3f", "03-research/phase-2339-occupied-aperture/experiments/control.txt"),
    "03-research/phase-2338-causal-band/checks/control.py": ("e81f8586433e765f92b52286308892af33de061f9e0bc8c5fc15ef03caa6eaef", "03-research/phase-2338-causal-band/experiments/control.txt"),
    "03-research/phase-2337-positive-band/checks/control.py": ("0f29c752d52d2b29f73ea9779a36f748441b59500aecc0d99c020e09700df1a9", "03-research/phase-2337-positive-band/experiments/control.txt"),
    "03-research/phase-2336-single-stream/checks/control.py": ("1d295a77eaf0165f08eebbabe7def78413e3912ce4793a1875c5ca4a3e05c4a3", "03-research/phase-2336-single-stream/experiments/control.txt"),
    "03-research/phase-2335-shrinking-exposure/checks/control.py": ("6675544c1941a1a07277b1e3d8acb55e8aad3a69cff9cfebcc0b174cc1cd68a8", "03-research/phase-2335-shrinking-exposure/experiments/control.txt"),
    "03-research/phase-2334-drifting-wiring/checks/control.py": ("b7b851afc2313a2013cecc63bee37213ba52884b34dfbe1e2ad7565639da4f3b", "03-research/phase-2334-drifting-wiring/experiments/control.txt"),
    "03-research/phase-2333-fixed-wiring/checks/control.py": ("3b15543504212c702f5cf218dc739ecaa624340b5a446296f8d8fb62e3b34b2c", "03-research/phase-2333-fixed-wiring/experiments/control.txt"),
    "03-research/phase-2332-correlated-masks/checks/control.py": ("dce7b063af741a7cb86d553d92ce4d59c0ec55f1446c1af0b2ac9490a2c1c694", "03-research/phase-2332-correlated-masks/experiments/control.txt"),
    "03-research/phase-2331-noise-frontier/checks/control.py": ("75214eab10195d4e6c64fa06375dc772e9cd99039059431bb373a8da04620736", "03-research/phase-2331-noise-frontier/experiments/control.txt"),
    "03-research/phase-2330-noisy-bin/checks/control.py": ("a101383803e12e3d78a59d2b227f33e7489c6524a8103877216361ce04805174", "03-research/phase-2330-noisy-bin/experiments/control.txt"),
    "03-research/phase-2329-dark-bin/checks/control.py": ("f54e5b5712c0033dfcabb7555464585c3b7f115e68639c01a5dcd133f8c26b9d", "03-research/phase-2329-dark-bin/experiments/control.txt"),
    "03-research/phase-2328-coincidence-floor/checks/control.py": ("55501909191ba3f2d4c68e6f042894d7aa6696f3376ac323398c2acf8e3d8003", "03-research/phase-2328-coincidence-floor/experiments/control.txt"),
    "03-research/phase-2327-bin-contraction/checks/control.py": ("44ede798f0850c1138c89ca80cd7281bdbce148fa106344a085073ff08435d08", "03-research/phase-2327-bin-contraction/experiments/control.txt"),
    "03-research/phase-2326-common-carrier/checks/control.py": ("240d10b55af949b705362315b889ddd11c3fcc16270261849e412b30d14fd6f1", "03-research/phase-2326-common-carrier/experiments/control.txt"),
    "03-research/phase-2325-phase-moment/checks/control.py": ("fbd6755ef67f3795527acc2b88a7ba2eb903cae74cfd3c38228782910fc38a17", "03-research/phase-2325-phase-moment/experiments/control.txt"),
    "03-research/phase-2324-shared-phase/checks/control.py": ("528123ff4f250b2dd4d5f0dca497a5fc801f213944da7bdbe68231ee51be83ba", "03-research/phase-2324-shared-phase/experiments/control.txt"),
    "03-research/phase-2323-edge-gauge/checks/control.py": ("9bf04e7f1716643570522798707582a813592bbf6f27ad57a58fc96dc5f771a2", "03-research/phase-2323-edge-gauge/experiments/control.txt"),
    "03-research/phase-2322-blind-thermometry/checks/control.py": ("1c3648dd1b4687cedd1d69e3867a1970faf99b189b444d06d5077762c3b80f29", "03-research/phase-2322-blind-thermometry/experiments/control.txt"),
    "03-research/phase-2321-shape-transfer/checks/control.py": ("ccfb00cacdbf96ef11459a489eaaff8ace01ff7123abe20c6d977fbef9e9f4f2", "03-research/phase-2321-shape-transfer/experiments/control.txt"),
    "03-research/phase-2320-drift-calibration/checks/control.py": ("ee0cbbdbc832802bcd98b370715c0b00b6ec7ae1860dad1afebae7a4f19ddd6e", "03-research/phase-2320-drift-calibration/experiments/control.txt"),
    "03-research/phase-2319-continuous-calibration/checks/control.py": ("526ad001a22e12b85b0b70b3569db046667cf07a4cca0edfad102a793316a6c2", "03-research/phase-2319-continuous-calibration/experiments/control.txt"),
    "03-research/phase-2318-dark-reference/checks/control.py": ("9f2e4efb2d1eeb379adcc8f5f357ecf850a6515789e588dabfbd192a3ea08ccb", "03-research/phase-2318-dark-reference/experiments/control.txt"),
    "03-research/phase-2317-dense-sweep/checks/control.py": ("b4a9268c38c8ed2142c59ae6cf8d91e1f0f1592dd48b3f48cdd239327f19d35c", "03-research/phase-2317-dense-sweep/experiments/control.txt"),
    "03-research/phase-2316-mirror-search/checks/control.py": ("e3dd9573bf8762e5b4e4c96114e04167376da1bd5e8493c1da11f1cb0a2ee581", "03-research/phase-2316-mirror-search/experiments/control.txt"),
    "03-research/phase-2315-hidden-carrier/checks/control.py": ("546c89e1aeeab36b7fc9b0326d9abe0291a9421f1a00cd8b2dcb3ba6e26dae2a", "03-research/phase-2315-hidden-carrier/experiments/control.txt"),
    "03-research/phase-2314-detail-sketch/checks/control.py": ("81d52037bfff48cd2d54657f4c52885ba2055961395de625e6b878fe7c5ef1a5", "03-research/phase-2314-detail-sketch/experiments/control.txt"),
    "03-research/phase-2313-replica-calibration/checks/control.py": ("669988c5cb6f823a3040db4c9fc0511e9b9f4c6be141db9f7d9c6f1a14204661", "03-research/phase-2313-replica-calibration/experiments/control.txt"),
    "03-research/phase-2312-weak-calibration/checks/control.py": ("3639c12809deb35c765dc31f29767bf088c225acc8914d5d9e4059c2ca73a085", "03-research/phase-2312-weak-calibration/experiments/control.txt"),
    "03-research/phase-2311-thermal-power/checks/control.py": ("b4d03fa775d6cc0490af93598478cb87d3d970ed43718044154a70f60524c909", "03-research/phase-2311-thermal-power/experiments/control.txt"),
    "03-research/phase-2310-thermal-inverse/checks/control.py": ("ef15b3ea849b0e84c44d5fa6d19f690d85097cdadcb242ed2ecc66d169968fff", "03-research/phase-2310-thermal-inverse/experiments/control.txt"),
    "03-research/phase-2309-heralded-pair/checks/control.py": ("bca6891326656410c03d2e92191b40a5a79d99d8105e0f9971c5302537b58257", "03-research/phase-2309-heralded-pair/experiments/control.txt"),
    "03-research/phase-2308-centered-sea/checks/control.py": ("b46a1b43aa14c7079660810611929b3c9af6ae9ad19dcef0dacc85087ff4defb", "03-research/phase-2308-centered-sea/experiments/control.txt"),
    "03-research/phase-2307-sea-phase-calibration/checks/control.py": ("710888f65e40be41e2743cb453deeddcca041bc7c6cf2e67a295300cec5d3966", "03-research/phase-2307-sea-phase-calibration/experiments/control.txt"),
    "03-research/phase-2306-blind-gain/checks/control.py": ("611b7ee2b80389e9fcad60dbec58bf503af59fce5ff7707934e251399dc07a5d", "03-research/phase-2306-blind-gain/experiments/control.txt"),
    "03-research/phase-2305-gain-ladder/checks/control.py": ("3194f6b2b31865a0baadfbe7280cd200d6b81ee1084d5ae939b075ebb26cc1c0", "03-research/phase-2305-gain-ladder/experiments/control.txt"),
    "03-research/phase-2304-shrinking-codes/checks/control.py": ("21af9ab319085ae11a51ddfaf94dd91a5bf44625f62a8cda4dcf212415c9f022", "03-research/phase-2304-shrinking-codes/experiments/control.txt"),
    "03-research/phase-2303-amplitude-threshold/checks/control.py": ("5894bdbe6cd987d52076d5bb64db603f704065d615ac9266d10087542b99d2d0", "03-research/phase-2303-amplitude-threshold/experiments/control.txt"),
    "03-research/phase-2302-clock-threshold/checks/control.py": ("cffde1204ba9aaa71c680f72138fc1ca32bda2fa6664150e52bae820f354e2d0", "03-research/phase-2302-clock-threshold/experiments/control.txt"),
    "03-research/phase-2301-digital-slew/checks/control.py": ("768b678f8b8ec92efe09436aa464a38e565ea00888b703a2873e6afa0f4f2769", "03-research/phase-2301-digital-slew/experiments/control.txt"),
    "03-research/phase-2300-fixed-tone-memory/checks/control.py": ("fc3d5ad868ec63790f970912d4169784baae645dd23b4999766a19da1438ca1c", "03-research/phase-2300-fixed-tone-memory/experiments/control.txt"),
    "03-research/phase-2299-causal-split-loader/checks/control.py": ("73e35006ff95cd810896504ba780b4a05855b15dadc94d544f3f881998cd2d75", "03-research/phase-2299-causal-split-loader/experiments/control.txt"),
    "03-research/phase-2298-sparse-sea-readout/checks/control.py": ("f2e6038581eb26c7ddb158fb7135161c74f8762952b5a7c0e8cba1cc487fd363", "03-research/phase-2298-sparse-sea-readout/experiments/control.txt"),
    "03-research/phase-2297-modular-memory/checks/control.py": ("214034e0dcb52ecf4b9184caaaeb0155fc1bdc3a940098f2f4190694b8189ef5", "03-research/phase-2297-modular-memory/experiments/control.txt"),
    "03-research/phase-2296-sea-contrast/checks/control.py": ("cfb2c019aa08af1a809c808e11354a45122f83c32c9d66dca092c7ffa7cdc298", "03-research/phase-2296-sea-contrast/experiments/control.txt"),
    "03-research/phase-2295-positive-aperture/checks/control.py": ("4528790ac1042f4abf77a0650550168855d02e17845cb9147c3287ae9ddcf710", "03-research/phase-2295-positive-aperture/experiments/control.txt"),
    "03-research/phase-2294-delay-minimax/checks/control.py": ("f221c1cb55710c9e7bd162cf27020f6f067f93a7b78366b41f0a00b386f52d79", "03-research/phase-2294-delay-minimax/experiments/control.txt"),
    "03-research/phase-2293-delay-spin-record/checks/control.py": ("e14a8d201a9ef365daa8feed2e294a9522d2c61f56c5c5c8ac24ceb29d9d8ac0", "03-research/phase-2293-delay-spin-record/experiments/control.txt"),
    "03-research/phase-2292-private-port-routing/checks/control.py": ("eba1c21efb5f3a33b8fc368326a1b0a21eae343f2f596d996838aec37ca6cbdd", "03-research/phase-2292-private-port-routing/experiments/control.txt"),
    "03-research/phase-2291-binary-spin-counts/checks/control.py": ("8da5e715c3ea5eb324115f2973fe367dc03c8ea448fe3ebdeecd04e41a94b12b", "03-research/phase-2291-binary-spin-counts/experiments/control.txt"),
    "03-research/phase-2290-destructive-counting/checks/control.py": ("4c7e7eb96ba89e9fd97f7f2d3e72d56caf3fe882ee0db2e67396348eff87d6fc", "03-research/phase-2290-destructive-counting/experiments/control.txt"),
    "03-research/phase-2289-charge-envelope/checks/control.py": ("b2ca93bec311ef8e82564b41a791c03baa2ae943b26c5b2e0df2dccd7a3a5434", "03-research/phase-2289-charge-envelope/experiments/control.txt"),
    "03-research/phase-2288-spin-field-tomography/checks/control.py": ("f9101d08f6d035ba887ecd0ef39dc919a5062cc895e4ae76816a605a25451f03", "03-research/phase-2288-spin-field-tomography/experiments/control.txt"),
    "03-research/phase-2287-internal-spin-reference/checks/control.py": ("86f278bc4571fc74316f28de7004d5f92fc2f7c032390a248cd50358fb968ccd", "03-research/phase-2287-internal-spin-reference/experiments/control.txt"),
    "03-research/phase-2286-paired-gain-audit/checks/control.py": ("5dd4ccd7352eafac10d980c139d248a106020b07d32edcf914f8c297e3803d67", "03-research/phase-2286-paired-gain-audit/experiments/control.txt"),
    "03-research/phase-2285-sector-certificate/checks/control.py": ("ac131cb799c932ffaa843a5af7406e7ab8604ef74a4a0e3afe8710817e09564b", "03-research/phase-2285-sector-certificate/experiments/control.txt"),
    "03-research/phase-2284-spin-replacement/checks/control.py": ("27b158154ee53dc683a6424f054d3652b2d97ea34f79c8a9d8327096bc3f78be", "03-research/phase-2284-spin-replacement/experiments/control.txt"),
    "03-research/phase-2283-spin-axis-swap/checks/control.py": ("a0fdbbb6a6101b4d2c3283f119a39a15652d181c6660738fba1aa8251bf48ad3", "03-research/phase-2283-spin-axis-swap/experiments/control.txt"),
    "03-research/phase-2282-spin-quadratures/checks/control.py": ("0bd714c0e084f14a9e696c95d468463de9d6bdaf9de403c366b5eee7bdb6948c", "03-research/phase-2282-spin-quadratures/experiments/control.txt"),
    "03-research/phase-2281-visibility-budget/checks/control.py": ("08bb02b44742a2e89cd23ea99d81cb4f002720568ec918f03d4f810c675322cd", "03-research/phase-2281-visibility-budget/experiments/control.txt"),
    "03-research/phase-2280-replicated-correction/checks/control.py": ("546e54446bc8dacc1d7235e4c078acedcdb53f65785d9886b255317deed8428f", "03-research/phase-2280-replicated-correction/experiments/control.txt"),
    "03-research/phase-2279-multiscale-damping/checks/control.py": ("831be62c45d53bda903010001eafe9f95c44f2faf529d61369bec81dc43dd4f1", "03-research/phase-2279-multiscale-damping/experiments/control.txt"),
    "03-research/phase-2278-damped-exchange/checks/control.py": ("efcb264048b6f11e43374d1e8abd51fa7315bffcca86e236d9bb503e3d7340c9", "03-research/phase-2278-damped-exchange/experiments/control.txt"),
    "03-research/phase-2277-length-calibration/checks/control.py": ("805bb21565df7c1b65eedf9260d91e7337a11bd4f1d51d802a2c533ab6ab767d", "03-research/phase-2277-length-calibration/experiments/control.txt"),
    "03-research/phase-2276-four-sign-transfer/checks/control.py": ("f5ed8ef19b7aa46cc985c934fc66e5542263eaeeaf272bd7de3a985a5e9c6329", "03-research/phase-2276-four-sign-transfer/experiments/control.txt"),
    "03-research/phase-2275-carrier-hole-code/checks/control.py": ("6bc316bedc47fe451ac1da15e553306d11fd25c529a7453b10fc113bdba91ef7", "03-research/phase-2275-carrier-hole-code/experiments/control.txt"),
    "03-research/phase-2274-calibrated-rail-noise/checks/control.py": ("a5ab203a69a642071ddc4df0c7a003e0660b1a232de0d164019512803da712fd", "03-research/phase-2274-calibrated-rail-noise/experiments/control.txt"),
    "03-research/phase-2273-rail-bell-frontier/checks/control.py": ("deb6ef026d0744262fa1d2792b09cf271b7b548e68c3d33397b2b0c91b86761f", "03-research/phase-2273-rail-bell-frontier/experiments/control.txt"),
    "03-research/phase-2272-unfiltered-tag-bell/checks/control.py": ("8ee548a43dc8eb57c430958a07b8335fbe1fb128d8290e56a156b0d59faa61ba", "03-research/phase-2272-unfiltered-tag-bell/experiments/control.txt"),
    "03-research/phase-2271-lossy-tag-bell/checks/control.py": ("9050914a4338a73d9ad40ab3456b559f7a705d6e4009883e7d8e34121af3645b", "03-research/phase-2271-lossy-tag-bell/experiments/control.txt"),
    "03-research/phase-2270-heralded-tag-bell/checks/control.py": ("1099bf16cff79cb1edad1ef051c3c9becfb74c1e5926962bc96152c9748f2723", "03-research/phase-2270-heralded-tag-bell/experiments/control.txt"),
    "03-research/phase-2269-equal-clock-tag/checks/control.py": ("de99915448837bb7ac6daa47185bfce204dfad18c1a36b156c6acee9e0adaef4", "03-research/phase-2269-equal-clock-tag/experiments/control.txt"),
    "03-research/phase-2268-finite-sector-risk/checks/control.py": ("85a34aa0147bd04804a62dbee58883e4e877d94e98f54af67ded0d346b1d9860", "03-research/phase-2268-finite-sector-risk/experiments/control.txt"),
    "03-research/phase-2267-sparse-port-calibration/checks/control.py": ("ff1bab92480a7d43963b9388f06f8909809b1c38a1375a4e54c9de22443f5ca2", "03-research/phase-2267-sparse-port-calibration/experiments/control.txt"),
    "03-research/phase-2266-heterogeneous-ports/checks/control.py": ("945b4a56b23b4f8dd81251802ddab4a0017a19e711045c02d11da70081d31b66", "03-research/phase-2266-heterogeneous-ports/experiments/control.txt"),
    "03-research/phase-2265-cascade-calibration/checks/control.py": ("a938597c955e60774eecbf416e1101f322bf457818514f7c507a4273249acb8c", "03-research/phase-2265-cascade-calibration/experiments/control.txt"),
    "03-research/phase-2264-stampless-calibration/checks/control.py": ("1e6a9cf66f66d7d3b194356dd9b5bfecb43553b71659906c85b54f4c700bec55", "03-research/phase-2264-stampless-calibration/experiments/control.txt"),
    "03-research/phase-2263-jitter-calibration/checks/control.py": ("2fcc7fa673d79fac913717b0cceea2222e5d5c7004dbd521a54f23a2b3a353fb", "03-research/phase-2263-jitter-calibration/experiments/control.txt"),
    "03-research/phase-2262-gate-spacing/checks/control.py": ("bb2fc61d6a5cba6277968d4791e6192c3da9a26b78e42d8a3c9378b934928cd9", "03-research/phase-2262-gate-spacing/experiments/control.txt"),
    "03-research/phase-2261-programmable-clock/checks/control.py": ("747e026d215c7fb1a5299ce289fd2e332674b0aaa638ccceb875ccac605acf1b", "03-research/phase-2261-programmable-clock/experiments/control.txt"),
    "03-research/phase-2260-response-onset/checks/control.py": ("ae8011aad1e2c212fc3d098986a50c9b5f110e0f2e731ab3307f53e0ae7b2e48", "03-research/phase-2260-response-onset/experiments/control.txt"),
    "03-research/phase-2259-blind-causal-response/checks/control.py": ("5c68060ad559d574de0d7bac4ee95b85b989ed9ab8dedf0769edda8d1b9630e5", "03-research/phase-2259-blind-causal-response/experiments/control.txt"),
    "03-research/phase-2258-exponential-timestamp/checks/control.py": ("b08a60ddab1c46703e45635a9e00153f4e558768544eb41a19b96dae82c84659", "03-research/phase-2258-exponential-timestamp/experiments/control.txt"),
    "03-research/phase-2257-serial-timestamp/checks/control.py": ("1f14b00522761b2f78af04a5145be0cb54a5da4d3b23fb3d8155fd97e7b2327a", "03-research/phase-2257-serial-timestamp/experiments/control.txt"),
    "03-research/phase-2256-decaying-phase-field/checks/control.py": ("4b775d539cca22f76482278f49c6d54ce522be23374b2bc3bed572a45e7852ee", "03-research/phase-2256-decaying-phase-field/experiments/control.txt"),
    "03-research/phase-2255-causal-tag-tree/checks/control.py": ("86518c0e3dd6acafc8641ef1b91b59ed303fa21803c088250f1432da9f590b38", "03-research/phase-2255-causal-tag-tree/experiments/control.txt"),
    "03-research/phase-2254-noisy-tag-memory/checks/control.py": ("2e38b1091dfd7f7aa96ab455cb7028a0395283696dbc1739533f717270cb5724", "03-research/phase-2254-noisy-tag-memory/experiments/control.txt"),
    "03-research/phase-2253-stopped-pilot/checks/control.py": ("ab16fb39aafcb0b4e58d1bbccb1b763a229a2b69eac662accde85bfc6f993c98", "03-research/phase-2253-stopped-pilot/experiments/control.txt"),
    "03-research/phase-2252-finite-chiral-risk/checks/control.py": ("9ef803d62b8dd5d59cd6c21b555a3228fd45e19edd5fd5b8b841b79304fa150d", "03-research/phase-2252-finite-chiral-risk/experiments/control.txt"),
    "03-research/phase-2251-chiral-frame/checks/control.py": ("fa9fa082c187da3e6c393bb3b4c9467c841136cbbb1580154870b1cdb3b1be91", "03-research/phase-2251-chiral-frame/experiments/control.txt"),
    "03-research/phase-2250-blind-orientation/checks/control.py": ("5a6a0f031db2eecdcac6956deba09c9a553cb6f20c795123f77e77f4968a4d0a", "03-research/phase-2250-blind-orientation/experiments/control.txt"),
    "03-research/phase-2249-signed-risk/checks/control.py": ("55b8aea232b313b44337efde5787561b9b915e3e008b5551e542fd81893ea32d", "03-research/phase-2249-signed-risk/experiments/control.txt"),
    "03-research/phase-2248-central-gram/checks/control.py": ("e7c2633e7bc9a55877c6d77892f4ee6d63ce5a8f479c78cd706665a4f2129727", "03-research/phase-2248-central-gram/experiments/control.txt"),
    "03-research/phase-2247-polarized-record/checks/control.py": ("80ccaf0e0db874efbfe5de9bb955c15b1e43955d46a7cd89b402d0d2f3af41b5", "03-research/phase-2247-polarized-record/experiments/control.txt"),
    "03-research/phase-2246-shared-bath-axis/checks/control.py": ("32a448423cc8d88348f51b6909748bb40e674a3a210bfcd9df84d6ba602984ca", "03-research/phase-2246-shared-bath-axis/experiments/control.txt"),
    "03-research/phase-2245-loss-parity/checks/control.py": ("34366f10b9de426bc9146cb6d2283f7b0bc5e7c4df6082d66fdb9a5ddc9849c3", "03-research/phase-2245-loss-parity/experiments/control.txt"),
    "03-research/phase-2244-continuum-parity/checks/control.py": ("41322090a93da320e2bb5c89369c37516a792f383509abf865382ba6356a8687", "03-research/phase-2244-continuum-parity/experiments/control.txt"),
    "03-research/phase-2243-adjoint-filter/checks/control.py": ("73d544e615c92d421bf3f8a7de1d256a12125b896b6fc8863e23ee654fd782ec", "03-research/phase-2243-adjoint-filter/experiments/control.txt"),
    "03-research/phase-2242-causal-loading/checks/control.py": ("1bf5b4006b7206f4921a23831373cdd9758c643c1e77e4170e9fe57e3e8ad6e2", "03-research/phase-2242-causal-loading/experiments/control.txt"),
    "03-research/phase-2241-thermal-comparator/checks/control.py": ("5a59aa047141f117d59958957a601faa24d2c8dc92d25477143412d3892583b4", "03-research/phase-2241-thermal-comparator/experiments/control.txt"),
    "03-research/phase-2240-response-transfer/checks/control.py": ("6e97c9ce1e7ac522b9ff6ef64db949f41deaa5bade6e124f4006bfef9244dbc2", "03-research/phase-2240-response-transfer/experiments/control.txt"),
    "03-research/phase-2239-distributed-offset/checks/control.py": ("ed6810b3bbd9451fa6abbe40b5e3d4258f56d18412fde857a44da3c970479f87", "03-research/phase-2239-distributed-offset/experiments/control.txt"),
    "03-research/phase-2238-static-exchange/checks/control.py": ("a0b860d232e9437cb4d82ce64eae9ab5ae4fd26042e0d3e2012652791ac21625", "03-research/phase-2238-static-exchange/experiments/control.txt"),
    "03-research/phase-2237-exchange-information/checks/control.py": ("d9503ef61b849e0ecf1ca32e88f0c3b4517eb245dfc1c80ac8a814eeb82f34f9", "03-research/phase-2237-exchange-information/experiments/control.txt"),
    "03-research/phase-2236-late-rail-choice/checks/control.py": ("abba3f24389d3d52064bee3a7c320ac98c0de02bb64faf34d08e0f2f4aecd48e", "03-research/phase-2236-late-rail-choice/experiments/control.txt"),
    "03-research/phase-2235-positive-rail-train/checks/control.py": ("3674c2dd1485f23c21db757bb18d55e322e736895247cbfc84edc50aed7c4f64", "03-research/phase-2235-positive-rail-train/experiments/control.txt"),
    "03-research/phase-2234-gated-phase-counts/checks/control.py": ("6376c3fdf4e8eebf9af236f62ace7acc7927bedddb6ee511639f07bccb9accb3", "03-research/phase-2234-gated-phase-counts/experiments/control.txt"),
    "03-research/phase-2233-passive-phase-kernel/checks/control.py": ("c815c0e4841b72ce015a94b3d5d3332c0cf27d17f180efa0a9c74dee82b61c01", "03-research/phase-2233-passive-phase-kernel/experiments/control.txt"),
    "03-research/phase-2232-causal-phase-value/checks/control.py": ("a944057d56f0fa8ed5c7ec8135fc49e0392948dd47ee1b60c64afc0a888baeef", "03-research/phase-2232-causal-phase-value/experiments/control.txt"),
    "03-research/phase-2231-adaptive-phase-cut/checks/control.py": ("5d05a9ed4baf2cb6308ee8316410d314ce9afabfcd51ca6581ac5a88bfdb2ea5", "03-research/phase-2231-adaptive-phase-cut/experiments/control.txt"),
    "03-research/phase-2230-pilot-free-stream/checks/control.py": ("c728e86199d04d8eefc01cf23b8fea06526cdbf4346ef2339ade21bc9d33e442", "03-research/phase-2230-pilot-free-stream/experiments/control.txt"),
    "03-research/phase-2229-priced-pole/checks/control.py": ("15c96ff8390f7d6bb6657e80fa380093864a6ffcb16e074eb87c395505a74a5e", "03-research/phase-2229-priced-pole/experiments/control.txt"),
    "03-research/phase-2228-synchronous-charge/checks/control.py": ("8ce8daf2976ba8f323f2a99f446d3c7adad10b5c9ea91077f9b59dcb1d434f60", "03-research/phase-2228-synchronous-charge/experiments/control.txt"),
    "03-research/phase-2227-integrated-charge/checks/control.py": ("3bfbe1ecae807b2099846ff1da64ebd0d09096aa0dbfb1892deb09d17f73cd58", "03-research/phase-2227-integrated-charge/experiments/control.txt"),
    "03-research/phase-2226-rotating-analyzer/checks/control.py": ("819f48247dab9017673becde1dafba80fb30f086c87edb876123f50d7b6dcab5", "03-research/phase-2226-rotating-analyzer/experiments/control.txt"),
    "03-research/phase-2225-global-phase-stream/checks/control.py": ("002fbcb9cb815465a6fd468d7f5279a1e9a23b6d3e72ce60109a7f7934565745", "03-research/phase-2225-global-phase-stream/experiments/control.txt"),
    "03-research/phase-2224-hidden-phase-information/checks/control.py": ("7a161fee3d73593fb9bd2456de94f4293da5b0578a6e111208d687941386dcc1", "03-research/phase-2224-hidden-phase-information/experiments/control.txt"),
    "03-research/phase-2223-memory-phase-stream/checks/control.py": ("d80b222e72d95ef8f5c0565a854b817b7abbae2fcbb7217e8800f1cdfc5a1e3f", "03-research/phase-2223-memory-phase-stream/experiments/control.txt"),
    "03-research/phase-2222-threshold-exponent/checks/control.py": ("a0e346aa4b9e603193fe1cdfcdb5c0140f6510e92084b7768a0cfaeeae679315", "03-research/phase-2222-threshold-exponent/experiments/control.txt"),
    "03-research/phase-2221-nonorthogonal-anchors/checks/control.py": ("dbe28164dc968c44595b64c4e544c54d794f3c8e160dd80c3f30d9ce569d2787", "03-research/phase-2221-nonorthogonal-anchors/experiments/control.txt"),
    "03-research/phase-2220-charge-quota/checks/control.py": ("2c0b97081602b504bd1db31113ba1786ab13c10ee292eeaea797269fb3692bfc", "03-research/phase-2220-charge-quota/experiments/control.txt"),
    "03-research/phase-2219-coherent-reset/checks/control.py": ("a31e333cf0a9bd0b66e36df2f83e0cedc1af8803fbcbfb5546abb6d1627c94cd", "03-research/phase-2219-coherent-reset/experiments/control.txt"),
    "03-research/phase-2218-segmented-memory/checks/control.py": ("739ba083fffd949937995ecc8ee577691846b6905feefb67ecca1e3fef6362f3", "03-research/phase-2218-segmented-memory/experiments/control.txt"),
    "03-research/phase-2217-boundary-tags/checks/control.py": ("9542e87fb63955366851a41d935390c4e3d48f922e44ffce45b0c3f3436eda86", "03-research/phase-2217-boundary-tags/experiments/control.txt"),
    "03-research/phase-2216-memory-pressure/checks/control.py": ("e27b9063c6613a920041e83cc9ef51ce521cbc2c6c06c7459ed36723ca779b65", "03-research/phase-2216-memory-pressure/experiments/control.txt"),
    "03-research/phase-2215-coherent-selection/checks/control.py": ("22d37fc958b7deedfb0b79986c6e87e3c3273442a6b9002a33ed4d28406cfb4e", "03-research/phase-2215-coherent-selection/experiments/control.txt"),
    "03-research/phase-2214-loss-access/checks/control.py": ("f8a8c04b3c70d9fc7c52eeb6c8d43f8d38f63dcc50d6325755874d50e2acbfa2", "03-research/phase-2214-loss-access/experiments/control.txt"),
    "03-research/phase-2213-unmonitored-readout/checks/control.py": ("48afab500b19162c5d4f4c871173ebbf449a6fd7d3c61a41862ee86a9de9b8a3", "03-research/phase-2213-unmonitored-readout/experiments/control.txt"),
    "03-research/phase-2212-live-strata/checks/control.py": ("6736a135bb3773dbab559ece9b2529fe1a1db4a748aac15d16c936f4c34153d2", "03-research/phase-2212-live-strata/experiments/control.txt"),
    "03-research/phase-2211-calibration-leakage/checks/control.py": ("026fec27e39d06935fb5f29631ffd99bc6489de1f1a7646bc4c4a46102d07448", "03-research/phase-2211-calibration-leakage/experiments/control.txt"),
    "03-research/phase-2210-local-equalizer/checks/control.py": ("d2ec3902f33614d7fa1137d55afb272b58606942339e7834902953904559bd84", "03-research/phase-2210-local-equalizer/experiments/control.txt"),
    "03-research/phase-2209-mode-equalization/checks/control.py": ("524311606890867896793c0ec5d19077a90bdc366fd52a633d0f004d899d29d7", "03-research/phase-2209-mode-equalization/experiments/control.txt"),
    "03-research/phase-2208-role-tags/checks/control.py": ("cec0ff15f5b18c46640e76a8aeb6ca10f908b4491405f1b4740fe4cbeb347266", "03-research/phase-2208-role-tags/experiments/control.txt"),
    "03-research/phase-2207-blind-windows/checks/control.py": ("51d867033d12262fa5aec16c167d91135a6308f2415f8d1b31579e410d1e4889", "03-research/phase-2207-blind-windows/experiments/control.txt"),
    "03-research/phase-2206-lane-pooling/checks/control.py": ("e1cbcc2cee4a785f966e9690850aaae93bc89cae033f615a9dda9ed83d8ccf79", "03-research/phase-2206-lane-pooling/experiments/control.txt"),
    "03-research/phase-2205-differential-votes/checks/control.py": ("238d0261630e029dc28d7d09f61ae4c7c5769c1806805e6563a12ca910721284", "03-research/phase-2205-differential-votes/experiments/control.txt"),
    "03-research/phase-2204-shared-polarity/checks/control.py": ("c64df35d841d3d603a3aa56e1d1575fd7938bb5fb6f326e644a9fb7e4da98633", "03-research/phase-2204-shared-polarity/experiments/control.txt"),
    "03-research/phase-2203-batched-readout/checks/control.py": ("c1dd795abc267e92fb6513d5f98c3d759f383510057518f9d6a22d2149497470", "03-research/phase-2203-batched-readout/experiments/control.txt"),
    "03-research/phase-2202-sequential-budget/checks/control.py": ("dd68afcda02b31736f93c958dc49d2e6badbb7423a99c946a3016a660e451b0d", "03-research/phase-2202-sequential-budget/experiments/control.txt"),
    "03-research/phase-2201-raw-signs/checks/control.py": ("4317ca346da5e540980c0fa573f52e8b81b7615bc668c34b00a0e5751220922d", "03-research/phase-2201-raw-signs/experiments/control.txt"),
    "03-research/phase-2200-noisy-parity/checks/control.py": ("73e095670c64a4e7abadfd873544fd5ae06d3d212a28e746d8f9e4c88552e17c", "03-research/phase-2200-noisy-parity/experiments/control.txt"),
    "03-research/phase-2199-internal-standards/checks/control.py": ("7bb4d0c251a9cbf343fd265b95c031c6526071a69e7ab9e7579efa8a28a1636e", "03-research/phase-2199-internal-standards/experiments/control.txt"),
    "03-research/phase-2198-unknown-support/checks/control.py": ("70ff5507c72020399ad490ec25f70165b6dad356f8eb167ee2fb1af45571c754", "03-research/phase-2198-unknown-support/experiments/control.txt"),
    "03-research/phase-2197-storage-clock/checks/control.py": ("6b26028644d20e8576dc1fb904edf6c00cf7e5c3c747d28529145b84c079733f", "03-research/phase-2197-storage-clock/experiments/control.txt"),
    "03-research/phase-2196-rail-errors/checks/control.py": ("43825143b5f0073e2b7a7e7c7d4452630416b1c2cec597765e7fd04669ceb693", "03-research/phase-2196-rail-errors/experiments/control.txt"),
    "03-research/phase-2195-staggered-gain/checks/control.py": ("b04c1dd45973870ee22fa0d35ed40fea0d459084c9bf6a3b67a04b4bc5822c94", "03-research/phase-2195-staggered-gain/experiments/control.txt"),
    "03-research/phase-2194-thermal-write/checks/control.py": ("ea8fd1feba62dd468c2cad7e336c3da0ced56331657f3b056fa1dc82e45285f2", "03-research/phase-2194-thermal-write/experiments/control.txt"),
    "03-research/phase-2193-decaying-write/checks/control.py": ("3e7dcfca2d5dd8d100bdb3f9123a11b32b8f1c16dd97c3e3fbe80df988e4b94c", "03-research/phase-2193-decaying-write/experiments/control.txt"),
    "03-research/phase-2192-local-number/checks/control.py": ("2d42222b1f194547a740ae98d696e97a615cc104f48c76835a22768b3c21052e", "03-research/phase-2192-local-number/experiments/control.txt"),
    "03-research/phase-2191-heralded-write/checks/control.py": ("6227177e4b28d8921f4cdc6b2efbf1060f9ab119f96d30798abe6108bf556cae", "03-research/phase-2191-heralded-write/experiments/control.txt"),
    "03-research/phase-2190-complementary-rails/checks/control.py": ("9430cfda1727eb6bc4b2c97092bc0f3cd818b82d468a58946bfda027066ca9e8", "03-research/phase-2190-complementary-rails/experiments/control.txt"),
    "03-research/phase-2189-dependent-paths/checks/control.py": ("63bc1ee99b6a2c49c5a0685564a72803a53c2b895aa7c3a6eeaed1d219e76eb8", "03-research/phase-2189-dependent-paths/experiments/control.txt"),
    "03-research/phase-2188-independent-path/checks/control.py": ("87a69863de1f46f4eeb092e212857866e3d07b94ea8b5300ec15cb0a424917d9", "03-research/phase-2188-independent-path/experiments/control.txt"),
    "03-research/phase-2187-blind-gates/checks/control.py": ("4d78cd6c99c40af6051c16270ce4ed26ec08bb96828f5834083864ba61cbf444", "03-research/phase-2187-blind-gates/experiments/control.txt"),
    "03-research/phase-2186-redundant-flags/checks/control.py": ("fbfbec3055a4c579f0432b6832477439afb0ee83412b756932638b6ad4fd1aa2", "03-research/phase-2186-redundant-flags/experiments/control.txt"),
    "03-research/phase-2185-rotation-chords/checks/control.py": ("4e757d7b5f29391eec71ddb11e086de82f599ff0402ffdf89bbab290a6246c60", "03-research/phase-2185-rotation-chords/experiments/control.txt"),
    "03-research/phase-2184-orbital-orbit/checks/control.py": ("b4822867fdb386740e15298301f315aed34b35174cef3a1b160174cff33681d7", "03-research/phase-2184-orbital-orbit/experiments/control.txt"),
    "03-research/phase-2183-click-extrapolation/checks/control.py": ("166c2e5059d4e50d7a2a126e69e6cc865b7bbf243bf608e7e9b12afca4e64ce2", "03-research/phase-2183-click-extrapolation/experiments/control.txt"),
    "03-research/phase-2182-joint-audit/checks/control.py": ("055c35adb49639080b6a7054fc931e35323c768dde516711c4f4555e47b5f49f", "03-research/phase-2182-joint-audit/experiments/control.txt"),
    "03-research/phase-2181-lossy-audit/checks/control.py": ("a692f9c35230b0d1ba46cf99af907053327daa0164b7b7ba848ae1bb608207d0", "03-research/phase-2181-lossy-audit/experiments/control.txt"),
    "03-research/phase-2180-source-audit/checks/control.py": ("5885ce97072d13e01d14170b492a7ff2721a323463baca5d51498e0e0cc2c804", "03-research/phase-2180-source-audit/experiments/control.txt"),
    "03-research/phase-2179-singlet-feedback/checks/control.py": ("22164f30ff03e1e900184986370c9a66a15e33cd7499018cf33a8ccb4e7dbd44", "03-research/phase-2179-singlet-feedback/experiments/control.txt"),
    "03-research/phase-2178-adaptive-readout/checks/control.py": ("13bce78686f6382d20fef7b649584f72417056505b6cdcc63911e70e9918694d", "03-research/phase-2178-adaptive-readout/experiments/control.txt"),
    "03-research/phase-2177-loss-converse/checks/control.py": ("175c13fae76d9b17bfd7c09c30896faeafca7d82a02c7546e7e3b350a148d58e", "03-research/phase-2177-loss-converse/experiments/control.txt"),
    "03-research/phase-2176-polar-contrast/checks/control.py": ("61d9c43a9130c76577f61021315adf3b9a6a3a150a5316e9efb2166dd416f67c", "03-research/phase-2176-polar-contrast/experiments/control.txt"),
    "03-research/phase-2175-phase-cost/checks/control.py": ("12744160a1089f62f3fcdf93171983f8a2d13775695f192d558a1388f9526ccb", "03-research/phase-2175-phase-cost/experiments/control.txt"),
    "03-research/phase-2174-coincidence-inverse/checks/control.py": ("eb2fd9161c2089aa0fd5b0954b438f9783e24bd548cc77cb406b9301f73f158b", "03-research/phase-2174-coincidence-inverse/experiments/control.txt"),
    "03-research/phase-2173-random-routing/checks/control.py": ("f99fb6de9fd155949783c8107380295f7f3bb426b5286db86aa7980f8c31e2f4", "03-research/phase-2173-random-routing/experiments/control.txt"),
    "03-research/phase-2172-exchange-symmetry/checks/control.py": ("3669f38abdde405ac9a0c6d3876b552448d7e3672550e7e4d36f226b7f8ba0ee", "03-research/phase-2172-exchange-symmetry/experiments/control.txt"),
    "03-research/phase-2171-coupled-gap/checks/control.py": ("0be8f849f910094099b29d86919893292a9e6e87fe3c08ed313c25b0c1848ba5", "03-research/phase-2171-coupled-gap/experiments/control.txt"),
    "03-research/phase-2170-matrix-converse/checks/control.py": ("a3b2cde8c9ca6d812417b37afddd5cd0f28f43016b77dd0bf329fffb03aa5721", "03-research/phase-2170-matrix-converse/experiments/control.txt"),
    "03-research/phase-2169-free-tensors/checks/control.py": ("a26007e8f9761524ae94e87cc45c537b0b480ea1f86b83a2a2396d7bf0628f4a", "03-research/phase-2169-free-tensors/experiments/control.txt"),
    "03-research/phase-2168-separable-gap/checks/control.py": ("c0574980d3d15c2387cceddddad52920123439b547ccf0e67d1147ff4128b88a", "03-research/phase-2168-separable-gap/experiments/control.txt"),
    "03-research/phase-2167-exchange-standard/checks/control.py": ("5a447bfe6617038cda8c739beab4ed57db8288c2527131a74424730eafe03ca0", "03-research/phase-2167-exchange-standard/experiments/control.txt"),
    "03-research/phase-2166-paid-phase/checks/control.py": ("6d2f0c8f98ed7510eba946995f53ed456a491df03a29796eec4da585aa5d9405", "03-research/phase-2166-paid-phase/experiments/control.txt"),
    "03-research/phase-2165-additive-flags/checks/control.py": ("faab4794b001db710cf3ac4d626ae898dd0338b8ac635b29c33e923f7ccf055b", "03-research/phase-2165-additive-flags/experiments/control.txt"),
    "03-research/phase-2164-forced-bypass/checks/control.py": ("fa3afaa6a7dc8729a9def697f3a866100e6ed53da68ece8912c647e6ffe2536e", "03-research/phase-2164-forced-bypass/experiments/control.txt"),
    "03-research/phase-2163-silent-frames/checks/control.py": ("3edcfc0ab2d88abb864ad956d3736b51f5d1ec89abc994dde6a7f05fc0351056", "03-research/phase-2163-silent-frames/experiments/control.txt"),
    "03-research/phase-2162-hidden-motion/checks/control.py": ("971ac957303684f7d6a50d3d2b9aaf672e490c4a44a41c45b876ef6cd59708ad", "03-research/phase-2162-hidden-motion/experiments/control.txt"),
    "03-research/phase-2161-tracked-banks/checks/control.py": ("6f492818620a709408fc6394424b1fecf79f30030af851802e1bdaf6f8f02cb8", "03-research/phase-2161-tracked-banks/experiments/control.txt"),
    "03-research/phase-2160-direct-banks/checks/control.py": ("d47400cda81a2e391947e80ce00ec2b453dc50c9836fdb032752049528906b14", "03-research/phase-2160-direct-banks/experiments/control.txt"),
    "03-research/phase-2159-paid-gain/checks/control.py": ("7554ab29c7ed526ed5b2e9416c32b3231af7e15fd63ed04fa5a04c7d56c2de81", "03-research/phase-2159-paid-gain/experiments/control.txt"),
    "03-research/phase-2158-positive-loops/checks/control.py": ("3c5b4bd3d1c85ba1451dd578c181bbc03a953a334c2d1438268c6dbcf823dd21", "03-research/phase-2158-positive-loops/experiments/control.txt"),
    "03-research/phase-2157-complementary-turns/checks/control.py": ("c2baffbafe8fb73632ab652991819681965985cca8b6d272637f0399c6115dae", "03-research/phase-2157-complementary-turns/experiments/control.txt"),
    "03-research/phase-2156-rotation-shield/checks/control.py": ("71e9addeb7b59be55ca1f887d434b9b83e37802a90943348d62e3523246e4b27", "03-research/phase-2156-rotation-shield/experiments/control.txt"),
    "03-research/phase-2155-terminal-tetrahedron/checks/control.py": ("e13745e61e6e98b725d67899f0917ab543861ea4298ff4d982aa24a52b2e779a", "03-research/phase-2155-terminal-tetrahedron/experiments/control.txt"),
    "03-research/phase-2154-shared-offset/checks/control.py": ("ba93fa08f399297802586e6cfe4f6881767506f4f43b3924c903cbf2ee9eb0f2", "03-research/phase-2154-shared-offset/experiments/control.txt"),
    "03-research/phase-2153-phase-flag/checks/control.py": ("46046c0f73fad8b90807b1b6adcf9a25daa9f16a4a57d718d90f2595ed5f03d4", "03-research/phase-2153-phase-flag/experiments/control.txt"),
    "03-research/phase-2152-sphere-transfer/checks/control.py": ("0e6b46ce450c47bf4285b39f5b36d84a6f99ca8c3d801fed3a87254e685cfb66", "03-research/phase-2152-sphere-transfer/experiments/control.txt"),
    "03-research/phase-2151-memory-match/checks/control.py": ("3be665445538a2a26494feeb2dead7de789a4f3a95ef311df16e80a20cd8e03a", "03-research/phase-2151-memory-match/experiments/control.txt"),
    "03-research/phase-2150-adaptive-envelope/checks/control.py": ("3bfe82c35b4cb5670e2005c5ef15cbaa540193e0b5d4c57abd5cd6591ed3cada", "03-research/phase-2150-adaptive-envelope/experiments/control.txt"),
    "03-research/phase-2149-weak-ceiling/checks/control.py": ("d4fc76be29d3fb6dec8eb91393746a6179b9592e470c5c723cdf679154b33f74", "03-research/phase-2149-weak-ceiling/experiments/control.txt"),
    "03-research/phase-2148-priced-kick/checks/control.py": ("8a924f8b1cba563753ff661e98e26bd87df91ac4a5ecf083dc892bd097a55bcd", "03-research/phase-2148-priced-kick/experiments/control.txt"),
    "03-research/phase-2147-spectral-width/checks/control.py": ("e210db6fde71f05fd41debbb29ffaee4802f99c264e40dcd31d7cd4b4734ae28", "03-research/phase-2147-spectral-width/experiments/control.txt"),
    "03-research/phase-2146-cubic-residual/checks/control.py": ("6aa7a156acc08cd2cd7cbfc9d1ca791a5c8712f2fa626b6b0bdf2177108e3629", "03-research/phase-2146-cubic-residual/experiments/control.txt"),
    "03-research/phase-2145-radial-control/checks/control.py": ("5b1aa04aabda4acd06faf22a965c34b642bab1e40604c13dc0e700ca811a28e4", "03-research/phase-2145-radial-control/experiments/control.txt"),
    "03-research/phase-2144-coherent-kick/checks/control.py": ("bc1f0f6ecaaab021e50c6cc535c6ef615ff177e7bdf14d909cda553462f8eee7", "03-research/phase-2144-coherent-kick/experiments/control.txt"),
    "03-research/phase-2143-weak-envelope/checks/control.py": ("1eee14958badbca7660e44ed6b72e63e120c96baaef394e97f6172f6bfa58a19", "03-research/phase-2143-weak-envelope/experiments/control.txt"),
    "03-research/phase-2142-lifted-record/checks/control.py": ("137071d6d5f33dfc62339857e56a6dcd7cf0b748df21436fe79e5081677b238e", "03-research/phase-2142-lifted-record/experiments/control.txt"),
    "03-research/phase-2141-paid-pilot/checks/control.py": ("3308aa5b5f669672eaf67acb255f242ec94b521c70090e52fe50e4f2be676db3", "03-research/phase-2141-paid-pilot/experiments/control.txt"),
    "03-research/phase-2140-split-price/checks/control.py": ("bb4576039636a5cc01ab199a37fa8086d4ecd10f2f2e0d020624cdc04f1a93cd", "03-research/phase-2140-split-price/experiments/control.txt"),
    "03-research/phase-2139-commuting-symbols/checks/control.py": ("cb4be86928b7ed107164b58a4adffd8dcca8ea1136b8e02e508e592e61be96e7", "03-research/phase-2139-commuting-symbols/experiments/control.txt"),
    "03-research/phase-2138-orbit-readout/checks/control.py": ("9fd4e367e9508e742ce4a7bd7cec8f14e1955a7ff738bd6639db29176c3b84c8", "03-research/phase-2138-orbit-readout/experiments/control.txt"),
    "03-research/phase-2137-responsive-curvature/checks/control.py": ("d71f523c0fc63401e6cd13fd1824e0d95a84aeef8c68de6720a7747b581c6810", "03-research/phase-2137-responsive-curvature/experiments/control.txt"),
    "03-research/phase-2136-shared-saturation/checks/control.py": ("77b1bc93e0a81ae9a5bc5ee121a06a1b1c0b007e8994743c0bc0f2fd6459259d", "03-research/phase-2136-shared-saturation/experiments/control.txt"),
    "03-research/phase-2135-curvature-floor/checks/control.py": ("38da21c425a6f38d4998a2f66f1b370d0607df9a662515509a3e9d8a534d1551", "03-research/phase-2135-curvature-floor/experiments/control.txt"),
    "03-research/phase-2134-radial-equalizer/checks/control.py": ("287f694167ff33a366aa32908180c754957c23ed3e05095cce9f9b0132eccc23", "03-research/phase-2134-radial-equalizer/experiments/control.txt"),
    "03-research/phase-2133-tail-tilt/checks/control.py": ("58df42f61cc290b2d31c12baf4f7586360224b88939c8a6d7299b9fd713c01fb", "03-research/phase-2133-tail-tilt/experiments/control.txt"),
    "03-research/phase-2132-boundary-exclusion/checks/control.py": ("bbff0eb674f321263b544ce6e2d5f78bc1d72af85f6641390e38c5e627d52606", "03-research/phase-2132-boundary-exclusion/experiments/control.txt"),
    "03-research/phase-2131-projection-transform/checks/control.py": ("d2271924225fbc1cbf957d0bbe95f7e2fdd277a3240fedfc747a3ec4d8d3630b", "03-research/phase-2131-projection-transform/experiments/control.txt"),
    "03-research/phase-2130-projected-replacement/checks/control.py": ("2590f2f8d4a76f4f37973d815c60f7dd93110a605a984bdd031eba706b69a2a2", "03-research/phase-2130-projected-replacement/experiments/control.txt"),
    "03-research/phase-2129-record-replacement/checks/control.py": ("bfa7300a7ab3e6f80befabf20a145c87cd6e4e88c85d0db15da30d392c7aea55", "03-research/phase-2129-record-replacement/experiments/control.txt"),
    "03-research/phase-2128-finite-risk/checks/control.py": ("f9e2adb51c0b467f6bf5aebec05d5a0e8139c507a07f375aeda9581268d61df0", "03-research/phase-2128-finite-risk/experiments/control.txt"),
    "03-research/phase-2127-unknown-bath/checks/control.py": ("63bb8c29b3d1607c1245349a1de03e3573b89642e8f79ccf8e54ca8fc203e7e5", "03-research/phase-2127-unknown-bath/experiments/control.txt"),
    "03-research/phase-2126-joint-minimax/checks/control.py": ("9a95f79cd7d52e2ba20ac123d8c34ea94607926f3aa7d280e8189396710c2985", "03-research/phase-2126-joint-minimax/experiments/control.txt"),
    "03-research/phase-2125-orientation-risk/checks/control.py": ("f9b19d528068258a9e2b513cd171703be5027c4a71b761860aaf8664505d637c", "03-research/phase-2125-orientation-risk/experiments/control.txt"),
    "03-research/phase-2124-response-price/checks/control.py": ("a22c37bdc632fb4c35136172e5bfab390c7791f45378b4604e33a1a3b385aa7f", "03-research/phase-2124-response-price/experiments/control.txt"),
    "03-research/phase-2123-tag-covariance/checks/control.py": ("c53340305b34f27e1249add8a7e0d739ef7f1a2e2ea4057ebca6455ef4402b0e", "03-research/phase-2123-tag-covariance/experiments/control.txt"),
    "03-research/phase-2122-dark-record/checks/control.py": ("e35e53e4e55a4279c63c0f9651afe72572560f2f8012645286229ca22288870e", "03-research/phase-2122-dark-record/experiments/control.txt"),
    "03-research/phase-2121-blind-batches/checks/control.py": ("c43b806cd144f7af5c4633b40aa6196fa7ae667cef036eb4eb09be792dbfda5f", "03-research/phase-2121-blind-batches/experiments/control.txt"),
    "03-research/phase-2120-blind-fusion/checks/control.py": ("3ac7373ac10a2980149251d5cdef679fbb1ec10cf84f399ef601d187176c2a4e", "03-research/phase-2120-blind-fusion/experiments/control.txt"),
    "03-research/phase-2119-blind-tangent/checks/control.py": ("fa43049c30507e13e8f5951f106f5039de78744f16efe162c8938f3124cb67a0", "03-research/phase-2119-blind-tangent/experiments/control.txt"),
    "03-research/phase-2118-charge-harmonic/checks/control.py": ("4308724bc0c85efc442dc3db215122a4a7434129e6786e4cea20e5cccca7f08b", "03-research/phase-2118-charge-harmonic/experiments/control.txt"),
    "03-research/phase-2117-split-gains/checks/control.py": ("f14af768a8297b99fe1d06f58f2e15af78d2a293531dda68fe96cb8f5d35e731", "03-research/phase-2117-split-gains/experiments/control.txt"),
    "03-research/phase-2116-common-gain/checks/control.py": ("0950f39292bdd3d31dffe3c145f1e0802c5a9049748f5d75fa2d4e5d221440aa", "03-research/phase-2116-common-gain/experiments/control.txt"),
    "03-research/phase-2115-paired-drift/checks/control.py": ("4ebd9af8c61b9a0f9977a627e20b5eaab114710f1ea14e2df8e6beb315278628", "03-research/phase-2115-paired-drift/experiments/control.txt"),
    "03-research/phase-2114-local-readout/checks/control.py": ("7a32008b77c5e275b8545cf450cdeaecab7803679a04acaa251bdca994231690", "03-research/phase-2114-local-readout/experiments/control.txt"),
    "03-research/phase-2113-charge-switch/checks/control.py": ("128f907763d4bf95e84fff405e0827affb7c8e48f8587f7bae853e5c5724d8cc", "03-research/phase-2113-charge-switch/experiments/control.txt"),
    "03-research/phase-2112-short-batches/checks/control.py": ("aaefd58403fa485f77a112a1eb578eb688d471cbaa9e873c5d6d9394f469b575", "03-research/phase-2112-short-batches/experiments/control.txt"),
    "03-research/phase-2111-fourier-registers/checks/control.py": ("fe2c91eb1c36755967c8379892f5652f7e08adac120530b1d2e952d0d3bdcc21", "03-research/phase-2111-fourier-registers/experiments/control.txt"),
    "03-research/phase-2110-endpoint-risk/checks/control.py": ("95bb6fb20054b3d0d16fa1b183ba8574b3c59dd04fa9bdf3d49e5503107362ae", "03-research/phase-2110-endpoint-risk/experiments/control.txt"),
    "03-research/phase-2109-fixed-scores/checks/control.py": ("22ed31b5bc61e5ac72e38fe27a9da427c65cbdbf92003e9e8cd1b4a447b01f22", "03-research/phase-2109-fixed-scores/experiments/control.txt"),
    "03-research/phase-2108-radial-bias/checks/control.py": ("3ce5b25a37ffb00fad5a81d6c021b740deeafa8d127359a55ac2bf2014266889", "03-research/phase-2108-radial-bias/experiments/control.txt"),
    "03-research/phase-2107-risk-obstruction/checks/control.py": ("55e6ed822c52e923dabce73df768fd480460dc31fee019d5a07f8fab6028f0e8", "03-research/phase-2107-risk-obstruction/experiments/control.txt"),
    "03-research/phase-2106-streaming-scores/checks/control.py": ("62500f3228e8e918053c1d032f25cbd4085ef736f652fcc5ff0f50ebcbe4904b", "03-research/phase-2106-streaming-scores/experiments/control.txt"),
    "03-research/phase-2105-collective-scores/checks/control.py": ("aea344c3adba96077ceb705bf4f3d60d44387e762e4976ce03c41b40117d7caa", "03-research/phase-2105-collective-scores/experiments/control.txt"),
    "03-research/phase-2104-output-mixing/checks/control.py": ("49ecdf8386a3c42446c8b9ef76d97ae2967615cbddf794da6c483a9c115d89b8", "03-research/phase-2104-output-mixing/experiments/control.txt"),
    "03-research/phase-2103-triple-information/checks/control.py": ("8ac6db8da1429b319f43263c0385a7dd0e124936dd8dc546ae5e8f105608c85f", "03-research/phase-2103-triple-information/experiments/control.txt"),
    "03-research/phase-2102-rotated-loader/checks/control.py": ("990d5b0db136390fccab0572343ac6e60d5589127130d7b19862c02fa3a3580a", "03-research/phase-2102-rotated-loader/experiments/control.txt"),
    "03-research/phase-2101-state-budget/checks/control.py": ("edabfa04519a960b99a34e27df868a0c75a1451d5d726acb54606c07952e3139", "03-research/phase-2101-state-budget/experiments/control.txt"),
    "03-research/phase-2100-priced-filters/checks/control.py": ("a131797bb3711ac04a91a37ec3726c3edc62f70c17434b0b6f8470d1da7f0577", "03-research/phase-2100-priced-filters/experiments/control.txt"),
    "03-research/phase-2099-chiral-return/checks/control.py": ("c896d8460e80ee7636383863a43063586add1c53e17fc834864cb132d278984a", "03-research/phase-2099-chiral-return/experiments/control.txt"),
    "03-research/phase-2098-coherent-collision/checks/control.py": ("c43b75fcfed9f42f1c3a0380ddbb11435e76682bfbeaa5acb1b31152d10e1206", "03-research/phase-2098-coherent-collision/experiments/control.txt"),
    "03-research/phase-2097-connected-reference/checks/control.py": ("9fd25cc90789ffab49832a5cd82864da79a7081653155dbe1e0e9a42c144cf98", "03-research/phase-2097-connected-reference/experiments/control.txt"),
    "03-research/phase-2096-thermal-reference/checks/control.py": ("5ecb9c9e669510d5d11fd95c140a697e2a3840c70bb64503a219ec2b7def0bf0", "03-research/phase-2096-thermal-reference/experiments/control.txt"),
    "03-research/phase-2095-thermal-anchor/checks/control.py": ("2ced5910cf08ba2f44d3afa2763ba6f1f4185a18fb64680dd80ea04e1afeae95", "03-research/phase-2095-thermal-anchor/experiments/control.txt"),
    "03-research/phase-2094-anchor-tomography/checks/control.py": ("314215c48808a28769e9d46dd43106f7eca889ce4d2ba38211cfa23e87c096a3", "03-research/phase-2094-anchor-tomography/experiments/control.txt"),
    "03-research/phase-2093-shared-gains/checks/control.py": ("2e07d6d6c4f5e8c7fccb8226c24f4e09895ebcda0c9f1a73678b2fc7d4ecde42", "03-research/phase-2093-shared-gains/experiments/control.txt"),
    "03-research/phase-2092-random-rails/checks/control.py": ("13002151587881b0971bfa2655bbe9544652d2dcd7cabf94223c85149e5c5e64", "03-research/phase-2092-random-rails/experiments/control.txt"),
    "03-research/phase-2091-charge-echo/checks/control.py": ("9083201d88d5e80a1cada8fed424821d312d8f5542a48ef2cb3bd8f5bdb99b95", "03-research/phase-2091-charge-echo/experiments/control.txt"),
    "03-research/phase-2090-drift-geometry/checks/control.py": ("3efd46be350a831239516b0ef5e5fc025028a46db5057fe9e7c1d3924303c3c4", "03-research/phase-2090-drift-geometry/experiments/control.txt"),
    "03-research/phase-2089-local-phase-pilots/checks/control.py": ("6da16649bd4f8f993b72a89a26263c57ccde96ca9b97d0a384e72459d49a6f23", "03-research/phase-2089-local-phase-pilots/experiments/control.txt"),
    "03-research/phase-2088-pilot-triangle/checks/control.py": ("cbce945266e5fccf412bd6a71e983835ea398e54a41665a2b7f42380aca3d50e", "03-research/phase-2088-pilot-triangle/experiments/control.txt"),
    "03-research/phase-2087-vacancy-endpoints/checks/control.py": ("0b70899b4f1f3e15c560587f1e846a89d978ecb3fb9a39e8d1c89ca33fbcf167", "03-research/phase-2087-vacancy-endpoints/experiments/control.txt"),
    "03-research/phase-2086-driven-vacancy/checks/control.py": ("2f1598367c40e5f52db6882c8f2588bd02a9da6801b3637e8f0c75f3242c94f0", "03-research/phase-2086-driven-vacancy/experiments/control.txt"),
    "03-research/phase-2085-vacancy-code/checks/control.py": ("d54ced59b8e0f7d944f6058480443fba7f3b293f4d33febd8218829d3489a6fa", "03-research/phase-2085-vacancy-code/experiments/control.txt"),
    "03-research/phase-2084-charge-memory/checks/control.py": ("d66d8e3452f936d9d355d1acb901daca4053d72539d8deeb871e8506f392935c", "03-research/phase-2084-charge-memory/experiments/control.txt"),
    "03-research/phase-2083-dense-reads/checks/control.py": ("a5b82ebc88ce933eda09850720a1edda6ceed1a84facbc8ca1f7dbc2ecd3a997", "03-research/phase-2083-dense-reads/experiments/control.txt"),
    "03-research/phase-2082-thermal-reads/checks/control.py": ("3efad5147968141d357d92d4d358656dadf8ed6ba5cb215f3e777e6c0ccf4171", "03-research/phase-2082-thermal-reads/experiments/control.txt"),
    "03-research/phase-2081-sequential-sea/checks/control.py": ("4e21b4eaafc75661557d2de5c40ad25b49e4cbd6883d0f60b82ac1ccfbc06d37", "03-research/phase-2081-sequential-sea/experiments/control.txt"),
    "03-research/phase-2080-capture-lifetime/checks/control.py": ("e11ba0fda3c9ab446691516fb17a202af4586d4ab735cc47628f87c7f9a62108", "03-research/phase-2080-capture-lifetime/experiments/control.txt"),
    "03-research/phase-2079-aperture-threshold/checks/control.py": ("4ed1f80e112c0cfd88058a94b9fd83aaa855ca18cf3294f757954096adf3a219", "03-research/phase-2079-aperture-threshold/experiments/control.txt"),
    "03-research/phase-2078-fast-arrivals/checks/control.py": ("d654ef4b2f839a4b9c9719b53bb2a9e7988df2713b7ba7ad16cd65481a72c258", "03-research/phase-2078-fast-arrivals/experiments/control.txt"),
    "03-research/phase-2077-arrival-envelope/checks/control.py": ("93c948b1488c85678bb2621c2f5f4a40912295b8f2f9651488305dacde817bee", "03-research/phase-2077-arrival-envelope/experiments/control.txt"),
    "03-research/phase-2076-one-excess/checks/control.py": ("623edcf04ac3db024216fc8e199c867d958f95d01880f92a307899e57da373b6", "03-research/phase-2076-one-excess/experiments/control.txt"),
    "03-research/phase-2075-plane-defect/checks/control.py": ("4ad465ac7eda61592e0967dc88e7b69d5a4cd3899c3a04591ecd48ec9b910d27", "03-research/phase-2075-plane-defect/experiments/control.txt"),
    "03-research/phase-2074-real-routing/checks/control.py": ("9da5181ebc081c916b4506d59826833e6dca0191a9abe7d8768214a7f4b9b7fc", "03-research/phase-2074-real-routing/experiments/control.txt"),
    "03-research/phase-2073-balanced-contact/checks/control.py": ("d0d26dcfe90c2c996d31979f3d869d8feefcdd13a8f7b2a7c551365c7b08baea", "03-research/phase-2073-balanced-contact/experiments/control.txt"),
    "03-research/phase-2072-thermal-contact/checks/control.py": ("95771a1cccb86e2fa941e42c8a88419a283e8c28bbcb46e28ca2068dfcde7e37", "03-research/phase-2072-thermal-contact/experiments/control.txt"),
    "03-research/phase-2071-parity-preview/checks/control.py": ("c969db2312fb700bf2a50c3e899ee28ed39a25de2112b73e579d39c17fcbe721", "03-research/phase-2071-parity-preview/experiments/control.txt"),
    "03-research/phase-2070-adaptive-access/checks/control.py": ("a3c6eb764892d1214057453965ec4ff8d86496c9151d4893a64e682292bbc83f", "03-research/phase-2070-adaptive-access/experiments/control.txt"),
    "03-research/phase-2069-prior-path/checks/control.py": ("4897f9eb730cf5d4c33ceca1a02598179f1d3207cc2b8c59576ff466419be645", "03-research/phase-2069-prior-path/experiments/control.txt"),
    "03-research/phase-2068-angle-risk/checks/control.py": ("47da457339e147b5be4908869fa13d5a4bf572f1b07ff7f26306de11ad2d3fa5", "03-research/phase-2068-angle-risk/experiments/control.txt"),
    "03-research/phase-2067-sign-drift/checks/control.py": ("d8206ed9092f6126b0c5dd4a05d285fb90ebdaf3c35b9a607d455614db4ab7cb", "03-research/phase-2067-sign-drift/experiments/control.txt"),
    "03-research/phase-2066-sign-calibration/checks/control.py": ("26d692c00f1eea28f8fdd02b8867936369595adfb8dd0d520d50dfd278c62811", "03-research/phase-2066-sign-calibration/experiments/control.txt"),
    "03-research/phase-2065-feedback-time/checks/control.py": ("7330258235997f24c822388dd4bcdab16baed900ec867473d45018d4ff961241", "03-research/phase-2065-feedback-time/experiments/control.txt"),
    "03-research/phase-2064-score-messages/checks/control.py": ("faf95a21ac72b8a83e23bab31bcb5e5eb0208cca4fd1f6c27c763b7a54c8a1d7", "03-research/phase-2064-score-messages/experiments/control.txt"),
    "03-research/phase-2063-diffuse-tail/checks/control.py": ("b48f1a2f9d3c24d6e2171121326b4b852bd011654426bbb458fc1cc477a6776a", "03-research/phase-2063-diffuse-tail/experiments/control.txt"),
    "03-research/phase-2062-clock-cluster/checks/control.py": ("1b906a8afd6be756bd03e4ab2caffd085751244727c3217ba2e18ba1e5002c84", "03-research/phase-2062-clock-cluster/experiments/control.txt"),
    "03-research/phase-2061-delay-lift/checks/control.py": ("8d75bfc9c8d3afee30c1d060f4b2f88ebc47bdbe30a2ea33a08bd6bc8d8e1de6", "03-research/phase-2061-delay-lift/experiments/control.txt"),
    "03-research/phase-2060-weak-port/checks/control.py": ("684d447227289978b4f93f50f77078aa9fad9b7eefd5c8643bf6a0bc7486ec7d", "03-research/phase-2060-weak-port/experiments/control.txt"),
    "03-research/phase-2059-trine-cost/checks/control.py": ("188bc0e2360a8202e1480044a18a523c1e343f4e85f87d08acf8028d16f1cbb2", "03-research/phase-2059-trine-cost/experiments/control.txt"),
    "03-research/phase-2058-score-disks/checks/control.py": ("969e0b65e6814c9a596d73ab24d3e37907456550ff1351ea3c7b0907eaaf2cd7", "03-research/phase-2058-score-disks/experiments/control.txt"),
    "03-research/phase-2057-shared-triples/checks/control.py": ("4b3e5f300a66c27b092a9efd1806eaf409ad9b174062aa7ebe3ab895b1509376", "03-research/phase-2057-shared-triples/experiments/control.txt"),
    "03-research/phase-2056-local-bases/checks/control.py": ("bb6fa4307e9b91b85546f4140c4ac4afbef00d3bf661a0742089f82789d4b8ad", "03-research/phase-2056-local-bases/experiments/control.txt"),
    "03-research/phase-2055-clock-compression/checks/control.py": ("2428d6d79d103b600355f4baa816049bc01b1ee7dcbb9e4e3eecb77177dc18e4", "03-research/phase-2055-clock-compression/experiments/control.txt"),
    "03-research/phase-2054-port-extension/checks/control.py": ("dd0971d8fe15683530be492c8ec57429c7a87a56d9f959e52cc66537fa7cbe9d", "03-research/phase-2054-port-extension/experiments/control.txt"),
    "03-research/phase-2053-matched-budget/checks/control.py": ("cc4e2f0c6d834535f420d6a5b7c235896412a72aeb032f112080ddd23e8727b3", "03-research/phase-2053-matched-budget/experiments/control.txt"),
    "03-research/phase-2052-shared-monitor/checks/control.py": ("674a44f821c7861fdfdc45833a9789f85435d6fa14786e8dbee28911194f42a9", "03-research/phase-2052-shared-monitor/experiments/control.txt"),
    "03-research/phase-2051-paid-coherence/checks/control.py": ("b6ce4a14bf6b656c3274c4d76b3e5fffd216e11d5bbb03cfa08b33a885e1f924", "03-research/phase-2051-paid-coherence/experiments/control.txt"),
    "03-research/phase-2050-memory-drift/checks/control.py": ("a73a542ab30569b42daed408370e54ab96202e95eeed1d17a722a0aa5ad6acb3", "03-research/phase-2050-memory-drift/experiments/control.txt"),
    "03-research/phase-2049-integrated-support/checks/control.py": ("bf182ba25bec895d89b4a8e8cb5c59f26dea622a2d8fc2c84f19806e5a09e067", "03-research/phase-2049-integrated-support/experiments/control.txt"),
    "03-research/phase-2048-global-support/checks/control.py": ("772ffff98c0bb111663c4d91f446355b15b366a47cf84a1998404a17ce72d280", "03-research/phase-2048-global-support/experiments/control.txt"),
    "03-research/phase-2047-shared-quadrature/checks/control.py": ("4d7e7a5d820138ba57b25b093ae669b6ce7695e75361ea9adb5b865f55f5dd72", "03-research/phase-2047-shared-quadrature/experiments/control.txt"),
    "03-research/phase-2046-joint-obstruction/checks/control.py": ("b45bfeea007ee24893d49f0d37c61eee1d97f763224db5f1d4de1a9c01e5fb40", "03-research/phase-2046-joint-obstruction/experiments/control.txt"),
    "03-research/phase-2045-signed-risk/checks/control.py": ("90402f0ee6c84e0e82ad8c554bb220ea7330e307d1a02ba0fe31c999fe146e4d", "03-research/phase-2045-signed-risk/experiments/control.txt"),
    "03-research/phase-2044-bandwidth-compression/checks/control.py": ("6c1087cc7b844ae5705b422229b250a41523f63be9690cac4936f7a3bef510e0", "03-research/phase-2044-bandwidth-compression/experiments/control.txt"),
    "03-research/phase-2043-channel-obstruction/checks/control.py": ("b0d57a845368bda66b76cc57e7e70e1dcaf242b433c6e74c065f3c2a98b8550e", "03-research/phase-2043-channel-obstruction/experiments/control.txt"),
    "03-research/phase-2042-sharp-support/checks/control.py": ("e4b8a8ca3c243052a626f5e2c9404771a1a728920aab1b391261360b81b80d92", "03-research/phase-2042-sharp-support/experiments/control.txt"),
    "03-research/phase-2041-seven-delays/checks/control.py": ("35ab80d7e1a45b3e9a6a86f8edf36601dee1d11dc66926ef7c94dd29919f204a", "03-research/phase-2041-seven-delays/experiments/control.txt"),
    "03-research/phase-2040-coupled-support/checks/control.py": ("f6f62f74e7a728339fbea8f4ca4f218fa94dece04c08fc57d674ed864b01ad02", "03-research/phase-2040-coupled-support/experiments/control.txt"),
    "03-research/phase-2039-parallel-relaxation/checks/control.py": ("1dd03e40e2ac045b8875fde782d4a46e38b5503c43077081c67b6fda57006821", "03-research/phase-2039-parallel-relaxation/experiments/control.txt"),
    "03-research/phase-2038-free-delays/checks/control.py": ("26c80346b79cd5b0e3759c6b336a6b0b73a71b308f036e38936268b5ba982727", "03-research/phase-2038-free-delays/experiments/control.txt"),
    "03-research/phase-2037-free-clocks/checks/control.py": ("4015743418f3eca10855a4d99d693fe21bdc7c9eb16b63fc556850c46c54c45e", "03-research/phase-2037-free-clocks/experiments/control.txt"),
    "03-research/phase-2036-slew-frontier/checks/control.py": ("8cfa38fb86354ebb1f25415c51777e348ebc19cdd8d3084b323145c248cbfd52", "03-research/phase-2036-slew-frontier/experiments/control.txt"),
    "03-research/phase-2035-programmable-risk/checks/control.py": ("e0da8fc097c179582fc8e5648cf663af3c16ebe759b2078f6d6561a676aef5cf", "03-research/phase-2035-programmable-risk/experiments/control.txt"),
    "03-research/phase-2034-staggered-loss/checks/control.py": ("9c0a820cafb7c1437a5c428c9b139fda79373285781e6ce22cd83b196b0a0b9c", "03-research/phase-2034-staggered-loss/experiments/control.txt"),
    "03-research/phase-2033-memory-crossing/checks/control.py": ("4178237ab79db576389475f724e12512c65af14e6f3d3cd6d7bbf77debaad8ef", "03-research/phase-2033-memory-crossing/experiments/control.txt"),
    "03-research/phase-2032-intrinsic-risk/checks/control.py": ("6c8287264983c1dbdac195ec9aa6723790719f45eea60d915473265e97ed301c", "03-research/phase-2032-intrinsic-risk/experiments/control.txt"),
    "03-research/phase-2031-contrast-risk/checks/control.py": ("d10099214cad61115910627f957421684a8f5a15eaaa1f740bc8370dc0b5ee76", "03-research/phase-2031-contrast-risk/experiments/control.txt"),
    "03-research/phase-2030-robust-score/checks/control.py": ("807e88660111c7e7065fa7c768feda849b42e4dc56a84861f65e15857dd88a02", "03-research/phase-2030-robust-score/experiments/control.txt"),
    "03-research/phase-2029-global-separation/checks/control.py": ("82c4411bb3d57a8be5df72377981b40fb23c40d1f8fe7ddc49db431a2495b792", "03-research/phase-2029-global-separation/experiments/control.txt"),
    "03-research/phase-2028-phase-design/checks/control.py": ("d88b7d5a673357744490d13c29988a2c95d4057787a77b0974b43a710629cb3e", "03-research/phase-2028-phase-design/experiments/control.txt"),
    "03-research/phase-2027-calibrated-clocks/checks/control.py": ("4707134c0fe86e0108ce7e878e08f99869c0dca3087bdf224cb69c4a3b5d19de", "03-research/phase-2027-calibrated-clocks/experiments/control.txt"),
    "03-research/phase-2026-span-frontier/checks/control.py": ("686a914099108054855bcf35fd837876b38892f6bfc8a33581ca4fa39cf69359", "03-research/phase-2026-span-frontier/experiments/control.txt"),
    "03-research/phase-2025-two-ports/checks/control.py": ("368e151dbce53cfa2a812f31014cb5948aa66dfe42efacafc5515fa4d937f1db", "03-research/phase-2025-two-ports/experiments/control.txt"),
    "03-research/phase-2024-passive-delay/checks/control.py": ("6c79d0865f92bde9b3396d5cf3aa2f1134714819e59a5e46d9cadd0502a9eedc", "03-research/phase-2024-passive-delay/experiments/control.txt"),
    "03-research/phase-2023-phase-slope/checks/control.py": ("ddb52092b0cc3f1dd5cef93eafa424c177ecffeb8adbabe1a5451614dbe3fa1e", "03-research/phase-2023-phase-slope/experiments/control.txt"),
    "03-research/phase-2022-partner-quadrature/checks/control.py": ("6cb5454cfac0dc75608d5936bb0555e27e8299b9a9a5ce085bc305fdafc7117e", "03-research/phase-2022-partner-quadrature/experiments/control.txt"),
    "03-research/phase-2021-spectral-collision/checks/control.py": ("a013e5497b749c3807d57b7543eec71410c53d98015ffb1d46d80ecafda876fa", "03-research/phase-2021-spectral-collision/experiments/control.txt"),
    "03-research/phase-2020-equilibrium-capture/checks/control.py": ("49c402330b5d7e98ad87f2c5cb0d8630e4d3ad73e6a1c073bc9371370a8ccdd6", "03-research/phase-2020-equilibrium-capture/experiments/control.txt"),
    "03-research/phase-2019-coincident-memory/checks/control.py": ("1b330e8cfd3d8df56329f6edc3987dbf9f1e5e6d753289dfa590ed13c978982b", "03-research/phase-2019-coincident-memory/experiments/control.txt"),
    "03-research/phase-2018-bandwidth-threshold/checks/control.py": ("936e009e09aad2d0a1412b1ed202d80d09decde31fe78cd74620421d93b63edf", "03-research/phase-2018-bandwidth-threshold/experiments/control.txt"),
    "03-research/phase-2017-calibrated-rate/checks/control.py": ("97dce6f49d07151247bc574574eceb60e2327120f098ea061ef412b2a24f618c", "03-research/phase-2017-calibrated-rate/experiments/control.txt"),
    "03-research/phase-2016-paired-fibres/checks/control.py": ("21c6b3fbb851d5686a293aec3abd29f74c2199dbf88bedbed38ff46e0f5bf653", "03-research/phase-2016-paired-fibres/experiments/control.txt"),
    "03-research/phase-2015-thermal-subsets/checks/control.py": ("6889b7e3269349ecc307ad2d948a8cbcb51c434da3ff3a5edd782325d9981a86", "03-research/phase-2015-thermal-subsets/experiments/control.txt"),
    "03-research/phase-2014-thermal-frontier/checks/control.py": ("296912e433e8df18abc4a1dc1df566ea836d177ec9020640984cada24e25a8d1", "03-research/phase-2014-thermal-frontier/experiments/control.txt"),
    "03-research/phase-2013-finite-directions/checks/control.py": ("25e95fbe367ca25aaed5aa844494ec60d86c50b43b8dd0cff69d3c80cdd61293", "03-research/phase-2013-finite-directions/experiments/control.txt"),
    "03-research/phase-2012-directional-frontier/checks/control.py": ("09f1f0cd94aa467a3971a027588e7e00aaf5c2712e88a03054aa4bacc440c979", "03-research/phase-2012-directional-frontier/experiments/control.txt"),
    "03-research/phase-2011-shared-frontier/checks/control.py": ("8d9fc2644ae83cfaa8ee000ebe045ab195620ba640570cbf81f0367bb238d5bc", "03-research/phase-2011-shared-frontier/experiments/control.txt"),
    "03-research/phase-2010-fixed-prior/checks/control.py": ("7ebb10aa56bc8e5ac6adc6acea67ce433b181e5ef014cae21cd983adc26ffe88", "03-research/phase-2010-fixed-prior/experiments/control.txt"),
    "03-research/phase-2009-clifford-rate/checks/control.py": ("167c66b517401c076213785f3575a4c475de64d989fe3274c6c2b275675d1d60", "03-research/phase-2009-clifford-rate/experiments/control.txt"),
    "03-research/phase-2008-clifford-radius/checks/control.py": ("39ea5639e341a9fb14c956f505f38a9bffefb1c74729fdbe68944fca572768b8", "03-research/phase-2008-clifford-radius/experiments/control.txt"),
    "03-research/phase-2007-prefix-frontier/checks/control.py": ("fdc8b3f4dd366bc5a5c7d5392e8ebbe9c7ab9309c4768091ba9fa669de6a550e", "03-research/phase-2007-prefix-frontier/experiments/control.txt"),
    "03-research/phase-2006-coherent-output/checks/control.py": ("efa6f989f02fc548d350e7e9cbe5bcb8dcffc4f38ed5abf106990035def0ca09", "03-research/phase-2006-coherent-output/experiments/control.txt"),
    "03-research/phase-2005-binary-side/checks/control.py": ("44486c1c78990b20a59b08ca6f3a04584469282f207378e59b72a7390cb5a00d", "03-research/phase-2005-binary-side/experiments/control.txt"),
    "03-research/phase-2004-quantum-actions/checks/control.py": ("26f25d5155c75a35f77cac69c05f592e6f48918959e03cca38199ade7b353342", "03-research/phase-2004-quantum-actions/experiments/control.txt"),
    "03-research/phase-2003-multiscale-decisions/checks/control.py": ("fc57b0dbf203211d6d8bd990c54f5527709bd751bb1698d2a8cc5e5d0ef4793b", "03-research/phase-2003-multiscale-decisions/experiments/control.txt"),
    "03-research/phase-2002-rare-lists/checks/control.py": ("6b50dd28265ad2fefe4cf4be5d373769840042a314421f1b812f1fc702b1ab94", "03-research/phase-2002-rare-lists/experiments/control.txt"),
    "03-research/phase-2001-common-return/checks/control.py": ("1de82aa32c9ccdab09ba0716335494def11c61ffd77330b9cdd9e6a9f669a9e0", "03-research/phase-2001-common-return/experiments/control.txt"),
    "03-research/phase-2000-restriction-equality/checks/control.py": ("2e4eb051b7fabcc8509a43aed0dd46d546b93f98a3672c827612f9cb31b90960", "03-research/phase-2000-restriction-equality/experiments/control.txt"),
    "03-research/phase-1999-attainable-orientation/checks/control.py": ("3d5cecae802f19f0f815caa1801c78c5d8bc374c5d854379aa2fff82720229cc", "03-research/phase-1999-attainable-orientation/experiments/control.txt"),
    "03-research/phase-1998-oriented-scores/checks/control.py": ("3b04d07d0d935c33197c7fcbdec049cbeffd9ff38ec3d4e425ebbaa4fc804925", "03-research/phase-1998-oriented-scores/experiments/control.txt"),
    "03-research/phase-1997-safe-bias/checks/control.py": ("58d0edaf2fc4a3e31e4e11641b890e950296bbba865c9816ca8392d4abd8f71c", "03-research/phase-1997-safe-bias/experiments/control.txt"),
    "03-research/phase-1996-entropy-inversion/checks/control.py": ("93c151d4ee1b44d3b12b0520d63640d59c13f1ca84932fce2fc11c0c54fe1ebb", "03-research/phase-1996-entropy-inversion/experiments/control.txt"),
    "03-research/phase-1995-entropy-crossing/checks/control.py": ("66353a2c32e69c026eb46a58e98d26c363b6b480f1676ee9056db0cf3de5142b", "03-research/phase-1995-entropy-crossing/experiments/control.txt"),
    "03-research/phase-1994-shift-recovery/checks/control.py": ("0e80cf28d806f10fdcff5a435fb078c8508e4925d7ef0b7d34aec52ce5bdab3d", "03-research/phase-1994-shift-recovery/experiments/control.txt"),
    "03-research/phase-1993-flagless-scores/checks/control.py": ("73400a49a506f20f002b4ee779fd8aa7d55dab1d24c6af96cd439bf564d3c8cb", "03-research/phase-1993-flagless-scores/experiments/control.txt"),
    "03-research/phase-1992-common-midpoint/checks/control.py": ("35e2bfeb184569968f95dad54564f3b7502c45008883918f1ba6c3ce9b876656", "03-research/phase-1992-common-midpoint/experiments/control.txt"),
    "03-research/phase-1991-conditional-erasure/checks/control.py": ("524f64454914d9db16520191aa9bfaa6b75e0f10c5aa2353d08ae1021b9cbccc", "03-research/phase-1991-conditional-erasure/experiments/control.txt"),
    "03-research/phase-1990-irreducible-inclusion/checks/control.py": ("025c7908e381ecbbe0abd4ad56b24ef7c840d828a1a65638e2531c7cbb6743eb", "03-research/phase-1990-irreducible-inclusion/experiments/control.txt"),
    "03-research/phase-1989-matched-recovery/checks/control.py": ("4bd5ccb0e27c2536110bb4f0812b840d90240efa362698c43fcd428d94a204d5", "03-research/phase-1989-matched-recovery/experiments/control.txt"),
    "03-research/phase-1988-periodic-weights/checks/control.py": ("4290232f03bc2540da033b5477666b5a74c71332fe4f5c06f25bcdfd0c9b3f52", "03-research/phase-1988-periodic-weights/experiments/control.txt"),
    "03-research/phase-1987-pair-converse/checks/control.py": ("471dba68660227bf10624018893318ed7ad0e0f3f128206a76f64da72739f6ee", "03-research/phase-1987-pair-converse/experiments/control.txt"),
    "03-research/phase-1986-pair-tangents/checks/control.py": ("ec0d959a85733223031df1a42bccc9364125408ff1e539188a425d6c1bb7a121", "03-research/phase-1986-pair-tangents/experiments/control.txt"),
    "03-research/phase-1985-graded-correction/checks/control.py": ("9712f25a047989b70a2063b82a24ec66e2ee9566eca9110a9507145ae9b79450", "03-research/phase-1985-graded-correction/experiments/control.txt"),
    "03-research/phase-1984-residual-memory/checks/control.py": ("478857e7e8f239e310678b6da91263abed0a5f281e47f09fb4d93e05bd3f642f", "03-research/phase-1984-residual-memory/experiments/control.txt"),
    "03-research/phase-1983-collective-coefficient/checks/control.py": ("f14c4c5f3d1573707a2655470034d081fc1cb105a6ade3d53834ac45afd90639", "03-research/phase-1983-collective-coefficient/experiments/control.txt"),
    "03-research/phase-1982-exchange-curvature/checks/control.py": ("ddc0a3e53fdf5315ab54b08267bea6ed826ec4129e7bae0096ac296954c0c861", "03-research/phase-1982-exchange-curvature/experiments/control.txt"),
    "03-research/phase-1981-compressed-exchange/checks/control.py": ("a23d1a53b618b1c8f1558d2bd13978d73339bdfdc5a4765f820657c4a2ed7c6c", "03-research/phase-1981-compressed-exchange/experiments/control.txt"),
    "03-research/phase-1980-recursive-exchange/checks/control.py": ("2fb36af9cdc8969eacc9d4971d40dddbc5b6f2ec5cb632530cf8a40fa972c0ac", "03-research/phase-1980-recursive-exchange/experiments/control.txt"),
    "03-research/phase-1979-exchange-coding/checks/control.py": ("ac0a9e6d162d67d65024601d89207a21e6fefc5cda11ebcfa35a63a434232b75", "03-research/phase-1979-exchange-coding/experiments/control.txt"),
    "03-research/phase-1978-dual-vacuum/checks/control.py": ("1fe930e6c834c79c55d89e9db7539af0c0a991a2894e89a6dec97b1660dd15c4", "03-research/phase-1978-dual-vacuum/experiments/control.txt"),
    "03-research/phase-1977-local-comparison/checks/control.py": ("b9eac032baf3cba8c603d10d149d8e91f28d7aa8fb7f5a1760ae0a097f2e5928", "03-research/phase-1977-local-comparison/experiments/control.txt"),
    "03-research/phase-1976-schmidt-energy/checks/control.py": ("8da76501be736a860ee4e695e0bb4b8e54292aeba833f172cd75741e688dd6c4", "03-research/phase-1976-schmidt-energy/experiments/control.txt"),
    "03-research/phase-1975-thermal-roof/checks/control.py": ("eca5044ca77f5a7367ca69606597a462b921828f4e8ccdb63ac3341a4b08cce4", "03-research/phase-1975-thermal-roof/experiments/control.txt"),
    "03-research/phase-1974-orbit-barrier/checks/control.py": ("1d7e020f5196539e05d9bc6bff79d94e25d07ae0b1f0429a064aa1b8612e16a2", "03-research/phase-1974-orbit-barrier/experiments/control.txt"),
    "03-research/phase-1973-lacunary-converse/checks/control.py": ("f50e6fcf7a82a236c6b5c145b9286d179555c18a1be5ce0df3ce645ab47f8755", "03-research/phase-1973-lacunary-converse/experiments/control.txt"),
    "03-research/phase-1972-entangled-bases/checks/control.py": ("2def9b92e84ff78ce4881fb65f4ae31c11c2e237cf63a6ad2f8cb2805c768926", "03-research/phase-1972-entangled-bases/experiments/control.txt"),
    "03-research/phase-1971-coherent-blocks/checks/control.py": ("7c72f230b8e65d330e0c6bb78dc583b73e50304c71b8429c519eca5f459e5374", "03-research/phase-1971-coherent-blocks/experiments/control.txt"),
    "03-research/phase-1970-suffix-tilt/checks/control.py": ("8361e8521e7d170ccf6854fd7b3c2517a9b359cc51e4bdb53e77d572cbfefcf7", "03-research/phase-1970-suffix-tilt/experiments/control.txt"),
    "03-research/phase-1969-orbit-converse/checks/control.py": ("51a69a1f597d3e10a1f13fdfa5b69f016ba22ed804e8373e06205a155a7b6f93", "03-research/phase-1969-orbit-converse/experiments/control.txt"),
    "03-research/phase-1968-cutoff-converse/checks/control.py": ("f363bd4ee3dc1ff6c7b5e858ae5df1975c1a3454db40e01aac3fcdf6c9bfe919", "03-research/phase-1968-cutoff-converse/experiments/control.txt"),
    "03-research/phase-1967-thermal-coding/checks/control.py": ("1029c44cc50226677b9819312f07ca4743cf14609144af26866986706e37fdb0", "03-research/phase-1967-thermal-coding/experiments/control.txt"),
    "03-research/phase-1966-shannon-price/checks/control.py": ("38bec1bfa956e0ccd974aafe23022b56ea25b6cf9f752d92752e3088c1f184f3", "03-research/phase-1966-shannon-price/experiments/control.txt"),
    "03-research/phase-1965-modular-inversion/checks/control.py": ("1a0d612fdb6122a786c4b42c5d9b45213077d6e2989e630a5d7ddedc2bc53911", "03-research/phase-1965-modular-inversion/experiments/control.txt"),
    "03-research/phase-1964-shannon-algebra/checks/control.py": ("5739d2a2beee56713f875566aa649eb3d15143891edc49cdd46280c8c2eb2580", "03-research/phase-1964-shannon-algebra/experiments/control.txt"),
    "03-research/phase-1963-two-thermal-scores/checks/control.py": ("eb14026608b0302d676d60930ce42c355792b83f874a9573f6db951dd3e136c9", "03-research/phase-1963-two-thermal-scores/experiments/control.txt"),
    "03-research/phase-1962-thermal-registers/checks/control.py": ("751fdf70fa4645a06a35251dcc7794f10fa67309bba79bd84c3e5587aeba56ad", "03-research/phase-1962-thermal-registers/experiments/control.txt"),
    "03-research/phase-1961-thermal-score/checks/control.py": ("f2945f3352cc1f34b27139195539c2f423b8bec33624f84e8887966de48fcfd2", "03-research/phase-1961-thermal-score/experiments/control.txt"),
    "03-research/phase-1960-factor-memory/checks/control.py": ("4e91092223c0c868d9408d93b931a5203dab79ebd7d6749ddb3a800d44de5440", "03-research/phase-1960-factor-memory/experiments/control.txt"),
    "03-research/phase-1959-clifford-cost/checks/control.py": ("33f3da4168dc33a07a231e85399422c22b917b4f93bb1fb7d5779e1cc1ed0c28", "03-research/phase-1959-clifford-cost/experiments/control.txt"),
    "03-research/phase-1958-record-cost/checks/control.py": ("eac310a20b130b2992b6d852a4aaa74f23bcf05bd036f8b87ff0971c79706ddc", "03-research/phase-1958-record-cost/experiments/control.txt"),
    "03-research/phase-1957-normal-amplitude/checks/control.py": ("85db65a76f500424f2cc049e13ee61675dbb67fd8d97a98af5895df0d23b4525", "03-research/phase-1957-normal-amplitude/experiments/control.txt"),
    "03-research/phase-1956-robust-amplitude/checks/control.py": ("37d5d7f4e67c44db68f12c4d1783ba2e1e3ea7036c4bfc7658902493f504d2a7", "03-research/phase-1956-robust-amplitude/experiments/control.txt"),
    "03-research/phase-1955-optimal-record/checks/control.py": ("16bca9b0553065209800e2da8f7333106331cdf4bc90104e94f9ddbfecbd1143", "03-research/phase-1955-optimal-record/experiments/control.txt"),
    "03-research/phase-1954-testing-profile/checks/control.py": ("033f9290fb43b548c501ade68fc54b0df0b00b0952f9a1ec38e11b72669e295c", "03-research/phase-1954-testing-profile/experiments/control.txt"),
    "03-research/phase-1953-finite-entropy/checks/control.py": ("0c68f794421b7bf6ddd57116dfe1fd11c8eee24496bbe503995ced0fc907d10b", "03-research/phase-1953-finite-entropy/experiments/control.txt"),
    "03-research/phase-1952-history-bit/checks/control.py": ("184ea274cec86524a480d9660a5ab6acf8d9f7b303a109eabe5823b90d3d0440", "03-research/phase-1952-history-bit/experiments/control.txt"),
    "03-research/phase-1951-angular-threshold/checks/control.py": ("c537c2f57a8eac017d89213e5e9fa3eadb0816449f709f5dfb4c77c715c5f4bc", "03-research/phase-1951-angular-threshold/experiments/control.txt"),
    "03-research/phase-1950-reference-transition/checks/control.py": ("724221fa9478ce433c34b7f5c6af81679a6c6c36a18076a0ef840128a5b0600c", "03-research/phase-1950-reference-transition/experiments/control.txt"),
    "03-research/phase-1949-reversal-robustness/checks/control.py": ("d6d8fd58e2f5262e8ce962afd36fd8399999e6106568e5e29afea7a9240687f7", "03-research/phase-1949-reversal-robustness/experiments/control.txt"),
    "03-research/phase-1948-calibration-price/checks/control.py": ("edf022c4e6ee0f58779551ad3861ed4b2996a6f8043ceaf2812cff7d67746493", "03-research/phase-1948-calibration-price/experiments/control.txt"),
    "03-research/phase-1947-protected-observables/checks/control.py": ("05da97005889fc7d95f8dce041c4d395692fb07bc564dab5369a45a90b22ee93", "03-research/phase-1947-protected-observables/experiments/control.txt"),
    "03-research/phase-1946-alphabet-cost/checks/control.py": ("ffe5f02472716bc90e6f3af8dd436f634f9648ee7ff19875ea558033a51bceb9", "03-research/phase-1946-alphabet-cost/experiments/control.txt"),
    "03-research/phase-1945-simultaneous-protection/checks/control.py": ("101a0251c47acd3d961577d9be2366e5c79b6fa5c35967a82db9236193e7a596", "03-research/phase-1945-simultaneous-protection/experiments/control.txt"),
    "03-research/phase-1944-central-envelope/checks/control.py": ("17c494febec7d7cefc5df67abaef9e9e526b8e775f36e5f840a43cf9a357af5c", "03-research/phase-1944-central-envelope/experiments/control.txt"),
    "03-research/phase-1943-factor-protection/checks/control.py": ("6b77b614c7f25206841161b0721a55f58a21b40f6aab92f0b709492043e4d7e5", "03-research/phase-1943-factor-protection/experiments/control.txt"),
    "03-research/phase-1942-infinite-refinement/checks/control.py": ("4412c4f34f24fde4a8460e15f520d54945b769d92172817533fbe41488683587", "03-research/phase-1942-infinite-refinement/experiments/control.txt"),
    "03-research/phase-1941-frame-criterion/checks/control.py": ("57c09c79477ac50f762d4075ffdbabd72f97ad60a28d0c8670f6ba7720d6049e", "03-research/phase-1941-frame-criterion/experiments/control.txt"),
    "03-research/phase-1940-mixed-ancilla/checks/control.py": ("3b4a3329456d441cf0391aac09936ef5571c27227c875c273812f1e5a7ab3544", "03-research/phase-1940-mixed-ancilla/experiments/control.txt"),
    "03-research/phase-1939-frame-separation/checks/control.py": ("78e93b573d4caae1cefe6c9eaded8199cad212ecb366d4d888553399199b172c", "03-research/phase-1939-frame-separation/experiments/control.txt"),
    "03-research/phase-1938-optimized-modulus/checks/control.py": ("450fe02896a1109bf21f775f02aff79a929cb2a36c65fcb7d4053c578c7cfa1e", "03-research/phase-1938-optimized-modulus/experiments/control.txt"),
    "03-research/phase-1937-minimax-envelope/checks/control.py": ("2b977f4d9ed4821bb040198824beae198f989f785e1d054ef9cf5c784b3ee268", "03-research/phase-1937-minimax-envelope/experiments/control.txt"),
    "03-research/phase-1936-minimax-deletion/checks/control.py": ("0292ca95fef8a7a3b89d4a9f3f19affadc3563dbf760b22090f3e900e4e97035", "03-research/phase-1936-minimax-deletion/experiments/control.txt"),
    "03-research/phase-1935-merged-miss/checks/control.py": ("766f6ccda0f3d6d3cf6dad95358eb55993e44644b8a84b31c851efee1d913e1b", "03-research/phase-1935-merged-miss/experiments/control.txt"),
    "03-research/phase-1934-erasure-envelope/checks/control.py": ("4bc63b4beae6254188e5bd568a1b076a413879e8c8a79e5fa2c4b44f1624f15b", "03-research/phase-1934-erasure-envelope/experiments/control.txt"),
    "03-research/phase-1933-selective-loss/checks/control.py": ("3e36fadd654984de9cd4ea8fce9782f9c02256b20b9729119bed8eb7b1e7f21a", "03-research/phase-1933-selective-loss/experiments/control.txt"),
    "03-research/phase-1932-noisy-window/checks/control.py": ("900c5d9c1cc5fcacdf846800276c7c529513afc0031f73f60c5ed097ebf9a82a", "03-research/phase-1932-noisy-window/experiments/control.txt"),
    "03-research/phase-1931-sparse-aperture/checks/control.py": ("05cde235f54f1e62457c70ff9bd7bbb555d7aba45124110a755112f3086f1568", "03-research/phase-1931-sparse-aperture/experiments/control.txt"),
    "03-research/phase-1930-finite-window-gain/checks/control.py": ("ebf00d168b0f8cc17b6cbdc9bd5254d0c4f322bc9bbd68f2a81b0025dabded52", "03-research/phase-1930-finite-window-gain/experiments/control.txt"),
    "03-research/phase-1929-one-copy/checks/control.py": ("975f3594d84ab232afb1f4f016b29d3c5edbefe60307b92317dfaf5acec5c910", "03-research/phase-1929-one-copy/experiments/control.txt"),
    "03-research/phase-1928-measurement-threshold/checks/control.py": ("a726b948d888770438f3935714581a6efb673a5496e261eb2d097679286b0458", "03-research/phase-1928-measurement-threshold/experiments/control.txt"),
    "03-research/phase-1927-prior-radius/checks/control.py": ("14d396e1c7909e5bd24fd74d7bf156528eba9a7ce22e0ed4a3e047914871b714", "03-research/phase-1927-prior-radius/experiments/control.txt"),
    "03-research/phase-1926-window-spectrum/checks/control.py": ("216916caefca6e49a99dbebe07f149858db8826279bb2e64a42af99d85b4bb9f", "03-research/phase-1926-window-spectrum/experiments/control.txt"),
    "03-research/phase-1925-window-mass/checks/control.py": ("f522b039a73675b1598f4eb1e004233ea63db14609d84d4259b8eb42a251395d", "03-research/phase-1925-window-mass/experiments/control.txt"),
    "03-research/phase-1924-energy-threshold/checks/control.py": ("72b3e918c48d35cf146f8b5bc94d666afb10fd811098ce784b15eed09d6a72b0", "03-research/phase-1924-energy-threshold/experiments/control.txt"),
    "03-research/phase-1923-score-tail/checks/control.py": ("b3df17b47e42f21008466a8284d1645757b82d93c685637d7f627e1ed2e2f312", "03-research/phase-1923-score-tail/experiments/control.txt"),
    "03-research/phase-1922-continuous-posteriors/checks/control.py": ("54d57760a647281372732106db463c7768372531b804105bdf91b839669d504b", "03-research/phase-1922-continuous-posteriors/experiments/control.txt"),
    "03-research/phase-1921-faithful-posteriors/checks/control.py": ("c558d321d59cd9d5d65ef1739e8c16edebffbd70c9dce346cfeab23d37a88dc9", "03-research/phase-1921-faithful-posteriors/experiments/control.txt"),
    "03-research/phase-1920-normal-decoder/checks/control.py": ("adb706e5a3f64641c5c44eaf7e6da37f387ba917cf65eaac1e051efec90f5db5", "03-research/phase-1920-normal-decoder/experiments/control.txt"),
    "03-research/phase-1919-petz-allocation/checks/control.py": ("511ad0bdd68d40c19096cb5acecb4aa31bca45c335aa1aa62b0fc2d8e79abb9d", "03-research/phase-1919-petz-allocation/experiments/control.txt"),
    "03-research/phase-1918-recovery-profile/checks/control.py": ("532cc0aad4b41e77fa6690ba9536f130e461e8b8b5436a940dc8df21171a15f9", "03-research/phase-1918-recovery-profile/experiments/control.txt"),
    "03-research/phase-1917-uniform-crossover/checks/control.py": ("73deb249d94de86c266f484b1fe322badccebbc5ac910a7e82514e85f420ec28", "03-research/phase-1917-uniform-crossover/experiments/control.txt"),
    "03-research/phase-1916-conditioned-tradeoff/checks/control.py": ("63b3b6e1ea0c693b5b1345fdfaee3949a46816bd9aa368bbec7b4b26f49a13fe", "03-research/phase-1916-conditioned-tradeoff/experiments/control.txt"),
    "03-research/phase-1915-logarithmic-tradeoff/checks/control.py": ("08c477ba42aa5f49155347772b45661b8ddd623a8995f50c0da504cbc7d56110", "03-research/phase-1915-logarithmic-tradeoff/experiments/control.txt"),
    "03-research/phase-1914-common-optimum/checks/control.py": ("096d0112f04407cc4f8154d6ab0d4ebce4ead8b9ca187285ec5f1910986f1e5b", "03-research/phase-1914-common-optimum/experiments/control.txt"),
    "03-research/phase-1913-shared-quadratures/checks/control.py": ("b50d44b80f58ea6b974b570134314a9f302049e153eec50ce987b23a3da86186", "03-research/phase-1913-shared-quadratures/experiments/control.txt"),
    "03-research/phase-1912-logarithmic-sharpness/checks/control.py": ("c8cc0eac219f09e9581a602cd26df9897f9bd2902a368bc905430688401ec19f", "03-research/phase-1912-logarithmic-sharpness/experiments/control.txt"),
    "03-research/phase-1911-inclusion-profile/checks/control.py": ("261050f2e7052ca828cda9163772d004d72644fd11bd400e52c3e364134831b5", "03-research/phase-1911-inclusion-profile/experiments/control.txt"),
    "03-research/phase-1910-uniform-transfer/checks/control.py": ("28f71c58ec37a66a8d2656ea8613637a7682fe740e400621d3ded829ba5f164b", "03-research/phase-1910-uniform-transfer/experiments/control.txt"),
    "03-research/phase-1909-real-compression/checks/control.py": ("ad3f4988af5443d8fa2de26544ff98189283314fd8e677f8c930f1933702c35c", "03-research/phase-1909-real-compression/experiments/control.txt"),
    "03-research/phase-1908-passive-stability/checks/control.py": ("3be5f495e792d4e2bb1dd1c99c0c6221cd438a0c5e2863e4a2fb481582bc47ed", "03-research/phase-1908-passive-stability/experiments/control.txt"),
    "03-research/phase-1907-spectral-saturation/checks/control.py": ("bdd1dd90c5fd2db3946aab0756eae77c536f2bd283566ea83ad7067222c6badf", "03-research/phase-1907-spectral-saturation/experiments/control.txt"),
    "03-research/phase-1906-blind-spectrum/checks/control.py": ("c1331f1ca2e212cfab28da360b20da89b469f942c223800b19f7347344279470", "03-research/phase-1906-blind-spectrum/experiments/control.txt"),
    "03-research/phase-1905-coherent-pairing/checks/control.py": ("31038663502b264c1fc6350c94f86cf316442d47ba35ce82b7fb7521e2f92026", "03-research/phase-1905-coherent-pairing/experiments/control.txt"),
    "03-research/phase-1904-correlated-pairing/checks/control.py": ("422d07abc15cc9acc59c18309b19b4dc867ac739c7071022243026b921e00202", "03-research/phase-1904-correlated-pairing/experiments/control.txt"),
    "03-research/phase-1903-filled-aperture/checks/control.py": ("ef1da12f09af20324f18890d5d6af027c12ec93aa0336a23906ac9a8a7db8bbc", "03-research/phase-1903-filled-aperture/experiments/control.txt"),
    "03-research/phase-1900-cube-frontiers/checks/control.py": ("a2d0d7e5a027c3d54216179b2640ebb526f88006689e7eb344a5b940bd23b56c", "03-research/phase-1900-cube-frontiers/experiments/control.txt"),
    "03-research/phase-1899-rare-cube/checks/control.py": ("3d31fa9749d0384f5dee7f84dea99afd8066ff42be6ad38ecbc20cdb460d4110", "03-research/phase-1899-rare-cube/experiments/control.txt"),
    "03-research/phase-1897-sequential-record/checks/control.py": ("eec429e72ea6e54d8c06b3aaea4dd14c2f31498a46ebd30e39f42479b1b509a7", "03-research/phase-1897-sequential-record/experiments/control.txt"),
    "03-research/phase-1896-explicit-record/checks/control.py": ("28a013b3974f5c1b706321404c366408819d8f5e25c00ee222f6a4bea833b28e", "03-research/phase-1896-explicit-record/experiments/control.txt"),
    "03-research/phase-1890-coherent-chain/checks/control.py": ("4e9b792fff25078b2d75ee4ba4b0b7eb86976abfaca3fee555aaa1918f162052", "03-research/phase-1890-coherent-chain/experiments/control.txt"),
    "03-research/phase-1889-tilted-chain/checks/control.py": ("9bab8fcbee4e13a232a49402d41ed5c8412d52699c257ad7adb698876544f10c", "03-research/phase-1889-tilted-chain/experiments/control.txt"),
    "03-research/phase-1888-spectral-response/checks/control.py": ("c1471af6264f0aec8c732349573b1f2f1c8ce12d381350fc67e06044213b0fc7", "03-research/phase-1888-spectral-response/experiments/control.txt"),
    "03-research/phase-1885-direct-response/checks/control.py": ("1d3df1641994eb95dc086157429143cc165744ca1468b8272c1f54b1504d5529", "03-research/phase-1885-direct-response/experiments/control.txt"),
    "03-research/phase-1884-single-model/checks/scale.py": ("1632e10322f436cc05caa420f5ab1d2e6fca6f6210ea88a4ff29f20aab31f176", "03-research/phase-1884-single-model/experiments/scale.txt"),
    "03-research/phase-1868-extra-directions/checks/extra.py": ("a78c704bf2863bffb1e3c1da5c325958ccf2af556c3bf4a16dd9e93ea93fd049", "03-research/phase-1868-extra-directions/experiments/extra.txt"),
    "03-research/phase-1865-binary-envelope/checks/budgets.py": ("82d076e6c9f18384f41fbbc5f810e252983af6f6f510149aaafc4ab04765c27c", "03-research/phase-1865-binary-envelope/experiments/budgets.txt"),
    "03-research/phase-1864-modular-escape/checks/endpoint.py": ("e0fcc3a704cb889534373a7c7ab85295e0e94e54d7171ddcb2fe748e0832bb24", "03-research/phase-1864-modular-escape/experiments/endpoint.txt"),
    "03-research/phase-1860-tilted-columns/checks/certificate.py": ("9a10925b79150123c4f9bd081326c826d63552d5d725364def97043db34f884b", "03-research/phase-1860-tilted-columns/experiments/certificate.txt"),
    "03-research/phase-1858-quantum-gap/checks/certificate.py": ("9ca267be5ba8204ddd37a152f45fe7d525ed398c51a8b595075908e80abab5bf", "03-research/phase-1858-quantum-gap/experiments/certificate.txt"),
    "03-research/phase-1850-finite-frontier/checks/frontier.py": ("11216823ad3c8466188c5c6df842f45403d3415daa76e9f638d09cf3ab6b4da3", "03-research/phase-1850-finite-frontier/experiments/frontier.txt"),
    "03-research/phase-1830-local-decisions/checks/tails.py": ("f5ba73c4765e76d97ac8b1cbc83ea48fe24c31088bb7f90eebadaa98e7f5e538", "03-research/phase-1830-local-decisions/experiments/tails.txt"),
    "03-research/phase-1828-entropy-curvature/checks/fractional.py": ("2d8b80e7b950ed7c2645d478976dcad6d0e9a5467c84d025a949afa545ef6221", "03-research/phase-1828-entropy-curvature/experiments/fractional.txt"),
    "03-research/phase-1828-entropy-curvature/checks/deficit.py": ("7f360f3e140de9a718adb97cf25eac9bece669d28b040f8ce33bb2409a06c7bf", "03-research/phase-1828-entropy-curvature/experiments/deficit.txt"),
    "03-research/phase-1828-entropy-curvature/checks/energy.py": ("e136b1c4a4b0096434a1b40b4db9d46bf26076899b2a34c1180b80be7ae47d22", "03-research/phase-1828-entropy-curvature/experiments/energy.txt"),
    "03-research/phase-1828-entropy-curvature/checks/polygon.py": ("662a88d0dad368aca157f0a36e164a8d61192aecc29b41fcf8635b282b6d1d63", "03-research/phase-1828-entropy-curvature/experiments/polygon.txt"),
    "03-research/phase-1828-entropy-curvature/checks/factor.py": ("a8068e95a02c25fc64da9b8313f227131f8a3cb9f47d82535f816bc5f3a0ee10", "03-research/phase-1828-entropy-curvature/experiments/factor.txt"),
    "03-research/phase-1828-entropy-curvature/checks/rotations.py": ("3a98ff6cdd95503ab0f6e72eff74a329711e7d7c95751e1ae16eeb8bf5b1b871", "03-research/phase-1828-entropy-curvature/experiments/rotations.txt"),
    "03-research/phase-1828-entropy-curvature/checks/separable.py": ("b747f5f5352356040414b8cd2e2d1c42896be264e1a9b424a1252abe936f722e", "03-research/phase-1828-entropy-curvature/experiments/separable.txt"),
    "03-research/phase-1828-entropy-curvature/checks/fixed.py": ("f5457fd25f5977e080d0cd75f870b7c870741be2e4c11008b58f17e7c20cf295", "03-research/phase-1828-entropy-curvature/experiments/fixed.txt"),
    "03-research/phase-1828-entropy-curvature/checks/envelope.py": ("00e4868ab1a547ac80a76817b0efd8dec2efc5626c28ac30f35c95db7fc06e9e", "03-research/phase-1828-entropy-curvature/experiments/envelope.txt"),
    "03-research/phase-1828-entropy-curvature/checks/hybrid.py": ("157ff8719f457a30f9eb00feea406a7d5cf13cd7e45da017d03a978066821f67", "03-research/phase-1828-entropy-curvature/experiments/hybrid.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/weak_record.py": ("02bd2fb82e4157c1abd05aefed85ec24d6ec989bcb3fee433a1f5f73d917ae4a", "03-research/phase-1827-asymmetric-pooling/experiments/weak_record.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/cold_edge.py": ("143bca99259aa338166e332f9a41dcfaa8965d6ec9806fbeddc7a708927a5b20", "03-research/phase-1827-asymmetric-pooling/experiments/cold_edge.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/contact.py": ("fe7960ec6f383a9adc7a035454570edc0c20b42e0f5d849687f307fb63fad245", "03-research/phase-1827-asymmetric-pooling/experiments/contact.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/reset_gap.py": ("7ac55500e7b65b546bce925a8b9db5e18bc0c65a7b492744e143b7192570e4ec", "03-research/phase-1827-asymmetric-pooling/experiments/reset_gap.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/filter_gain.py": ("b66abd219cdea5417e90aa645ad4fd510f3b38d9b7b73f78f490e9c5f567534c", "03-research/phase-1827-asymmetric-pooling/experiments/filter_gain.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/bell_bias.py": ("b8a06a39cf08d02c0ec98b1cc9a5197457af858ea115b75f784f9914723661af", "03-research/phase-1827-asymmetric-pooling/experiments/bell_bias.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/pair_reference.py": ("11de065f03eeaea32eda89b94388ac374ea844a6b0216c3739c60cd9c3fed9c9", "03-research/phase-1827-asymmetric-pooling/experiments/pair_reference.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/pair_optimum.py": ("ee88d137402adef52ee8a5439806708c9382846787d5a07fa0ee7c63c20df5b8", "03-research/phase-1827-asymmetric-pooling/experiments/pair_optimum.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/adjacent_gain.py": ("6ff905d82e63582a15b571ba0e6d4f8c3b3f1f6562ebbee30e659935ae5909a1", "03-research/phase-1827-asymmetric-pooling/experiments/adjacent_gain.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/herald_ceiling.py": ("664cb732ef7c777361f044fd7e6b8efdc45c3ab91b51c92252b2ca3f25c9a509", "03-research/phase-1827-asymmetric-pooling/experiments/herald_ceiling.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/online_pair.py": ("8e891960a2c63ed0175476ac325473612d70c7721e4f84e68d16442d18685df1", "03-research/phase-1827-asymmetric-pooling/experiments/online_pair.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/single_bath.py": ("543a333b0744627d9f2029a7c7bf04c441fae31fb03545a4f8f40ac209cee653", "03-research/phase-1827-asymmetric-pooling/experiments/single_bath.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/flag_price.py": ("47aa2b406b7f9e0d40f844d65049735b0198dfc2b93468a7891088c018cd77b3", "03-research/phase-1827-asymmetric-pooling/experiments/flag_price.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/bath_simulation.py": ("5a6a106362c9abddc6c7532367110bf4a96a0ef3ef31d1900ce934636d33789c", "03-research/phase-1827-asymmetric-pooling/experiments/bath_simulation.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/path_control.py": ("e05c4adce36c35140e86955a3ed1f721833fe45e50a535ff14d79466d4c06ce5", "03-research/phase-1827-asymmetric-pooling/experiments/path_control.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/feedback_pairs.py": ("b5f9ada5cc6b73aa639d8942a5b8ff4aaa8b78a136186137765ae7a3096a2b60", "03-research/phase-1827-asymmetric-pooling/experiments/feedback_pairs.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/local_score.py": ("fba0206cd80b5bc887027387abd43738149bff11b4efe6e7cad11d8b2de8c5ac", "03-research/phase-1827-asymmetric-pooling/experiments/local_score.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/score_transfer.py": ("44cd11d1c4b890291a875c5c4c19c25f0bd86fbb6fc6e07648fd76351b564f13", "03-research/phase-1827-asymmetric-pooling/experiments/score_transfer.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/parity_divergence.py": ("e20980e875cec16122b1bf25a5f864812f2d7f77fec405ff3bf0088a044fe1cb", "03-research/phase-1827-asymmetric-pooling/experiments/parity_divergence.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/sea_pair.py": ("cce707d167de8d9c705b30f5d15056e74b8963d0859904ca60e80e6d5a55f904", "03-research/phase-1827-asymmetric-pooling/experiments/sea_pair.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/warm_ports.py": ("bbe0fdbf03189ada6878ff083e25725a369af077a6f1aa01f2b26cf4882463ec", "03-research/phase-1827-asymmetric-pooling/experiments/warm_ports.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/causal_drain.py": ("b05f2a776529bd0520c54d5fd5e4b1026ff052f92e8161c6b3d6f62c5cf419c6", "03-research/phase-1827-asymmetric-pooling/experiments/causal_drain.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/edge_train.py": ("102d61c92fff50cd6646a0333b8091e353358602f47e019818fe97ef66e3bdfc", "03-research/phase-1827-asymmetric-pooling/experiments/edge_train.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/shared_sea.py": ("0482a0f0d688a424a1b75362b56c5ea67fce40aab159d6d7d3ac06a36139e0a4", "03-research/phase-1827-asymmetric-pooling/experiments/shared_sea.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/thermal_loader.py": ("4292c102a87fd38b0a5534aad15c5ffc6541ccb94480f4e5402d9d0a81626c92", "03-research/phase-1827-asymmetric-pooling/experiments/thermal_loader.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/mixed_storage.py": ("05e19cc93350b01ac690f86c60cf92573908c70dfe775d8bf545065e0407037a", "03-research/phase-1827-asymmetric-pooling/experiments/mixed_storage.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/storage_echo.py": ("f9c8989846ed1b34b1b62f80156f091067d755b4cf34b9459f42bcbde06bd7c8", "03-research/phase-1827-asymmetric-pooling/experiments/storage_echo.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/internal_phase.py": ("fdcf7eb0a255aa175155daf82bfd1e500c157373007a3e5446964122fa3897d4", "03-research/phase-1827-asymmetric-pooling/experiments/internal_phase.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/phase_memory.py": ("6307f7d2a8371e75554265ec04b337e6a5b4f2ff2f182ab03125f5ffe1eda24a", "03-research/phase-1827-asymmetric-pooling/experiments/phase_memory.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/latency.py": ("aea694b65616427ac083755a4618228bc0598871904bdb71523b053dd77d48f1", "03-research/phase-1827-asymmetric-pooling/experiments/latency.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/switched_counts.py": ("6dc56b7c4795b5c196ee3e63c2517e8c9f8f55f72733e19bfdc8b521edb42e5d", "03-research/phase-1827-asymmetric-pooling/experiments/switched_counts.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/dual_flags.py": ("4b509c265cc409af65b8f916dd28f1cd988f1941b47cbe906ba4ef369357b1b5", "03-research/phase-1827-asymmetric-pooling/experiments/dual_flags.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/five_risk.py": ("2e81b58e9ee8c2c1dc3b483dbc1c46ced4b7c6e1486f79677f394fc2a7f0b55f", "03-research/phase-1827-asymmetric-pooling/experiments/five_risk.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/shared_row.py": ("1949e082978460ca8c03d3b4c14575b1c252fa03e45bf38d0d2cf576576c83fa", "03-research/phase-1827-asymmetric-pooling/experiments/shared_row.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/reference_loss.py": ("c4484bbfe8e6b52ba1dbb2b729daa8ac565296f6493a185424e5d710b1059488", "03-research/phase-1827-asymmetric-pooling/experiments/reference_loss.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/two_misses.py": ("9136e6e5a41dfb4383ad3251a30b30a90c1485b0dbffdd84520192e7c08ceafd", "03-research/phase-1827-asymmetric-pooling/experiments/two_misses.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/majority.py": ("c057ae7b5e7295bec58374d3e79c8941064223215a3b38862f53851d05908b9d", "03-research/phase-1827-asymmetric-pooling/experiments/majority.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/finite_angles.py": ("9a398bde118032520952db1b880bdbc456233fbf901e8241c4423483987ba2a6", "03-research/phase-1827-asymmetric-pooling/experiments/finite_angles.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/coherent_leakage.py": ("3c8eb1d7fec612ff00991b4da4e4aac7eef302ae44db566ec1f5fccdb1049e48", "03-research/phase-1827-asymmetric-pooling/experiments/coherent_leakage.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/virtual_scores.py": ("019d204db1dacd512d421e9362fa22edb7281d3c414968e1c5b1fff6d2974623", "03-research/phase-1827-asymmetric-pooling/experiments/virtual_scores.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/pooled_fibres.py": ("7843248c7ac96adcdcd3a9f23ea5b8b50846327cf10ae22ef094b59a104d8009", "03-research/phase-1827-asymmetric-pooling/experiments/pooled_fibres.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/branch_volume.py": ("e981308e4b59734cd67653f5830ad6a07b7a0a3a018f9809815ce236bdbf35c6", "03-research/phase-1827-asymmetric-pooling/experiments/branch_volume.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/exterior_wedge.py": ("83f577feb302d20c6953ec90981ca143be75cc4206081c69fd97da98efb7fd02", "03-research/phase-1827-asymmetric-pooling/experiments/exterior_wedge.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/face_stability.py": ("179d7887a30907316bc6f65aa4e2ce297f72aaa6a5d9595b57ee96206c6b76d2", "03-research/phase-1827-asymmetric-pooling/experiments/face_stability.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/spectral_spread.py": ("1ff32e663840f977501ba3a4d40e04d70cee67e0e8005132e68dc71ee3b5e203", "03-research/phase-1827-asymmetric-pooling/experiments/spectral_spread.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/hybrid_stability.py": ("f4abc746389f85665e9d12241d953d4e17f2b37a34186b80728ea089968c8a27", "03-research/phase-1827-asymmetric-pooling/experiments/hybrid_stability.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/overlap_endpoint.py": ("c65ac7284bba3787a879d417a77ac45ece5609a01272ef3e06a9e5777596274e", "03-research/phase-1827-asymmetric-pooling/experiments/overlap_endpoint.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/angular_endpoint.py": ("826ebd71966cf3f047b3137cc35e3e63bdead02b0824a8f1df6ae733f5d67770", "03-research/phase-1827-asymmetric-pooling/experiments/angular_endpoint.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/mixed_endpoint.py": ("7452f8ae207e9341922da669cbb08d9a9333ce3d1fba2390d1ecb2d494a8cd35", "03-research/phase-1827-asymmetric-pooling/experiments/mixed_endpoint.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/single_endpoint.py": ("56b27f75ac80fb63cc575f47da7aa73c420bd963d82060a1df2e4358f942d557", "03-research/phase-1827-asymmetric-pooling/experiments/single_endpoint.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/harmonic_tail.py": ("b4332101bfa3ed09c2b3a646928be1574cd8ee5b90f9a8c3471d5e7925edb38e", "03-research/phase-1827-asymmetric-pooling/experiments/harmonic_tail.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/shared_odds.py": ("7e32c8b9ade1de7aa979eb20e7229d10090a78cb4d671e4d9873f6e8be5ccf19", "03-research/phase-1827-asymmetric-pooling/experiments/shared_odds.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/complementary_routes.py": ("d79ae200afcfaf33340551deff81879accab8174c652025c70942d9fb88b2a5e", "03-research/phase-1827-asymmetric-pooling/experiments/complementary_routes.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/all_partner_quadratic.py": ("ca5dea02ea6e349ba009a95e2409030d0a7830d805e5fdb5d3878216eefe2388", "03-research/phase-1827-asymmetric-pooling/experiments/all_partner_quadratic.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/half_probe.py": ("e7016e7600248a74dee2b3ffb16271e25a4f18d47d06dcc427384310837b39f4", "03-research/phase-1827-asymmetric-pooling/experiments/half_probe.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/charge_premium.py": ("24e395893992c0d8608ebc0a436f5170284cf4951cad8b5dd06aad11d6bbbe20", "03-research/phase-1827-asymmetric-pooling/experiments/charge_premium.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/near_curvature.py": ("80cec547ee1061ca3e945b100aefbf6bc5cdac6a28e4ffa088fce28a1a75fe63", "03-research/phase-1827-asymmetric-pooling/experiments/near_curvature.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/mixed_cover.py": ("9f2415140c8b4b097e4ea9ebc61efb12d460d929a29ae3e26fe620569bf7a757", "03-research/phase-1827-asymmetric-pooling/experiments/mixed_cover.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/joint_charge.py": ("bfa3ccb76b01462bc96bbe52eaddc8578365d1939705fdc9de87d4657debc531", "03-research/phase-1827-asymmetric-pooling/experiments/joint_charge.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/anchor_cover.py": ("94d5e24e04e228687c0cce7dde762e14616b948ef993ae2126c42b6e15c3e2d5", "03-research/phase-1827-asymmetric-pooling/experiments/anchor_cover.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/anchor_equal.py": ("f37810989bd6df4921b934467a594171b5db1a673bdf5bb176dc66bd6ac7cf1e", "03-research/phase-1827-asymmetric-pooling/experiments/anchor_equal.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/charge_gap.py": ("3fa05b6ac0d38ebb20adfecee66ec67466eb888032ccf2315c0ae525688e765e", "03-research/phase-1827-asymmetric-pooling/experiments/charge_gap.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/graph_overlap.py": ("84a190716f6b527ec7a33de2cee8aecdd52b0c74c0ddc0757c1d79f561964dc5", "03-research/phase-1827-asymmetric-pooling/experiments/graph_overlap.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/remote.py": ("2ef27799be45a71ec5b16d374d5f9089f50387a8dab7f5a32c252cae18f623a7", "03-research/phase-1827-asymmetric-pooling/experiments/remote.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/transverse.py": ("1aa0d6cb613f18f2f7ddcf50ddc2117e6d278e2e7ed179f558a792eb9cce6794", "03-research/phase-1827-asymmetric-pooling/experiments/transverse.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/tilt.py": ("5a8df59bc26471089b8925b889c4285f01f33517951348fc9ec82160e1919e98", "03-research/phase-1827-asymmetric-pooling/experiments/tilt.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/all_arms.py": ("d41dba749ef57276090c8d51312d53be588566baff5725a7430ac05c8a47f88e", "03-research/phase-1827-asymmetric-pooling/experiments/all_arms.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/directional.py": ("08599a7c62146337212c83047bc744c601c6625ab04a907c3d79bc5fcb040b81", "03-research/phase-1827-asymmetric-pooling/experiments/directional.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/port_dual.py": ("2ff24fde809241d7ff32c0d712acd190bb6a44068ee350ef3ae149d886d24412", "03-research/phase-1827-asymmetric-pooling/experiments/port_dual.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/curvature.py": ("99d6dab02cf292a1fdf05d37a26b042eef6854a3da15d73cb1b396f1848a3dfb", "03-research/phase-1827-asymmetric-pooling/experiments/curvature.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/score_envelope.py": ("de69a67e406e8da31529812bd3e6fd1669ab4796517de32b1693c66e3caf53df", "03-research/phase-1827-asymmetric-pooling/experiments/score_envelope.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/finite_frontier.py": ("f56a21e0f8272e29897598c19bd94b65665df2ccb6d607571682882451f85681", "03-research/phase-1827-asymmetric-pooling/experiments/finite_frontier.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/disk_risk.py": ("d4d08ddfb0fbf8cf1d23ff3f64fe81da87c63a35b77abe4edf2d648850f60c98", "03-research/phase-1827-asymmetric-pooling/experiments/disk_risk.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/all_separations.py": ("3a273c1ea425169b8ea8d9a9b1f8ae42c7afd912c284b474416cd6fb729ea7a9", "03-research/phase-1827-asymmetric-pooling/experiments/all_separations.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/plane_bound.py": ("77411cbdd390a3c6c1a0e83b616e5859145f095ea04b470326af024a0f5049c6", "03-research/phase-1827-asymmetric-pooling/experiments/plane_bound.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/plane_readout.py": ("60cc9e3c5d02ff8cf73d239e88081cfd0d758480fd848d1f6f3ea3186cffc4b1", "03-research/phase-1827-asymmetric-pooling/experiments/plane_readout.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/two_outputs.py": ("a96b34cb16f9463da83654b52495a518fb0fe30308621f8ec1e8d315011e3746", "03-research/phase-1827-asymmetric-pooling/experiments/two_outputs.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/free_flags.py": ("f313c01b0afde454b6d22283d8bc0a8e083a0aefcc53f3c6926fbda401770d32", "03-research/phase-1827-asymmetric-pooling/experiments/free_flags.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/flag_counter.py": ("940c208d09e709f5117a62bb26fab0d9d86e0cc039d1fe78cee9c4e118b241ab", "03-research/phase-1827-asymmetric-pooling/experiments/flag_counter.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/spectral_lifts.py": ("f38ec3daeb00b9c55ee91ecf04b2484d3281a169eab4ca721a6eba429df01dbd", "03-research/phase-1827-asymmetric-pooling/experiments/spectral_lifts.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/neighbor.py": ("23ce2574397fbf8f7bc74359f44434a377813fc0c38f458fd0164f9738fcc274", "03-research/phase-1827-asymmetric-pooling/experiments/neighbor.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/distributed.py": ("fd4345cb396a0cc23e87353cc19ff20edb456aebf261b926bfdf2537c9381c9c", "03-research/phase-1827-asymmetric-pooling/experiments/distributed.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/reciprocal.py": ("4e76882283741f24c6022c241c9c9b14e411407c3d389893169929f584721d3b", "03-research/phase-1827-asymmetric-pooling/experiments/reciprocal.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/matching_cycle.py": ("21ab046962ffc21e0a2097e853a05134809d50bd680e35080548fb409b052d04", "03-research/phase-1827-asymmetric-pooling/experiments/matching_cycle.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/incidence.py": ("ed5462d776182b4a266c41920749eae5e24fe9e2e5902df64be33f3d2f836a46", "03-research/phase-1827-asymmetric-pooling/experiments/incidence.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/mixing.py": ("ce628defb15752561eb95bd5f1a7cec8a102b291adc160fa8871e57543fb3745", "03-research/phase-1827-asymmetric-pooling/experiments/mixing.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/rigidity.py": ("d2d9747090377fc44420e633dca8a6fd6bc64d9205cbaf1c9bd9d8f5f9f93d3a", "03-research/phase-1827-asymmetric-pooling/experiments/rigidity.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/recenter.py": ("bc523296fef16a2c93033f47a18a86164e66e6d0023b943e73d40ae8c52267e5", "03-research/phase-1827-asymmetric-pooling/experiments/recenter.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/local_parity.py": ("3c0fe7931183cffa49b07c4572187ff00b0b97fd6dc5d8c24c3e83255f45263f", "03-research/phase-1827-asymmetric-pooling/experiments/local_parity.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/overlap.py": ("9f07e80d86d93d767ff0821562ccbd61f1c920fd8a25939426d56a68c1325bab", "03-research/phase-1827-asymmetric-pooling/experiments/overlap.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/frame_lift.py": ("5fca88b6f0133286477a9fab0399401cb28fdfc32e19a79b31085e49ad5ce565", "03-research/phase-1827-asymmetric-pooling/experiments/frame_lift.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/lift_gap.py": ("a2cce231fe8542826883b735780b2891d31a7755e56f3f4afb4bd784d8900b9e", "03-research/phase-1827-asymmetric-pooling/experiments/lift_gap.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/uniform_lift.py": ("c962c70532d0951bf8d7e2ce685dae429c6da885365b18386cec248566c6a265", "03-research/phase-1827-asymmetric-pooling/experiments/uniform_lift.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/reverse_cut.py": ("c2f3914f61fdd6717a08770307ed1c5d2a716b088ed7a504c7b268d8cad5ae1f", "03-research/phase-1827-asymmetric-pooling/experiments/reverse_cut.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/hybrid_sites.py": ("664d2e7011166d2f5c91c331d72fdf88bfa5300eae8ff5cd840e41d25eacf0c0", "03-research/phase-1827-asymmetric-pooling/experiments/hybrid_sites.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/full_triples.py": ("40f3a1e6e4de0f7545b6db21d07be9e69d2fa41be27c15994c3732ee8e239251", "03-research/phase-1827-asymmetric-pooling/experiments/full_triples.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/flag_odds.py": ("fa102ae55f7a9d6f205b61d3caaeebd3009de5a3b7985e083e80b7059835333d", "03-research/phase-1827-asymmetric-pooling/experiments/flag_odds.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/partner_odds.py": ("6a33f9de8aa3ce1a40bacb4688a639bf3dad151961a9e0f6a6cb02e40157fa22", "03-research/phase-1827-asymmetric-pooling/experiments/partner_odds.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/frame.py": ("06d9c0e6461236a86552e87f664a3954a9332c17c17407c13d381758e8ea97a9", "03-research/phase-1827-asymmetric-pooling/experiments/frame.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/angle_cost.py": ("5c9cf26c52e1f3235d1444b17373e2c83fc941c9d5f84952ff0778afc9950b49", "03-research/phase-1827-asymmetric-pooling/experiments/angle_cost.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/high_rate.py": ("d33f4d7af1a924daadca946aad08d90c24f14ecda7d955509f8b5524f743d4ae", "03-research/phase-1827-asymmetric-pooling/experiments/high_rate.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/rate_transfer.py": ("278bdf35262dfd6e2c37acd6188a6e3ae1feda68dd505e378ff55b49d911ea19", "03-research/phase-1827-asymmetric-pooling/experiments/rate_transfer.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/complement.py": ("d6d4de56be1489479278db21c0ba9e9536edf1ba1cb1d646dfd0ed611ef7df8b", "03-research/phase-1827-asymmetric-pooling/experiments/complement.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/split_angles.py": ("bd1bea2a4a2f0bbb770a4bfc23978840ff5212d61562d5c333cea1cd16d2aca4", "03-research/phase-1827-asymmetric-pooling/experiments/split_angles.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/angles.py": ("a30fc94ab2ef9061c593d94aaca1e2ac7ff17a187965b907e881c5d306d2b7b4", "03-research/phase-1827-asymmetric-pooling/experiments/angles.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/blind_plane.py": ("746c71cc6371e8a1f216e4ce0ab515ca87e60bef19af6000e1913c8202c712d2", "03-research/phase-1827-asymmetric-pooling/experiments/blind_plane.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/joint_floor.py": ("6389f8a323a6d2ea18c9862b1aa99d7de3ce9b1338f3367be02105a3504c6b80", "03-research/phase-1827-asymmetric-pooling/experiments/joint_floor.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/spectral_donors.py": ("8a3899c4fce2f66a32d7807ff989b3387402fe26ecd5ac6ac484d5e707f5f68e", "03-research/phase-1827-asymmetric-pooling/experiments/spectral_donors.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/mixed_edges.py": ("a8f3c5c44ae6417961af72f32f0850cc20478bf02b743921f3e8e3685cac9a24", "03-research/phase-1827-asymmetric-pooling/experiments/mixed_edges.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/odds.py": ("22b0872585c32fa37404a5ad3185140936e4010c7ea97111531a7d9e8d188a4f", "03-research/phase-1827-asymmetric-pooling/experiments/odds.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/graded.py": ("8e510f2dfab35fe2a933315c446f62d3f5acae62707136676511681cc16a68e9", "03-research/phase-1827-asymmetric-pooling/experiments/graded.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/traffic.py": ("29e99bd41696da8ece753acf67488a1cbe3ce8bdd4884087832b200f7bf66ba7", "03-research/phase-1827-asymmetric-pooling/experiments/traffic.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/routing.py": ("1a04868de9a2a7c0afef63ce9161c9e691f6617be5601de5d741251f7ecc65cc", "03-research/phase-1827-asymmetric-pooling/experiments/routing.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/regular.py": ("fa411a460f0535b19dd92a31fef6c04e02aeaab16b2770591c8208c9f63cc6dc", "03-research/phase-1827-asymmetric-pooling/experiments/regular.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/unequal.py": ("7535169dc50aa9ecc46a6bef611810a3180559cc05e00d8faa832f384859973c", "03-research/phase-1827-asymmetric-pooling/experiments/unequal.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/lifted.py": ("3cb3bdec515a444382657f9e1e0c4a3a988c994af333af686a61cfb771686de6", "03-research/phase-1827-asymmetric-pooling/experiments/lifted.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/trace.py": ("6eb1fb23e51647f91de5e0c31aaf0c6c23e3b83c81fea6073bd4659b0e694b1e", "03-research/phase-1827-asymmetric-pooling/experiments/trace.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/concentration.py": ("3d5514431ef5c881a928cd86770375d1aca0efd67f8c4f251e1baad9b3a44ffd", "03-research/phase-1827-asymmetric-pooling/experiments/concentration.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/graph.py": ("d35f9c759c080925a975684105427319a640133a901fa60589e5fc68270880c7", "03-research/phase-1827-asymmetric-pooling/experiments/graph.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/cross.py": ("3f2ce10f739d9879451af8038540d4dd49918f7d7973d07f32c2b68942e2947f", "03-research/phase-1827-asymmetric-pooling/experiments/cross.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/recipient.py": ("becb49bfd6ee12f781ce2a0046883cb4ee2a7930cf383957aebef7b65cc354fc", "03-research/phase-1827-asymmetric-pooling/experiments/recipient.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/wedge.py": ("8b99ca3b2de1b6dd711d1170df7d65c15278bab5d78abfd16ad03ede3aac23e9", "03-research/phase-1827-asymmetric-pooling/experiments/wedge.txt"),
    "03-research/phase-1827-asymmetric-pooling/checks/mixed.py": ("cdb474951d6f58f05bdc4325974a5556e3e061e62cd437951e6e35cb436cefbb", "03-research/phase-1827-asymmetric-pooling/experiments/mixed.txt"),
    "03-research/phase-1826-balanced-compressions/checks/coupled.py": ("3a40f05c8c967db924657a6433cca0f41a6c50329ca485a88fdf4db43642204a", "03-research/phase-1826-balanced-compressions/experiments/coupled.txt"),
    "03-research/phase-1826-balanced-compressions/checks/reverse.py": ("06f6919ce9b4d24d737da6017165779b18dd70d8538a728db53ace3a04bcd785", "03-research/phase-1826-balanced-compressions/experiments/reverse.txt"),
    "03-research/phase-1826-balanced-compressions/checks/physical.py": ("15435d3034a5e868563ae73545745a29adf17935540f16fc829c119e9cd31a78", "03-research/phase-1826-balanced-compressions/experiments/physical.txt"),
    "03-research/phase-1826-balanced-compressions/checks/local.py": ("b1d253323c4adb960a4c6467fc798c5f18aab318cd59c829a88cde9867ac743c", "03-research/phase-1826-balanced-compressions/experiments/local.txt"),
    "03-research/phase-1825-pooling-window/checks/local.py": ("a1ed8c31323bf2392b75a337646288a82b120c7e76dd65f7790e2f1c30b44f9a", "03-research/phase-1825-pooling-window/experiments/local.txt"),
    "03-research/phase-1824-shared-rigidity/checks/local.py": ("42959d66416c90977b7ad3bd748ac55c0474c8e8cbef601dc90aa88e81f7926a", "03-research/phase-1824-shared-rigidity/experiments/local.txt"),
    "03-research/phase-1823-frequency-quotient/checks/local.py": ("7573b85e5764fd06d8bb14d5169b9e00cfece6fdedfaedcff81a195f91515428", "03-research/phase-1823-frequency-quotient/experiments/local.txt"),
    "03-research/phase-1822-bath-curvature/checks/local.py": ("cd2afdefd569737b9b82497dc4ccfc4fbb3e61688bd803b3f1af0b5937c5ec9b", "03-research/phase-1822-bath-curvature/experiments/local.txt"),
    "03-research/phase-1821-noisy-register/checks/local.py": ("5a67b5aa142888f79ee53719f9ec209945d94c655dda092096612351068b0b6a", "03-research/phase-1821-noisy-register/experiments/local.txt"),
    "03-research/phase-1820-streaming-disk/checks/local.py": ("f518d7ce01529e1f9a498292d8ae99c0f95c793c0c1c7d761acfdd485a8a17d6", "03-research/phase-1820-streaming-disk/experiments/local.txt"),
    "03-research/phase-1819-shared-disk/checks/local.py": ("c8dd67689914e1bc26b4daf877b22bc825eccda25043386c9e1d4593efa98500", "03-research/phase-1819-shared-disk/experiments/local.txt"),
    "03-research/phase-1818-intact-score/checks/local.py": ("a57d4daa70ea8b966c4e61a4f6aff421c5eef30b92f6b86ded3e0d79caed5d25", "03-research/phase-1818-intact-score/experiments/local.txt"),
    "03-research/phase-1817-score-compatibility/checks/local.py": ("82718a378da6f9b4ffc16a4ea57ef2b1aca93aefa5208d4a0ad4aad27c463b89", "03-research/phase-1817-score-compatibility/experiments/local.txt"),
    "03-research/phase-1816-allocation-frontier/checks/local.py": ("c9aa8c8439312b2566ca7a86a8b9fe342c1b004ab692a1f71f2924e4818a0088", "03-research/phase-1816-allocation-frontier/experiments/local.txt"),
    "03-research/phase-1815-pooled-deficit/checks/local.py": ("44c6d4d0bdfb85b6cfaff3a3c0ef7e5ab0d4c16a30405a42009d1439147891f1", "03-research/phase-1815-pooled-deficit/experiments/local.txt"),
    "03-research/phase-1814-loss-flags/checks/local.py": ("cd4aa707791cd6772e8aa9dbdb8cfc64aff3bbe08c10264c9292d5855f04f864", "03-research/phase-1814-loss-flags/experiments/local.txt"),
    "03-research/phase-1813-copy-threshold/checks/local.py": ("861ac14b114916c8d154ac49f0bde75b1ad64cc07147bdef405741eccb259615", "03-research/phase-1813-copy-threshold/experiments/local.txt"),
    "03-research/phase-1812-passive-emulator/checks/local.py": ("b6a1a569ce7f1c6e33995fbeb3bc6c5c9fdd65f0b71aacd8049f5b3049efb360", "03-research/phase-1812-passive-emulator/experiments/local.txt"),
    "03-research/phase-1811-driven-parity/checks/local.py": ("2d07214802d5c77f0d219d6aa09cd31025b38669ac13a12c57e9fcb4beb1039e", "03-research/phase-1811-driven-parity/experiments/local.txt"),
    "03-research/phase-1810-contour-influence/checks/local.py": ("4ead148efebf0c0f4a60b222ac820e41bbe748f4f4d2406b14b4b22f837d97d5", "03-research/phase-1810-contour-influence/experiments/local.txt"),
    "03-research/phase-1809-graded-influence/checks/local.py": ("b60893917e1efbc0139de97d8163ca6f035268e75aa986b21e01f92f3401f43c", "03-research/phase-1809-graded-influence/experiments/local.txt"),
    "03-research/phase-1808-causal-influence/checks/local.py": ("464c04fb4584f5f12cf775361cecc960d0a836e1c9a4fc9f938c5b328e1f34f9", "03-research/phase-1808-causal-influence/experiments/local.txt"),
    "03-research/phase-1807-thermal-compression/checks/local.py": ("08d67ded5db86f396c84b28a337178e447919b2dd8a6237bbb344a219fb1b184", "03-research/phase-1807-thermal-compression/experiments/local.txt"),
    "03-research/phase-1806-intermittent-memory/checks/local.py": ("5d8b21713fcf9838edbe590e4107875e868a69b4f8c791f8337b28f43dd138cf", "03-research/phase-1806-intermittent-memory/experiments/local.txt"),
    "03-research/phase-1805-returning-contacts/checks/local.py": ("931ef201ab4c3f8406dc9f274e0d68b3a1c188d7256d2f570370f21f04ae86ae", "03-research/phase-1805-returning-contacts/experiments/local.txt"),
    "03-research/phase-1804-clock-guard/checks/local.py": ("b01e2013831f2fb6027c8b10e1021953d083fed2c7804a9ef91ac2a11e7f3244", "03-research/phase-1804-clock-guard/experiments/local.txt"),
    "03-research/phase-1803-private-sign-reset/checks/local.py": ("61f53c4b493ff83f73ce10285bdf43217d2a1f6bd113a3ad97553704d8a56f80", "03-research/phase-1803-private-sign-reset/experiments/local.txt"),
    "03-research/phase-1802-passive-reset/checks/local.py": ("347c4eaf8f62dada1839df41ff2bd625a29ed37bd6e2cfa0f52103b577f28ac4", "03-research/phase-1802-passive-reset/experiments/local.txt"),
    "03-research/phase-1801-sublattice-reset/checks/local.py": ("e76e6443b5ccdb7ee5ffb58633f730ca7b2128e2748084ad4b96735d653a80d3", "03-research/phase-1801-sublattice-reset/experiments/local.txt"),
    "03-research/phase-1800-short-train/checks/local.py": ("9a738e0463936b32301dac2ea6e8d8fb27d269d6f62b883617ab9cc7a8365b55", "03-research/phase-1800-short-train/experiments/local.txt"),
    "03-research/phase-1799-local-parity-train/checks/local.py": ("044689e2fdce0d4460dbdd5cb0bbd7d56160c9f8ce27db9cf7e04442b688dac6", "03-research/phase-1799-local-parity-train/experiments/local.txt"),
    "03-research/phase-1798-remote-parity/checks/local.py": ("265568dd06a3d078e3af63c2a7e0192bf44aad1b551477e95cdcfe30fade2386", "03-research/phase-1798-remote-parity/experiments/local.txt"),
    "03-research/phase-1797-offline-orbit/checks/local.py": ("6698410c8940a89a35cc198497b570654bb32a447e9bf1f31e9f7ff277da5c13", "03-research/phase-1797-offline-orbit/experiments/local.txt"),
    "03-research/phase-1796-loss-feedback/checks/local.py": ("0a48e5dd1e97cab08913a1f091876cfc7f21951724df2bf5c1913d29b41ace97", "03-research/phase-1796-loss-feedback/experiments/local.txt"),
    "03-research/phase-1795-intrapulse-residue/checks/local.py": ("a216216e951a8b024d4b77669b4a1869f9ae03a43e38a3f070b401cfb17b79db", "03-research/phase-1795-intrapulse-residue/experiments/local.txt"),
    "03-research/phase-1794-residue-controller/checks/local.py": ("8365e3a94e481ae1037b9754ef41fad3e92d5ac513463418f28b9e03d3068be3", "03-research/phase-1794-residue-controller/experiments/local.txt"),
    "03-research/phase-1793-controller-uncertainty/checks/local.py": ("cfdfc908caafbf1ffdb870ac638266695667b2e3b06e48010be7b5c3e4e6c747", "03-research/phase-1793-controller-uncertainty/experiments/local.txt"),
    "03-research/phase-1792-squeezed-controller/checks/local.py": ("d2bd808cf066330af92feddd57c72302f8c499b116a29b47dd4b2da30cf32edf", "03-research/phase-1792-squeezed-controller/experiments/local.txt"),
    "03-research/phase-1791-quantized-drive/checks/local.py": ("e907fe6ef6771acf7eaafd1064b880c2d02fb456cf89a95e5bfef1cd1f4ba626", "03-research/phase-1791-quantized-drive/experiments/local.txt"),
    "03-research/phase-1790-filtered-line/checks/local.py": ("9aa11e2e8826307cb3f6dc3a7d346212844d886c386c092f29a539c018c529f8", "03-research/phase-1790-filtered-line/experiments/local.txt"),
    "03-research/phase-1789-current-echo/checks/local.py": ("7f45687c5ed47f29d2863ac6cc1ebf3e2e5ed982627a20fdd7e00221f8cfc9a9", "03-research/phase-1789-current-echo/experiments/local.txt"),
    "03-research/phase-1788-dispersive-challenge/checks/local.py": ("006b1c79d3b7e8bf7782a0f9180a7ca772ca4a148215778c02df4ae7f06d6f43", "03-research/phase-1788-dispersive-challenge/experiments/local.txt"),
    "03-research/phase-1787-private-visibility/checks/local.py": ("6782c308b24b8bfd35e4b472e97cf2be2915600fbd1e5ebb103bdee5950717b5", "03-research/phase-1787-private-visibility/experiments/local.txt"),
    "03-research/phase-1786-visibility-probe/checks/local.py": ("68c51b5d6265e6f68599ad718a3eb09a87468ac6ff200feb59d98577201a5fde", "03-research/phase-1786-visibility-probe/experiments/local.txt"),
    "03-research/phase-1785-harmonic-recovery/checks/local.py": ("f078b10cb7ba066f84acc4461740744176d6354c8d78f5c0276d1bd4fc8fec9a", "03-research/phase-1785-harmonic-recovery/experiments/local.txt"),
    "03-research/phase-1784-modular-split/checks/local.py": ("8df8235f2c639748519ed55db692ac34ab2776762a5df8e0394522b84ab51ae1", "03-research/phase-1784-modular-split/experiments/local.txt"),
    "03-research/phase-1783-subnormal-score/checks/local.py": ("60deba0257d688f789cbe650973973fab5f7296e3936618763fd14bc8a6b9777", "03-research/phase-1783-subnormal-score/experiments/local.txt"),
    "03-research/phase-1782-hybrid-score/checks/local.py": ("e2868a6fd5e44efa37c785423bdaaf17ef26cf88af11b908bf5da962cc3096d0", "03-research/phase-1782-hybrid-score/experiments/local.txt"),
    "03-research/phase-1781-phase-pooling/checks/local.py": ("f77d537ff87fe274aff2b27cf648954ae7d36d541f1334412c802f050fb50d2d", "03-research/phase-1781-phase-pooling/experiments/local.txt"),
    "03-research/phase-1780-noisy-program/checks/local.py": ("03ee7cb30f4a418b65a7618e323541d0e819a5236e0d635525fb927523d02efa", "03-research/phase-1780-noisy-program/experiments/local.txt"),
    "03-research/phase-1779-coherent-calibration/checks/local.py": ("5884485ef6635c1d8e886b4e8b9b72f87593cc3c2aeb9f266bc021a403e78358", "03-research/phase-1779-coherent-calibration/experiments/local.txt"),
    "03-research/phase-1778-calibrated-erasure/checks/local.py": ("bb7ac45bfd3843ca2c395b142e5a5138f99be2e79e6171f04ddfacb885c370e7", "03-research/phase-1778-calibrated-erasure/experiments/local.txt"),
    "03-research/phase-1777-path-visibility/checks/local.py": ("85c98f07bdbfa622b4c97ea55950dc301684cdf0c8e133a187068063b9d66fa4", "03-research/phase-1777-path-visibility/experiments/local.txt"),
    "03-research/phase-1776-radial-erasure/checks/local.py": ("55ba2a2397ef4582455feead7ff05381c2a739f3d86ca8c9a39f146aebe9e6d1", "03-research/phase-1776-radial-erasure/experiments/local.txt"),
    "03-research/phase-1775-local-obstruction/checks/local.py": ("aac6b2ea23e8d5fa4f0b40a538726b2c7e7f75767b67431b66649ad550cc441c", "03-research/phase-1775-local-obstruction/experiments/local.txt"),
    "03-research/phase-1774-spectral-tolerance/checks/local.py": ("e8c81ef4147f5094ea6b336b0c1504ae5553557dd12bcd363ce25124eb7253a3", "03-research/phase-1774-spectral-tolerance/experiments/local.txt"),
    "03-research/phase-1773-chirped-analyzer/checks/local.py": ("5275899dc95296c348296d1562024a4212357143748032c0e17a86eca566c06d", "03-research/phase-1773-chirped-analyzer/experiments/local.txt"),
    "03-research/phase-1772-selective-analyzer/checks/local.py": ("3d56233b00046023ef083f9ba8e41394cb8a98790c4143d3736829b8eefdcc1b", "03-research/phase-1772-selective-analyzer/experiments/local.txt"),
    "03-research/phase-1771-noisy-orbit/checks/local.py": ("1d9fda9098e1c1e718ad18fa67bbaad3586ceb608c95c157745cdc861ae8b6f8", "03-research/phase-1771-noisy-orbit/experiments/local.txt"),
    "03-research/phase-1770-orbital-parity/checks/local.py": ("62835e83af4fd2b44e32706279bbacd52df9374db5c7855b908050e3c44680bd", "03-research/phase-1770-orbital-parity/experiments/local.txt"),
    "03-research/phase-1769-gaussian-access/checks/local.py": ("d0f279089fde34416c1a7c5f9936df317d01b7bb26c1fa66ac1b004a2a1f8e01", "03-research/phase-1769-gaussian-access/experiments/local.txt"),
    "03-research/phase-1768-canonical-envelope/checks/local.py": ("f41419e0f0c0ec8b98b4b201480acbef2ffd09b518748da96c95dc5fc542372a", "03-research/phase-1768-canonical-envelope/experiments/local.txt"),
    "03-research/phase-1767-gram-distance/checks/local.py": ("6504f1996254d7c4c34faf0cb96b48d5980b1154ea98e1c1a4a1d65ea8e1bd7a", "03-research/phase-1767-gram-distance/experiments/local.txt"),
    "03-research/phase-1766-modular-stability/checks/local.py": ("cbb87be73fcae25be79af4b47b6ea65d852cb2052a5f1b89527780dc4ef63f18", "03-research/phase-1766-modular-stability/experiments/local.txt"),
    "03-research/phase-1765-quantum-frame/checks/local.py": ("ee82e3610931c5885c79ad52a700fb370c496e3a67e59f36717608fe9f8330ac", "03-research/phase-1765-quantum-frame/experiments/local.txt"),
    "03-research/phase-1764-orbit-risk/checks/local.py": ("9c0cc78d1f56062de6226e352d6b727a45337830a8aab0da3b7e435583462ab0", "03-research/phase-1764-orbit-risk/experiments/local.txt"),
    "03-research/phase-1763-frame-resets/checks/local.py": ("acab3521c373714b347c16ebb033d570b8dfb90abe0d86d6e0aea75377362a77", "03-research/phase-1763-frame-resets/experiments/local.txt"),
    "03-research/phase-1762-calibrated-register/checks/local.py": ("4f6d29acdaafe615e39ced7bca35d680a10c289fe16f7228b3306d3578d5aeeb", "03-research/phase-1762-calibrated-register/experiments/local.txt"),
    "03-research/phase-1761-gaussian-memory/checks/local.py": ("b06b45b52154af67cd3f8ab3e480fbedd427092922e6a099a5cdf627a467a156", "03-research/phase-1761-gaussian-memory/experiments/local.txt"),
    "03-research/phase-1760-loss-clock/checks/local.py": ("cf6c50df9677902f108f40de61a93f17770a91103a48af6aec2a7f9146ec6fab", "03-research/phase-1760-loss-clock/experiments/local.txt"),
    "03-research/phase-1759-axis-storage/checks/local.py": ("6ba5f1d8008f369010d361500165fc06c5ef6ca7f00291566cb276ce5ca5075c", "03-research/phase-1759-axis-storage/experiments/local.txt"),
    "03-research/phase-1758-lifetime-threshold/checks/local.py": ("4d5a24d1aabd7d8db6ee9ac94b209963d4cbdf6b082f6f9eecb9609f43182eaf", "03-research/phase-1758-lifetime-threshold/experiments/local.txt"),
    "03-research/phase-1757-capacitive-frontier/checks/local.py": ("054ddd6219bb052e6e2b3e5835de490451dc74966884e2f28e9003ec528db079", "03-research/phase-1757-capacitive-frontier/experiments/local.txt"),
    "03-research/phase-1756-bath-clock/checks/local.py": ("d7ff57f6e9ec3cd566f901f6e82d26dfe7e3550380b73f027cafd89b24a64f5d", "03-research/phase-1756-bath-clock/experiments/local.txt"),
    "03-research/phase-1755-drift-risk/checks/local.py": ("c67f077f2d62b7285e53aa611f6c60cd4fbd212265c40713fa435475a23ffe89", "03-research/phase-1755-drift-risk/experiments/local.txt"),
    "03-research/phase-1754-calibrated-aperture/checks/local.py": ("76e216caeb61017719dd906b0acd36db34f16dba27a57b29799b43a86568262c", "03-research/phase-1754-calibrated-aperture/experiments/local.txt"),
    "03-research/phase-1753-aperture-clock/checks/local.py": ("0cce52215cea3dc481d125932f9e504f57097d4ca499fc990890e319b07f2c24", "03-research/phase-1753-aperture-clock/experiments/local.txt"),
    "03-research/phase-1752-qubit-clock/checks/local.py": ("253d0bf1d55eb5f1bfb7e677157a1e5e9af68c36cba445cebd38ac73453d1805", "03-research/phase-1752-qubit-clock/experiments/local.txt"),
    "03-research/phase-1751-triple-frontier/checks/local.py": ("4f538bb32873bd3424d40685dee761596cccb8b737cff9fbc091d8a9f07e877e", "03-research/phase-1751-triple-frontier/experiments/local.txt"),
    "03-research/phase-1750-disk-frontier/checks/local.py": ("0bda7fbffad57a76f9bf7fe2882e1fd508de620cc4548c72983b4a4b73603b29", "03-research/phase-1750-disk-frontier/experiments/local.txt"),
    "03-research/phase-1749-audited-reset/checks/local.py": ("09bb13e4b8484e739c5c1a22136114f270c251f624c61d8bcdc4320976e602eb", "03-research/phase-1749-audited-reset/experiments/local.txt"),
    "03-research/phase-1748-exchange-memory/checks/local.py": ("f153b513bacacee86d29d9cac83aab35240cd0d0932bc427638627536c2bc760", "03-research/phase-1748-exchange-memory/experiments/local.txt"),
    "03-research/phase-1747-exchange-geometry/checks/local.py": ("0343b2fa37b1605924d6296883165e6ff0e54ea28b596a47c3e77026522c719d", "03-research/phase-1747-exchange-geometry/experiments/local.txt"),
    "03-research/phase-1746-exchange-drive/checks/local.py": ("b1c62f17f3151dbf1968c5f0d27ffc8e1b9a9a8aca046eb5ac03ff2aab55a8ae", "03-research/phase-1746-exchange-drive/experiments/local.txt"),
    "03-research/phase-1745-distributed-loss/checks/local.py": ("0d4a2205fa2f2d69a8f334bf6e07732eaee06e2fa6e72dec227f491616af65ec", "03-research/phase-1745-distributed-loss/experiments/local.txt"),
    "03-research/phase-1744-loss-crossover/checks/local.py": ("4e385363f87e97209c9bc400f0745f8094a3bcc7db62c21269b980240ec0ce96", "03-research/phase-1744-loss-crossover/experiments/local.txt"),
    "03-research/phase-1743-drive-energy/checks/local.py": ("b3c3b1032ed75439b67e392a9d219f9c9ded6fe5fb8e71868ca7ae2aa6ec0230", "03-research/phase-1743-drive-energy/experiments/local.txt"),
    "03-research/phase-1742-matched-rails/checks/local.py": ("8ad8104576d1cfa1c1ad7953469ed2a2eab407011ac31383eb6e046430794f61", "03-research/phase-1742-matched-rails/experiments/local.txt"),
    "03-research/phase-1741-fourier-echo/checks/local.py": ("ab75a7688318d1571e5f410a5422a43bf729f87abf6eeb8db9c240ccd6ef3777", "03-research/phase-1741-fourier-echo/experiments/local.txt"),
    "03-research/phase-1740-meter-pulses/checks/local.py": ("47ecf1da29cfdc118c3fa90caafc8b6e0cbb151f39f2a7431b373481ecd9c15b", "03-research/phase-1740-meter-pulses/experiments/local.txt"),
    "03-research/phase-1739-reflected-meter/checks/local.py": ("8c382f271c620a962766168e779c4dbf225909fd3e200ea74a41194c16bcfe18", "03-research/phase-1739-reflected-meter/experiments/local.txt"),
    "03-research/phase-1738-flag-calibration/checks/local.py": ("f97f9513cbd5d1eb5ff2b184bc3326afdda3ee66fb49cb06aef174ef31d527cb", "03-research/phase-1738-flag-calibration/experiments/local.txt"),
    "03-research/phase-1737-random-mixers/checks/local.py": ("f42b88869f545fa29f5383351b55ce55c700fe6fa50c2f761ef77eb56327737d", "03-research/phase-1737-random-mixers/experiments/local.txt"),
    "03-research/phase-1736-paired-tail/checks/local.py": ("4945783d589bfa4fd63c6e16714ec38b053ae2138b94ed90599e819c3597348c", "03-research/phase-1736-paired-tail/experiments/local.txt"),
    "03-research/phase-1735-count-degree/checks/local.py": ("2b346fc3c4e7a8db9ab892022955e241711aa0bb2629c2315bdbd88d749bfdfd", "03-research/phase-1735-count-degree/experiments/local.txt"),
    "03-research/phase-1734-fourier-holes/checks/local.py": ("329b456eda732ce4622fc24a6fffcb7c02ef919ec1e3c622e695991356b47a3e", "03-research/phase-1734-fourier-holes/experiments/local.txt"),
    "03-research/phase-1733-folded-signs/checks/local.py": ("2714344127d622423b5a5a2c8b5e5f3539eab0111e47e9acafc7b047eeb444c6", "03-research/phase-1733-folded-signs/experiments/local.txt"),
    "03-research/phase-1732-coincidence-limit/checks/local.py": ("22966d58bdd6f57b6a18f64398cadced0778cc9fe0a66333489dbfe6e4e294e9", "03-research/phase-1732-coincidence-limit/experiments/local.txt"),
    "03-research/phase-1731-resolved-words/checks/local.py": ("914caee96cf89be4f7fc50873afdb994e1b9386d4e929f96b704bbf482b218ad", "03-research/phase-1731-resolved-words/experiments/local.txt"),
    "03-research/phase-1730-aligned-bank/checks/local.py": ("fb5f7ee6ca4b4f886e6a0f537386d2e3dfd7088f825e06df71a551b58795dfc0", "03-research/phase-1730-aligned-bank/experiments/local.txt"),
    "03-research/phase-1729-sign-entropy/checks/local.py": ("ee1d2570e67b0962aea0dc1b40924c5dc4e1144eb5c938fdf138cd84b5ea7fbc", "03-research/phase-1729-sign-entropy/experiments/local.txt"),
    "03-research/phase-1728-local-rigidity/checks/local.py": ("04482379d97be9d2e00e72cd678ecf4996414f49465b0f494bdf1e62b437aa29", "03-research/phase-1728-local-rigidity/experiments/local.txt"),
    "03-research/phase-1727-vacancy-gap/checks/local.py": ("b055c666b4fff367553ab1c650ad661d78f2a1c423b6d8b0afab76fd8499a66c", "03-research/phase-1727-vacancy-gap/experiments/local.txt"),
    "03-research/phase-1726-exposed-charge/checks/local.py": ("44a75e51bba8f81e321b9a877df276de6ffa91bcc88b064e57e18a54eeb6601f", "03-research/phase-1726-exposed-charge/experiments/local.txt"),
    "03-research/phase-1725-spin-envelope/checks/local.py": ("ae61f7bb9ae0b0523a6f1134762235963f5af13099d033f640fae951a223a2fa", "03-research/phase-1725-spin-envelope/experiments/local.txt"),
    "03-research/phase-1724-signal-comparison/checks/local.py": ("a99d2714f8d0a438b98b4cb15b3adebf7646151a66f46c82d3b4527765e2b6a9", "03-research/phase-1724-signal-comparison/experiments/local.txt"),
    "03-research/phase-1723-diagonal-refresh/checks/local.py": ("4af24bf2b9ed38c1c52d50baebbeb8d44e0b7e6704a8322cdffc57b876c5bc8d", "03-research/phase-1723-diagonal-refresh/experiments/local.txt"),
    "03-research/phase-1722-syndrome-history/checks/local.py": ("1e3a7c6d843b09308efede18fa71742aa6437eefdacc44f8a9d629c520dbb860", "03-research/phase-1722-syndrome-history/experiments/local.txt"),
    "03-research/phase-1721-charge-compiler/checks/local.py": ("f67d33a9c86780f0ccd7aa9d908a6b3875625ddc891f6c4250f2ff75809c1497", "03-research/phase-1721-charge-compiler/experiments/local.txt"),
    "03-research/phase-1720-meter-frontier/checks/local.py": ("ace98f6ae1c4424fdd621afece29239ef9f9f47a974ebafd2f2623de0afe5d52", "03-research/phase-1720-meter-frontier/experiments/local.txt"),
    "03-research/phase-1719-streaming-reflection/checks/local.py": ("e5e286088af226917d91a0623afcdb9da75ecc1c99c9308b1341968bf22e6511", "03-research/phase-1719-streaming-reflection/experiments/local.txt"),
    "03-research/phase-1718-collective-balance/checks/local.py": ("7ab2ea6f89f87f22808927dc4d1f894de42a051f473b64a36658f9aac2099201", "03-research/phase-1718-collective-balance/experiments/local.txt"),
    "03-research/phase-1717-shared-score/checks/local.py": ("74a71896be3b1ae9fddaa8a7eb8035c7215d634ba9f56bbc28bdbcf7eef2e819", "03-research/phase-1717-shared-score/experiments/local.txt"),
    "03-research/phase-1716-commutant-balance/checks/local.py": ("05c96f0be06b76c89ae1879532d9f87cede78c20d8761840cf81ff0264ec59ca", "03-research/phase-1716-commutant-balance/experiments/local.txt"),
    "03-research/phase-1715-charge-deficit/checks/local.py": ("7b3519631b33fbeed933319f7bc21a4284f27efe2fe02133ab5e283a877d66ad", "03-research/phase-1715-charge-deficit/experiments/local.txt"),
    "03-research/phase-1714-isolated-charges/checks/local.py": ("ecaeb961837599c8507ad8adf66d40bc7a997788db8ce33d09503b0b349c8268", "03-research/phase-1714-isolated-charges/experiments/local.txt"),
    "03-research/phase-1713-passive-interleaving/checks/local.py": ("55af1127414fbad7c9c2f04d43aa8888ea089b59d1cfb76d4c8e12185c13ce85", "03-research/phase-1713-passive-interleaving/experiments/local.txt"),
    "03-research/phase-1712-charge-rigidity/checks/local.py": ("d2b0651309911bdfb420dcfc7c33a1a246b03aca1f592f466649ca58ca8d6cbd", "03-research/phase-1712-charge-rigidity/experiments/local.txt"),
    "03-research/phase-1711-joint-charge-code/checks/local.py": ("592f9fa91bd665f062c5fab60ba05162a8e2c27b4bc2f64157407b21604f8351", "03-research/phase-1711-joint-charge-code/experiments/local.txt"),
    "03-research/phase-1710-pair-disk/checks/local.py": ("294a52d3ced2583d51317c8927f92ed07ac7ece6b40320fc215c84b2321f26ff", "03-research/phase-1710-pair-disk/experiments/local.txt"),
    "03-research/phase-1709-band-redesign/checks/local.py": ("de569b1e8307ee68c6a5e634c7bc31e743b03c31c1e5ee37e2c341eb80d18308", "03-research/phase-1709-band-redesign/experiments/local.txt"),
    "03-research/phase-1708-aperture-cost/checks/local.py": ("58353c6941f03a0db12d3439ca029ba921710464bdb9954a7ac0366470294c44", "03-research/phase-1708-aperture-cost/experiments/local.txt"),
    "03-research/phase-1707-aperture-witness/checks/local.py": ("f3ef79e8be42bfc2cfca6aa164d0c70af7dd2b14552cc632b71596ace7240dcf", "03-research/phase-1707-aperture-witness/experiments/local.txt"),
    "03-research/phase-1706-interaction-lock/checks/local.py": ("a6b3d15d59ee311feba255c11b28332b9274e9ea73411ed273f95576b7449928", "03-research/phase-1706-interaction-lock/experiments/local.txt"),
    "03-research/phase-1705-stationary-obstruction/checks/local.py": ("d662213b28aba8d5aee77f3cc5343e646a419c140f89078b5040ed5ac03eaa97", "03-research/phase-1705-stationary-obstruction/experiments/local.txt"),
    "03-research/phase-1704-common-pair/checks/local.py": ("082babea29b48fc81828ba05bceba599f1bebf08cf2434c9ba7d2ffdbdeb3948", "03-research/phase-1704-common-pair/experiments/local.txt"),
    "03-research/phase-1703-dispersive-pilots/checks/local.py": ("257875691a21c08ebdc47b8430d338b52662a82deab38da233738003316ebf66", "03-research/phase-1703-dispersive-pilots/experiments/local.txt"),
    "03-research/phase-1702-linked-moments/checks/local.py": ("1140fd8970c0477b46d6347ab780208a84da4b79d420b106ca1a52f22037662b", "03-research/phase-1702-linked-moments/experiments/local.txt"),
    "03-research/phase-1701-pilot-envelope/checks/local.py": ("ffa33b8ec1db750cc20c22e984cb77cdc3630d41c7259e4a00f0458620cc9ede", "03-research/phase-1701-pilot-envelope/experiments/local.txt"),
    "03-research/phase-1700-drift-radius/checks/local.py": ("3573832b59221bc13d7732a7eb61bf06a12faa6acd6e0ae29ca762c776a7e54b", "03-research/phase-1700-drift-radius/experiments/local.txt"),
    "03-research/phase-1699-sea-calibration/checks/local.py": ("1a113e437f23c367559bed46683055cefba42921b0284240ef23bb87b0510f6b", "03-research/phase-1699-sea-calibration/experiments/local.txt"),
    "03-research/phase-1698-source-capture/checks/local.py": ("bc9fb79874a676e5dd241ca0bce6ea8cba9c5f5d99bd46a1d47b423ead578c8c", "03-research/phase-1698-source-capture/experiments/local.txt"),
    "03-research/phase-1697-terminal-parity/checks/local.py": ("a04b269b65e90f431007c58b506654458c5369dd18f0f06055ad7f7d0b8ef496", "03-research/phase-1697-terminal-parity/experiments/local.txt"),
    "03-research/phase-1696-parity-feedback/checks/local.py": ("9751788fcfa80d286a9b840aa69f9dd086ec07ce43fb598fd02574c6a413be08", "03-research/phase-1696-parity-feedback/experiments/local.txt"),
    "03-research/phase-1695-capacitive-score/checks/local.py": ("0eae61bf022370389095860af35c1c431f5862a76e7d1886fd85e7fbb7473ff9", "03-research/phase-1695-capacitive-score/experiments/local.txt"),
    "03-research/phase-1694-clock-coherence/checks/local.py": ("5bc30768be6527d2a38b04a9f9ce7a79a5d9047560be8063479aef9dc1a04010", "03-research/phase-1694-clock-coherence/experiments/local.txt"),
    "03-research/phase-1693-monitoring-crossover/checks/local.py": ("fd6b3063ef3e148da853bdb5bd31abc51d7ce40df5a09cafa33e68ce8d094b51", "03-research/phase-1693-monitoring-crossover/experiments/local.txt"),
    "03-research/phase-1692-weak-switch-echo/checks/local.py": ("e1ea6db589a3b53fed7dfe0ada4d973102a4b6d808fa0951f33e9c048c99e690", "03-research/phase-1692-weak-switch-echo/experiments/local.txt"),
    "03-research/phase-1691-monitored-excursions/checks/local.py": ("1fddc5527a25d36dba99a6606b9eb63d51294fc5418a33305b949c148646b631", "03-research/phase-1691-monitored-excursions/experiments/local.txt"),
    "03-research/phase-1690-excursion-bound/checks/local.py": ("9368553739fb8cce95173184034e4728db9ea882bbb8c012a9ac56c43f1df4c3", "03-research/phase-1690-excursion-bound/experiments/local.txt"),
    "03-research/phase-1689-critical-search/checks/local.py": ("13aa5b617ee443a8196af73d1445fc2097fe85a9204f3158d638848eeaacf9c5", "03-research/phase-1689-critical-search/experiments/local.txt"),
    "03-research/phase-1688-rare-residence/checks/local.py": ("1d984c00146eb3a5c45ee73cca551972e09bc46c878533f4d10af63be6d0e9bd", "03-research/phase-1688-rare-residence/experiments/local.txt"),
    "03-research/phase-1687-asymmetric-dwell/checks/local.py": ("e6580bd83692bfa6165868845d6a43c269181f8b53585bd3aa3a06ccb67e6704", "03-research/phase-1687-asymmetric-dwell/experiments/local.txt"),
    "03-research/phase-1686-reflection-equivalence/checks/local.py": ("c1be77276b0ee8a5735ca4a9959fae1432287157a8a485debe4b4cf6963e02c8", "03-research/phase-1686-reflection-equivalence/experiments/local.txt"),
    "03-research/phase-1685-switch-frame/checks/local.py": ("3febeb99d2967ce56837511f1f32271a7e2973875462b0da81c403294345f738", "03-research/phase-1685-switch-frame/experiments/local.txt"),
    "03-research/phase-1684-geometric-switching/checks/local.py": ("b29f894ed58032ca96f857041926086966343899b6374b991be09c7001617fbc", "03-research/phase-1684-geometric-switching/experiments/local.txt"),
    "03-research/phase-1683-sector-refresh/checks/local.py": ("46a45e76c62698ffd1769c03c44ef763ecc4f26259df1515a18c363e8923246c", "03-research/phase-1683-sector-refresh/experiments/local.txt"),
    "03-research/phase-1682-spectral-monitor/checks/local.py": ("7c6e188bbaf5979e51a3b00c1995c0e0cadc44b569848a39f6f989d071a273fa", "03-research/phase-1682-spectral-monitor/experiments/local.txt"),
    "03-research/phase-1681-tangent-contraction/checks/local.py": ("103495131da6a6c12dd7c7836098c57d21c8dbff64bcea3cf6a4f3c7a597c5f3", "03-research/phase-1681-tangent-contraction/experiments/local.txt"),
    "03-research/phase-1680-virtual-cuts/checks/local.py": ("a48b80bb370a681b74affbb98065b398a2c8bec428b751a9e0bb768fb8a6724c", "03-research/phase-1680-virtual-cuts/experiments/local.txt"),
    "03-research/phase-1679-adaptive-bath/checks/local.py": ("42b3142c5c6a567e1bb7a77ebe724c22d9408a0a608644907e8353b1e52c86f2", "03-research/phase-1679-adaptive-bath/experiments/local.txt"),
    "03-research/phase-1678-partial-monitor/checks/local.py": ("4c2b473d6fda10155a710ec42b79d8699ad12be1db5de20025d99e06a7358e82", "03-research/phase-1678-partial-monitor/experiments/local.txt"),
    "03-research/phase-1677-coherent-echo/checks/local.py": ("6715b22ca17c860d36724dbfd08d9ae2be11dc1ebbf472d37cf86d66af99069a", "03-research/phase-1677-coherent-echo/experiments/local.txt"),
    "03-research/phase-1676-markov-memory/checks/local.py": ("3e3e4bbc6599fcf22b6416cfec57396744e79c0b7c45ee301b07df8d558ce821", "03-research/phase-1676-markov-memory/experiments/local.txt"),
    "03-research/phase-1675-unital-lifetime/checks/local.py": ("2bef5e09690e977175cf2b6655af6691fd9b748f7bdae23a9270cc04580cfe34", "03-research/phase-1675-unital-lifetime/experiments/local.txt"),
    "03-research/phase-1674-coherence-law/checks/local.py": ("edad400d0421582fbe8e79c6b873cf6d63f2644510ba9ea795b7a2cabd7621d9", "03-research/phase-1674-coherence-law/experiments/local.txt"),
    "03-research/phase-1673-recycled-rate/checks/local.py": ("d41dc4c21195ed49d44e4fac5781b73d0a71ed1c9d15892af3da37468ec26903", "03-research/phase-1673-recycled-rate/experiments/local.txt"),
    "03-research/phase-1672-calibrated-register/checks/local.py": ("32161a0e363499bb8fc003aa9d20d8bda2b6704e5ffca606de6f61a0741692df", "03-research/phase-1672-calibrated-register/experiments/local.txt"),
    "03-research/phase-1671-two-scales/checks/local.py": ("87c227fc21e92e3e4b2513ab2722bf6cb0a98f902c9cf3ed603f1d88a91ac661", "03-research/phase-1671-two-scales/experiments/local.txt"),
    "03-research/phase-1670-risk-reversal/checks/local.py": ("8269a51d06ccd53b1b608759a6fa45a963bbe7b797566379f26da48414709b4c", "03-research/phase-1670-risk-reversal/experiments/local.txt"),
    "03-research/phase-1669-uncapped-reset/checks/local.py": ("1fbafa061013742121de188427bb2b8c138a15024dc4c9029b0a565a8d479edc", "03-research/phase-1669-uncapped-reset/experiments/local.txt"),
    "03-research/phase-1668-midpoint-optimum/checks/local.py": ("9818e2f8a7d51e7e1b0fcdf8d357c31552277357a68da89fdf6eeaf1fb85f481", "03-research/phase-1668-midpoint-optimum/experiments/local.txt"),
    "03-research/phase-1667-partial-meter/checks/local.py": ("73bdc4c777ddd9f9db185fdb6f5ceb0ea71f6735e2362ab081295d3b38857436", "03-research/phase-1667-partial-meter/experiments/local.txt"),
    "03-research/phase-1666-strong-control/checks/local.py": ("e736612637e51e22c94599d78242d178213bd744d73ac0ffba51f485b54732e3", "03-research/phase-1666-strong-control/experiments/local.txt"),
    "03-research/phase-1665-controlled-memory/checks/local.py": ("4eb2c82bac2d3bf9c94142b2a71abf978d8fd139524140ae82b874da258a7480", "03-research/phase-1665-controlled-memory/experiments/local.txt"),
    "03-research/phase-1664-joint-ramsey/checks/local.py": ("f3a15a959b41dc7f6a5d3f5cfd31422686709e428cdc985a37529c1fec5f31c4", "03-research/phase-1664-joint-ramsey/experiments/local.txt"),
    "03-research/phase-1663-ramsey-memory/checks/local.py": ("8a57f4638ecf81a9556d85d5d4dde432666b73d253e34afc03d95e617001569c", "03-research/phase-1663-ramsey-memory/experiments/local.txt"),
    "03-research/phase-1662-pair-dual/checks/local.py": ("aef29c7558da6c7f731d39baf6b92a9bb6314a4e1b46021d949057c77e8e0334", "03-research/phase-1662-pair-dual/experiments/local.txt"),
    "03-research/phase-1661-one-qubit/checks/local.py": ("478c95c7b8fcd403299274c6aeef5c2fdd0a83b7ec0922bca25c94e188cbd3d2", "03-research/phase-1661-one-qubit/experiments/local.txt"),
    "03-research/phase-1660-separable-ceiling/checks/local.py": ("63a6e2b180864998e52de5165da62a50714189e1fc5f15de716173516c39d36e", "03-research/phase-1660-separable-ceiling/experiments/local.txt"),
    "03-research/phase-1659-noisy-carry/checks/local.py": ("9a4f7e3b07646422ab651a4168a4a8b756a5557df100f58089eb7ee1a7113b68", "03-research/phase-1659-noisy-carry/experiments/local.txt"),
    "03-research/phase-1658-streaming-bell/checks/local.py": ("43f356bad456ce4c3c764a68ab6bcb64f7439c5737679a04ec916aa24b42ded9", "03-research/phase-1658-streaming-bell/experiments/local.txt"),
    "03-research/phase-1657-blind-mixer/checks/local.py": ("bb7cb80fb51ded82da0fc812d5c031c4a47ed4433f81cdbb5173e9463b1099c2", "03-research/phase-1657-blind-mixer/experiments/local.txt"),
    "03-research/phase-1656-disk-risk/checks/loose.py": ("c429d706548bbf047793f5f90a298344111b279c0ec85543c6b629aedddece40", "03-research/phase-1656-disk-risk/experiments/loose.txt"),
    "03-research/phase-1656-disk-risk/checks/local.py": ("0c7d23cfbfc4ea3394eba75d6a4ba4d2d5044cc763ad2a27f81209266458a96b", "03-research/phase-1656-disk-risk/experiments/local.txt"),
    "03-research/phase-1655-bank-law/checks/local.py": ("fc64c2c1634ca3dae346135b9e8a7e5b0cc6de5d1c9af6dd1cf4a68c6afa0873", "03-research/phase-1655-bank-law/experiments/local.txt"),
    "03-research/phase-1654-passive-pairs/checks/local.py": ("405fe0cf4f94e050bce7835e79c87a69affabcbbf62054714a69604d7f727caf", "03-research/phase-1654-passive-pairs/experiments/local.txt"),
    "03-research/phase-1653-correlated-program/checks/local.py": ("6ba8deb7273809febcc73fd1433a963cdda999a4739a5355dd8f1243d047e390", "03-research/phase-1653-correlated-program/experiments/local.txt"),
    "03-research/phase-1652-coherent-partner/checks/local.py": ("847cfd2c9391cb7cd3659b6399f9749c014e4fb104fe3588c6117859842edb85", "03-research/phase-1652-coherent-partner/experiments/local.txt"),
    "03-research/phase-1651-programmable-interface/checks/local.py": ("b140a05b1a43889e595fb625d9aa124fe7901d0b2d3964b4cf3a7de21d473059", "03-research/phase-1651-programmable-interface/experiments/local.txt"),
    "03-research/phase-1650-edge-pair/checks/local.py": ("3055fcab3ce434d82daf19f54188b8a0b5643c916c48840cfb927d5ea413fa26", "03-research/phase-1650-edge-pair/experiments/local.txt"),
    "03-research/phase-1649-spectator-ceiling/checks/local.py": ("6b309f0c68061bf5e3203565daabc9a30b2c7077511384e9f78aa55bedf1a0d8", "03-research/phase-1649-spectator-ceiling/experiments/local.txt"),
    "03-research/phase-1648-persistent-drift/checks/local.py": ("6b2859449f2e7ce2ac8568fb95d9604c3e7371ab02437df9672aa15831d4e55e", "03-research/phase-1648-persistent-drift/experiments/local.txt"),
    "03-research/phase-1647-persistent-source/checks/local.py": ("f139fc37c74ff2552a5c7547855d64ac60891342ff9817322d4e2877bc90d3c2", "03-research/phase-1647-persistent-source/experiments/local.txt"),
    "03-research/phase-1646-storage-envelope/checks/local.py": ("62a68ca78882b66f292225768648914573c577b785d2f49d64419f0c607a24cf", "03-research/phase-1646-storage-envelope/experiments/local.txt"),
    "03-research/phase-1645-open-loop/checks/local.py": ("06ec6563fc9687747f29d3105ac22614f5f743e0e28b5f68f1424fe77f807ff3", "03-research/phase-1645-open-loop/experiments/local.txt"),
    "03-research/phase-1644-quartet-readout/checks/local.py": ("72b20fcbe78bf87a01e4ef8208e4004ce427be4b6e5b7aa1df94b3423a6dca7b", "03-research/phase-1644-quartet-readout/experiments/local.txt"),
    "03-research/phase-1643-blind-drift/checks/local.py": ("58fd8142b1747bedf24b69782b2f345462b132a2279f4f37634fb1b7fa1f62d5", "03-research/phase-1643-blind-drift/experiments/local.txt"),
    "03-research/phase-1642-matched-risk/checks/local.py": ("6b7fb165c0559caa13f47eba296fdfc22d6d90eac334bdb859e6b45f6c93135e", "03-research/phase-1642-matched-risk/experiments/local.txt"),
    "03-research/phase-1641-state-metric/checks/local.py": ("bb8e015398dbb132cf3566b51d8a153831e17174b40bb3051ef11422613c4b35", "03-research/phase-1641-state-metric/experiments/local.txt"),
    "03-research/phase-1640-network-overlap/checks/local.py": ("8bf03d9fc74f44c14ed3411fec223af7a538f38b5f8ba6aa280c664d8e5ba8fb", "03-research/phase-1640-network-overlap/experiments/local.txt"),
    "03-research/phase-1639-cycle-effects/checks/local.py": ("801a0fc6175e6c9a5656c38a3db69614813f222af66da2196a9496022649a366", "03-research/phase-1639-cycle-effects/experiments/local.txt"),
    "03-research/phase-1638-global-risk/checks/local.py": ("b084f89003a4cd3c0f3429b22422d4dfb094c9cb1f3a7f985be1e94a4b3cfe39", "03-research/phase-1638-global-risk/experiments/local.txt"),
    "03-research/phase-1637-local-minimax/checks/local.py": ("074bbbaa5d64d5a4247b6447fa5c096e53e3ca6d46491400e68390b2d18a234c", "03-research/phase-1637-local-minimax/experiments/local.txt"),
    "03-research/phase-1636-raw-stream/checks/local.py": ("d793b274d1959ffa36ad3f1bd39dcc66bf6860dca9a0c2df572130bf18344598", "03-research/phase-1636-raw-stream/experiments/local.txt"),
    "03-research/phase-1635-approximate-memory/checks/local.py": ("4a2781366c1404e321794258dfa8d4948d4d132bfbf76ad1c0cb39e4c0dbf26f", "03-research/phase-1635-approximate-memory/experiments/local.txt"),
    "03-research/phase-1634-compensation-memory/checks/local.py": ("9894cc4d526ceb4986d6f9748680aedfd0ea0bcf55b18761cbc1b4daff1a6faf", "03-research/phase-1634-compensation-memory/experiments/local.txt"),
    "03-research/phase-1633-thermal-nulling/checks/local.py": ("024ff84fb2e22537be7ac5a96e9781cc973c8c44f358a4f32c640d137f34b3b4", "03-research/phase-1633-thermal-nulling/experiments/local.txt"),
    "03-research/phase-1632-shared-flags/checks/local.py": ("1db9ff6ea27c7448b3c8d5b2738b15997d726d41a21fb3aa3e7c4ef15874d8e8", "03-research/phase-1632-shared-flags/experiments/local.txt"),
    "03-research/phase-1631-recycled-storage/checks/local.py": ("aafc20859c77e7a5585df4c7808c8f6e15192a63c6637996ee1906e897220ccc", "03-research/phase-1631-recycled-storage/experiments/local.txt"),
    "03-research/phase-1630-adaptive-storage/checks/local.py": ("fca118a6931df6afd61dc633a848b959ad3b17da9624dda91608abda98c407a0", "03-research/phase-1630-adaptive-storage/experiments/local.txt"),
    "03-research/phase-1629-storage-information/checks/local.py": ("d19d1aa20b791112f3e5da2f9a611adb8980acb1087cc7acf0ae86c48207c9ee", "03-research/phase-1629-storage-information/experiments/local.txt"),
    "03-research/phase-1628-passive-storage/checks/local.py": ("6e850d866e5e172da79e1d89e681e26b692bb73383cfe6ae0902524fc5aaa26b", "03-research/phase-1628-passive-storage/experiments/local.txt"),
    "03-research/phase-1627-stored-quartets/checks/local.py": ("10bae091ca03ce99b20d85e626ac0d3ec10ff91f1cde905058099075a0004848", "03-research/phase-1627-stored-quartets/experiments/local.txt"),
    "03-research/phase-1626-train-risk/checks/local.py": ("93b6a0469440f2d1e50004379782f7a83f7f5c4150a76dc5fc6838de29a7daa5", "03-research/phase-1626-train-risk/experiments/local.txt"),
    "03-research/phase-1625-invariant-frame/checks/local.py": ("ff6f6b7ffac9ebc434ee99df695788a6d9d0ef99d5baf05f7b14ad22238a2cbb", "03-research/phase-1625-invariant-frame/experiments/local.txt"),
    "03-research/phase-1624-passive-coincidences/checks/local.py": ("e59a4064fe74f61581b4d012255b44f688a58ae1bd266fa11e7f6553beb57fd9", "03-research/phase-1624-passive-coincidences/experiments/local.txt"),
    "03-research/phase-1623-survival-calibration/checks/local.py": ("cb8ccfd92438d792727086c0a470934059aa01837672aafe90b8aa323d9d75e5", "03-research/phase-1623-survival-calibration/experiments/local.txt"),
    "03-research/phase-1622-loss-variation/checks/local.py": ("26cd5cfa0850bb2bab15d0cdbdacf3fc03ff0cc61e3f15f8d9a7c36ca43a4338", "03-research/phase-1622-loss-variation/experiments/local.txt"),
    "03-research/phase-1621-neutral-pilots/checks/local.py": ("4284c5b0b80ab4ba418597f86f229ea6ef5e9629c52c9ab8f90f2714aad74b5e", "03-research/phase-1621-neutral-pilots/experiments/local.txt"),
    "03-research/phase-1620-thermal-pooling/checks/local.py": ("4a1b5216448cf870d70f46e738f24eb28ee643e171e98e4ab74eab3d8af53dca", "03-research/phase-1620-thermal-pooling/experiments/local.txt"),
    "03-research/phase-1619-dyadic-drift/checks/local.py": ("1ae85d6414bfb530570f630f2a8a7370dba04f618b8239903e2e2ad7bd3054ce", "03-research/phase-1619-dyadic-drift/experiments/local.txt"),
    "03-research/phase-1618-smooth-mixture/checks/local.py": ("01045b928d1636ebd892f1daa91cb89c307808b99927a75ff883958ada4ca2a2", "03-research/phase-1618-smooth-mixture/experiments/local.txt"),
    "03-research/phase-1617-lag-products/checks/local.py": ("b739af19c7e1f51e44c92aba77ba70985c7953c5b57552d6979314a6ea7ac0a1", "03-research/phase-1617-lag-products/experiments/local.txt"),
    "03-research/phase-1616-hidden-resets/checks/local.py": ("dbc1cfc35dd7951ba80615bc04812d7093e54b9fef7d3183c7cda551fef4c983", "03-research/phase-1616-hidden-resets/experiments/local.txt"),
    "03-research/phase-1615-affine-span/checks/local.py": ("c2efd34ec6d2a357bd3d5af0ba10604c48d53905b04c1c561327f67bb59a07cb", "03-research/phase-1615-affine-span/experiments/local.txt"),
    "03-research/phase-1614-drift-relations/checks/local.py": ("1ad58bf93befe87a91e0c179e37dedb5c828adade78c88e532e874ee86438999", "03-research/phase-1614-drift-relations/experiments/local.txt"),
    "03-research/phase-1613-relative-pairs/checks/local.py": ("ea29739757ee87ff08cb27d08ce54ec0e9029fd7dba092e2d89b4f3551f51a83", "03-research/phase-1613-relative-pairs/experiments/local.txt"),
    "03-research/phase-1612-causal-standard/checks/local.py": ("2815b41408561db5a3b4227867ce69bd87db955656510473b421e898fca0bdd5", "03-research/phase-1612-causal-standard/experiments/local.txt"),
    "03-research/phase-1611-coherent-standard/checks/local.py": ("fc8c05ad0592dbd6621f43cb93827f51e6ba9d07ed6d7d384a4d4b906aebd976", "03-research/phase-1611-coherent-standard/experiments/local.txt"),
    "03-research/phase-1610-joint-score/checks/local.py": ("ba188d7fb8184a07dc37853f7ab61c38c8139b5362f54d65e495f0a47ddc6869", "03-research/phase-1610-joint-score/experiments/local.txt"),
    "03-research/phase-1609-shared-standard/checks/local.py": ("3f303ac26a9ff35f9f9568f24f596876f8ee45415eaaec5b3bb993be0f34af4a", "03-research/phase-1609-shared-standard/experiments/local.txt"),
    "03-research/phase-1608-loss-frontier/checks/local.py": ("d9245131d3015deb3d5d3ae13d1262895fe837d31df8a2118c105a89e53d31b5", "03-research/phase-1608-loss-frontier/experiments/local.txt"),
    "03-research/phase-1607-repeated-clocks/checks/local.py": ("c02bab1389c1b57bc247c36ac9ecf9505340d4f3bae1c22362a70e6a6549ff21", "03-research/phase-1607-repeated-clocks/experiments/local.txt"),
    "03-research/phase-1606-binary-dephasing/checks/local.py": ("7a3f32e92b6ead6ebe92b5b0b0d4c176898e56ced65f403da9114fc623040dc3", "03-research/phase-1606-binary-dephasing/experiments/local.txt"),
    "03-research/phase-1605-phase-clock/checks/local.py": ("d5faee191fe75168ac597b04061f0c94ca2bab9da21394586ab26f2717e62677", "03-research/phase-1605-phase-clock/experiments/local.txt"),
    "03-research/phase-1604-finite-bell-risk/checks/local.py": ("6f68371a8ed19be55785f3cf4c3fe20ecff9a1e2ffd426b69616087f4c8ff21d", "03-research/phase-1604-finite-bell-risk/experiments/local.txt"),
    "03-research/phase-1603-coherent-loading/checks/local.py": ("cb4122ed5b7fd7a00d170a2c1d93bd5f61264df00d1c19e38dfceaef3fc92814", "03-research/phase-1603-coherent-loading/experiments/local.txt"),
    "03-research/phase-1602-pooled-loading/checks/local.py": ("8831067f0e345030f3808ff4f27f6d0cb4c86612979a35639746f0e92fc3f654", "03-research/phase-1602-pooled-loading/experiments/local.txt"),
    "03-research/phase-1601-loading-calibration/checks/local.py": ("e888bf9de3ffbe4e53f5d233e62d14d26925e68e490e57e2b1c28fd9a1b283c8", "03-research/phase-1601-loading-calibration/experiments/local.txt"),
    "03-research/phase-1600-correlated-estimation/checks/local.py": ("743acc88f2dd5082548ae25f11371e4ded5b6a24b7a223e20dfcd0bfe96fd9aa", "03-research/phase-1600-correlated-estimation/experiments/local.txt"),
    "03-research/phase-1599-common-recovery/checks/local.py": ("3a2bfb12766d71daf2fb5c4e40574b98b0781d780305aca3390bbe987a65fb94", "03-research/phase-1599-common-recovery/experiments/local.txt"),
    "03-research/phase-1598-six-ceiling/checks/local.py": ("d693982a25785915760d22b96729b8023201e8841427e1849f618aebabea4231", "03-research/phase-1598-six-ceiling/experiments/local.txt"),
    "03-research/phase-1597-explicit-skew/checks/local.py": ("cf70530c76227902aa0b10741066c8923ea75d62b6a4bd49832091a3a365af74", "03-research/phase-1597-explicit-skew/experiments/local.txt"),
    "03-research/phase-1596-skew-cycle/checks/local.py": ("82918f65525e5975050e31bf06349f3375d8bee17f6ce9a7f2cbc9cd0a1c8d4e", "03-research/phase-1596-skew-cycle/experiments/local.txt"),
    "03-research/phase-1595-moving-lines/checks/local.py": ("d11b6c2197238603a5096cc1ab8f3886194ce5abcea99034b0f209cc9494489a", "03-research/phase-1595-moving-lines/experiments/local.txt"),
    "03-research/phase-1594-seven-triangle/checks/local.py": ("48d722b94da8043e17790ccdffda55ff1737b6890561eeeb19b9243db49c3203", "03-research/phase-1594-seven-triangle/experiments/local.txt"),
    "03-research/phase-1593-plane-erasure/checks/local.py": ("e7abd6620ff88db490e22d1c8f8bfb7b0b3505fc493f4c7ba8ea7ad534fb9f3f", "03-research/phase-1593-plane-erasure/experiments/local.txt"),
    "03-research/phase-1592-six-controls/checks/local.py": ("3e33a1aa3bbfeb95c6a8c9bdb85d2812868bb63fee48087e7a6e494537d5bafc", "03-research/phase-1592-six-controls/experiments/local.txt"),
    "03-research/phase-1591-three-drift/checks/local.py": ("fce59ad6fd7d8231009e15329f4874460e9d14df13828ece5329a182f27eb974", "03-research/phase-1591-three-drift/experiments/local.txt"),
    "03-research/phase-1590-drift-character/checks/local.py": ("41a2da7a21dc61deb8e25b9227d51dec26a1996c8963c18631ffbe1726d56022", "03-research/phase-1590-drift-character/experiments/local.txt"),
    "03-research/phase-1589-drift-trine/checks/local.py": ("4fc3a0f95074018486bc6bfaff88a9401ea291efe3aba9b186a438e261070ce7", "03-research/phase-1589-drift-trine/experiments/local.txt"),
    "03-research/phase-1588-preset-reciprocity/checks/local.py": ("3329bc238072887403f6df4e38e8392dc9be41d00ad01b2c109bece71da2fe86", "03-research/phase-1588-preset-reciprocity/experiments/local.txt"),
    "03-research/phase-1587-capture-converse/checks/local.py": ("677d4ac94fdaceac6d65c874e4c6ed007b1293804fcfe154c91b5f895593086f", "03-research/phase-1587-capture-converse/experiments/local.txt"),
    "03-research/phase-1586-filled-parity/checks/local.py": ("65bc67f0dc3530e46542263c00256b2f0ccb87a837822a9a7de6a107d2f2d9b7", "03-research/phase-1586-filled-parity/experiments/local.txt"),
    "03-research/phase-1585-feedback-divergence/checks/local.py": ("8d889437a6dfa8bb9af1c54a9444bdafb54c049508a6077fce8ce611de26eec7", "03-research/phase-1585-feedback-divergence/experiments/local.txt"),
    "03-research/phase-1584-alignment-law/checks/local.py": ("a21418f053c9b9a6898725e22e07178bfed6da1798227b5addc6a1c20e8a1b25", "03-research/phase-1584-alignment-law/experiments/local.txt"),
    "03-research/phase-1583-blind-frame/checks/local.py": ("435bceb7272d9d2b98fd04b5ea727b5dca141dce47f17e6584fc6ac2c47c394f", "03-research/phase-1583-blind-frame/experiments/local.txt"),
    "03-research/phase-1582-orbital-width/checks/local.py": ("c06f5a48c6f620124879f04b0b83d5ad68169ade533add6bb54f1664a6e6371c", "03-research/phase-1582-orbital-width/experiments/local.txt"),
    "03-research/phase-1581-orbital-visibility/checks/local.py": ("ed659ddf9c2575cca8c147c15c54b21fabff6b89e45ff76df7662e2d26ee43dd", "03-research/phase-1581-orbital-visibility/experiments/local.txt"),
    "03-research/phase-1580-coherent-pilot/checks/local.py": ("22a5f3e5f74e59128a0948abfc97532b1c719d98106c2e953d5bfd3bb8271ae7", "03-research/phase-1580-coherent-pilot/experiments/local.txt"),
    "03-research/phase-1579-randomized-port/checks/local.py": ("c98a4f28721b69c0863a35eeac29141bccd5912f81858c3d14862395b4c95686", "03-research/phase-1579-randomized-port/experiments/local.txt"),
    "03-research/phase-1578-port-fibers/checks/local.py": ("2beabe319f3c1070193f0000accbf82707ebefcf3d76237aef57f7d3f2ca161f", "03-research/phase-1578-port-fibers/experiments/local.txt"),
    "03-research/phase-1577-finite-split/checks/local.py": ("2b4e83e8485da7a16d93ceba417bc69ddb7c9659194cc8e7ec87ea31b46fe85d", "03-research/phase-1577-finite-split/experiments/local.txt"),
    "03-research/phase-1576-disk-efficiency/checks/local.py": ("8fa2cf84c2405fb83f74af15a023fda9ae643d64a07bc6e4cc09dd91d673e7a9", "03-research/phase-1576-disk-efficiency/experiments/local.txt"),
    "03-research/phase-1575-interleaved-sufficiency/checks/local.py": ("2c6412090e141e75762e9038ae9dfcd9b91116d4f15483f3e8af592b8a4a67d3", "03-research/phase-1575-interleaved-sufficiency/experiments/local.txt"),
    "03-research/phase-1574-rare-sufficiency/checks/local.py": ("502feb57d6023835ffd200f8dc8e05e1f01c560156e585dbd61249ba8ac5292d", "03-research/phase-1574-rare-sufficiency/experiments/local.txt"),
    "03-research/phase-1573-loss-sufficiency/checks/local.py": ("57da0d0b6496ff47c71051d7972e91a7195f0708428114746e43045a7ddcf306", "03-research/phase-1573-loss-sufficiency/experiments/local.txt"),
    "03-research/phase-1572-adaptive-frontier/checks/local.py": ("2ca75ba4265251f007a1409dc7007246272552cd4f37c8cb84d71498dac362bf", "03-research/phase-1572-adaptive-frontier/experiments/local.txt"),
    "03-research/phase-1571-physical-inspection/checks/local.py": ("c56a6a997c57b2605431892f4d21afa5a08859dbdfef2fff32131b8277985b61", "03-research/phase-1571-physical-inspection/experiments/local.txt"),
    "03-research/phase-1570-statistical-score/checks/local.py": ("d7257f220a713fce7c9822993089e883728bb3b014250ee38ce26348b3a56dcb", "03-research/phase-1570-statistical-score/experiments/local.txt"),
    "03-research/phase-1569-reversible-score/checks/local.py": ("1a0303261908eaaa288d25b1e0556f7bc20e57993477ff65b7e0c7f22c4e0e33", "03-research/phase-1569-reversible-score/experiments/local.txt"),
    "03-research/phase-1568-parity-record/checks/local.py": ("6f60227fbf6fc672710dac9efcac08588fa0310ed9fc761aefdc9794d9199f88", "03-research/phase-1568-parity-record/experiments/local.txt"),
    "03-research/phase-1567-burst-storage/checks/local.py": ("f45354878c6dbd0388adc4fefd3850c963a93fccc45a658d93e82f7e5348a4d5", "03-research/phase-1567-burst-storage/experiments/local.txt"),
    "03-research/phase-1566-counter-redundancy/checks/local.py": ("d9d1f044fce67f6ce07c6a6fdba540b43e6276c4977053c17a1f61dc9f607c4f", "03-research/phase-1566-counter-redundancy/experiments/local.txt"),
    "03-research/phase-1565-differential-loss/checks/local.py": ("85d3d6ce05b812cd797138a19465c6fbe19705909d21ff872e7b8b4fce848c90", "03-research/phase-1565-differential-loss/experiments/local.txt"),
    "03-research/phase-1564-relational-counter/checks/local.py": ("572459530c78fabe0344930e33e3232613c6fa12a6e6cf26659c9179c57baf82", "03-research/phase-1564-relational-counter/experiments/local.txt"),
    "03-research/phase-1563-randomized-drift/checks/local.py": ("2509868d9ba6b018883d15f2dbd0638efbd281c37e89a8a9a9019a79b70a3fa2", "03-research/phase-1563-randomized-drift/experiments/local.txt"),
    "03-research/phase-1562-phase-pilots/checks/local.py": ("98b460dc72b77a17b59a9382786ea3e4247d0578f1eeba9324ae4e7e54c029a1", "03-research/phase-1562-phase-pilots/experiments/local.txt"),
    "03-research/phase-1561-dispersive-link/checks/local.py": ("8561ff781be0fd61d8d82db3d10b5266586a7a893b2aa92f664972ccb89ce393", "03-research/phase-1561-dispersive-link/experiments/local.txt"),
    "03-research/phase-1560-thermal-cascade/checks/local.py": ("1c3cb6549cc8cc4ff70a77d2e2bca34709e41418ab615f8bacbf5036314a234d", "03-research/phase-1560-thermal-cascade/experiments/local.txt"),
    "03-research/phase-1559-common-sea/checks/local.py": ("b49de4faea930371e41c15930dfcffbbd4e1fb2dd53cd02d6b69e05e63454546", "03-research/phase-1559-common-sea/experiments/local.txt"),
    "03-research/phase-1558-band-collection/checks/local.py": ("9459ecc688152282c8513d6ac886f69cabbefc3b922dbe44b8558fe164308753", "03-research/phase-1558-band-collection/experiments/local.txt"),
    "03-research/phase-1557-fixed-charge-flag/checks/local.py": ("72a265b3620c37fec937ea7b8f5d3e69659687caea1a8474fbe584ed33cd4ee7", "03-research/phase-1557-fixed-charge-flag/experiments/local.txt"),
    "03-research/phase-1556-readout-bit/checks/local.py": ("02442d000a4e8d1569f907316a3e91030f13d2f06110ab8c7617581208421083", "03-research/phase-1556-readout-bit/experiments/local.txt"),
    "03-research/phase-1555-destructive-reference/checks/local.py": ("8d14345c95a30e3de6777a09385f6a555b44cb7339a83be9ecdeb0c0e6b96158", "03-research/phase-1555-destructive-reference/experiments/local.txt"),
    "03-research/phase-1554-heralded-port/checks/local.py": ("45096aac7337526be75f063b16b5d65553d5ae63e7ba620588bbf7049ae4a148", "03-research/phase-1554-heralded-port/experiments/local.txt"),
    "03-research/phase-1553-bath-pattern/checks/local.py": ("65c0cb69866562e62719832b81e0b1c0b4f86d44fe94c0941e0adc2001c73b9d", "03-research/phase-1553-bath-pattern/experiments/local.txt"),
    "03-research/phase-1552-charge-benchmark/checks/local.py": ("a16923987e38441871207114f3ed7e39f4774116d50719e5b78deda710b1e53e", "03-research/phase-1552-charge-benchmark/experiments/local.txt"),
    "03-research/phase-1551-disk-frontier/checks/local.py": ("b083d7517808c1e85097bfd258ee3d3b7ae77f3246f1c8f111c99083628386b5", "03-research/phase-1551-disk-frontier/experiments/local.txt"),
    "03-research/phase-1550-fast-motion/checks/local.py": ("5168c4c39e97db792fa46f4c4673bd75c04a5be70b1ee4c2c2d4863d0d9f96b7", "03-research/phase-1550-fast-motion/experiments/local.txt"),
    "03-research/phase-1549-moving-contacts/checks/local.py": ("41a171f13c0453669b9ae5ec20471ec310fe0e2b65308bdc83b4dc8b2ce36aac", "03-research/phase-1549-moving-contacts/experiments/local.txt"),
    "03-research/phase-1548-contact-dual/checks/local.py": ("9c6449fb31b2c82505ee757f99d39871fb0be440f3c70f18f2c0032ced348b1c", "03-research/phase-1548-contact-dual/experiments/local.txt"),
    "03-research/phase-1547-turning-layer/checks/local.py": ("edcad6bdbeb3dfa7ed7351c8b6e92a7d30c85f3a687a36396ca7c35467205cc1", "03-research/phase-1547-turning-layer/experiments/local.txt"),
    "03-research/phase-1546-band-exponent/checks/local.py": ("dbbabb3006c3deb4464bcaf01febc3bfe54611f390340c0e4dcf59797550a2f7", "03-research/phase-1546-band-exponent/experiments/local.txt"),
    "03-research/phase-1545-transverse-gap/checks/local.py": ("fa6f015838c4c5cf115ee0eee0aca9a4de8310ca872062f41bbe6a659120eb73", "03-research/phase-1545-transverse-gap/experiments/local.txt"),
    "03-research/phase-1544-rotating-tail/checks/local.py": ("8fb475ae68c62396b87b9a1d3846f5b322dca3e4e90f1f01eb441ce43db52528", "03-research/phase-1544-rotating-tail/experiments/local.txt"),
    "03-research/phase-1543-sharp-geometry/checks/local.py": ("0ce803e7c4c2948b019e4d71a1c91efeb04b8e788f2fe11812e180eba8fdbf4e", "03-research/phase-1543-sharp-geometry/experiments/local.txt"),
    "03-research/phase-1542-endpoint-gap/checks/local.py": ("02989d47dda0c3e3bb5565d2201b6769ddfd64cb02de60947b8d5854fd62ca9d", "03-research/phase-1542-endpoint-gap/experiments/local.txt"),
    "03-research/phase-1541-commutator/checks/local.py": ("2f8bbfa092a6ffa36824eafba7c26557951dc2b12df0c14adb960f91a507e77d", "03-research/phase-1541-commutator/experiments/local.txt"),
    "03-research/phase-1540-signed-kernel/checks/local.py": ("c680093dbf5c207004c8eeb1f753ebf9450c97ec11154da18b7386bd5a12e970", "03-research/phase-1540-signed-kernel/experiments/local.txt"),
    "03-research/phase-1539-spectral-price/checks/local.py": ("efe135c158c06b515224b82928b65f906638ac614a3ef855c6cb23dfd428f26f", "03-research/phase-1539-spectral-price/experiments/local.txt"),
    "03-research/phase-1538-switch-cap/checks/local.py": ("a594b423843ecedb78f637b4c6a6c7644b6e412f1af91e95d225e5816c0c7caf", "03-research/phase-1538-switch-cap/experiments/local.txt"),
    "03-research/phase-1537-late-mixer/checks/local.py": ("0c0031511e6de14d96327a5090d37177b0a2986862251e8df0d3c1f0028feecb", "03-research/phase-1537-late-mixer/experiments/local.txt"),
    "03-research/phase-1536-role-leakage/checks/local.py": ("8f9b35fce1cc82cac9dd5f9060e3860ba3810c1da36b050d2e822469817c1bf0", "03-research/phase-1536-role-leakage/experiments/local.txt"),
    "03-research/phase-1535-private-audit/checks/local.py": ("cb033cc09a2f7a0f51ea67af1b7f4e5baae24550d81dfd14ebe44d9c374b05cd", "03-research/phase-1535-private-audit/experiments/local.txt"),
    "03-research/phase-1534-thermal-risk/checks/local.py": ("42a90c9025ccb404f6f7051a8145737e71a8335b99896d51b9df6e5d26a82eac", "03-research/phase-1534-thermal-risk/experiments/local.txt"),
    "03-research/phase-1533-thermal-clock/checks/local.py": ("0e33263c59a85a4998c100c33bea84325d26856045bf61ebf9d9d122a2013fa2", "03-research/phase-1533-thermal-clock/experiments/local.txt"),
    "03-research/phase-1532-polarized-storage/checks/local.py": ("cf624e2e6b489ef0293f02409306f3e49725a814c589502c22740c162572162c", "03-research/phase-1532-polarized-storage/experiments/local.txt"),
    "03-research/phase-1531-noisy-clock/checks/local.py": ("883e00f48b71f491d4470c46fd41b6dbf360208f50e6c06b75747911243037e4", "03-research/phase-1531-noisy-clock/experiments/local.txt"),
    "03-research/phase-1530-local-register/checks/local.py": ("67aa6d08afbe863a6e7a4783a7b1a89bf7a16b77a9059046971f25a1c7d423bf", "03-research/phase-1530-local-register/experiments/local.txt"),
    "03-research/phase-1529-intermediate-rate/checks/local.py": ("c580048afba41bb909999e9a3850893b2f65717f58e5a6380497ced470203a42", "03-research/phase-1529-intermediate-rate/experiments/local.txt"),
    "03-research/phase-1528-disk-memory/checks/local.py": ("0797fa292254b2e06e7d2a297bbfc8157f1ec03bacd6c4492672aabbc37d01c2", "03-research/phase-1528-disk-memory/experiments/local.txt"),
    "03-research/phase-1527-compressed-erasure/checks/local.py": ("656d0ef17a5bdf6e8e028a03f2d7cf9f68f81ff76e6540a4ad4f033aeb282da9", "03-research/phase-1527-compressed-erasure/experiments/local.txt"),
    "03-research/phase-1526-memory-reuse/checks/local.py": ("ad8a104b8fb9f3e096fbb04f28bac123443c12fa9cc37a4cf3e41efb43761f10", "03-research/phase-1526-memory-reuse/experiments/local.txt"),
    "03-research/phase-1525-memory-spectrum/checks/local.py": ("09a866c4a06161eb3fcd0e6c12c0de8ef4c7d3da81ae39d15a488d04199c25bd", "03-research/phase-1525-memory-spectrum/experiments/local.txt"),
    "03-research/phase-1524-transfer-budget/checks/local.py": ("b31f76ac6f5c6bf03a6b0519de8c14b0338db8062a9c0f0c576d808e6885fbb4", "03-research/phase-1524-transfer-budget/experiments/local.txt"),
    "03-research/phase-1523-orbital-blocks/checks/local.py": ("dba76119893293902dd08cf0c14a636806432ef93fabcba8c28cf5f80a247d0a", "03-research/phase-1523-orbital-blocks/experiments/local.txt"),
    "03-research/phase-1522-pulse-order/checks/local.py": ("48a22a6529af5e835eb95c85393026206859eac8bce1057dabbd8fce566b3ffe", "03-research/phase-1522-pulse-order/experiments/local.txt"),
    "03-research/phase-1521-resonance-tolerance/checks/local.py": ("0ab90d556e7aa5332ebcd94fc6c9c6e2bbb1430ff0f6c2974a9cad568cb11945", "03-research/phase-1521-resonance-tolerance/experiments/local.txt"),
    "03-research/phase-1520-traced-resonance/checks/local.py": ("7b2cd6eee0898aedebab263114a1cc8bedb018bc1c064769e6b5e2d2f559575b", "03-research/phase-1520-traced-resonance/experiments/local.txt"),
    "03-research/phase-1519-resonant-packets/checks/local.py": ("2e75f789011a0569fceabe8d4b3b7d37ee5d1ddf326a606496db6f3a25eaaca5", "03-research/phase-1519-resonant-packets/experiments/local.txt"),
    "03-research/phase-1518-local-accumulator/checks/local.py": ("9b3c37fb5dd49a6e4f454e2a04151b22351af6ba9af4e36aa7c8b2c91eb45c78", "03-research/phase-1518-local-accumulator/experiments/local.txt"),
    "03-research/phase-1517-quantum-pointer/checks/local.py": ("69d0ce2804f121becec342db6404c151afd28de5906bd71a3e37f57fc84c42cf", "03-research/phase-1517-quantum-pointer/experiments/local.txt"),
    "03-research/phase-1516-pilot-free/checks/local.py": ("293d852ee0cbc3f148c8bfc00d309e03edd98ea3fc621174f793c7cfc73793cf", "03-research/phase-1516-pilot-free/experiments/local.txt"),
    "03-research/phase-1515-record-resolution/checks/local.py": ("9f902906db54523107c6ff87a9bacad6bba8851eddcd2325553b8f8b725cdbc8", "03-research/phase-1515-record-resolution/experiments/local.txt"),
    "03-research/phase-1514-parity-envelope/checks/local.py": ("eeeb822e8e59de573d8055eb6ec7bd53a5c1b81027fdf7b7fafafd7f703d52f3", "03-research/phase-1514-parity-envelope/experiments/local.txt"),
    "03-research/phase-1513-self-calibration/checks/local.py": ("536f6f3c122931e43cef8655e983c741dc669b39780e3b41327648acf2fed9f9", "03-research/phase-1513-self-calibration/experiments/local.txt"),
    "03-research/phase-1512-poisson-access/checks/local.py": ("939021920aefed841490a393c4be0989676543d6e33efb88f54a105e29205582", "03-research/phase-1512-poisson-access/experiments/local.txt"),
    "03-research/phase-1511-interval-access/checks/local.py": ("c00d7ab1d913ed52f3b4ba407a0f845c5f41e427c1bc0b5b1e2507ce7844c7cb", "03-research/phase-1511-interval-access/experiments/local.txt"),
    "03-research/phase-1510-shared-collisions/checks/local.py": ("b286d9ed57faf895d090042f5da10d0f28a00b73f02333511ab168d67fac66df", "03-research/phase-1510-shared-collisions/experiments/local.txt"),
    "03-research/phase-1509-first-event/checks/local.py": ("689674072df1cad87c95f7c643392f72781e11a6d99510004f0e5bd3352739c2", "03-research/phase-1509-first-event/experiments/local.txt"),
    "03-research/phase-1508-switched-pinching/checks/local.py": ("0cc942a2cfe2ed5e7bf31d3230bc8182a73387132442d862d8576a5b686027e9", "03-research/phase-1508-switched-pinching/experiments/local.txt"),
    "03-research/phase-1507-pinched-spectrum/checks/local.py": ("264c4661337138a1fbc8354cd9e12a9e23b10aa33be1c434418045f25123c2cf", "03-research/phase-1507-pinched-spectrum/experiments/local.txt"),
    "03-research/phase-1506-reference-echo/checks/local.py": ("456e780473ce5d3258b8e514fa756b062347f3bbe648411697405b39a3ce8954", "03-research/phase-1506-reference-echo/experiments/local.txt"),
    "03-research/phase-1505-coherent-budget/checks/local.py": ("431b6820d38c76712a40e68df1fd82d1f73b7eeb57beb11c5946e16595f3590e", "03-research/phase-1505-coherent-budget/experiments/local.txt"),
    "03-research/phase-1504-polar-readout/checks/local.py": ("240dc131f9343b97cddbd5566122fd76d6c5c41812d3253917eed42928f24e13", "03-research/phase-1504-polar-readout/experiments/local.txt"),
    "03-research/phase-1503-robust-allocation/experiments/search.py": ("9cd0922b2e8e0fc934b777646287af41150caa5ccce0d78558b16365ea256ede", "03-research/phase-1503-robust-allocation/experiments/search.txt"),
    "03-research/phase-1503-robust-allocation/checks/local.py": ("27415d8ff6fccd8fecae46f0d4c401920139d468b7fb420d90aa4023d33503de", "03-research/phase-1503-robust-allocation/experiments/local.txt"),
    "03-research/phase-1502-common-experiment/checks/local.py": ("a07b9ebf14a63f8df099432f08b1e1a3a9c41fc87f46b771c58f121773cbfea6", "03-research/phase-1502-common-experiment/experiments/local.txt"),
    "03-research/phase-1501-continuous-drift/checks/local.py": ("761627daa0885544141f3fddeea223bb22ffafa2b85328b02ee8301fdfcbea32", "03-research/phase-1501-continuous-drift/experiments/local.txt"),
    "03-research/phase-1500-phase-memory/checks/local.py": ("761764575264d857071f71cb14043fc1478168e7ee4ac8b95f3436a783e3ae51", "03-research/phase-1500-phase-memory/experiments/local.txt"),
    "03-research/phase-1499-block-charge/checks/local.py": ("49a6b872fd4fa94caf1e14a465d14cd6ccbc8f334275a0f501c6b25e3561ccb8", "03-research/phase-1499-block-charge/experiments/local.txt"),
    "03-research/phase-1498-charge-slice/checks/local.py": ("1d875a4d5d92d20e468931663e2d18c29f52f570bad9159ecdf28dbadf9b15b5", "03-research/phase-1498-charge-slice/experiments/local.txt"),
    "03-research/phase-1497-occupation-price/checks/local.py": ("7239567b2faacafd0bbf6fed7c9a1ee8d3b4740bb1e480dfb0bca85c53496d94", "03-research/phase-1497-occupation-price/experiments/local.txt"),
    "03-research/phase-1496-reference-channel/checks/local.py": ("13d30cdfa14c06d2fb5877d8843214ff1eb81cfa1fecff566a56259c0fe7fc45", "03-research/phase-1496-reference-channel/experiments/local.txt"),
    "03-research/phase-1495-scale-limit/checks/local.py": ("e0cf8e3cf5ec8782805b98881a6f6f79be436018c9e5df4cc58dba7fa1db4022", "03-research/phase-1495-scale-limit/experiments/local.txt"),
    "03-research/phase-1494-selective-loss/checks/local.py": ("5b6536344562d3055ac99b762d70513410fbb579d20d40ea60c2d82d85cc9503", "03-research/phase-1494-selective-loss/experiments/local.txt"),
    "03-research/phase-1493-passive-pilots/checks/local.py": ("a9006b3b8ae8fa271eb2fcb95db2bc4054b7b2fc212ff404bb48f52be9ee6b2a", "03-research/phase-1493-passive-pilots/experiments/local.txt"),
    "03-research/phase-1492-private-character/checks/local.py": ("af6e208406641157ed845e628e9b335fb664ea9ef3a271dd410016c7cb25e209", "03-research/phase-1492-private-character/experiments/local.txt"),
    "03-research/phase-1491-joint-reference/checks/local.py": ("6c3c533ddbe326a72003ff20b50f33ea5c6bfeb2d3aeab29c80436e8d863617f", "03-research/phase-1491-joint-reference/experiments/local.txt"),
    "03-research/phase-1490-capture-tolerance/checks/local.py": ("381e9b192d4c0ab83229b6b8f015494679d33d0933f87e6547e0d822c2a7c19a", "03-research/phase-1490-capture-tolerance/experiments/local.txt"),
    "03-research/phase-1489-sign-polytope/checks/local.py": ("d62b6652e9bc15998ceebbaadbd9ef4ad5e5861fe6cd3fed2e6563a82850c7cb", "03-research/phase-1489-sign-polytope/experiments/local.txt"),
    "03-research/phase-1488-sign-leakage/checks/local.py": ("974dd7c718485f3667a14358460480de6f2467f736f94eb8b840844c71a009a5", "03-research/phase-1488-sign-leakage/experiments/local.txt"),
    "03-research/phase-1487-asymmetric-triples/checks/local.py": ("593e4106048a5140f2a919cbf18bc1234280ecc4804f3b6f7844a1595d3f3d00", "03-research/phase-1487-asymmetric-triples/experiments/local.txt"),
    "03-research/phase-1486-sign-experiment/checks/local.py": ("e91f47d3425584148239b0d6837ab3b1c79ef123df0c19c0ea01da7b3659e554", "03-research/phase-1486-sign-experiment/experiments/local.txt"),
    "03-research/phase-1485-activation-ceiling/checks/local.py": ("7122fb21464eede46e5e63b850c14754abdb7b44ee0257d6742786b939916182", "03-research/phase-1485-activation-ceiling/experiments/local.txt"),
    "03-research/phase-1484-six-mode-reduction/checks/local.py": ("8d2723013e01f144c410c096eb02ab5d2351340d60a323b2428d66c8451dd3bf", "03-research/phase-1484-six-mode-reduction/experiments/local.txt"),
    "03-research/phase-1483-bypass-budget/checks/local.py": ("931d924a86dcde23769c632bd76d68703271124cf98a83cb8288d68e9796e8ff", "03-research/phase-1483-bypass-budget/experiments/local.txt"),
    "03-research/phase-1482-unpaired-bound/checks/local.py": ("1879eaaa39c0ebb6c9ce31ec68c5c2a6916162a5a06f558a781260b83cb3a488", "03-research/phase-1482-unpaired-bound/experiments/local.txt"),
    "03-research/phase-1481-complement-bound/checks/local.py": ("ab11f39d0d7c2e02c372b5c7c9a2820ffae0d41c2040bcd6667ffb15fb8d8427", "03-research/phase-1481-complement-bound/experiments/local.txt"),
    "03-research/phase-1480-global-readout/checks/local.py": ("ef9d3c683d44cb61bfcb79b6cb8012bf0eb03ea1164e602078e515c4cd9c7520", "03-research/phase-1480-global-readout/experiments/local.txt"),
    "03-research/phase-1479-continuous-local/checks/local.py": ("ec48e5c5c74cf34e3dffc148fe454479b0d411dbadf26f47063d750101a0351e", "03-research/phase-1479-continuous-local/experiments/local.txt"),
    "03-research/phase-1478-rotated-correlators/checks/local.py": ("19999df6410b6346bd2ca64fa9fbe3c02b17b094e10b6b67a87a95ab7ce839bb", "03-research/phase-1478-rotated-correlators/experiments/local.txt"),
    "03-research/phase-1477-resource-frontier/checks/local.py": ("6110c01840d7da516e5dcc1bfefee5d9ed2485fc8ecb2aa779aed463af1c9417", "03-research/phase-1477-resource-frontier/experiments/local.txt"),
    "03-research/phase-1476-passive-boundary/checks/local.py": ("38246367c8ae6a589c832e2cda0f8398f5bf9482377d442e5f77286085eb8b82", "03-research/phase-1476-passive-boundary/experiments/local.txt"),
    "03-research/phase-1475-phase-order/checks/local.py": ("4d9fcee27a9dcca19399224eaee4f0c4ab0e79b5e8625e1f3bd0e5017dfb0904", "03-research/phase-1475-phase-order/experiments/local.txt"),
    "03-research/phase-1474-odd-reference/checks/local.py": ("e97b7585a90d93bc337e6870ca61f3cec1a840caf2e136b7aa4fdc00346391d0", "03-research/phase-1474-odd-reference/experiments/local.txt"),
    "03-research/phase-1473-interleaved-reference/checks/local.py": ("048a7daceaae568898e54dde8b20300c84cc6ab1c2b939a87aa8c56cee54d161", "03-research/phase-1473-interleaved-reference/experiments/local.txt"),
    "03-research/phase-1472-capacitive-readout/checks/local.py": ("df4b9155498b125f85e2851123727f5720d43636f4163c85d5a9cb22def8f2b6", "03-research/phase-1472-capacitive-readout/experiments/local.txt"),
    "03-research/phase-1471-joint-disk/checks/local.py": ("59930c4f19b6953505a29e845fe029b3d41ce0640ab1a0fd85492597684c84f7", "03-research/phase-1471-joint-disk/experiments/local.txt"),
    "03-research/phase-1470-parity-price/checks/local.py": ("429bf6b97400fa1b7e2d585b0106284a9e628e4b8740290d1527ceb9f6bb01a9", "03-research/phase-1470-parity-price/experiments/local.txt"),
    "03-research/phase-1469-bath-rigidity/checks/local.py": ("73e78c4dd8c3fb700cd97922dca80bd4d3721b4be292b506ff986bec5048392d", "03-research/phase-1469-bath-rigidity/experiments/local.txt"),
    "03-research/phase-1468-fixed-readout/checks/local.py": ("60380af1ecd492eefb0e4b4a904c5c9568606e1b5cc47af0887b221878ccc7af", "03-research/phase-1468-fixed-readout/experiments/local.txt"),
    "03-research/phase-1467-continuum-margin/checks/local.py": ("5f9f69ea4d9a54a71e1a57e146450c16a83ca58b882d871ce18310261092e049", "03-research/phase-1467-continuum-margin/experiments/local.txt"),
    "03-research/phase-1466-original-phase/checks/local.py": ("5f552bbd7a0c06a55f3f5befbc70270afb5ce6209cdfbf327d0c57da33fbbaef", "03-research/phase-1466-original-phase/experiments/local.txt"),
    "03-research/phase-1465-cyclic-frontier/checks/local.py": ("be539877f72f88a8bdf9722c37fc57df4ea09177d1b8c6eed624e853ce613b79", "03-research/phase-1465-cyclic-frontier/experiments/local.txt"),
    "03-research/phase-1464-five-phases/checks/local.py": ("0d8d0bd86a688977eedbeaa36451514ad0956dfb78a679a0e61d2ca5575826e7", "03-research/phase-1464-five-phases/experiments/local.txt"),
    "03-research/phase-1463-late-exchange/checks/local.py": ("e2d363af025854c25cf5c0e568e55cc5b4aaa3ef74cad6b4c9263115933489ec", "03-research/phase-1463-late-exchange/experiments/local.txt"),
    "03-research/phase-1462-mask-leakage/checks/local.py": ("385b7e6d5f33c132eb7fe20c4029b9b4e00df21dc2207c8d48549699fa7c670c", "03-research/phase-1462-mask-leakage/experiments/local.txt"),
    "03-research/phase-1461-private-loading/checks/local.py": ("4ba054bfd098c24b2285e37d6fe8f54dc67c6e0f30adbfce452d3f328e5300f6", "03-research/phase-1461-private-loading/experiments/local.txt"),
    "03-research/phase-1460-occupied-exchange/checks/local.py": ("890082169bf427973bb7bd5d8d6c5bd0ede932dcc15873857b55651ea4fdfcd2", "03-research/phase-1460-occupied-exchange/experiments/local.txt"),
    "03-research/phase-1459-exchange-test/checks/local.py": ("887b120599f8e37c515b2a50332bee963ed28128b024ed92b7ea12a15da11151", "03-research/phase-1459-exchange-test/experiments/local.txt"),
    "03-research/phase-1458-balanced-gap/checks/local.py": ("7e65ee941f64e172d1f7ff94987f5798eb9d58a43bac2b985fb557817fe7c918", "03-research/phase-1458-balanced-gap/experiments/local.txt"),
    "03-research/phase-1457-charge-decoder/checks/local.py": ("94c5f99d0339da71e00989ce3ca0b8adc111ced34026dd0278904a6506a068bc", "03-research/phase-1457-charge-decoder/experiments/local.txt"),
    "03-research/phase-1456-passive-gap/checks/local.py": ("c3af8e267fa2b38e8fbb001cb842b5c60788bbcad6bfd8d30d0db6fdd575c9e2", "03-research/phase-1456-passive-gap/experiments/local.txt"),
    "03-research/phase-1455-phase-free/checks/local.py": ("8ea99d5d4baec285970e29da3757ba3d61b85e41c462e940e68d9ca8a5f7d700", "03-research/phase-1455-phase-free/experiments/local.txt"),
    "03-research/phase-1454-blind-phase/checks/local.py": ("05d87ab19b58edb47b0f0c3b06c720347bf98bd2a79b3f1f66660e69b118a4f0", "03-research/phase-1454-blind-phase/experiments/local.txt"),
    "03-research/phase-1453-fixed-charge/checks/local.py": ("ac68ecdc63ad6f238c6feb8ee5f5795d06a9b8ff1506e0fce89c88390f8431f2", "03-research/phase-1453-fixed-charge/experiments/local.txt"),
    "03-research/phase-1452-hidden-reference/checks/local.py": ("0ffc6c283f44750b6cb0e8d30dbb8efc0e15bc58a5b2db992b81b8dd26cda770", "03-research/phase-1452-hidden-reference/experiments/local.txt"),
    "03-research/phase-1451-complement-ceiling/checks/local.py": ("53d47b6bbc40a3fcae5eca66eebf1418a960ba4610348d4d81dbf0dd0bb1c3d3", "03-research/phase-1451-complement-ceiling/experiments/local.txt"),
    "03-research/phase-1450-bin-order/checks/local.py": ("7b90df592700b48fb524f4b67ff7cbed94afce1eb711f59241f4a81d3ba55fe4", "03-research/phase-1450-bin-order/experiments/local.txt"),
    "03-research/phase-1449-time-bin-energy/checks/local.py": ("22ef86a0d6096baff2edec6af781bea7af392b168911ee458db3a74737c2070f", "03-research/phase-1449-time-bin-energy/experiments/local.txt"),
    "03-research/phase-1448-sea-energy/checks/local.py": ("6ed025823360d70003face416ffcbad54d0d5c26371bf52db7969ea4abf909ca", "03-research/phase-1448-sea-energy/experiments/local.txt"),
    "03-research/phase-1447-finite-emitter/checks/local.py": ("cf6b9c35e0e2db6aec22f75312e89ca3e318d602f680dca851e2d22e7936274f", "03-research/phase-1447-finite-emitter/experiments/local.txt"),
    "03-research/phase-1446-calibrated-train/checks/local.py": ("7579658534763eced11013ab24242796cc8abf802fa715368e0f0ac3f34b7c31", "03-research/phase-1446-calibrated-train/experiments/local.txt"),
    "03-research/phase-1445-invisible-memory/checks/local.py": ("5cf43761fa3672425eb20c4549c9059aca85537d5b08e12c20d30f74979d8634", "03-research/phase-1445-invisible-memory/experiments/local.txt"),
    "03-research/phase-1444-delayed-fisher/checks/local.py": ("277f14e10c32474ef15cf6b006d3742bad09c99a3ec32dff08ef331c0237a971", "03-research/phase-1444-delayed-fisher/experiments/local.txt"),
    "03-research/phase-1443-finite-records/checks/local.py": ("88b49771ddbf3a3ece908d20e8c371ddd17c8e9d6425dfcbf4c11148bcde094d", "03-research/phase-1443-finite-records/experiments/local.txt"),
    "03-research/phase-1442-interior-obstruction/checks/local.py": ("9d48e1626596e06bc957323182cdb3d22ec3fe0a93fb43d8c489a7fee0ece7ae", "03-research/phase-1442-interior-obstruction/experiments/local.txt"),
    "03-research/phase-1441-jordan-gap/checks/local.py": ("2b84977b28ef5bf3a1f56a88c1b958d5bd9aad7a3211c19c32ca9eaeca76d3e6", "03-research/phase-1441-jordan-gap/experiments/local.txt"),
    "03-research/phase-1440-stationary-obstruction/checks/local.py": ("73b82d8cbc883cc8b9e392eea2857fff5ba9f6448c91163765935d300d055df4", "03-research/phase-1440-stationary-obstruction/experiments/local.txt"),
    "03-research/phase-1439-recurrent-recovery/checks/local.py": ("8b293897e8baa7085029bd6163873c3175cd029cb15413198012183781cc2e46", "03-research/phase-1439-recurrent-recovery/experiments/local.txt"),
    "03-research/phase-1438-unbounded-recovery/checks/local.py": ("28f4f1266318c3ff17aae735d2921613824d606aca5dbbc1ddc792bb9c0436d6", "03-research/phase-1438-unbounded-recovery/experiments/local.txt"),
    "03-research/phase-1437-diffuse-recovery/checks/local.py": ("9b3ceec05bc071b61321597e4b42037a96e783925163c4fd9dcc25c9b6cdbbe1", "03-research/phase-1437-diffuse-recovery/experiments/local.txt"),
    "03-research/phase-1436-recovery-stability/checks/local.py": ("f0f6c868695fb9e2d70a9de880e755bbb7e32d4f2551414fb99ae2ad64becf80", "03-research/phase-1436-recovery-stability/experiments/local.txt"),
    "03-research/phase-1435-reciprocal-scores/checks/local.py": ("37011c9594da4dca757c8515df77265a6f34bd8892bff1f0562b05fdebadd303", "03-research/phase-1435-reciprocal-scores/experiments/local.txt"),
    "03-research/phase-1434-flag-recovery/checks/local.py": ("b855ea456401f6f5809ead30224a2d533870bba1809d83140b847c9ebaf71d73", "03-research/phase-1434-flag-recovery/experiments/local.txt"),
    "03-research/phase-1433-graded-information/checks/local.py": ("216c935b9e7603b23153c3e36c46561ed080c4c2c7a3c56598fcf290c15a7e55", "03-research/phase-1433-graded-information/experiments/local.txt"),
    "03-research/phase-1432-bridge-information/checks/local.py": ("46ba192df3861d9b041a199618b977e7a5869b4ab9526d6fafceed19f9aa1ff0", "03-research/phase-1432-bridge-information/experiments/local.txt"),
    "03-research/phase-1431-direct-loading/checks/local.py": ("822565e272b5c59b7f643ac6451a986ab20fd752721ea3456bf98ba6de447b9c", "03-research/phase-1431-direct-loading/experiments/local.txt"),
    "03-research/phase-1430-clock-loader/checks/local.py": ("1833b5191d987b0d9c309b608fe074517ec1cf4341125b9389f7127bc0d557ad", "03-research/phase-1430-clock-loader/experiments/local.txt"),
    "03-research/phase-1429-gibbs-pilots/checks/local.py": ("d9a77fba52fbf6965edc80780622833ae2848548219c86b6a3c2b3aac6fdfa34", "03-research/phase-1429-gibbs-pilots/experiments/local.txt"),
    "03-research/phase-1428-priced-reference/checks/local.py": ("653392ec17095ab111f94a54c532a4c615bbd4aa118c766da14732607b4ea41e", "03-research/phase-1428-priced-reference/experiments/local.txt"),
    "03-research/phase-1427-band-clock/checks/local.py": ("043318d3d763b9dd19492132ca87337b54b3f4ffc67112dd8bf91b8dd11065b8", "03-research/phase-1427-band-clock/experiments/local.txt"),
    "03-research/phase-1426-separable-frontier/checks/local.py": ("d8b74a84898bd12d8a403543f3a07793f792c28f42179c65a24823a071d56834", "03-research/phase-1426-separable-frontier/experiments/local.txt"),
    "03-research/phase-1425-outcome-value/checks/local.py": ("78bca37c13507fb6be0cc89b1ac1b5b3f00290e201bcb5753da91ec441375b91", "03-research/phase-1425-outcome-value/experiments/local.txt"),
    "03-research/phase-1424-shared-herald/checks/local.py": ("9a3cf52060f0d9ef4d1cb200832b3c43fbc486e45a315c0f087bc72e96531d29", "03-research/phase-1424-shared-herald/experiments/local.txt"),
    "03-research/phase-1423-finite-herald/checks/local.py": ("ca012cddb8e3584652308c799728bf25357bb504214186cc44c70b91b1e7cb85", "03-research/phase-1423-finite-herald/experiments/local.txt"),
    "03-research/phase-1422-interacting-link/checks/local.py": ("07bca04c8160356be31bf4636512310e8d66e66e3d1e7fb126761874cc7bed22", "03-research/phase-1422-interacting-link/experiments/local.txt"),
    "03-research/phase-1421-transcript-support/checks/local.py": ("5126c7fb6ea33515440ee95a04f1caa0c2a3bcabf1313e631e4148902c518a7f", "03-research/phase-1421-transcript-support/experiments/local.txt"),
    "03-research/phase-1420-delay-penalty/checks/local.py": ("733cf98fd75f3d777c6c38cd7bea4e7f4519977577426706987e25d2ad93104d", "03-research/phase-1420-delay-penalty/experiments/local.txt"),
    "03-research/phase-1419-causal-link/checks/local.py": ("ed62983d943ba1def49c40384e2f8e4fd56274b1f74d73c28a01bf92fcb4a5af", "03-research/phase-1419-causal-link/experiments/local.txt"),
    "03-research/phase-1418-early-rate/checks/local.py": ("7b116c42cb940f4e81361fce2142c0faedff71a7e2370c628f8888e03aadc545", "03-research/phase-1418-early-rate/experiments/local.txt"),
    "03-research/phase-1417-fixed-interferometer/checks/local.py": ("037fa7da92c0a4af7471686731cf644089e3e415c6ca1e35edaac244c615fb01", "03-research/phase-1417-fixed-interferometer/experiments/local.txt"),
    "03-research/phase-1416-flag-routing/checks/local.py": ("36d146ee4eda902bb99ef4d17c7c80d104621b4b7423675962198174dbb9528d", "03-research/phase-1416-flag-routing/experiments/local.txt"),
    "03-research/phase-1415-extensive-deficit/checks/local.py": ("3f320a6e45eb654ee5a2eabc705cd4ead654b4e5b3eda1794c90a1d3d9b87d74", "03-research/phase-1415-extensive-deficit/experiments/local.txt"),
    "03-research/phase-1414-rotated-pair/checks/local.py": ("a983278c89fca8b3b3cb33e26c2daceff27f6b9745cb59f31ee05e0e36caa6f6", "03-research/phase-1414-rotated-pair/experiments/local.txt"),
    "03-research/phase-1413-common-attenuation/checks/local.py": ("6e5286418cc21938063ab8942540c5926bb3f3457ea3c94ac580a16b982a9508", "03-research/phase-1413-common-attenuation/experiments/local.txt"),
    "03-research/phase-1412-spectator-access/checks/local.py": ("373e28f6365efb430f2a75a8f5916a0ba67c340982008cdb6c9ff3b0b54f30d3", "03-research/phase-1412-spectator-access/experiments/local.txt"),
    "03-research/phase-1411-joint-disk/checks/local.py": ("578fd090182a1e5d84226075f7e39f48897d5b5bce2f72a5727929539b4aa827", "03-research/phase-1411-joint-disk/experiments/local.txt"),
    "03-research/phase-1410-bias-parity/checks/local.py": ("d868e302bd48992320d3d164793f822f6e623f23cc3eabe71d4e662fe96d5131", "03-research/phase-1410-bias-parity/experiments/local.txt"),
    "03-research/phase-1409-clock-transfer/checks/local.py": ("30e7d400034212086c9920a3b24dba8a4f78506ca05516d7199a1f1c56f734b9", "03-research/phase-1409-clock-transfer/experiments/local.txt"),
    "03-research/phase-1408-finite-clock-risk/checks/local.py": ("ffb99d0acf009c52f63be5b06687c64331544ae8f95bd09573d6f558cdea4b74", "03-research/phase-1408-finite-clock-risk/experiments/local.txt"),
    "03-research/phase-1407-blind-clock/checks/local.py": ("2627d036c0a7c448d01c7f898bcf2fb12f1ea8ebe48a2ed03a4b4187d08ea3d9", "03-research/phase-1407-blind-clock/experiments/local.txt"),
    "03-research/phase-1406-triangular-meter/checks/local.py": ("aa5ad1991e7a8459e4352acb2ea5940b95e410c2cad33978b72b4aeba912239f", "03-research/phase-1406-triangular-meter/experiments/local.txt"),
    "03-research/phase-1405-verified-parity/checks/local.py": ("e499bda5523dea602b80d65061fe93660f472b0c05d534cfdc7ce3bfe5c2bfc8", "03-research/phase-1405-verified-parity/experiments/local.txt"),
    "03-research/phase-1404-parity-workspace/checks/local.py": ("26c1dad9d9e7ced006968e36eaf8524cf87f7126710710d7d020b774248f13d3", "03-research/phase-1404-parity-workspace/experiments/local.txt"),
    "03-research/phase-1403-meter-dephasing/checks/local.py": ("ce612a36e986df4dbb343314a05de9173729d16f0c9ba8d5593a9c1052c577dd", "03-research/phase-1403-meter-dephasing/experiments/local.txt"),
    "03-research/phase-1402-finite-spectator-meter/checks/local.py": ("2b444049b6388664612c0ab6191b1851be484e092dc189c9330efe8d6099f4a4", "03-research/phase-1402-finite-spectator-meter/experiments/local.txt"),
    "03-research/phase-1401-retained-spectator/checks/local.py": ("d5974927506bcf323c9ceec6fc7e6d04997ec1522a5700dd8aa860719a102c9d", "03-research/phase-1401-retained-spectator/experiments/local.txt"),
    "03-research/phase-1400-coherent-blocking/checks/local.py": ("2d67a5a6e66f503b98142449f4d53627b40949ed858a742b74a436f314470f6c", "03-research/phase-1400-coherent-blocking/experiments/local.txt"),
    "03-research/phase-1399-correlated-electron-width/checks/local.py": ("39b067c8ee3bf3950d067dd50fe592ed465005bd292c92565361185c1568affa", "03-research/phase-1399-correlated-electron-width/experiments/local.txt"),
    "03-research/phase-1398-two-metric-width/checks/local.py": ("585c8b0937e8a414f5db66fc9c2934eec12e04bcbb13ec3dc6b77d1a8c9275cc", "03-research/phase-1398-two-metric-width/experiments/local.txt"),
    "03-research/phase-1397-singular-width/checks/local.py": ("ce2b612558536e71ba2f5e980616b2c874daab21fb4d7a92a95077c71b4c1129", "03-research/phase-1397-singular-width/experiments/local.txt"),
    "03-research/phase-1396-estimation-width/checks/local.py": ("931860422e82e29a489effd381909570524c974d7a5514f8afa58ccddd7024ef", "03-research/phase-1396-estimation-width/experiments/local.txt"),
    "03-research/phase-1395-schur-correction/checks/local.py": ("401373aea1a7cffd8bc2e2ad80af62b5054e2ba31a399cb1825752e5ea453958", "03-research/phase-1395-schur-correction/experiments/local.txt"),
    "03-research/phase-1394-preserved-diagonal/checks/local.py": ("bc9c559c3a20cf34818267891ab78dbf1b141a7c02b6d82d893bf3bad69d0699", "03-research/phase-1394-preserved-diagonal/experiments/local.txt"),
    "03-research/phase-1393-contracting-carry/checks/local.py": ("8ff081931c1f034a8422467e75c9fe989321173a9bd0f414743f18e348647bf9", "03-research/phase-1393-contracting-carry/experiments/local.txt"),
    "03-research/phase-1392-imperfect-boundaries/checks/local.py": ("00fcfc930a6811fa09852106b7c2e62101a4fa189d48fc67edbdaffb94734d12", "03-research/phase-1392-imperfect-boundaries/experiments/local.txt"),
    "03-research/phase-1391-stopped-centralizer/checks/local.py": ("fd1efb8717cb94708775738aacb417407d881c019c1689a9a262c64c98c2c43e", "03-research/phase-1391-stopped-centralizer/experiments/local.txt"),
    "03-research/phase-1390-adaptive-resets/checks/local.py": ("2ebdf9c2bc6ab368cfccdfa356d01cef418abf3ce6dfa2b6ee9ebca3a2fa34e3", "03-research/phase-1390-adaptive-resets/experiments/local.txt"),
    "03-research/phase-1389-clock-converse/checks/local.py": ("fe6ab53f15371cb5fdc9af7b893ba399027bbf94f4e4805c8dc4f9b2aee8df15", "03-research/phase-1389-clock-converse/experiments/local.txt"),
    "03-research/phase-1388-clock-unwrapping/checks/local.py": ("a8d88eeee50b22453711e565a77b36a0e54f673d5da24a80e0b1ceb961f3524d", "03-research/phase-1388-clock-unwrapping/experiments/local.txt"),
    "03-research/phase-1387-streaming-pointer/checks/local.py": ("04acc28815ba83cf71321216502b5847fe6922e4dd9c68c11147c186b0a1ea00", "03-research/phase-1387-streaming-pointer/experiments/local.txt"),
    "03-research/phase-1386-pointer-transfer/checks/local.py": ("6d859e0874456f0b0c2a6b70853dbc8b9343df7ce96093b00934267de3fa0552", "03-research/phase-1386-pointer-transfer/experiments/local.txt"),
    "03-research/phase-1385-probe-budget/checks/local.py": ("c2402242f815fea886abca88f8c5f758fc4c0aeb864d21d429cddb60ba81f8fd", "03-research/phase-1385-probe-budget/experiments/local.txt"),
    "03-research/phase-1384-flip-witness/checks/local.py": ("0920edab7d6176723738a84e19583a47dfdfed123a1d8ca1f422eebd7f0cd816", "03-research/phase-1384-flip-witness/experiments/local.txt"),
    "03-research/phase-1383-correlated-readout/checks/local.py": ("54aad81177961c443ed909da71f1cc6c73823ffc43ed1a17f6dea6ced7bf377f", "03-research/phase-1383-correlated-readout/experiments/local.txt"),
    "03-research/phase-1382-prefix-cost/checks/local.py": ("9847135bf24b7e4520ba2be3c581ff169411b53d9dae868296a3f6d061604414", "03-research/phase-1382-prefix-cost/experiments/local.txt"),
    "03-research/phase-1381-unwarned-checkpoints/checks/local.py": ("016774f1f3306d7582c087daedeb94eda315e9916b10508877620e54809b1127", "03-research/phase-1381-unwarned-checkpoints/experiments/local.txt"),
    "03-research/phase-1380-capture-crossover/checks/local.py": ("adb71bc4f26ddf410756df7d7ea2537c4f2d9f1111b8702fccc2dd51bceae0ee", "03-research/phase-1380-capture-crossover/experiments/local.txt"),
    "03-research/phase-1379-streaming-calibration/checks/local.py": ("0298e33c4ce182812216442ccc52015ae158da563f8b39ed017abac758276eb2", "03-research/phase-1379-streaming-calibration/experiments/local.txt"),
    "03-research/phase-1378-uniform-self-calibration/checks/local.py": ("10b756061c122f24a591f8bee437dc8345cffa76e8d55fb35265027da6ae7fee", "03-research/phase-1378-uniform-self-calibration/experiments/local.txt"),
    "03-research/phase-1377-singular-calibration/checks/local.py": ("88aa4aa8e756444adee3238121f50558f1f2f104c195f0cb8de227f47b3d80d4", "03-research/phase-1377-singular-calibration/experiments/local.txt"),
    "03-research/phase-1376-polynomial-calibration/checks/local.py": ("17dfa103872f7ab9331a31a95cfad9e4938ad82c8aed7c47da8a8f2d28c34556", "03-research/phase-1376-polynomial-calibration/experiments/local.txt"),
    "03-research/phase-1375-calibration-transversality/checks/local.py": ("5077c609ac81815dafb3e193621091a5c3a3a72227ddec191dc6d2166c10cd3c", "03-research/phase-1375-calibration-transversality/experiments/local.txt"),
    "03-research/phase-1374-reusable-calibration/checks/local.py": ("32bdd8f44a27671161f0169b3240e7aceab3da0a0fbf465f7c03d3e522d081d4", "03-research/phase-1374-reusable-calibration/experiments/local.txt"),
    "03-research/phase-1373-paid-orbit-learning/checks/local.py": ("0085480f72405568ab349255c916f5ea3af1b77efb30c0cb39a6b486c09cfe0a", "03-research/phase-1373-paid-orbit-learning/experiments/local.txt"),
    "03-research/phase-1372-bending-orbits/checks/local.py": ("f03d6303866e9ddb41e9d5d139e8da4da1269061538c8cdc29a7b5ca140b5ca1", "03-research/phase-1372-bending-orbits/experiments/local.txt"),
    "03-research/phase-1371-centralizer-crossover/checks/local.py": ("ecb4a36f2729ba08858aaf8bd42dded699078c11f2c45dc56bacc1bea5ab4be9", "03-research/phase-1371-centralizer-crossover/experiments/local.txt"),
    "03-research/phase-1370-polarization-crossover/checks/local.py": ("a4ad06b2e8f4b2e6153f66a3464ccfb39cbae95867f22ad8de22e07816075f8b", "03-research/phase-1370-polarization-crossover/experiments/local.txt"),
    "03-research/phase-1369-orbit-meter/checks/local.py": ("3b29e5af2cd4462532a16a1ffc8709f34ee32ac7bc14e000c8b5076b4f60a3db", "03-research/phase-1369-orbit-meter/experiments/local.txt"),
    "03-research/phase-1368-centralizer-depth/checks/local.py": ("283d3a169284ae58197fa997ef9fd186fc1f7c3bec0cb323548d949c91a71d74", "03-research/phase-1368-centralizer-depth/experiments/local.txt"),
    "03-research/phase-1367-spectral-meter/checks/local.py": ("c6a7aa00eb253cd90f5acceeb961b49be3e379b8ab157a6e65440e6999d30ecd", "03-research/phase-1367-spectral-meter/experiments/local.txt"),
    "03-research/phase-1366-reversed-pointer/checks/local.py": ("e9981d8954ae9fd653ce00408417aa65e937dde4f8ad26c4f9d052a5c1f8b738", "03-research/phase-1366-reversed-pointer/experiments/local.txt"),
    "03-research/phase-1365-pointer-feedback/checks/local.py": ("20b8310c8116ecebc76e531866ff1974c60c6c327766af1a99ec38acd02f4f1d", "03-research/phase-1365-pointer-feedback/experiments/local.txt"),
    "03-research/phase-1364-depth-witness/checks/local.py": ("7133955f622882778fa0d9467b0bedeb0be135aabccc9b4c200b37ac6c559f23", "03-research/phase-1364-depth-witness/experiments/local.txt"),
    "03-research/phase-1363-collective-scores/checks/local.py": ("ee281ba3d32f525f66ca68ff88bc2e0a584507e83e2e4f4dc0639f9c6210b996", "03-research/phase-1363-collective-scores/experiments/local.txt"),
    "03-research/phase-1362-radial-information/checks/local.py": ("008262c23129eba667482ed366e62dcba6613c9fef78bee98e4ec9890a83dc3e", "03-research/phase-1362-radial-information/experiments/local.txt"),
    "03-research/phase-1361-shared-excitation/checks/local.py": ("93ac05e627bd0444071918d9ec41610c0c9487fa79a2ddfefd283b70cd05c296", "03-research/phase-1361-shared-excitation/experiments/local.txt"),
    "03-research/phase-1360-global-reconstruction/checks/local.py": ("d2d74db6b89284b894067ec413eb8a5877490ec65ca071379391f135c23a4189", "03-research/phase-1360-global-reconstruction/experiments/local.txt"),
    "03-research/phase-1359-magnitude-conditioning/checks/local.py": ("2dde1d528d460197fd46741b4694b4d4493c5950d0fc4ed42c796e75e3972638", "03-research/phase-1359-magnitude-conditioning/experiments/local.txt"),
    "03-research/phase-1358-sparse-reference/checks/local.py": ("7219a9303810c98f254a1d241a5083986543ff22d2eeb390656c8a9d6bec7738", "03-research/phase-1358-sparse-reference/experiments/local.txt"),
    "03-research/phase-1357-finite-access-gap/checks/local.py": ("647a6a66ebd806b440b1a31d153c58f633f938f680b43798ea7f54be99c0fad2", "03-research/phase-1357-finite-access-gap/experiments/local.txt"),
    "03-research/phase-1356-reference-access/checks/local.py": ("4d9d45704a32566417331e478848db55d06861c26b6e169d7f7f1fce0faa5f88", "03-research/phase-1356-reference-access/experiments/local.txt"),
    "03-research/phase-1355-direct-reconstruction/checks/local.py": ("6219ac2ef90da9dfcc15d660ba08ad2b75bba32235af0efe6ca6d6fea8fdf69a", "03-research/phase-1355-direct-reconstruction/experiments/local.txt"),
    "03-research/phase-1354-balanced-routing/checks/local.py": ("4ec7682e043eae28687c0fcc75f79af373119b3cee79c29f8ec5c4495fee5a87", "03-research/phase-1354-balanced-routing/experiments/local.txt"),
    "03-research/phase-1353-aperture-exchange/checks/local.py": ("689938ccded6403d6e953f9cbecfaa9386ab797c5bdefea746f7ffe99da61211", "03-research/phase-1353-aperture-exchange/experiments/local.txt"),
    "03-research/phase-1352-exchange-network/checks/local.py": ("a9964c9dd2716f7ce93092f39191d40d34a2b9f3d814cf4ae08b763ddc8d81af", "03-research/phase-1352-exchange-network/experiments/local.txt"),
    "03-research/phase-1351-collective-exchange/checks/local.py": ("6440a3b2e12cd9e201a464d2080d813a70bab93af6a846090b389b83f324c542", "03-research/phase-1351-collective-exchange/experiments/local.txt"),
    "03-research/phase-1350-exchange-resolution/checks/local.py": ("415482a70c1f74780da40243304eed18f225879284c51594e5ef9ca6ff715077", "03-research/phase-1350-exchange-resolution/experiments/local.txt"),
    "03-research/phase-1349-exchange-audit/checks/local.py": ("75495acefae9889817b6e958c39747fdb279fd30025bce56c445e35da62806da", "03-research/phase-1349-exchange-audit/experiments/local.txt"),
    "03-research/phase-1348-shared-history/checks/local.py": ("74774957a162e29713d1ec9301ebd319804441ce3d1283b3b39f51bf21bdc0fb", "03-research/phase-1348-shared-history/experiments/local.txt"),
    "03-research/phase-1347-clock-composition/checks/local.py": ("501ae64a897fae9c4e0594a31cd6c1407fe10cc6d7873dc079549bfbc2620bb8", "03-research/phase-1347-clock-composition/experiments/local.txt"),
    "03-research/phase-1346-exchange-budget/checks/local.py": ("cb63b87484418541204623aca8cec9627b25752a3a8cc88b1fca33e147d333b5", "03-research/phase-1346-exchange-budget/experiments/local.txt"),
    "03-research/phase-1345-calibration-geometry/checks/local.py": ("d3d0235b3d7e1b1404701aa7d77237171f9afd3ebaf86f58ef9d4d8cb108598d", "03-research/phase-1345-calibration-geometry/experiments/local.txt"),
    "03-research/phase-1344-pilot-threshold/checks/local.py": ("3da1e5bb44385102b903cd587e05040ef0b7aa4a053d1178b822aec00e61c62f", "03-research/phase-1344-pilot-threshold/experiments/local.txt"),
    "03-research/phase-1343-calibrated-coherence/checks/local.py": ("e7f46d43f9f6ac1d45cf0b5e6a2e3e295b2d0fc029237fd80417a2d13a26fe0b", "03-research/phase-1343-calibrated-coherence/experiments/local.txt"),
    "03-research/phase-1342-reference-order/checks/local.py": ("855718e5d70943083dd09799ae931e9c1c7f09763ac51831ebd31bb8b7c6c5c5", "03-research/phase-1342-reference-order/experiments/local.txt"),
    "03-research/phase-1341-diffusion-threshold/checks/local.py": ("504ebdb6cf14643d0e5d8177cabe61ae2ac43bd191bd9e949107ce4973c9c033", "03-research/phase-1341-diffusion-threshold/experiments/local.txt"),
    "03-research/phase-1340-fixed-strength/checks/local.py": ("ad75b766703202579f5408339c09797ff73fb850c0fcf4cbddd5ed67b28ceeef", "03-research/phase-1340-fixed-strength/experiments/local.txt"),
    "03-research/phase-1339-repulsive-lanes/checks/local.py": ("80c5a59f17418188176f93153ff25b653bf69c18377950b48d2155fb673cc438", "03-research/phase-1339-repulsive-lanes/experiments/local.txt"),
    "03-research/phase-1338-correlated-reference/checks/local.py": ("666ec8e0ef5df2b9a124c91da0f4638107bde9c617a583d38299ee4659b955b2", "03-research/phase-1338-correlated-reference/experiments/local.txt"),
    "03-research/phase-1337-correlation-frontier/checks/local.py": ("7922746ffc9406a830cb2d0d2a7b03df4f35435d2663276fa007f4b46f5df69a", "03-research/phase-1337-correlation-frontier/experiments/local.txt"),
    "03-research/phase-1336-universal-flight/checks/local.py": ("c534f342ffd67051fd96dbde891e9e1865945de1849ad955f21a2e8853c61655", "03-research/phase-1336-universal-flight/experiments/local.txt"),
    "03-research/phase-1335-joint-flight-audit/checks/local.py": ("fa7b83a11ecaaa23b35cf5431a51164c15021124e07a77e08c24896d70e972a1", "03-research/phase-1335-joint-flight-audit/experiments/local.txt"),
    "03-research/phase-1334-unlabelled-routing/checks/local.py": ("63799f07a35142864d9d50cb21340e937406166219b9d713f10d484520a6b5c5", "03-research/phase-1334-unlabelled-routing/experiments/local.txt"),
    "03-research/phase-1333-spatial-audit/checks/local.py": ("ea5231e389013c2491fff3f3695331c94312ebb280867f3964c7c55e284e70c1", "03-research/phase-1333-spatial-audit/experiments/local.txt"),
    "03-research/phase-1332-switched-readout/checks/local.py": ("b89bfd39007a85a486ad6b358ae67a8bf8994a95b940c4bca25a4dcca60d2be9", "03-research/phase-1332-switched-readout/experiments/local.txt"),
    "03-research/phase-1331-finite-barrier/checks/local.py": ("3e8109ea0fc3b28ee189debda16d21d03c95d34917f9a2216cfc9da85bf1df21", "03-research/phase-1331-finite-barrier/experiments/local.txt"),
    "03-research/phase-1330-contact-source/checks/local.py": ("0d5d76359b5884b038bee97e987ec4a63fe83d31f6308db0d691f4806ac74c0d", "03-research/phase-1330-contact-source/experiments/local.txt"),
    "03-research/phase-1329-joint-energy/checks/local.py": ("ecf8f687dfeab6f95c85ed9c5624961a4e8da9cb245e0175a0bf2118a88d5460", "03-research/phase-1329-joint-energy/experiments/local.txt"),
    "03-research/phase-1328-spatial-energy/checks/local.py": ("152844b6716b307475be53182d5d64e8f142690210e9c6a5995125625e5a7a60", "03-research/phase-1328-spatial-energy/experiments/local.txt"),
    "03-research/phase-1327-continuum-comparison/checks/local.py": ("969fd5aa2563ff4e46dbbe20b503ee421efedef04c5ef928bade7e035a14e32b", "03-research/phase-1327-continuum-comparison/experiments/local.txt"),
    "03-research/phase-1326-commutant-comparison/checks/local.py": ("a73531bf9b0e36a90e08d56d534b6514d8cd057c4dea2584afe7bccb68c938c4", "03-research/phase-1326-commutant-comparison/experiments/local.txt"),
    "03-research/phase-1325-operator-score/checks/local.py": ("e23b74cb1f647e83e867d9f353738ad587a1bbb7ec1eb3926e80542367362e46", "03-research/phase-1325-operator-score/experiments/local.txt"),
    "03-research/phase-1324-route-twirl/checks/local.py": ("166901a87904dceb26248244aab68056a7abf4e4519ddc859965b7f503c1b040", "03-research/phase-1324-route-twirl/experiments/local.txt"),
    "03-research/phase-1323-neighbor-encoder/checks/local.py": ("ae797425a9028c6256625311a121f7e3abbd61a27787863c6969d5294e35416d", "03-research/phase-1323-neighbor-encoder/experiments/local.txt"),
    "03-research/phase-1322-encoder-budget/checks/local.py": ("ca557c278544c69d2f33a14f5286922cf1d6afa2a0f65e1590187d5b82b9689c", "03-research/phase-1322-encoder-budget/experiments/local.txt"),
    "03-research/phase-1321-source-twirl/checks/local.py": ("904ff5d688dc7c1fed4b84c63225ac3a91a2840ddb46333108126841ea803e85", "03-research/phase-1321-source-twirl/experiments/local.txt"),
    "03-research/phase-1320-collective-tails/checks/local.py": ("af9b9db9ff73d899700e8f248f38969502cd616d8c1474af02af26c474531b00", "03-research/phase-1320-collective-tails/experiments/local.txt"),
    "03-research/phase-1319-phase-prediction/checks/local.py": ("54f5c72b7bdab2108ca1fa2abd3912360db7fc82af732210f0fb1be6c5c7f8fd", "03-research/phase-1319-phase-prediction/experiments/local.txt"),
    "03-research/phase-1318-uniform-passive-gap/checks/local.py": ("c63532f529679861101c02d61a7952c4f0066fa98b9a3aa6f1c887f78cfd122a", "03-research/phase-1318-uniform-passive-gap/experiments/local.txt"),
    "03-research/phase-1317-ancillary-obstruction/checks/local.py": ("e1424b2258996659449152f52d9203eae0bdb6d920bbf7ef307fb410b19bc851", "03-research/phase-1317-ancillary-obstruction/experiments/local.txt"),
    "03-research/phase-1316-passive-attainment/checks/local.py": ("51de845e31d98211ceaaf0d17629edf1b528310a0e0ad3c27b7e1b077da570b8", "03-research/phase-1316-passive-attainment/experiments/local.txt"),
    "03-research/phase-1315-coherent-information/checks/local.py": ("f744353715a9f38a4c838fc7a35f88b6635c0aa024f3b95ee834fbf2a14fdb0c", "03-research/phase-1315-coherent-information/experiments/local.txt"),
    "03-research/phase-1314-persistent-dephasing/checks/local.py": ("0a8d1c603b7fd04cbcac391260612103a5fc8bed5542098bf5f7e2840d6542f6", "03-research/phase-1314-persistent-dephasing/experiments/local.txt"),
    "03-research/phase-1313-memory-cuts/checks/local.py": ("7356d28fd7525b4f82246924601b6c3d72c8e2111b4475bea1e55516185a7a70", "03-research/phase-1313-memory-cuts/experiments/local.txt"),
    "03-research/phase-1312-matched-admission/checks/local.py": ("30f86f327ee832c329309841fcdab9e1538c3cdcdba756eb1e449cb5f443ced8", "03-research/phase-1312-matched-admission/experiments/local.txt"),
    "03-research/phase-1311-serial-emitter/checks/local.py": ("853b481779cf83b7239f3b3cfc6c1a92f59a68f568e8a7eb9050206d2fabd22b", "03-research/phase-1311-serial-emitter/experiments/local.txt"),
    "03-research/phase-1310-shared-rails/checks/local.py": ("af234046f0621d4cd05873e7385bf685c37327607ebdbe12b11e0784ec59a69c", "03-research/phase-1310-shared-rails/experiments/local.txt"),
    "03-research/phase-1309-finite-band-clock/checks/local.py": ("68277b57d0e6924fb33f652694305f2fcb7b99b906fa403d813511f14b2f30f7", "03-research/phase-1309-finite-band-clock/experiments/local.txt"),
    "03-research/phase-1308-colored-capture/checks/local.py": ("1b9abdf210afdbb62883ac55ef92bb15882a1ae93602741302b92f458e7c1333", "03-research/phase-1308-colored-capture/experiments/local.txt"),
    "03-research/phase-1307-boundary-noise/checks/local.py": ("608ea94c7a6532b8a36fa3f1f4b4c8de3811394ada6a77a8805a1818f0366912", "03-research/phase-1307-boundary-noise/experiments/local.txt"),
    "03-research/phase-1306-randomized-swap-echo/checks/local.py": ("f2e1d80efc48f3931c04db9e5d7139c8b6cf29a85e6dd90d842f4d68471f124b", "03-research/phase-1306-randomized-swap-echo/experiments/local.txt"),
    "03-research/phase-1305-parity-echo/checks/local.py": ("979d8fb9bee31c650fd42c996734084ddf195f4a9a782cc8c1e5d5765f778d41", "03-research/phase-1305-parity-echo/experiments/local.txt"),
    "03-research/phase-1304-clocked-parity/checks/local.py": ("7972a93561387fd0facd6bc7086618b851bf7e7a456deb290b6e8d481c1c8779", "03-research/phase-1304-clocked-parity/experiments/local.txt"),
    "03-research/phase-1303-drifting-phase-risk/checks/local.py": ("97b791dc9457e5bbc9ec50e905baba6aec8823efecf7f27cdeb5986649bf13c5", "03-research/phase-1303-drifting-phase-risk/experiments/local.txt"),
    "03-research/phase-1302-adaptive-phase-risk/checks/local.py": ("f7e642fedef8240ffdb06db4b61553c154a611bd3fb753b7b150d39e4f11e7a7", "03-research/phase-1302-adaptive-phase-risk/experiments/local.txt"),
    "03-research/phase-1301-calibrated-phase-risk/checks/local.py": ("ba3f3840cb29d32eeef6480e091ec4df92e4d921f2971e474398d942dfa4b097", "03-research/phase-1301-calibrated-phase-risk/experiments/local.txt"),
    "03-research/phase-1300-shared-phase-information/checks/local.py": ("680d28fff47e44cb1de779123c85621277b37efc05310eac2bdb2acb772854f5", "03-research/phase-1300-shared-phase-information/experiments/local.txt"),
    "03-research/phase-1299-fourier-multiport/checks/local.py": ("134b7bcb287ef2c85baf6edc83f7978bb526e5d330e25443b1b2d71b1e4645f2", "03-research/phase-1299-fourier-multiport/experiments/local.txt"),
    "03-research/phase-1298-assisted-coherence/checks/local.py": ("a02f1c8fdf3ed506b6d5a8074ae19fb1d3e48eb4346ba1af1376d2a1b6009f22", "03-research/phase-1298-assisted-coherence/experiments/local.txt"),
    "03-research/phase-1297-upstream-audit/checks/local.py": ("bae6e32252c562d2fb4e557a283d334a446e8ee041ff90a2f20c368fa2595a92", "03-research/phase-1297-upstream-audit/experiments/local.txt"),
    "03-research/phase-1296-pointer-audit/checks/local.py": ("741525390e02a28465c06498dc501bea5848713277b29465c532f960848fdfd0", "03-research/phase-1296-pointer-audit/experiments/local.txt"),
    "03-research/phase-1295-charge-pointer/checks/local.py": ("55569c8c0eb501c4f6cbfc5e2840f42e2ba96634fc3c6e103c2a226727bd5138", "03-research/phase-1295-charge-pointer/experiments/local.txt"),
    "03-research/phase-1294-private-routing/checks/local.py": ("288ba51c923a54a670332e3437bad3132095d1533811dbb6d1a8eb8d81567156", "03-research/phase-1294-private-routing/experiments/local.txt"),
    "03-research/phase-1293-sequence-monitor/checks/local.py": ("4c003a4f145d463714787bc46fb35fa455df6e4da74695479a269d1cc92e9d0e", "03-research/phase-1293-sequence-monitor/experiments/local.txt"),
    "03-research/phase-1292-monitored-storage/checks/local.py": ("5422fd1a48775b9a884126880e634ede7afce3dd1f64afd7d87dc658ff55aca4", "03-research/phase-1292-monitored-storage/experiments/local.txt"),
    "03-research/phase-1291-private-phase-cascade/checks/local.py": ("61f74750e1ebe749d8f7ce0b208c116f2f498fb67c55461a04c269fd3e081a5d", "03-research/phase-1291-private-phase-cascade/experiments/local.txt"),
    "03-research/phase-1290-drift-coherence/checks/local.py": ("0c808bd6d959b918d7481d6225c5584417fef357a714814cfc3bbde2ecfe280d", "03-research/phase-1290-drift-coherence/experiments/local.txt"),
    "03-research/phase-1289-slater-calibration/checks/local.py": ("6ade51f9ef03eeef275146bf8e7f395fdc76c595af95f906abf01d6eb1265408", "03-research/phase-1289-slater-calibration/experiments/local.txt"),
    "03-research/phase-1288-detuning-cost/checks/local.py": ("37fb4b54cb4d11993b4d3acfcdc3f0d27ee47b432f6e51e7d21fa0167d699e3e", "03-research/phase-1288-detuning-cost/experiments/local.txt"),
    "03-research/phase-1287-fixed-source-criterion/checks/local.py": ("749f0c04f0ac150907fcc9f0a659277e7ddf2003d11279d2cd16cb6a027e2647", "03-research/phase-1287-fixed-source-criterion/experiments/local.txt"),
    "03-research/phase-1286-full-slew-frontier/checks/local.py": ("5222742a24e481a7b60e02524d00929142977069a3ae0c59278315130f6c478e", "03-research/phase-1286-full-slew-frontier/experiments/local.txt"),
    "03-research/phase-1285-random-mask-transfer/checks/local.py": ("f0466c299fc23203c5d48db7752e7d06ea84b7599cc37da73425ae5bae089d41", "03-research/phase-1285-random-mask-transfer/experiments/local.txt"),
    "03-research/phase-1284-aperture-transfer/checks/local.py": ("be0cb6c4ccdec3a1908aaf49998f8020291e4b13f0690ab6acada08afbcc418d", "03-research/phase-1284-aperture-transfer/experiments/local.txt"),
    "03-research/phase-1283-local-copy-interference/checks/local.py": ("57c2583a0b070e089d97fa4cd063b6f4383bedf843ea4eb18c3aa333aff9e947", "03-research/phase-1283-local-copy-interference/experiments/local.txt"),
    "03-research/phase-1282-harmonic-connectivity/checks/graph.py": ("f86045ae09cdc8d2ce0f8ccc525aa71d5b1ac5d707fde3a8e996fd5510211f1d", "03-research/phase-1282-harmonic-connectivity/experiments/graph.txt"),
    "03-research/phase-1281-operational-source-rigidity/checks/alignment.py": ("5fb52501b213b7669587417b14e291a5ac34a0fbe8af53791f89904d7650c83c", "03-research/phase-1281-operational-source-rigidity/experiments/alignment.txt"),
    "03-research/phase-1280-robust-source-span/checks/span.py": ("9e9ef38cc456f8ec4e6e7ee9fe7447622535da0b83a7f90519ac79fe816a117b", "03-research/phase-1280-robust-source-span/experiments/span.txt"),
    "03-research/phase-1279-common-finite-standard/checks/source.py": ("bc13bf971a71177556cee44504d920dfd1e218db60ab102e1f5bf9057fd18e10", "03-research/phase-1279-common-finite-standard/experiments/source.txt"),
    "03-research/phase-1278-local-reference-preparation/checks/preparation.py": ("e5219faa3ed620c6b875e2286c4321e31fb3452635e6456d63f651e4a583d9b6", "03-research/phase-1278-local-reference-preparation/experiments/preparation.txt"),
    "03-research/phase-1277-matched-reference-separation/checks/match.py": ("f90041a18189c6d3cb5b058020a0df4ba235142dd7ecb421b121bab4adc8bc84", "03-research/phase-1277-matched-reference-separation/experiments/match.txt"),
    "03-research/phase-1276-gaussian-phase-frontier/checks/project.py": ("c2dfceee9b8b43bf0586a7ec8477f5f1d71bde822814a61cb4759400ed0bd6c6", "03-research/phase-1276-gaussian-phase-frontier/experiments/project.txt"),
    "03-research/phase-1275-charge-dual-certificates/checks/dual.py": ("58718e7a30d0d4fb47c6f911e4df02956b2b86b1cfbeb77553c78aae8b2e537e", "03-research/phase-1275-charge-dual-certificates/experiments/dual.txt"),
    "03-research/phase-1274-general-charge-frontier/checks/frontier.py": ("5c13d8340857cd0248d7b8f0557dafeda5c312705f41cb6b38780d4d2473732d", "03-research/phase-1274-general-charge-frontier/experiments/frontier.txt"),
    "03-research/phase-1273-nonlinear-charge-response/checks/tilt.py": ("977e46bc7e7b04e8af1c59ba95ee4ce047d049a662f38492bac542617025be5a", "03-research/phase-1273-nonlinear-charge-response/experiments/tilt.txt"),
    "03-research/phase-1272-stopped-phase-cost/checks/stopping.py": ("f43f708f73115842d4e2ad12fc36cd5372b5162b62602b19bfbf56548d978c77", "03-research/phase-1272-stopped-phase-cost/experiments/stopping.txt"),
    "03-research/phase-1271-stopped-charge-frontier/checks/stopped.py": ("03786cba21540670f654f145098fa4478177e6d0273188b0ab962b357f4044d8", "03-research/phase-1271-stopped-charge-frontier/experiments/stopped.txt"),
    "03-research/phase-1270-meter-escape/checks/escape.py": ("8e414aa1b87b5d0799e22915b16e3f795b5acff58a95cf9b20cf44fd79483844", "03-research/phase-1270-meter-escape/experiments/escape.txt"),
    "03-research/phase-1269-recycled-phase-meter/checks/meter.py": ("9a441f2f44b8a186242f846a594b6239c148c9348584f7ad48eea329c781e1b9", "03-research/phase-1269-recycled-phase-meter/experiments/meter.txt"),
    "03-research/phase-1268-composable-block-phase/checks/blocks.py": ("5cb50da1f9885eaa30fdf5341a12a1763bc5b7d6dd15e81e4cf32b82036ef26b", "03-research/phase-1268-composable-block-phase/experiments/blocks.txt"),
    "03-research/phase-1267-fractional-cut-recovery/checks/cut.py": ("10c12b761e4c21802b2d61e20690a8f944475538b06f6df565d0463112817390", "03-research/phase-1267-fractional-cut-recovery/experiments/cut.txt"),
    "03-research/phase-1266-dynamic-gram-rigidity/checks/rigidity.py": ("686145e950603c9db770d9f3213b8131ae5b7a9e2c697f9f599042b1e827192f", "03-research/phase-1266-dynamic-gram-rigidity/experiments/rigidity.txt"),
    "03-research/phase-1265-prefix-rank-obstruction/checks/rank.py": ("21ac4ece208ec615048d4b1f73bb3617d59edf7c03fc424d1740de5fb1ae7755", "03-research/phase-1265-prefix-rank-obstruction/experiments/rank.txt"),
    "03-research/phase-1264-finite-stream-controls/checks/finite.py": ("65ac98f7d66b77a6b8e598198817f5bb9f9fde1733c6b5daafb920dda486a77d", "03-research/phase-1264-finite-stream-controls/experiments/finite.txt"),
    "03-research/phase-1263-centered-phase-routing/checks/center.py": ("40f65c3001577652bcb608df56440824f75a6ec579c7794c7e64fc21a87ba009", "03-research/phase-1263-centered-phase-routing/experiments/center.txt"),
    "03-research/phase-1262-neutral-block-routing/checks/routing.py": ("31d2dc8214faac026caf27a1d553a569fd96190bba8bb46724395c343cd25b43", "03-research/phase-1262-neutral-block-routing/experiments/routing.txt"),
    "03-research/phase-1261-prefix-translation/checks/prefix.py": ("48f1b8a244da64b141c325496a3fc43611a983fe96fd954bbbd548981f343918", "03-research/phase-1261-prefix-translation/experiments/prefix.txt"),
    "03-research/phase-1260-flat-reset-converse/checks/flat.py": ("e30682bf4f47eadfed55110b3e66adcb586fca0654631afe17270c8185bb1c7e", "03-research/phase-1260-flat-reset-converse/experiments/flat.txt"),
    "03-research/phase-1259-adaptive-reset-leakage/checks/feedback.py": ("4a9357b05fd1c3f7aaa596412dc4286afbd8301e0f5dc7247bf1f376298e2b55", "03-research/phase-1259-adaptive-reset-leakage/experiments/feedback.txt"),
    "03-research/phase-1258-reset-width-converse/checks/reset.py": ("2bc1917ae6852b14f76aa3f9e8cb9a557505e0bc35ed807da37e0c96f75e8867", "03-research/phase-1258-reset-width-converse/experiments/reset.txt"),
    "03-research/phase-1257-single-ladder-efficiency/checks/ladder.py": ("d49f852929a45edf0cd513cf207f6f6ffef76caed8d93a0396b462a2c98605a0", "03-research/phase-1257-single-ladder-efficiency/experiments/ladder.txt"),
    "03-research/phase-1256-cumulative-charge-stream/checks/strips.py": ("c3581ee9d5e20691e93f0b49d4c342c575b4bb57bdcfa5015caecb8e3c27885e", "03-research/phase-1256-cumulative-charge-stream/experiments/strips.txt"),
    "03-research/phase-1255-timing-width-dichotomy/checks/blocks.py": ("d969913284e6f18c9aceaf51552ae644b785085a704516fe9245e223a2b1fc2e", "03-research/phase-1255-timing-width-dichotomy/experiments/blocks.txt"),
    "03-research/phase-1254-stationary-stream/checks/stationary.py": ("c05f0c9b47e00dff0244574084efacd05864c2a868f92232a9603c001501ccfc", "03-research/phase-1254-stationary-stream/experiments/stationary.txt"),
    "03-research/phase-1253-suffix-information/checks/suffix.py": ("c8548f462184a70078c71a52411adee199954d5b5f14e16d5ba4d9acb982616d", "03-research/phase-1253-suffix-information/experiments/suffix.txt"),
    "03-research/phase-1252-single-qubit-cut/checks/qubit.py": ("46a3c3fc2cd6c9bd61ae81daf75ec7e3bf535ea5812a5684cd73fa9656f1ec38", "03-research/phase-1252-single-qubit-cut/experiments/qubit.txt"),
    "03-research/phase-1251-charge-window-risk/checks/window.py": ("6b614f790efc3ee6a194e42c3e269f0b4bb8440463b446b05fb5dd4b0452ed8b", "03-research/phase-1251-charge-window-risk/experiments/window.txt"),
    "03-research/phase-1250-last-probe-span/checks/span.py": ("a88d22e5a7a4d302c1e10bd390370d5f3538629aeed0c588955e89e8776a4cee", "03-research/phase-1250-last-probe-span/experiments/span.txt"),
    "03-research/phase-1249-terminal-observable/checks/terminal.py": ("261bca6badb54d4a0c8508a63daced1c82d4a394dfd0cd9da8eb378c45563690", "03-research/phase-1249-terminal-observable/experiments/terminal.txt"),
    "03-research/phase-1248-charge-capped-recovery/checks/cap.py": ("d19f64d3ec1dd5bd7dfe66e15e7ac0684aedf3d4d84f5ba3fbed8388312c2933", "03-research/phase-1248-charge-capped-recovery/experiments/cap.txt"),
    "03-research/phase-1247-differential-storage/checks/storage.py": ("0fb148f07f543b4f22dc8d1526f8da06035e518f6aeda1d715bb19fe8814d5c5", "03-research/phase-1247-differential-storage/experiments/storage.txt"),
    "03-research/phase-1246-reference-timing/checks/timing.py": ("4ef3418bbf4b178ead23470d5a55f0250b040aa7f0d21c5c86e9dff28d8fdd00", "03-research/phase-1246-reference-timing/experiments/timing.txt"),
    "03-research/phase-1245-storage-diffusion-law/checks/bound.py": ("17d74757134ac0a1c2a986d5ba7b66ee4f9ef6d4d47f4adc9c6191afb8fa659a", "03-research/phase-1245-storage-diffusion-law/experiments/bound.txt"),
    "03-research/phase-1244-recycled-stream/checks/recycle.py": ("7270751d08b565164bb16875ef3df4068abfd7b5371fb0048360af06e41f4dfd", "03-research/phase-1244-recycled-stream/experiments/recycle.txt"),
    "03-research/phase-1243-diffusing-stream/checks/diffusion.py": ("ea19430fc31a87a48ec4a7d8d49685538aeb5ae2d1f24dc3e9c7615060e77075", "03-research/phase-1243-diffusing-stream/experiments/diffusion.txt"),
    "03-research/phase-1242-streaming-reference/checks/stream.py": ("9f319dbe848d9f8b5b3124f62e46b79db3dc001665af037f91b1c148e397485b", "03-research/phase-1242-streaming-reference/experiments/stream.txt"),
    "03-research/phase-1241-shared-reference-risk/checks/threshold.py": ("1b8997f3c541ec31bd48656f7d5549a37bbdf3091dde5d43e4eece1367563c85", "03-research/phase-1241-shared-reference-risk/experiments/threshold.txt"),
    "03-research/phase-1240-direct-phase-control/checks/risk.py": ("56521b06f273884a75eebbbe1fe362bb02e6002d8de842bb6df9286923d6a3e9", "03-research/phase-1240-direct-phase-control/experiments/risk.txt"),
    "03-research/phase-1239-loss-fisher-crossover/checks/loss.py": ("814921cd1efc3cbd356c748f2d4464e55a4512dea66303d0ee7efe634baf661d", "03-research/phase-1239-loss-fisher-crossover/experiments/loss.txt"),
    "03-research/phase-1238-matched-fisher-gap/checks/gap.py": ("2bd2a6ca02ceb25888ba6d752cd92fd19e5c189765fda32a1e8db7cc17e83644", "03-research/phase-1238-matched-fisher-gap/experiments/gap.txt"),
    "03-research/phase-1237-pentagon-fisher-ceiling/checks/fringes.py": ("e571158c2656aacd52c9c55744e7f136ac749602af4a5499d077a255547259be", "03-research/phase-1237-pentagon-fisher-ceiling/experiments/fringes.txt"),
    "03-research/phase-1236-charge-priced-pilots/checks/charge.py": ("d04d6b4d2225bf34fdd9b35542ff6a72da272c06422ed9ad48a99fcfde2489cd", "03-research/phase-1236-charge-priced-pilots/experiments/charge.txt"),
    "03-research/phase-1233-causal-pilot-frontier/checks/cone.py": ("20913c2806f109ed1deadabee7ce1b8a85c754296d29a38e8f60af421e3d211d", "03-research/phase-1233-causal-pilot-frontier/experiments/cone.txt"),
    "03-research/phase-1232-majorana-pilot-bound/checks/majorana.py": ("034dfdf6ae48eb3035a5631dfe7784d77e683209371fbbddb3459f2b2e33a1be", "03-research/phase-1232-majorana-pilot-bound/experiments/majorana.txt"),
    "03-research/phase-1231-open-router-calibration/checks/open.py": ("7e1f3de68ce1c5a51ebcd63b5e67228051eccdd7e496e413477ff9a2b6a6a9d6", "03-research/phase-1231-open-router-calibration/experiments/open.txt"),
    "03-research/phase-1230-coherent-router-drift/checks/drift.py": ("b96283ee33e5a9d6f426b536ed28c414dddfef4f97b4802ed6ae7978b9e58d8e", "03-research/phase-1230-coherent-router-drift/experiments/drift.txt"),
    "03-research/phase-1229-paid-private-router/checks/router.py": ("532561d83df76447fd67b800b6306e816ae20cb5a4e05f104e1032a47cabe459", "03-research/phase-1229-paid-private-router/experiments/router.txt"),
    "03-research/phase-1228-untrusted-memory-readout/checks/overlap.py": ("e56e0fff2969102bb8e7397dce32b5855ee05460fc2b74bfa394b7a1ac08d7b8", "03-research/phase-1228-untrusted-memory-readout/experiments/overlap.txt"),
    "03-research/phase-1226-axis-privacy-frontier/checks/privacy.py": ("a1670e65a9821062b2bc2475a656d652f8588055b033cf245e02138a0152bbac", "03-research/phase-1226-axis-privacy-frontier/experiments/privacy.txt"),
    "03-research/phase-1225-optimal-pentagon-witness/checks/margin.py": ("d72ca0a041590a9c7085ff54e2b9f916d9a977937a99c04de655a04eb232ae27", "03-research/phase-1225-optimal-pentagon-witness/experiments/margin.txt"),
    "03-research/phase-1224-sharp-distance-frontier/checks/frontier.py": ("a58d1d0273858c104b602a6d20debac2e4bfb220b52988246516f4ed4b19af2e", "03-research/phase-1224-sharp-distance-frontier/experiments/frontier.txt"),
    "03-research/phase-1223-late-probe-encoding/checks/late.py": ("559090541005890078370684c8446493bd196404884e61d3be388801794a28e1", "03-research/phase-1223-late-probe-encoding/experiments/late.txt"),
    "03-research/phase-1222-occupied-port-twirl/checks/ports.py": ("b9945bcd3cb9777e809ebef41dca699332592f5a8cf274a4646481bc411e0687", "03-research/phase-1222-occupied-port-twirl/experiments/ports.txt"),
    "03-research/phase-1221-fluctuating-pentagon/checks/charge.py": ("aee1d2be8629b501952222c09fa139a787ae60279d56b48d79e008adcdb36f3a", "03-research/phase-1221-fluctuating-pentagon/experiments/charge.txt"),
    "03-research/phase-1220-pentagon-loss-audit/checks/audit.py": ("d0c4ea867014a66eb8c89469566bd487fbd7725234a0b7e5d692aa1233716e07", "03-research/phase-1220-pentagon-loss-audit/experiments/audit.txt"),
    "03-research/phase-1219-pentagon-phase-transfer/checks/pentagon.py": ("542ffd41cec05368eb53db4e46f278b7bd36c31d0eaaaf78968bd272f9f69efb", "03-research/phase-1219-pentagon-phase-transfer/experiments/pentagon.txt"),
    "03-research/phase-1201-adaptive-information-ceiling/checks/ceiling.py": ("c2393df39c74c736b23f126bf609a537fad92f6168211ccb3a1460253d303085", "03-research/phase-1201-adaptive-information-ceiling/experiments/ceiling.txt"),
    "03-research/phase-1200-adaptive-calibration-separation/checks/stop.py": ("ac8cc9885f232e839fb026261355e30e59ee1a15646520a3dd35ff63b61ef6c8", "03-research/phase-1200-adaptive-calibration-separation/experiments/stop.txt"),
    "03-research/phase-1199-nonlinear-reference-correction/checks/nonlinear.py": ("9d07918f46cc9a435f6a6042b3641cf1d293d8b6b6582b1ca798ed301d2c34e7", "03-research/phase-1199-nonlinear-reference-correction/experiments/nonlinear.txt"),
    "03-research/phase-1198-critical-pilot-threshold/checks/threshold.py": ("7fb11c21ef41fb87f55b2daeaf7567ca2a92971b0be234f8a8dbfb53d76afc41", "03-research/phase-1198-critical-pilot-threshold/experiments/threshold.txt"),
    "03-research/phase-1197-contrast-hull-law/checks/hull.py": ("eaec49c2a93cf6ae247f8a3c8f33269d12f494237efe840ca72e58d999d409e6", "03-research/phase-1197-contrast-hull-law/experiments/hull.txt"),
    "03-research/phase-1196-causal-arc-optimum/checks/arc.py": ("c26011f220a90146d6d4537d9ad2763545e6ac0cfb7c578747ed883d785a5ada", "03-research/phase-1196-causal-arc-optimum/experiments/arc.txt"),
    "03-research/phase-1195-paired-reference-normalization/checks/pairs.py": ("e8e567edeb4ff67d3381f785182e356b63047f4c5fb2aa9a5809897a9843bf22", "03-research/phase-1195-paired-reference-normalization/experiments/pairs.txt"),
    "03-research/phase-1194-adaptive-reference-law/checks/phase.py": ("bb9e5449dbf7622ef07f4aa604722a999c3a70508b115a8f2eb388d6840fbb7e", "03-research/phase-1194-adaptive-reference-law/experiments/phase.txt"),
    "03-research/phase-1193-early-prefix-reversal/checks/prefix.py": ("0f309782484ebdf783f245e1bd79dd8a53b4ac6fc609a04588c05a089093a616", "03-research/phase-1193-early-prefix-reversal/experiments/prefix.txt"),
    "03-research/phase-1192-late-basis-bandwidth/checks/link.py": ("c26bf5085516978b5030241035b1e67d7f023d6e0a69889d6f587749caea3bb7", "03-research/phase-1192-late-basis-bandwidth/experiments/link.txt"),
    "03-research/phase-1191-full-source-memory-gap/checks/source.py": ("59fde652d4a6c27107ae2218dd4bc9f08a677ab0f9395b544b4bc7284b051e37", "03-research/phase-1191-full-source-memory-gap/experiments/source.txt"),
    "03-research/phase-1190-capture-channel-twirl/checks/channel.py": ("972782bdff1a68bbbebc5e97c8aa4f9b8eb3b7cdf2046237a7a376412727da16", "03-research/phase-1190-capture-channel-twirl/experiments/channel.txt"),
    "03-research/phase-1189-randomized-bank-controls/checks/mix.py": ("791250899e54738aad5efa8eb8624947855481f1748a09d5045351a9eafcd911", "03-research/phase-1189-randomized-bank-controls/experiments/mix.txt"),
    "03-research/phase-1188-six-mode-control-budget/checks/control.py": ("9ee1075567d2fc7b488f81bdeeddbfdb29a230d2c30140a4e71c680c109485de", "03-research/phase-1188-six-mode-control-budget/experiments/control.txt"),
    "03-research/phase-1187-interleaved-phase-reference/checks/drift.py": ("c194e50dc62cf77632d991693112e2ad3b8b3ea35422f732112140497bd8c24c", "03-research/phase-1187-interleaved-phase-reference/experiments/drift.txt"),
    "03-research/phase-1186-advance-information-law/checks/leak.py": ("a073ed5586768b3be76a78294f173b8b83763d6d159dada69efe020a8528629d", "03-research/phase-1186-advance-information-law/experiments/leak.txt"),
    "03-research/phase-1185-late-weyl-record/checks/weyl.py": ("fe12b356788dbf66a2565da022e551e4aa2bdf1eed2895d5be57d4edddca9bb7", "03-research/phase-1185-late-weyl-record/experiments/weyl.txt"),
    "03-research/phase-1184-block-collision-deficit/checks/blocks.py": ("6837688cddee7a051c983951193db2a2d624488a904bfc94d3da74b1ce7cc52d", "03-research/phase-1184-block-collision-deficit/experiments/blocks.txt"),
    "03-research/phase-1183-hole-exposure-bound/checks/holes.py": ("b0d2d71bb3fc7b2f38c8c640e9e202ca5ba0da07276b22cc3ad82017d84a91d9", "03-research/phase-1183-hole-exposure-bound/experiments/holes.txt"),
    "03-research/phase-1182-balanced-aperture-risk/checks/balanced.py": ("ca36e5b169a136089f0973e3b4368cfe737f6d7fe6b0be4992e2d350a91a0f9d", "03-research/phase-1182-balanced-aperture-risk/experiments/balanced.txt"),
    "03-research/phase-1181-fixed-array-risk/checks/risk.py": ("d7216cc38185245d8354a3e1e896f32b7f8a98de812eb86e667e6244fc477d72", "03-research/phase-1181-fixed-array-risk/experiments/risk.txt"),
    "03-research/phase-1180-radial-dual-barrier/checks/radial.py": ("8bda0f2f0cdadb2c512a3f086fba37fdee17b0bff39fe15294ff8a277e184646", "03-research/phase-1180-radial-dual-barrier/experiments/radial.txt"),
    "03-research/phase-1179-critical-annulus/checks/annulus.py": ("a35653df4202312b3155d2f08d0370e8e3ffa6327a31292f8853864b7e9f10c5", "03-research/phase-1179-critical-annulus/experiments/annulus.txt"),
    "03-research/phase-1178-recycled-orientation/checks/reuse.py": ("02f9570a91b0169f99557383990f2515140326ca3d35d631bb023e5ee0c5e9ba", "03-research/phase-1178-recycled-orientation/experiments/reuse.txt"),
    "03-research/phase-1177-simultaneous-wide-limit/checks/wide.py": ("d6d505edbdd9ec7489b4d0c9bf107e337b0e84233b9a508d7cad8ab318fbe6e0", "03-research/phase-1177-simultaneous-wide-limit/experiments/wide.txt"),
    "03-research/phase-1176-joint-oracle-risk/checks/oracle.py": ("56254971e351663a7174b9a98eb4dacdde10a0f6c0e464f73d2a8711c7cbaee7", "03-research/phase-1176-joint-oracle-risk/experiments/oracle.txt"),
    "03-research/phase-1175-finite-shot-curvature/checks/finite.py": ("28779954374694cb3c14611522fd2ddc9d8d088af58057a88314e60e59cb0780", "03-research/phase-1175-finite-shot-curvature/experiments/finite.txt"),
    "03-research/phase-1174-sharp-visibility-coefficient/checks/match.py": ("bc33992cbf1521f78ed686132802ef1cee962d9903ed0a753e8a0f9f557fc92f", "03-research/phase-1174-sharp-visibility-coefficient/experiments/match.txt"),
    "03-research/phase-1173-unit-visibility-rate/checks/rate.py": ("61174e08664a0da7473e6260f877c925eab5e5cb1365b96364d27dbd46538120", "03-research/phase-1173-unit-visibility-rate/experiments/rate.txt"),
    "03-research/phase-1172-balanced-pilot-certificate/checks/balance.py": ("93d4feba551d2ac91b33792315a52926358bd680003d9b550ba84a9d3ff1ad93", "03-research/phase-1172-balanced-pilot-certificate/experiments/balance.txt"),
    "03-research/phase-1171-disk-design-constant/checks/design.py": ("cef3abeb3c76d6c1342a0c1ca1a6815cd6640a083b58ed4d5c793ca0f89853b0", "03-research/phase-1171-disk-design-constant/experiments/design.txt"),
    "03-research/phase-1170-mixed-row-nuisance-gap/checks/slope.py": ("f277c7c06b692b927d61dc6d519b8eccf3779cd195efed57e323df7967000a42", "03-research/phase-1170-mixed-row-nuisance-gap/experiments/slope.txt"),
    "03-research/phase-1169-radial-nuisance-law/checks/radial.py": ("c9dd9c7fa82cd839c2a14b45f79a2978a58796bad07815479d2222de94688821", "03-research/phase-1169-radial-nuisance-law/experiments/radial.txt"),
    "03-research/phase-1168-internal-visibility-pilot/checks/pilot.py": ("86779b09a5a1c73a41ed71a424b0d5ae0c28e2fb1ef321fc49df77c9875e4ca2", "03-research/phase-1168-internal-visibility-pilot/experiments/pilot.txt"),
    "03-research/phase-1167-full-dephasing-law/checks/curve.py": ("a694f7f625e60c7cbe942e20fac4dd02e525a355d6fcc3f8615b26acf4b73e86", "03-research/phase-1167-full-dephasing-law/experiments/curve.txt"),
    "03-research/phase-1166-dephased-optimal-allocation/checks/allocation.py": ("9d6addbd144884227fa5a25fb8390f1d61d39460bb10826c1b572c1f3ca1805e", "03-research/phase-1166-dephased-optimal-allocation/experiments/allocation.txt"),
    "03-research/phase-1165-slater-variance-latency/checks/variance.py": ("f524f3ae50bdae8687dd2199daf2eeef748724e3bd3e65accbdc4c52219e0fa4", "03-research/phase-1165-slater-variance-latency/experiments/variance.txt"),
    "03-research/phase-1164-fixed-array-fisher-gap/checks/gap.py": ("3bc33b0632addff3a9be4891f565855fe78ffbd35417c4eaf41ab93ade90cb91", "03-research/phase-1164-fixed-array-fisher-gap/experiments/gap.txt"),
    "03-research/phase-1163-message-basis-law/checks/law.py": ("14a0726dc9fddb6923bd6a76c1eba36e56c419dad3860852b0438830230e5b23", "03-research/phase-1163-message-basis-law/experiments/law.txt"),
    "03-research/phase-1162-one-way-disk-optimum/checks/oneway.py": ("d4fcf6068f25616392feacbd0a1c9e0418a744b869dfc18131a76f9b1ff19f1a", "03-research/phase-1162-one-way-disk-optimum/experiments/oneway.txt"),
    "03-research/phase-1161-crossed-passive-disk/checks/cross.py": ("3f2005c541632cbc20f501a4b9a07fd32582de8ac14736d177b7a9afc3939eb5", "03-research/phase-1161-crossed-passive-disk/experiments/cross.txt"),
    "03-research/phase-1160-traceless-disk-source/checks/strong.py": ("5106d172f80e563802d9c63214e1e479e3f93406bcd46459f1875ad38d884cf4", "03-research/phase-1160-traceless-disk-source/experiments/strong.txt"),
    "03-research/phase-1159-disk-shot-ceiling/checks/ceiling.py": ("dbe9a32fa3ad3f656064dadda5943dbebe44e147d7b78733e84e346f79036daa", "03-research/phase-1159-disk-shot-ceiling/experiments/ceiling.txt"),
    "03-research/phase-1158-blind-count-correction/checks/blank.py": ("2e66d64e546f573cdb0890142d9189c10f90d54b2cbbfa6cc6f649029d1beeb1", "03-research/phase-1158-blind-count-correction/experiments/blank.txt"),
    "03-research/phase-1157-fixed-aperture-calibration/checks/floor.py": ("e6adadddb21f7e191d0301ab4ce1f21475e9c704d1d9d74b9658ba3f109cbc94", "03-research/phase-1157-fixed-aperture-calibration/experiments/floor.txt"),
    "03-research/phase-1156-passive-branch-calibration/checks/branch.py": ("bfde80bef5f782b6aba5ada364b4b474c84f26c25ec7a2d95063c2171531777a", "03-research/phase-1156-passive-branch-calibration/experiments/branch.txt"),
    "03-research/phase-1155-internal-reference-cost/checks/cost.py": ("c8d2de25e4f0d3f405319abcdfc80d43edc98fc128d33232e5509731645572cc", "03-research/phase-1155-internal-reference-cost/experiments/cost.txt"),
    "03-research/phase-1154-relative-disk-reference/checks/ratio.py": ("9582a3a824675ffd5212b880d195ebb064fb2efff973cd9460fc52eeeeb76834", "03-research/phase-1154-relative-disk-reference/experiments/ratio.txt"),
    "03-research/phase-1153-calibrated-disk-aperture/checks/aperture.py": ("6b5f574ab89b9377e05f3f9cf16222c8fc0130859be785b09fd9935ed950caf1", "03-research/phase-1153-calibrated-disk-aperture/experiments/aperture.txt"),
    "03-research/phase-1152-continuous-coherence-budget/checks/budget.py": ("05af2d5098d60e9992408f98a43735e4027967f4e9cc25702fc7a9c9049a0d8b", "03-research/phase-1152-continuous-coherence-budget/experiments/budget.txt"),
    "03-research/phase-1151-diffuse-pair-price/checks/diffuse.py": ("a9c0fc93caac4f407d295ce066dbe1a65f2f8581aaf6457f0c55ac713ec56b53", "03-research/phase-1151-diffuse-pair-price/experiments/diffuse.txt"),
    "03-research/phase-1150-dyadic-incident-regret/checks/groups.py": ("f5fa81d15d6cd5de63706ab2c9d7d2b677935c72049ceccd250073f14ea29764", "03-research/phase-1150-dyadic-incident-regret/experiments/groups.txt"),
    "03-research/phase-1149-quiet-column-absorption/checks/budget.py": ("c911a54f4f3aa26159eddf66ff08bce7a4d6fd55bf72e658f8f2e0e1682f80a1", "03-research/phase-1149-quiet-column-absorption/experiments/budget.txt"),
    "03-research/phase-1148-incident-score-cancellation/checks/incident.py": ("b609b82d80131032c898ece81251b01085ae864b117c1167e43f019a9a11017f", "03-research/phase-1148-incident-score-cancellation/experiments/incident.txt"),
    "03-research/phase-1147-register-exchange-universality/checks/exchange.py": ("d70e6790f41a6d365d56c7399de2e522de0e2808719c2971a71470a7696be799", "03-research/phase-1147-register-exchange-universality/experiments/exchange.txt"),
    "03-research/phase-1146-fourth-direction-frontier/checks/frontier.py": ("98efc5bbc71eb89021ad4112ce4cf2ea667126a57499a7f25e8bfe1755c4e804", "03-research/phase-1146-fourth-direction-frontier/experiments/frontier.txt"),
    "03-research/phase-1145-uniform-split-obstruction/checks/gaps.py": ("54208671d40c5b1547b8b621b3254edee38d752d6a78b85611f1f0cf5fab3280", "03-research/phase-1145-uniform-split-obstruction/experiments/gaps.txt"),
    "03-research/phase-1144-quantile-contact-transport/checks/quantile.py": ("eb101a9d80b3eca9f89c49dfa216d53e7d0e050d49893874dfceb27fadcd8ef3", "03-research/phase-1144-quantile-contact-transport/experiments/quantile.txt"),
    "03-research/phase-1143-unstable-cyclic-split/checks/pairs.py": ("d096cc8046164b2fed90765e9829d043f03916ff248c6db7d30c67bcacce60c1", "03-research/phase-1143-unstable-cyclic-split/experiments/pairs.txt"),
    "03-research/phase-1142-extensive-conditional-exchange/checks/mixture.py": ("9fa5454756a00fcb06a61f6b5001ac529b2e851d66eb7fe3bb73bfb08e03280c", "03-research/phase-1142-extensive-conditional-exchange/experiments/mixture.txt"),
    "03-research/phase-1141-occupation-pattern-dual/checks/patterns.py": ("f34cb1668abd63453bbec04906db04d787b883e047e23f466f2e0f1a0d3e6a7e", "03-research/phase-1141-occupation-pattern-dual/experiments/patterns.txt"),
    "03-research/phase-1140-mixed-bank-separation/checks/banks.py": ("93669921cc0578da0347bb473c346ab0b0d4b1ad23447c114fedd601e4653846", "03-research/phase-1140-mixed-bank-separation/experiments/banks.txt"),
    "03-research/phase-1139-flagged-dual-stability/checks/flags.py": ("bf4bf75cd5241f72ab647a4a2f1fefa4f21f70eab3dedb827f6392c120104a08", "03-research/phase-1139-flagged-dual-stability/experiments/flags.txt"),
    "03-research/phase-1138-tetrahedral-dual-rigidity/checks/frame.py": ("02a93b84b2a2bdef77099e847317bc1c95533420c103acbf42eb8f3c573a18dc", "03-research/phase-1138-tetrahedral-dual-rigidity/experiments/frame.txt"),
    "03-research/phase-1137-dual-radius-localization/checks/angular.py": ("068316851463759c5d5c12aedc2210e2e544256fc8e4934ec9a2522e1d4b4460", "03-research/phase-1137-dual-radius-localization/experiments/angular.txt"),
    "03-research/phase-1136-radial-spectral-cone/checks/cone.py": ("c5fc8c960a90c56fe5da0a5c429b2761431a247f7acb27c270f9836bbe68233d", "03-research/phase-1136-radial-spectral-cone/experiments/cone.txt"),
    "03-research/phase-1135-radial-record-factorization/checks/radial.py": ("edb95ecbf121300c90840556fb7a106962a1754629b7b2282f15c447a7db1ffc", "03-research/phase-1135-radial-record-factorization/experiments/radial.txt"),
    "03-research/phase-1134-centered-prefix-columns/checks/columns.py": ("ea44518d8cc0ac5771368d4feff2c750a20e52c59410b732072af2ea4395401c", "03-research/phase-1134-centered-prefix-columns/experiments/columns.txt"),
    "03-research/phase-1133-centered-odds-filter/checks/center.py": ("2e5fc23e979bcf6ab752b779ea3ea038f6f28f9315f9482f529d6942fb4f6cec", "03-research/phase-1133-centered-odds-filter/experiments/center.txt"),
    "03-research/phase-1132-sparse-tilt-obstruction/checks/sparse.py": ("a95dc4348e391f9ee398def8f4eac7299c2e3bdcf3de9c9e6fb829ebb5af179c", "03-research/phase-1132-sparse-tilt-obstruction/experiments/sparse.txt"),
    "03-research/phase-1131-tilted-record-penalty/checks/tilt.py": ("d6aa1ef4693515d786250de2179611d5364f85d511f58c259718115ca3d7139f", "03-research/phase-1131-tilted-record-penalty/experiments/tilt.txt"),
    "03-research/phase-1130-affine-posterior-sector/checks/affine.py": ("e8f42614e04ab936e2375a7e99b7b5886512c6a129de9bdd92d597cde29bb268", "03-research/phase-1130-affine-posterior-sector/experiments/affine.txt"),
    "03-research/phase-1129-weighted-factor-prefixes/checks/prefix.py": ("06e2cd5d214eeeb1bb9c27ca42b7f2598bdfbd7fcd6bedcd2cfcc27b89b38023", "03-research/phase-1129-weighted-factor-prefixes/experiments/prefix.txt"),
    "03-research/phase-1128-two-factor-trimming/checks/factors.py": ("75d5d0df1f0d1847d0fe4543c478f5d6cd06763e2a33e3b152cee688a223e534", "03-research/phase-1128-two-factor-trimming/experiments/factors.txt"),
    "03-research/phase-1127-exact-sector-filter/checks/sector.py": ("27ed9fe8d511db64f02da24151480bc997654b410e301edcb74a6795ad46afdc", "03-research/phase-1127-exact-sector-filter/experiments/sector.txt"),
    "03-research/phase-1126-averaged-register-odds/checks/average.py": ("b0325867c0243dece4c4bf17e6180b90ff2e632e61076973a3c08ed4b76b7fb8", "03-research/phase-1126-averaged-register-odds/experiments/average.txt"),
    "03-research/phase-1125-relative-exterior-remainder/checks/remainder.py": ("248b1980c3aeeca71b208c15149f5e101d7b7031db35a312b88a4bd86fc52396", "03-research/phase-1125-relative-exterior-remainder/experiments/remainder.txt"),
    "03-research/phase-1124-inverse-exchange-lift/checks/lift.py": ("7127fba0bd2f04c2608390d28453d79b2bdb75f266adc9698b147dcda364e12f", "03-research/phase-1124-inverse-exchange-lift/experiments/lift.txt"),
    "03-research/phase-1123-adverse-bin-boundary/checks/boundary.py": ("38fa079b0b53f35b2fed65762be93656f202c7590935a6f1984d5c0b596f8111", "03-research/phase-1123-adverse-bin-boundary/experiments/boundary.txt"),
    "03-research/phase-1122-broken-level-orientations/checks/signs.py": ("38848835fdac262b3db2d6f4d6b27bf35962a8efaf8fca6ad8d65c78ceea6312", "03-research/phase-1122-broken-level-orientations/experiments/signs.txt"),
    "03-research/phase-1121-exchange-multiplicity/checks/swap.py": ("aed43e72f6caee03b2574ff4a562582d0b35ea0113687e7fc509b0c532854cf2", "03-research/phase-1121-exchange-multiplicity/experiments/swap.txt"),
    "03-research/phase-1120-distributed-register-coupling/checks/strength.py": ("e1eb26cd31dbaea2bd11f7cf560236e8f4765ec3a81c3a97062d85fade0475ee", "03-research/phase-1120-distributed-register-coupling/experiments/strength.txt"),
    "03-research/phase-1119-full-register-wedge/checks/wedge.py": ("f877adfdcf3a626168125926ec65d3278af566ebb123eb1b4109c57d3517bacd", "03-research/phase-1119-full-register-wedge/experiments/wedge.txt"),
    "03-research/phase-1118-enlarged-exchange-filter/checks/exchange.py": ("3dd5299342b3842b022d634117b05534863a7838d3df16e2e99c086f424e79f0", "03-research/phase-1118-enlarged-exchange-filter/experiments/exchange.txt"),
    "03-research/phase-1117-matrix-unit-obstruction/checks/witness.py": ("f3cc4f200fa7818c506354bf97a912276a03018a21a815045f3efec70b550288", "03-research/phase-1117-matrix-unit-obstruction/experiments/witness.txt"),
    "03-research/phase-1116-weyl-row-filter/checks/rows.py": ("04c54a46c86c73783ad52ed373a4e7cc198fc95fd1cc69993c1307d2daeb1c79", "03-research/phase-1116-weyl-row-filter/experiments/rows.txt"),
    "03-research/phase-1115-ordered-leakage-cancellation/checks/ordered.py": ("8b42fc6bee32b23699a7049714dd3d879ce80d9b3dfe845a0274cf64ce31f669", "03-research/phase-1115-ordered-leakage-cancellation/experiments/ordered.txt"),
    "03-research/phase-1114-relative-transverse-budget/checks/budget.py": ("18f698df3011e06c1cfe19555eafd132dfc126249dc92dd90b62ccf53f12148c", "03-research/phase-1114-relative-transverse-budget/experiments/budget.txt"),
    "03-research/phase-1113-multiscale-odds-filter/checks/scales.py": ("fc2f3c2fecd8fb8ab9bc17c7a09c5dbde109b46f64b69ef10db0bfdbab820871", "03-research/phase-1113-multiscale-odds-filter/experiments/scales.txt"),
    "03-research/phase-1112-extensive-noise-filter/checks/filter.py": ("b6dcf3e0e86a053ceeb474d93187f2f0ce8c346d754e66684a860c1cf9715431", "03-research/phase-1112-extensive-noise-filter/experiments/filter.txt"),
    "03-research/phase-1111-correlated-head-cluster/checks/cluster.py": ("b38d993d59a674b15deab1099bd5f00ee3177a54d9f7a9b8dfd4eee2007d904e", "03-research/phase-1111-correlated-head-cluster/experiments/cluster.txt"),
    "03-research/phase-1110-correlated-side-ports/checks/conditional.py": ("f2259d835879f64b5eb2995d02773b18396faa806e2be04b68647dd390651434", "03-research/phase-1110-correlated-side-ports/experiments/conditional.txt"),
    "03-research/phase-1109-false-tail-floor/checks/floor.py": ("977b5f6cd9fcc321a86e28d71280612665fff620a35405132d2aa57e1e7e4bd1", "03-research/phase-1109-false-tail-floor/experiments/floor.txt"),
    "03-research/phase-1108-shared-collector-separation/checks/collector.py": ("7962bbca9373e516f3d5ec6ffe4018cb79d1bf15541c8edcc77f13cdd72a8b53", "03-research/phase-1108-shared-collector-separation/experiments/collector.txt"),
    "03-research/phase-1107-matched-aperture-contrast/checks/contrast.py": ("ba5158ed0542a2af1822a6ea0fb4360798c2f3ef757cd8991c6acfdf42096bec", "03-research/phase-1107-matched-aperture-contrast/experiments/contrast.txt"),
    "03-research/phase-1106-direct-capture-cost/checks/capture.py": ("b90575772a62a0f73c127dfa3eb0b73bbf69c56779375d3471ee945ae41b958b", "03-research/phase-1106-direct-capture-cost/experiments/capture.txt"),
    "03-research/phase-1105-adaptive-exchange-instrument/checks/ports.py": ("5e02b995ad44f0a36e77a2c8d0706c3fa9369c3e30354b08d7b1978c5e026d29", "03-research/phase-1105-adaptive-exchange-instrument/experiments/ports.txt"),
    "03-research/phase-1104-occupied-aperture-bound/checks/wedge.py": ("a7f9d4dc50b139acc2e8ee50e97a02c8e09cd5f6b1ba8ffa6cbe21309bbb36b3", "03-research/phase-1104-occupied-aperture-bound/experiments/wedge.txt"),
    "03-research/phase-1103-passive-exchange-bound/checks/exchange.py": ("3d64ef31be7fc71c7b6de0c0b9b364ff91505e2a62adb8fc9affc0bb96d156fe", "03-research/phase-1103-passive-exchange-bound/experiments/exchange.txt"),
    "03-research/phase-1102-preparation-pinching/checks/exposure.py": ("d57a125d6562c81afe9531a2289bf2fe9fd0a9db523939bf64e6a48db3a763cc", "03-research/phase-1102-preparation-pinching/experiments/exposure.txt"),
    "03-research/phase-1101-sideband-bandwidth-frontier/checks/side.py": ("8d88e0baf84ce72addef1e053df34963bbe5c422b349db3eb157025b78f43a81", "03-research/phase-1101-sideband-bandwidth-frontier/experiments/side.txt"),
    "03-research/phase-1100-iterated-bandwidth-cuts/checks/cuts.py": ("128cd140b12633f28e9344d70480fb1a70e199854da884587d0f5f52de5eeb82", "03-research/phase-1100-iterated-bandwidth-cuts/experiments/cuts.txt"),
    "03-research/phase-1099-bandlimited-ladder-barrier/checks/band.py": ("c7a23e5762567551d3d51512d8a7128b31fb718aa2ec074f86881b7fae9fa61c", "03-research/phase-1099-bandlimited-ladder-barrier/experiments/band.txt"),
    "03-research/phase-1098-uniform-order-control/checks/order.py": ("5211dbac209f3e40a7123b03f46f3ba3445a15fb67ba00e27f47a6e4f721ab2a", "03-research/phase-1098-uniform-order-control/experiments/order.txt"),
    "03-research/phase-1097-balanced-sign-compiler/checks/sign.py": ("bc425c9764a91388fac748251d71fe7be29e168e767f1249c46766aa7dd93eff", "03-research/phase-1097-balanced-sign-compiler/experiments/sign.txt"),
    "03-research/phase-1096-cubic-resonance-cancellation/checks/cubic.py": ("602316bfb4fbeabc5d1e31c10e946b73370622334f7974263318a55d417cc2cb", "03-research/phase-1096-cubic-resonance-cancellation/experiments/cubic.txt"),
    "03-research/phase-1095-single-cosine-drive/checks/pulse.py": ("99fe1e7f39fd1f763515685b48d61a51895c7de2bc95ff926298f25b07d16661", "03-research/phase-1095-single-cosine-drive/experiments/pulse.txt"),
    "03-research/phase-1094-slew-limited-clock-code/checks/ramp.py": ("c7f19699acb233c516a3ff0852e974879acd326459304713097dcac8197bf13f", "03-research/phase-1094-slew-limited-clock-code/experiments/ramp.txt"),
    "03-research/phase-1093-mixed-clock-law/checks/mix.py": ("07a442cb0fbd9e757e027d6a8d01aa1b98068e794ebe9184570622ff13df682d", "03-research/phase-1093-mixed-clock-law/experiments/mix.txt"),
    "03-research/phase-1092-clock-energy-separation/checks/energy.py": ("90e0d5f03b790f9264e2b631049fd61157086d0d13a878664d94f16ba71f1f73", "03-research/phase-1092-clock-energy-separation/experiments/energy.txt"),
    "03-research/phase-1091-common-clock-threshold/checks/clock.py": ("d764b83476b47c51abf105ea07dff4a717e2925e4b1c947054af1f918497a4d5", "03-research/phase-1091-common-clock-threshold/experiments/clock.txt"),
    "03-research/phase-1090-spectral-dephasing-law/checks/weighted.py": ("4176902a8e544b93b33e72273b3a82c52f711001952b2609fff1368bd1ba0871", "03-research/phase-1090-spectral-dephasing-law/experiments/weighted.txt"),
    "03-research/phase-1089-feedback-energy-price/checks/energy.py": ("b31960b0a9ba7673836737254e9d01ac58479c3401d444f5a34557910cdbcd47", "03-research/phase-1089-feedback-energy-price/experiments/energy.txt"),
    "03-research/phase-1088-feedback-dephasing-threshold/checks/wait.py": ("fdd34cd38b09440d371097bc1db4c3bac29175ad60e007a836c264a6ae20e979", "03-research/phase-1088-feedback-dephasing-threshold/experiments/wait.txt"),
    "03-research/phase-1087-classical-feedback-cost/checks/bits.py": ("0583d440e60135bccd0a55b496323c12157c7b150306d8af1258dcc5a4081a37", "03-research/phase-1087-classical-feedback-cost/experiments/bits.txt"),
    "03-research/phase-1086-reverse-quantum-message/checks/reverse.py": ("89daf287cc5efe7a887856440d5c0b792e878d0d522fec7a3d70a7f36ba9607b", "03-research/phase-1086-reverse-quantum-message/experiments/reverse.txt"),
    "03-research/phase-1085-schmidt-register-law/checks/register.py": ("b8ea87211954979f3f0f0d81c2478b307cb2c96c1af9364f24a0c08387056819", "03-research/phase-1085-schmidt-register-law/experiments/register.txt"),
    "03-research/phase-1084-flat-tail-separation/checks/tail.py": ("5bbf487dafc3d8646b5ce8ef4885bb80afb418cd8779391b1ed1430221739ec0", "03-research/phase-1084-flat-tail-separation/experiments/tail.txt"),
    "03-research/phase-1083-environment-floor-law/checks/floor.py": ("423e37621435d68b630e083001e4372b818f54beebd67452000b7980f1d6609c", "03-research/phase-1083-environment-floor-law/experiments/floor.txt"),
    "03-research/phase-1082-coherent-purity-frontier/checks/front.py": ("6cf112ac3b7ec406ba8be46ecd1f4f3e11cc6ef624904d0260ff22e13f4b1a38", "03-research/phase-1082-coherent-purity-frontier/experiments/front.txt"),
    "03-research/phase-1081-noisy-record-margin/checks/noise.py": ("11d99652118a37508800eb974d2a4095317e864ab722f7e016d83e2477e5a933", "03-research/phase-1081-noisy-record-margin/experiments/noise.txt"),
    "03-research/phase-1080-sharp-record-margin/checks/margin.py": ("abaf9c246e66ce21e86bc10f194394eeea5058817a543113fc08351c0b2d01b6", "03-research/phase-1080-sharp-record-margin/experiments/margin.txt"),
    "03-research/phase-1079-linear-sharing-loss/checks/tie.py": ("86a502dedbfdf833498c63194b0227346ff106c6bb1adbb2626fcffbef80f19e", "03-research/phase-1079-linear-sharing-loss/experiments/tie.txt"),
    "03-research/phase-1078-shared-modular-transfer/checks/shared.py": ("cf1c50e1815c5198c070104ffbfa9da82f1ee37dadf886d8e73dc775110b881c", "03-research/phase-1078-shared-modular-transfer/experiments/shared.txt"),
    "03-research/phase-1077-modular-orbit-loss/checks/orbit.py": ("09a2821c160294c99cadbc4532dd9fa45c9fa3ed18c766f0a08e90372ca84424", "03-research/phase-1077-modular-orbit-loss/experiments/orbit.txt"),
    "03-research/phase-1076-bounded-modular-access/checks/cap.py": ("f799a0e63f33271af56abf74db5468c51f42f940373a8ed9f1bec9f146b3f2b6", "03-research/phase-1076-bounded-modular-access/experiments/cap.txt"),
    "03-research/phase-1075-coherent-scale-obstruction/checks/scale.py": ("8f495454f209c6d061483c09c13d5ce232e5064dffecf655baa44f9107514e9d", "03-research/phase-1075-coherent-scale-obstruction/experiments/scale.txt"),
    "03-research/phase-1074-qubit-resolvent/checks/gap.py": ("492a80cec516b4b0f456a077a9007048123aebb617c8e4b9e77db45471faf20c", "03-research/phase-1074-qubit-resolvent/experiments/gap.txt"),
    "03-research/phase-1073-modular-stability/checks/stability.py": ("36322392e5b44ed2d11c09ece6e13e0f4f90342e3a2c10ce53ef8e784e908a12", "03-research/phase-1073-modular-stability/experiments/stability.txt"),
    "03-research/phase-1072-charge-cut-teleportation/checks/cut.py": ("8aa5eee2d7895c61710a74889fe0197e625ee5b70c163424bcd7949aac59c437", "03-research/phase-1072-charge-cut-teleportation/experiments/cut.txt"),
    "03-research/phase-1071-fermionic-gate-teleportation/checks/teleport.py": ("89f5a7216e2da0419082123e80feb7af95237ea1ef35c8e49afad01643e589ac", "03-research/phase-1071-fermionic-gate-teleportation/experiments/teleport.txt"),
    "03-research/phase-1070-passive-covariance-martingale/checks/martingale.py": ("bc1c5af53699dddd47d6136200c834999127a6d0749807090b6b5c2174fcd4d0", "03-research/phase-1070-passive-covariance-martingale/experiments/martingale.txt"),
    "03-research/phase-1069-return-hazard-threshold/checks/hazard.py": ("3de2f784526c366a3caebe93b60d95882d31786d296e2df18cc02653d35bc570", "03-research/phase-1069-return-hazard-threshold/experiments/hazard.txt"),
    "03-research/phase-1068-reuse-and-thermal-risk/checks/reuse.py": ("783bdc82e1330c3cf0f48b004d52a8a7bcd77bbaef090fe57dc3fc7dcaed2343", "03-research/phase-1068-reuse-and-thermal-risk/experiments/reuse.txt"),
    "03-research/phase-1067-entangled-supply-stability/checks/charge.py": ("09e5cdc77c2b3b7043e5b7d44502e4f2df618d7ce8017a8d0ab72e174623d36f", "03-research/phase-1067-entangled-supply-stability/experiments/charge.txt"),
    "03-research/phase-1066-finite-reservoir-stability/checks/reservoir.py": ("29b0699964ca1c8e2dd9455b62778fe538a91bc89ebd605ad3ceffd05196010f", "03-research/phase-1066-finite-reservoir-stability/experiments/reservoir.txt"),
    "03-research/phase-1065-vacuum-click-ladder/checks/ladder.py": ("aafed19dccfd0dbf9a20d57e5998af93dced4e97584541050e886fbd26ae7d5a", "03-research/phase-1065-vacuum-click-ladder/experiments/ladder.txt"),
    "03-research/phase-1064-stable-passive-access/checks/modulus.py": ("ff2931dd236b650997757d298ef22eee9fe1f43b4454d1bb04c7837299b90055", "03-research/phase-1064-stable-passive-access/experiments/modulus.txt"),
    "03-research/phase-1063-passive-access-rigidity/checks/commutator.py": ("3ff3de44059fd1a45c5ee31b9e5b2a0c532a61a3845b3e8055e0bece87020c6c", "03-research/phase-1063-passive-access-rigidity/experiments/commutator.txt"),
    "03-research/phase-1062-passive-readout-obstruction/checks/readout.py": ("f2ca611ed3a9bd63efdf8000fec2b7ad506486908543a44cb6e8baa2ef36da00", "03-research/phase-1062-passive-readout-obstruction/experiments/readout.txt"),
    "03-research/phase-1061-joint-classical-phase-record/checks/joint.py": ("a631677a3312de38a8181cc75e737815e3df4ef271bf8f004f7fc013a1a4f002", "03-research/phase-1061-joint-classical-phase-record/experiments/joint.txt"),
    "03-research/phase-1060-shared-one-grant/checks/shared.py": ("015d2e23a9f13133926607a91337e3b264b93e5d402c790e22530e0ca8d2267d", "03-research/phase-1060-shared-one-grant/experiments/shared.txt"),
    "03-research/phase-1059-plane-score-selection/checks/selection.py": ("3e9d2d6eeb8c5a54a6fcbeb7677cf833e3534261f52efe4f7f853d6750339692", "03-research/phase-1059-plane-score-selection/experiments/selection.txt"),
    "03-research/phase-1058-conditional-first-direction/checks/bias.py": ("32b0ce02e167df282087409dfb3d1391394d13561147042a04b8b70caccff52b", "03-research/phase-1058-conditional-first-direction/experiments/bias.txt"),
    "03-research/phase-1057-plane-skip-frontier/checks/frontier.py": ("4561bea1d6267338462f2655ff32813b45f4f234540b15fb7089a27d9ad5cd2b", "03-research/phase-1057-plane-skip-frontier/experiments/frontier.txt"),
    "03-research/phase-1056-plane-first-skips/checks/plane.py": ("7f2200f01743a2ba293ae5ae300850cd08165f9d3cad1d0f336a6d1a5e9229bc", "03-research/phase-1056-plane-first-skips/experiments/plane.txt"),
    "03-research/phase-1055-collective-hole-bound/checks/holes.py": ("2842e3a147f112cf9aaa7f0bb9cd63db48e6224b20e27c57e9cc78d5d8964eae", "03-research/phase-1055-collective-hole-bound/experiments/holes.txt"),
    "03-research/phase-1054-optimal-silent-skip/checks/skip.py": ("1f6a656fa778f5b31a422adf596bfc5fcd59e8110bcdd78841d39e7806be8ee9", "03-research/phase-1054-optimal-silent-skip/experiments/skip.txt"),
    "03-research/phase-1053-adaptive-pair-compression/checks/pair.py": ("43aa7712e43278decc2aadfaea0922d328bed5c4258a08daac059dc9a061f0b4", "03-research/phase-1053-adaptive-pair-compression/experiments/pair.txt"),
    "03-research/phase-1052-mixed-bank-frontier/checks/mixed.py": ("63312aa5d6c6b136745ee65b4ba307aac3548adb961ea7b3b599c43f632c5fa1", "03-research/phase-1052-mixed-bank-frontier/experiments/mixed.txt"),
    "03-research/phase-1051-retrospective-charge-filter/checks/filter.py": ("604559b2b373c7cada8513b78222b68b60c3450fe849938ccad329962570e4d8", "03-research/phase-1051-retrospective-charge-filter/experiments/filter.txt"),
    "03-research/phase-1050-adaptive-partner-access/checks/adaptive.py": ("45fb4e261449fb9eece65f4e167e666aaa33271c5228f1d19dd3f6fdd83aa856", "03-research/phase-1050-adaptive-partner-access/experiments/adaptive.txt"),
    "03-research/phase-1049-continuum-partner-rank/checks/rank.py": ("454fd1239cdb24b6332369d6241d61b9c98a3e69258f805d0dcac951f3ffa9be", "03-research/phase-1049-continuum-partner-rank/experiments/rank.txt"),
    "03-research/phase-1048-angular-recovery/checks/angle.py": ("212b14eecdbf162dfa6b80d93645431e99261d1f299d6b723627a92966a1d4d0", "03-research/phase-1048-angular-recovery/experiments/angle.txt"),
    "03-research/phase-1047-delayed-phase-feedback/checks/delay.py": ("51c11516da38699789e982bd0d00cd017a653faeda22bc86eaf445a50fece5d5", "03-research/phase-1047-delayed-phase-feedback/experiments/delay.txt"),
    "03-research/phase-1046-private-phase-tracking/checks/tracking.py": ("0ba041a50cf8be7906721cb7f590363dea209dbb1ca2adb0fdb40848e94f33fd", "03-research/phase-1046-private-phase-tracking/experiments/tracking.txt"),
    "03-research/phase-1045-partner-error-envelope/checks/margin.py": ("01d237b3d582bf5b516fd24e3f3f159875a20e2e6f07648024be19586f0254db", "03-research/phase-1045-partner-error-envelope/experiments/margin.txt"),
    "03-research/phase-1044-common-filter-certificate/checks/filter.py": ("f865ac2cb677d89241b23254b704a8f9da770d15b908b046bc945c564925e7d3", "03-research/phase-1044-common-filter-certificate/experiments/filter.txt"),
    "03-research/phase-1043-thermal-partner-separation/checks/partner.py": ("54ccd0a26aa3059f59719e30159cebfc6dca2eb567f55b8d69e087e9c7a4fe52", "03-research/phase-1043-thermal-partner-separation/experiments/partner.txt"),
    "03-research/phase-1042-matched-readout-audit/checks/audit.py": ("09d492565c829ec6f00954491d1e0b40cccab3c25ac3e3109f977074f2cdc6ef", "03-research/phase-1042-matched-readout-audit/experiments/audit.txt"),
    "03-research/phase-1041-finite-shared-readout/checks/readout.py": ("4041edd6437e641cce46f91862ff737f82c8300730346017efe4d9dd28791772", "03-research/phase-1041-finite-shared-readout/experiments/readout.txt"),
    "03-research/phase-1040-scaled-linewidth/checks/scale.py": ("420e6e4c3a9c0d2a3c86408aabb50e81cbb9b27293c2c3f1e80e3adc6c582671", "03-research/phase-1040-scaled-linewidth/experiments/scale.txt"),
    "03-research/phase-1039-shared-contact-budget/checks/block.py": ("367322ade73db60754b92cbaf3bc9d76f4e6f5f2c68265b0d45544765097aeb7", "03-research/phase-1039-shared-contact-budget/experiments/block.txt"),
    "03-research/phase-1038-finite-cycle-switching/checks/cycle.py": ("96ed79ee586205dbdaaf5cd97f8b46548c0b8498944d124fc35f970fc1c426f5", "03-research/phase-1038-finite-cycle-switching/experiments/cycle.txt"),
    "03-research/phase-1037-filtered-causal-transport/checks/filter.py": ("5d4352a5790641a1c5428ba78f6676ee3a5b3c436957cab4644f2c3bf4787253", "03-research/phase-1037-filtered-causal-transport/experiments/filter.txt"),
    "03-research/phase-1036-causal-transport/checks/causal.py": ("fd2e5a9795ea0970ba74960874712f2db87e48273f34460a0be2dc885ef7ba30", "03-research/phase-1036-causal-transport/experiments/causal.txt"),
    "03-research/phase-1035-compact-source-leakage/checks/leakage.py": ("f695c5f05cd3b24f37387311a97e2a37ae5122c221dd587ae8b37f79c5ec6716", "03-research/phase-1035-compact-source-leakage/experiments/leakage.txt"),
    "03-research/phase-1034-duration-transport-law/checks/duration.py": ("74cd38b87f3f63559762b9e44919c452393380e628b448d344561d722a559cb4", "03-research/phase-1034-duration-transport-law/experiments/duration.txt"),
    "03-research/phase-1033-absolute-transport-frontier/checks/cuts.py": ("3303c2e4c8dc3fa9bf4f8f842255f11ab3cd04177188679e80064f5299aa9083", "03-research/phase-1033-absolute-transport-frontier/experiments/cuts.txt"),
    "03-research/phase-1032-hidden-redistribution/checks/restore.py": ("84d091fe171a56226531db0f7d95c68819ea57b77e4e69883ea908d5ec7bcdf0", "03-research/phase-1032-hidden-redistribution/experiments/restore.txt"),
    "03-research/phase-1031-thermal-hole-budget/checks/holes.py": ("fdb5c26d73c8abdab28f626c67edf3f79c7ee7060c905b5679bc5099f7fbe996", "03-research/phase-1031-thermal-hole-budget/experiments/holes.txt"),
    "03-research/phase-1030-passive-redistribution-cost/checks/transport.py": ("f41ce4f4c31a6b23e00a31a9f3ad060f2f0775a459a43f98073178221c67cb9c", "03-research/phase-1030-passive-redistribution-cost/experiments/transport.txt"),
    "03-research/phase-1029-positive-source-optimum/checks/optimum.py": ("386d8c31e91b654a94702cbeeb0c38d8422b0d07533e01006d8904888d971d86", "03-research/phase-1029-positive-source-optimum/experiments/optimum.txt"),
    "03-research/phase-1028-thermal-source-rotation/checks/rotation.py": ("c0ec86dd83f3094cfe24360acd2e89b5466a36216005b8ababe3f240b5749fa6", "03-research/phase-1028-thermal-source-rotation/experiments/rotation.txt"),
    "03-research/phase-1027-thermal-vacancy-crossover/checks/thermal.py": ("e0db4e2f6359c300a9ef0fcfc3962c17cf1ec9ddbcc88eff09bde98e75daf2c8", "03-research/phase-1027-thermal-vacancy-crossover/experiments/thermal.txt"),
    "03-research/phase-1026-loss-reservoir-frontier/checks/loss.py": ("4d1ea4f04c1a282afbe9b598f7b1a15007ab15f42f8c8c3a2e7c9cd836380c43", "03-research/phase-1026-loss-reservoir-frontier/experiments/loss.txt"),
    "03-research/phase-1025-rms-aperture-frontier/checks/rms.py": ("71d6fc8f9537e50f63cb9ca89a027ddc93e833bb06b7e6b60d0babd9e3e8e37d", "03-research/phase-1025-rms-aperture-frontier/experiments/rms.txt"),
    "03-research/phase-1024-complex-aperture-information/checks/aperture.py": ("da5986a687b32d1b6d13ddba2c453f6381ebc0a4d2c8dd89877e51f2e7ee9b57", "03-research/phase-1024-complex-aperture-information/experiments/aperture.txt"),
    "03-research/phase-1023-calibrated-soft-phase/checks/phase.py": ("c9ee85327497605e6645879a7d3696a03d85898592278315d7cfada27bd9b862", "03-research/phase-1023-calibrated-soft-phase/experiments/phase.txt"),
    "03-research/phase-1022-filled-memory-response/checks/response.py": ("891c2e97406ee4337684eac3ed86a691c6a23940d977faae67fc0ae3498cf0c3", "03-research/phase-1022-filled-memory-response/experiments/response.txt"),
    "03-research/phase-1021-memory-assisted-aperture/checks/energy.py": ("6bde1a3dd224e1ef2bc6b244d32616328931ef160c40eb4b7c405b7ea748d8fb", "03-research/phase-1021-memory-assisted-aperture/experiments/energy.txt"),
    "03-research/phase-1020-interleaved-route-test/checks/interleave.py": ("457933ddbae2c811bb8a59540259c25eb54b2b46d67bc84f7106d968598fda00", "03-research/phase-1020-interleaved-route-test/experiments/interleave.txt"),
    "03-research/phase-1019-isolation-audit-cost/checks/audit.py": ("80935377174e482784aac99b786d317f324570a5d02a75469cd7ecd45cf46def", "03-research/phase-1019-isolation-audit-cost/experiments/audit.txt"),
    "03-research/phase-1018-bounded-setting-leakage/checks/isolation.py": ("d28b561bc3ad0ab5b0e0d6d48f17892abaad0a2b21c3eb9c45e019770c53c031", "03-research/phase-1018-bounded-setting-leakage/experiments/isolation.txt"),
    "03-research/phase-1017-drifting-pair-test/checks/drift.py": ("4dafb973c37c04a6c89debb2cac2e2311b12be208343ad88aac73af102ecb6c3", "03-research/phase-1017-drifting-pair-test/experiments/drift.txt"),
    "03-research/phase-1016-unknown-phase-loss-test/checks/phase.py": ("7b282d0e783d7b975a08998a7be602eaed5e2852a979c32ff95a59fb30247b9a", "03-research/phase-1016-unknown-phase-loss-test/experiments/phase.txt"),
    "03-research/phase-1015-loss-record-frontier/checks/frontier.py": ("a0ce25b5c5dd8e2836cac64c60fec66a20e6278a8d1d56fc85940377244d9409", "03-research/phase-1015-loss-record-frontier/experiments/frontier.txt"),
    "03-research/phase-1014-continuous-pair-witness/checks/score.py": ("664065543b1d56f6ff81db19ce3790f4b1f52bb77fa107c7ae264c692d0abd4e", "03-research/phase-1014-continuous-pair-witness/experiments/score.txt"),
    "03-research/phase-1013-interacting-remix-law/checks/sectors.py": ("8bd216adaadae987a6830e8c987b7987e86cd5ce409b6fb6fe6610ffa676687d", "03-research/phase-1013-interacting-remix-law/experiments/sectors.txt"),
    "03-research/phase-1012-coherent-remix-gap/checks/gap.py": ("773669be15e7713d7cc4fe7cf5785c7182d402b286d016b4ebe6f4ce8596404a", "03-research/phase-1012-coherent-remix-gap/experiments/gap.txt"),
    "03-research/phase-1011-blind-family-ceiling/checks/family.py": ("cdd70dfc6195cfefd63a6987f189b349c5c8f03661241acb07ec0816c583bdbe", "03-research/phase-1011-blind-family-ceiling/experiments/family.txt"),
    "03-research/phase-1010-blind-plane-separation/checks/edge.py": ("883c136b38049dc818fa851a2c1d18cb5cc1eeae13d0e397e2afe84c69eecd34", "03-research/phase-1010-blind-plane-separation/experiments/edge.txt"),
    "03-research/phase-1009-occupied-plane-order/checks/occupied.py": ("b75559d3621e2b5e3741fb1782e91785ed294f8d8585d154a45e68d2b6b473b6", "03-research/phase-1009-occupied-plane-order/experiments/occupied.txt"),
    "03-research/phase-1008-matched-plane-order/checks/plane.py": ("d41ad30167168b0e534b140265683453884c2a2ed69cc508a07a5868998143d2", "03-research/phase-1008-matched-plane-order/experiments/plane.txt"),
    "03-research/phase-1007-fixed-bin-monitor/checks/bins.py": ("afd85f038094028f8fe021e7f2eccfcf76ce3d74cd6f08da1ee925670be1e012", "03-research/phase-1007-fixed-bin-monitor/experiments/bins.txt"),
    "03-research/phase-1006-operational-monitor/checks/operational.py": ("61a7b9e93ac16119d179d02e4c761c26803c2ef949baaddf2143d5e3246eed3d", "03-research/phase-1006-operational-monitor/experiments/operational.txt"),
    "03-research/phase-1005-time-monitor-budget/checks/monitor.py": ("258cee6444633c501766a9584dd7464a1e9f0483a64469710603faea98a18428", "03-research/phase-1005-time-monitor-budget/experiments/monitor.txt"),
    "03-research/phase-1004-sampled-transfer-certificate/checks/grid.py": ("3ccfdf7baf34338cbe4b17e3f819b7593e632ffc901ef7de4e93f55cb391aae4", "03-research/phase-1004-sampled-transfer-certificate/experiments/grid.txt"),
    "03-research/phase-1003-physical-transfer-envelope/checks/transfer.py": ("a4027d6fa7407b37f53402bbf77e48be5e11b089ed00190e6e3b266091bca32b", "03-research/phase-1003-physical-transfer-envelope/experiments/transfer.txt"),
    "03-research/phase-1002-stationary-orientation/checks/reference.py": ("ebbbd0be1436522c6ae4f73382a3d090280dd4533d7e407fc63b60f53b3bfc0d", "03-research/phase-1002-stationary-orientation/experiments/reference.txt"),
    "03-research/phase-1001-blank-calibrated-coherence/checks/ratio.py": ("55c142ad1777385407959e35be6faf4472c3d8e1b64487285824be6fa542ccf3", "03-research/phase-1001-blank-calibrated-coherence/experiments/ratio.txt"),
    "03-research/phase-1000-coverage-recovery/checks/coverage.py": ("c9acadf0f3f099fd39c41989664ec9b285a8f6cc0164022b730bc156b486ff55", "03-research/phase-1000-coverage-recovery/experiments/coverage.txt"),
    "03-research/phase-999-aperture-phase-ceiling/checks/ceiling.py": ("d49182d76d45fc85cc9205ee7451acbd02db1f534eff59573892da6e5d339c41", "03-research/phase-999-aperture-phase-ceiling/experiments/ceiling.txt"),
    "03-research/phase-996-report-ideal-criterion/checks/laurent.py": ("552d81052a64bde33714ee2d26b47e1f92c3aa14254a4d65b78173940878d284", "03-research/phase-996-report-ideal-criterion/experiments/laurent.txt"),
    "03-research/phase-995-anchored-menu-criterion/checks/partition.py": ("1b58b6aa4f3d1466f545fd67021fb0bed126a8abc94a80d81806fdf2f63124ff", "03-research/phase-995-anchored-menu-criterion/experiments/partition.txt"),
    "03-research/phase-994-posterior-spectrum-law/checks/contrast.py": ("60d78476e30ac655ac33eb1fe9f0e21e591457cc6e36b080a22f0577e396804f", "03-research/phase-994-posterior-spectrum-law/experiments/contrast.txt"),
    "03-research/phase-993-asymmetric-record-geometry/checks/geometry.py": ("9793e939aec157dadecdfb39ca549594520096ba6496b45e89d5ac87752742ed", "03-research/phase-993-asymmetric-record-geometry/experiments/geometry.txt"),
    "03-research/phase-992-blind-report-calibration/checks/decoder.py": ("5f59e9a982bb08ffa779d23b4ddc427bfd431eba1ee46dea11ec8512557a7445", "03-research/phase-992-blind-report-calibration/experiments/decoder.txt"),
    "03-research/phase-991-noisy-pole-record/checks/report.py": ("c8cc45f376bed0c8d6a59f3dc70bd83620e3044da5d73b2a6a8d1d594a5fabfc", "03-research/phase-991-noisy-pole-record/experiments/report.txt"),
    "03-research/phase-980-one-line-sea-reference/checks/probes.py": ("574ed7f59ff961f071519a831da723dd8e8c110012093ea8ddd79427457c5194", "03-research/phase-980-one-line-sea-reference/experiments/probes.txt"),
    "03-research/phase-979-real-counter-exchange/checks/exchange.py": ("b1f3591b6f3579d41c1fc5f81085698758487e3dd431a90daa42dc07292966af", "03-research/phase-979-real-counter-exchange/experiments/exchange.txt"),
    "03-research/phase-978-coherence-information-floor/checks/floor.py": ("036045f8247e84b7ce989957f9b894edb34e1de30cf7361b317a262d75084d2b", "03-research/phase-978-coherence-information-floor/experiments/floor.txt"),
    "03-research/phase-977-shrinking-phase-budget/checks/budget.py": ("f95ae5fa91aca4103ab20e3099abb23e390fff780a70dc9e424205295a271811", "03-research/phase-977-shrinking-phase-budget/experiments/budget.txt"),
    "03-research/phase-972-longitudinal-anchor/checks/anchor.py": ("df7f6bc68d94652554c3f07cacfd89e83792276d7c9e86aef45b622cd30630f4", "03-research/phase-972-longitudinal-anchor/experiments/anchor.txt"),
    "03-research/phase-970-trine-bisector-rigidity/checks/bisector.py": ("9361c0ed9397940d7028f3fcfc2e196ed8036cbf9951f958560951042bca162e", "03-research/phase-970-trine-bisector-rigidity/experiments/bisector.txt"),
    "03-research/phase-966-irreducible-spin-memory/checks/qutrit.py": ("0aeced4ef84dd8a94b398d6a9b9baca8a6eba74ab98658d8e56e58610f4be06c", "03-research/phase-966-irreducible-spin-memory/experiments/qutrit.txt"),
    "03-research/phase-960-clipping-certificate/checks/clipping.py": ("25632fe14384810e63c044a97160e33e57e0d6d8bc82f09b50f39d4daf3b3490", "03-research/phase-960-clipping-certificate/experiments/clipping.txt"),
    "03-research/phase-957-matched-frame-skewness/checks/skew.py": ("405a2a52d092645015f01f2fe63283e7b4cb7f4de76adcb52772f2909a277470", "03-research/phase-957-matched-frame-skewness/experiments/skew.txt"),
    "03-research/phase-956-anisotropic-recovery-curvature/checks/curvature.py": ("2af357060cc8f7c621e523ab2d19ff621048901179b6f5bbc528b13e4d1b4947", "03-research/phase-956-anisotropic-recovery-curvature/experiments/curvature.txt"),
    "03-research/phase-942-two-axis-recovery-frontier/checks/frontier.py": ("a95dad80b31ee9fa528974668de635752d456ad4ba1761f80a5c376d61283666", "03-research/phase-942-two-axis-recovery-frontier/experiments/frontier.txt"),
    "03-research/phase-941-hidden-spin-parity/checks/parity.py": ("28ed3b44ecc5465130182f02c6b9d78ac79d81e41e5fab6e23acf066f5485c93", "03-research/phase-941-hidden-spin-parity/experiments/parity.txt"),
    "03-research/phase-940-spin-assisted-rail-reset/checks/reset.py": ("afb74925df306e13d5e0c1cb205e999a1b0ba3bdae84acc4c4567143962c9f3c", "03-research/phase-940-spin-assisted-rail-reset/experiments/reset.txt"),
    "03-research/phase-939-same-orbital-calibration/checks/transfer.py": ("c0fc58c977b455f0b861e3bb602137981e00cb87ecfef17b208ba57a5951efa7", "03-research/phase-939-same-orbital-calibration/experiments/transfer.txt"),
    "03-research/phase-938-spatial-rotation-audit/checks/bounds.py": ("02e2327e41e5e4d9f556dc98218cba4048b2866053d65468c88337abd345aa42", "03-research/phase-938-spatial-rotation-audit/experiments/bounds.txt"),
    "03-research/phase-937-blind-axis-audit/checks/audit.py": ("a92ceb3b5dc2b24d2da395e2383f86d903d0ebefa12508043524e56a22c917cf", "03-research/phase-937-blind-axis-audit/experiments/audit.txt"),
    "03-research/phase-936-orbital-side-information/checks/flags.py": ("45cdca10d2997c16ecba474bb79ed4602115e48d3be744cc4ad55404a807dc62", "03-research/phase-936-orbital-side-information/experiments/flags.txt"),
    "03-research/phase-935-localized-monitor-echo/checks/budget.py": ("6452c1dc111cce30856647cdb778af46243d52993149db7fae9dc86127b4cd58", "03-research/phase-935-localized-monitor-echo/experiments/budget.txt"),
    "03-research/phase-934-interaction-readout/checks/readout.py": ("2316f63dad9d83f97ff888a0d8d87a1b2851d9a3bfd7ce515e5097b08a3bf88c", "03-research/phase-934-interaction-readout/experiments/readout.txt"),
    "03-research/phase-933-quadratic-rail-collision/checks/gap.py": ("4e5ea1d159c151a781790d0162b51d832a8e6ea6f148f664bcae941a74925a2b", "03-research/phase-933-quadratic-rail-collision/experiments/gap.txt"),
    "03-research/phase-932-correlated-monitor-contrast/checks/contrast.py": ("fa9f2b4667bbab59ba372a1c2023de659068b0e8558704697b64ffda8a6cca9f", "03-research/phase-932-correlated-monitor-contrast/experiments/contrast.txt"),
    "03-research/phase-931-causal-monitor-lags/checks/slopes.py": ("dd900f182ba0315e979e0eda213afbb78870ffc58efff0319cc05500e5944962", "03-research/phase-931-causal-monitor-lags/experiments/slopes.txt"),
    "03-research/phase-930-noisy-environment-monitor/checks/monitor.py": ("0fa0506990680b1050e283cfca2664b00f0d064da6cb36d673888a5ec74fe481", "03-research/phase-930-noisy-environment-monitor/experiments/monitor.txt"),
    "03-research/phase-929-blind-bypass-orbits/checks/orbits.py": ("ffd1d991d1dad4229396bf3bb56a211e58f2989c48469bd72f434c2a8537ce4e", "03-research/phase-929-blind-bypass-orbits/experiments/orbits.txt"),
    "03-research/phase-928-bypass-harmonic-identifiability/checks/law.py": ("995754173a4398bb17e5913a145dca44931a528434cd45b4f9b084a478471a55", "03-research/phase-928-bypass-harmonic-identifiability/experiments/law.txt"),
    "03-research/phase-927-paid-transfer-tomography/checks/pilots.py": ("216a95533c018cd191a76b495a76abec4cad7e6f12f409fba047aa55a9ec2387", "03-research/phase-927-paid-transfer-tomography/experiments/pilots.txt"),
    "03-research/phase-926-slew-aperture-loader/checks/cells.py": ("8fbc974bfffc20e886651f56a07a47081d26dc6b5185632701ba8bdbd2fcd98e", "03-research/phase-926-slew-aperture-loader/experiments/cells.txt"),
    "03-research/phase-925-local-charge-compiler/checks/chain.py": ("3c0c70567feb281cc773fcd4d55bae5cb46351606dcfe96ea0486ad3cba0f256", "03-research/phase-925-local-charge-compiler/experiments/chain.txt"),
    "03-research/phase-924-harmonic-charge-paths/checks/paths.py": ("b89f022c198cfd6656fa2c18de96f46e05ad64f1759f5d6202dde3013652b102", "03-research/phase-924-harmonic-charge-paths/experiments/paths.txt"),
    "03-research/phase-922-bounded-pair-recycling/checks/reset.py": ("b4a2f9c77c697ba134db08eb687c6b44b51e08908dcf341ce53901ecff54b976", "03-research/phase-922-bounded-pair-recycling/experiments/reset.txt"),
    "03-research/phase-921-shared-pair-reference/checks/shift.py": ("41dec4edbc27b2402f5b8665f1fbb6f5e9b26808c7ba287d116bf2720a18edf2", "03-research/phase-921-shared-pair-reference/experiments/shift.txt"),
    "03-research/phase-917-energy-counter-resolution/checks/nodes.py": ("17a15e3fddf18fae361559abdabc051e78192d199204092d5df2f16b4d218843", "03-research/phase-917-energy-counter-resolution/experiments/nodes.txt"),
    "03-research/phase-914-recycled-tracking-memory/checks/span.py": ("618e3914ba8276a073a726e3e5fd560adbef720b31d32a046404143363f141c7", "03-research/phase-914-recycled-tracking-memory/experiments/span.txt"),
    "03-research/phase-913-minimax-drift-tracking/checks/minimax.py": ("770750e736bb5647f1baa432bb46e766779c1e62e56cf0c85bc658dfac61f854", "03-research/phase-913-minimax-drift-tracking/experiments/minimax.txt"),
    "03-research/phase-912-pilot-pair-extrapolation/checks/pairs.py": ("099297797eac697d20690a8cb6d96277a81c54287710ec5afe3c34e96248027d", "03-research/phase-912-pilot-pair-extrapolation/experiments/pairs.txt"),
    "03-research/phase-911-pilot-budget-converse/checks/budget.py": ("f4f82a01522ea7b94ddbc56822abe1dcc3f87843df2e768afd0c660fa5ca763f", "03-research/phase-911-pilot-budget-converse/experiments/budget.txt"),
    "03-research/phase-910-paid-phase-tracking/checks/tracking.py": ("e3e5e85d8d64eeb0a2285252a7514776e3bcff0c035c6b9c39d691607a8b2b73", "03-research/phase-910-paid-phase-tracking/experiments/tracking.txt"),
    "03-research/phase-909-shared-drifting-burst-clock/checks/drift.py": ("8f73eb2fa663be8475c91f8813cab0a9335477b0d4bac8bb3091a60ea656d96b", "03-research/phase-909-shared-drifting-burst-clock/experiments/drift.txt"),
    "03-research/phase-908-public-phase-routing/checks/public.py": ("a06318e07149ad3387e10307ee777ce6afe58abda24c67ba320be1b9eb12736b", "03-research/phase-908-public-phase-routing/experiments/public.txt"),
    "03-research/phase-907-burst-phase-broadcast/checks/phase.py": ("ea4a09aa74e36a3510425d32094105fc7dd9527e18f527a4214aa3793cd15788", "03-research/phase-907-burst-phase-broadcast/experiments/phase.txt"),
    "03-research/phase-906-burst-clock-links/checks/burst.py": ("4007451f8d4a64efe4adf45ff99b334ccd45753dbef6bf299229ab3ca7938337", "03-research/phase-906-burst-clock-links/experiments/burst.txt"),
    "03-research/phase-905-covariant-link-repair/checks/repair.py": ("563cf7f2d94fac60ee5f30d9e5ce05d3720e56038e3937dcaf8535eb634f9910", "03-research/phase-905-covariant-link-repair/experiments/repair.txt"),
    "03-research/phase-904-retimed-clock-path/checks/retime.py": ("596c01eb1e932b87ee607da78544c4b831e5cb38aa559e22a666cc85fb9bda68", "03-research/phase-904-retimed-clock-path/experiments/retime.txt"),
    "03-research/phase-903-swept-clock-interface/checks/sweep.py": ("ffee78f2f6a9679f2df45609487320ed1110fe76185ab36c2db7b8a2ea9f42ee", "03-research/phase-903-swept-clock-interface/experiments/sweep.txt"),
    "03-research/phase-902-local-pointer-erasure/checks/meter.py": ("eaf1ba9cf4bbee710f92cf5c44046eb7d1eb3312f13f176d73eae90a4b1ba315", "03-research/phase-902-local-pointer-erasure/experiments/meter.txt"),
    "03-research/phase-901-homogeneous-clock-learning/checks/learn.py": ("f9588590fc6a32970ffdced14663e017712c3c19db010655465cda6897d2397c", "03-research/phase-901-homogeneous-clock-learning/experiments/learn.txt"),
    "03-research/phase-900-single-chain-clock/checks/chain.py": ("eb57e3c993121646b889ded3e6fc74233607f25c138b2bf7a24f364d61bbc7c0", "03-research/phase-900-single-chain-clock/experiments/chain.txt"),
    "03-research/phase-899-feedback-clock-loading/checks/feedback.py": ("b68cb82e4712e101922039976a358e222376c3d1c2e950c2c78fb96f3cebe9b5", "03-research/phase-899-feedback-clock-loading/experiments/feedback.txt"),
    "03-research/phase-898-collective-clock-coupling/checks/collective.py": ("267bec868f1fe449a2b9d8c55192dfed9235ecc9145cf4f0259a34e4758b24ab", "03-research/phase-898-collective-clock-coupling/experiments/collective.txt"),
    "03-research/phase-897-slew-limited-clock-gates/checks/gates.py": ("dfd42d1ec812eef249f1bb0404b888ecf7f128ec8549529e971b3b007db06c1f", "03-research/phase-897-slew-limited-clock-gates/experiments/gates.txt"),
    "03-research/phase-896-mixed-token-clock/checks/mixed.py": ("041ffe95299b28e2990b4f7a39fb85f4b7f025ebcec956691a6c0b99a9c5c480", "03-research/phase-896-mixed-token-clock/experiments/mixed.txt"),
    "03-research/phase-895-causal-filter-completion/checks/network.py": ("c7425ac3f8835bd2cb1ebb90375f7f77111ff89088f6e614322b5356b37b181b", "03-research/phase-895-causal-filter-completion/experiments/network.txt"),
    "03-research/phase-894-finite-response-harvest/checks/response.py": ("73e5b08899e2db3bf109738b4fe4ff47670c60573cbbcb89361868f5ab752519", "03-research/phase-894-finite-response-harvest/experiments/response.txt"),
    "03-research/phase-893-causal-clock-harvest/checks/walk.py": ("b79c39c8f6765fedfecc1bf23678d10552b3ac8a55ba0f64eb9809de27abfda1", "03-research/phase-893-causal-clock-harvest/experiments/walk.txt"),
    "03-research/phase-892-shared-clock-correlation/checks/shared.py": ("95fd064962373521b2a410afe0f4bb707000b5283e5a793bf010ebbb213a90d6", "03-research/phase-892-shared-clock-correlation/experiments/shared.txt"),
    "03-research/phase-891-finite-clock-band-cost/checks/cost.py": ("3797b7acbb0553c7e27b86119d814f43b160df251bd7f006fdce91733130728c", "03-research/phase-891-finite-clock-band-cost/experiments/cost.txt"),
    "03-research/phase-890-positive-band-emission/checks/band.py": ("9f7f5e34c02edcc5502d97f8b8d10cee2a4bda786595c705448844f3c51e606b", "03-research/phase-890-positive-band-emission/experiments/band.txt"),
    "03-research/phase-889-causal-port-calibration/checks/calibrate.py": ("de3f546643317334609fb0be84b7cdd3ac9a78bf03b87f3e990dbc3c033bc38c", "03-research/phase-889-causal-port-calibration/experiments/calibrate.txt"),
    "03-research/phase-888-finite-passive-aperture/checks/aperture.py": ("02c4e8f6fc09be205385aa590248900a2ebc5d61b9b08abdbb56eaeb32074b11", "03-research/phase-888-finite-passive-aperture/experiments/aperture.txt"),
    "03-research/phase-887-duration-contrast-threshold/checks/width.py": ("00a4b2413fa12a7b0950431ebb29745a31dc49ea222a07b826f320d64e5c813c", "03-research/phase-887-duration-contrast-threshold/experiments/width.txt"),
    "03-research/phase-886-finite-clock-support/checks/support.py": ("dec5651aabaf3dea862fc4cd7bfefdd5765520a7c5c90af49388683696e5e640", "03-research/phase-886-finite-clock-support/experiments/support.txt"),
    "03-research/phase-883-multiphase-energy-frontier/checks/frontier.py": ("4cb53c888eadd334c5c3b2814c7b493054c10b9f0a2a2beafdc2dc0928b9efbf", "03-research/phase-883-multiphase-energy-frontier/experiments/frontier.txt"),
    "03-research/phase-882-three-rail-variational/checks/three.py": ("8deec7c6280f2d93b2dc103f77374f173cb348c7b6baaf0d24d2f6ee0017f9d5", "03-research/phase-882-three-rail-variational/experiments/three.txt"),
    "03-research/phase-881-two-rail-transition/checks/moments.py": ("613f3bad1b3aef2892a2ddaf67424e9d35896a2be807afeb83591d2cca410ed8", "03-research/phase-881-two-rail-transition/experiments/moments.txt"),
    "03-research/phase-879-kinetic-reference-activation/checks/kinetic.py": ("18dd9f2b2e014ccf76287cb8dc0bd17fcc7f058b071311fa96d9735380665087", "03-research/phase-879-kinetic-reference-activation/experiments/kinetic.txt"),
    "03-research/phase-878-approximate-independent-errors/checks/suffix.py": ("9405253530c955dd6167bae788a498c889cb63f693cf840a6b0b6a1266c5d42f", "03-research/phase-878-approximate-independent-errors/experiments/suffix.txt"),
    "03-research/phase-877-joint-error-resources/checks/cost.py": ("498f2c405f6fdc3f49547f9da92b63425b18ec1828f6252f283e5939b9a89641", "03-research/phase-877-joint-error-resources/experiments/cost.txt"),
    "03-research/phase-876-branching-phase-memory/checks/tree.py": ("adb3aaacffdd0fc2ef1443732ea6e6943b58f2f560fcb10b36def57834ba9cb7", "03-research/phase-876-branching-phase-memory/experiments/tree.txt"),
    "03-research/phase-873-coherence-contraction/checks/decay.py": ("d4c0d39be57a4054bec14e3e4cec34e1cdcd768ec6d6b17990b6631a60f086c3", "03-research/phase-873-coherence-contraction/experiments/decay.txt"),
    "03-research/phase-872-stationary-ladder/checks/recycle.py": ("fde6e3d76d9e53147e8213b633f614e34888d75edb254879f910a6da305204e1", "03-research/phase-872-stationary-ladder/experiments/recycle.txt"),
    "03-research/phase-871-soft-ladder-reset/checks/reset.py": ("f1e7b274e4efd23587c59a551a0b512f536551466153a15d5cbf4321fff1209b", "03-research/phase-871-soft-ladder-reset/experiments/reset.txt"),
    "03-research/phase-869-confidence-square-bound/checks/square.py": ("892274b622a43d233fb102abaf365edc3a630e3610c5b61a6e9508d4f95b740e", "03-research/phase-869-confidence-square-bound/experiments/square.txt"),
    "03-research/phase-868-static-reference-readout/checks/ladder.py": ("fa8e4a7d2d3d2ff32750f5e0b4878a86740d08df4ccc205557c272c5ea10d4cd", "03-research/phase-868-static-reference-readout/experiments/ladder.txt"),
    "03-research/phase-867-local-sideband-converter/checks/switch.py": ("9fd174d539f25dd7c4e2be4bc5021b0e91c37d4791b23d540d547b7cfc3ce288", "03-research/phase-867-local-sideband-converter/experiments/switch.txt"),
    "03-research/phase-866-gated-timing-noise/checks/gate.py": ("a7a1dc5c10fe4932aa17a0b7c3f44074d552791f40b1ecf6ae6c22108e9d21bc", "03-research/phase-866-gated-timing-noise/experiments/gate.txt"),
    "03-research/phase-865-arrival-phase-record/checks/labels.py": ("17920cd5a28e97d4e1bb6554a3119ab512a99d0b2f6cf6dd90677965898c7641", "03-research/phase-865-arrival-phase-record/experiments/labels.txt"),
    "03-research/phase-863-differential-clock-link/checks/link.py": ("0217121c20761c4b6873622f0c9c31d9eb2e1f04464ba0164e6d54d3220cea0b", "03-research/phase-863-differential-clock-link/experiments/link.txt"),
    "03-research/phase-862-finite-phase-controls/checks/finite.py": ("3cd268b5190fb3cbd32b2387b15bfe075a9b73d4b5496936990489ff8c124cd4", "03-research/phase-862-finite-phase-controls/experiments/finite.txt"),
    "03-research/phase-861-local-phase-feedback/checks/local.py": ("f6d2c324765c66415b1678889fd9a8c643ac3b6dcfc74c3afac0b98fb74b531b", "03-research/phase-861-local-phase-feedback/experiments/local.txt"),
    "03-research/phase-860-product-phase-pilots/checks/pilot.py": ("85cc07eb4ab17322f440edebed01b36dc9056d70df45229b090af33868457799", "03-research/phase-860-product-phase-pilots/experiments/pilot.txt"),
    "03-research/phase-859-shared-phase-budget/checks/phase.py": ("9e7499c25fcb41be2e6e32143eef7f8da3e190362fa188f0fbfee54f29150f04", "03-research/phase-859-shared-phase-budget/experiments/phase.txt"),
    "03-research/phase-858-primary-record-guard/checks/guard.py": ("b0a64c5c7670dab9699a9246af6bf892d8235fffe5150131660970f027ee1c4f", "03-research/phase-858-primary-record-guard/experiments/guard.txt"),
    "03-research/phase-856-weight-syndrome/checks/residue.py": ("91ff10b0e421e53b139a8871251af6a492225fe8a83026d608df4cb0e76b8756", "03-research/phase-856-weight-syndrome/experiments/residue.txt"),
    "03-research/phase-855-diagonal-spin-pooling/checks/diagonal.py": ("f438f85235a4e7065abc878349fd167af1d2d4992133c54c0b63a9f2c4e26891", "03-research/phase-855-diagonal-spin-pooling/experiments/diagonal.txt"),
    "03-research/phase-854-balanced-reference-pooling/checks/pool.py": ("2b39407ed9c334f6595c1463a6a59d24ce432715bb21ad5bd85aeb985255574a", "03-research/phase-854-balanced-reference-pooling/experiments/pool.txt"),
    "03-research/phase-853-relational-terminal/checks/reference.py": ("a6528cee1a880d6c9c88bc2b9c8f6f98f3ab806526e033ffcf870fa2f2a0681d", "03-research/phase-853-relational-terminal/experiments/reference.txt"),
    "03-research/phase-852-spin-sum-audit/checks/labels.py": ("db75a731ee0f14c3136032b15f904edc59eea8f603c33a93386ee37ac95f7fa9", "03-research/phase-852-spin-sum-audit/experiments/labels.txt"),
    "03-research/phase-851-delayed-signal-audit/checks/prefix.py": ("466b492e652e75d8595b0449ade76aa0d386611b55508c14364ce73d570782cf", "03-research/phase-851-delayed-signal-audit/experiments/prefix.txt"),
    "03-research/phase-850-audited-collective-gap/checks/audit.py": ("3a353c56b5387baec169a116a16ede4705fd276286ea40feff85c3b1ad58cc7e", "03-research/phase-850-audited-collective-gap/experiments/audit.txt"),
    "03-research/phase-849-pointer-phase-noise/checks/noise.py": ("d25b2b0ed436061ec52070559e77f366a303a425dd8e7b7ed3733ddfa29845da", "03-research/phase-849-pointer-phase-noise/experiments/noise.txt"),
    "03-research/phase-848-collective-disk-limit/checks/pointer.py": ("d351f0284dbf7c4ed331be9c4d5561bdc02e729d7757743d3cd8efc4b152d654", "03-research/phase-848-collective-disk-limit/experiments/pointer.txt"),
    "03-research/phase-847-disk-information-ceiling/checks/cost.py": ("cb2c153577f3fd9ed251da3ce854813108a2b908a3e90b6ebe38eed134ab4795", "03-research/phase-847-disk-information-ceiling/experiments/cost.txt"),
    "03-research/phase-844-blind-disk-calibration/checks/blind.py": ("b8529c6f92106fd3e2412e71c866311e7c0848275ec80cee6dc7835fdd7a98b3", "03-research/phase-844-blind-disk-calibration/experiments/blind.txt"),
    "03-research/phase-843-intrinsic-disk-pilot/checks/pilot.py": ("1146d36f914606cc713c0f329d82fe87f56fe7ee06e4f528f607ecd368587ee3", "03-research/phase-843-intrinsic-disk-pilot/experiments/pilot.txt"),
    "03-research/phase-841-private-disk-certificate/checks/certificate.py": ("6b192b66b8a03a3562342a54a17a017b3f00b9d0ce8792766563b3749cc03f26", "03-research/phase-841-private-disk-certificate/experiments/certificate.txt"),
    "03-research/phase-837-sea-grating-collapse/checks/sea.py": ("ca95232e9907065a30c9d88fd7d57ca8bc2de456c98f022225446d46e03e8747", "03-research/phase-837-sea-grating-collapse/experiments/sea.txt"),
    "03-research/phase-836-edge-grating/checks/edge.py": ("70a4f8d2d1a0c8af028fd8d1028585b097d9cbc081f864a06ce47f3912ff58a4", "03-research/phase-836-edge-grating/experiments/edge.txt"),
    "03-research/phase-823-shared-bath/checks/bath.py": ("ade6d24ca82e651f957df55dbfa13ff14caecc25ae7704a8fc68d4e9ee1b9131", "03-research/phase-823-shared-bath/experiments/bath.txt"),
    "03-research/phase-822-distributed-actuation/checks/actuator.py": ("3830abfbd3473e632282356b28a6c9ded4897c67f353b66a5688bf642dfbb4f6", "03-research/phase-822-distributed-actuation/experiments/actuator.txt"),
    "03-research/phase-821-same-source/checks/source.py": ("793387afdece658a28a77fc063f1b4ba873fc85126fcb2033255918e30aa2e23", "03-research/phase-821-same-source/experiments/source.txt"),
    "03-research/phase-820-calibration-transfer/checks/mismatch.py": ("91fda52a5c00d6d098ed4354af1d48cc0c824f9360f40dc5efeb16df82334ab2", "03-research/phase-820-calibration-transfer/experiments/mismatch.txt"),
    "03-research/phase-819-blind-field-calibration/checks/blind.py": ("5cd3551dc6b5377ac7751a079f768dd7948d4b359ad35007fad15b7c1fcc9d23", "03-research/phase-819-blind-field-calibration/experiments/blind.txt"),
    "03-research/phase-818-staggered-field/checks/field.py": ("75b9a3cb280d3a0be5756de92eaaef91c1f6dc63dcc5659439868dce0b133db1", "03-research/phase-818-staggered-field/experiments/field.txt"),
    "03-research/phase-817-finite-clock-design/checks/menu.py": ("1e3c340af129707f2ce4727197991e7673239d94588e9d2cb45d3520375ff229", "03-research/phase-817-finite-clock-design/experiments/menu.txt"),
    "03-research/phase-816-clock-rigidity/checks/rigid.py": ("160deeb6fc8891e4b708f005c5b8d28556f670041bc7dfbce177b3d46910c978", "03-research/phase-816-clock-rigidity/experiments/rigid.txt"),
    "03-research/phase-815-private-timing/checks/timing.py": ("d6738f3f38c4c717bef86b34b1554cb04d459e1900334cf5636476c7fa8d3702", "03-research/phase-815-private-timing/experiments/timing.txt"),
    "03-research/phase-814-clock-stagger/checks/clock.py": ("8eaa6c8343e8742593767cc6edd3de2b4ee9b8a0d0c50d9124931ee91ee94d5b", "03-research/phase-814-clock-stagger/experiments/clock.txt"),
    "03-research/phase-813-triple-obstruction/checks/triple.py": ("767bdc518fb0b592ecdd8363771dcd88bf2dd3f6c3d753540e47eea1d20048fd", "03-research/phase-813-triple-obstruction/experiments/triple.txt"),
    "03-research/phase-812-differential-skew/checks/skew.py": ("7f992f5f6beeda735d5f542c6c32fd5055cb9f1b713fb79a6a5d8dcfdfda407d", "03-research/phase-812-differential-skew/experiments/skew.txt"),
    "03-research/phase-811-harmonic-drift/checks/arc.py": ("50c40557f9ce8e8a63a102e3c5ac23f8b763ce87c760377a33e6aa22dba71f38", "03-research/phase-811-harmonic-drift/experiments/arc.txt"),
    "03-research/phase-810-quantum-threshold/checks/score.py": ("dd31660da00893d5d7f3275a95c985712ed82750fe0a32673b69493a0eb4ec3d", "03-research/phase-810-quantum-threshold/experiments/score.txt"),
    "03-research/phase-809-threshold-filter/checks/filter.py": ("e22f2d9769e7eca64bd068684b085222b90e69beadf288445b0352990dbf4be7", "03-research/phase-809-threshold-filter/experiments/filter.txt"),
    "03-research/phase-808-long-reference/checks/knots.py": ("f55f10119d7f10e2f79aa6567d258f4f142d7444432e8beb31b19b0c6addfcde", "03-research/phase-808-long-reference/experiments/knots.txt"),
    "03-research/phase-807-moving-reference/checks/moving.py": ("b27dc53118522c048c01fbf139517014592f40ea499fef83fce30c66b0223897", "03-research/phase-807-moving-reference/experiments/moving.txt"),
    "03-research/phase-806-block-phase-drift/checks/drift.py": ("fb99b6496e58d607acf1ca8e1c062b46be725a169b98834e2ba8bcb9ac41daa6", "03-research/phase-806-block-phase-drift/experiments/drift.txt"),
    "03-research/phase-805-collective-phase-frontier/checks/frontier.py": ("463faf623a08795e8071e0e5774bf670418ada3a72793187f60a0a0fdc0bb362", "03-research/phase-805-collective-phase-frontier/experiments/frontier.txt"),
    "03-research/phase-804-paid-phase-transfer/checks/transfer.py": ("2e719f67bfa974546808dcc2ff4c85a0412037d684a408e9234fe903fe08c5bb", "03-research/phase-804-paid-phase-transfer/experiments/transfer.txt"),
    "03-research/phase-803-quantum-record-recovery/checks/quantum.py": ("f781bf4cbe9df6cd82285fb6f745439831421a5131372f17af749e9828ae6313", "03-research/phase-803-quantum-record-recovery/experiments/quantum.txt"),
    "03-research/phase-802-two-point-recovery/checks/recovery.py": ("2ff02ef496518e0872759db8cafda94358977b8d04a474cf08218ae306477313", "03-research/phase-802-two-point-recovery/experiments/recovery.txt"),
    "03-research/phase-801-residual-coherence/checks/residual.py": ("abdbb44d81e238da16f918c5dcb97e1a3f5fac3345f4c83e247210d1929df053", "03-research/phase-801-residual-coherence/experiments/residual.txt"),
    "03-research/phase-800-conversion-order/checks/order.py": ("f122d8bbb3161fc451de4633c6ebd06c96bd47d5b5bef83ef3be3954b491d312", "03-research/phase-800-conversion-order/experiments/order.txt"),
    "03-research/phase-799-conversion-dephasing/checks/dephase.py": ("100b1740c33a5b893aa5a5e4725071cfb560779a79a1b4faa6f45d624d1bc410", "03-research/phase-799-conversion-dephasing/experiments/dephase.txt"),
    "03-research/phase-798-phase-randomized-memory/checks/kicks.py": ("f5848d34d034fcf370f073c92537373a20606e294481f3e5846a83db3f912b3d", "03-research/phase-798-phase-randomized-memory/experiments/kicks.txt"),
    "03-research/phase-797-finite-storage-life/checks/lifetime.py": ("4691f768c60f11abbd6fb19cb20b2be6a157d75dd360339ca0f68bcba235e6eb", "03-research/phase-797-finite-storage-life/experiments/lifetime.txt"),
    "03-research/phase-796-matched-memory/checks/equal.py": ("e7136f0d5d314686a5b2378d49cb197f6763d8dc38d0e513298d399b7957545b", "03-research/phase-796-matched-memory/experiments/equal.txt"),
    "03-research/phase-795-protected-capture/checks/memory.py": ("c6c40e97948a896de6040058cb70082ac788ad6c4220767866fb11918c25da39", "03-research/phase-795-protected-capture/experiments/memory.txt"),
    "03-research/phase-794-finite-survivor-risk/checks/finite.py": ("bbc842765bb87840ef812b80ed8799dd6c80debc3d1080ebb97a34b78a317ced", "03-research/phase-794-finite-survivor-risk/experiments/finite.txt"),
    "03-research/phase-793-sequential-scales/checks/rounds.py": ("68a538402c4b94c214ff66bad53158718215fd2316567327b0ee96f60310d1be", "03-research/phase-793-sequential-scales/experiments/rounds.txt"),
    "03-research/phase-792-mixture-calibration/checks/design.py": ("772d5238d7d31e5bc476823cd6997db604f749cf156b7156c049a73e4d1015b8", "03-research/phase-792-mixture-calibration/experiments/design.txt"),
    "03-research/phase-791-ordered-reset/checks/order.py": ("d45cf05e1e56edfc18b2b08aa082a588e8b7f83bc4cfc195d12499a678d160a2", "03-research/phase-791-ordered-reset/experiments/order.txt"),
    "03-research/phase-790-clock-transfer/checks/clock.py": ("c53bfbcbf0dd65a8d496b5772e04fb039aae307da3b7abc3faf5a88d131e86ca", "03-research/phase-790-clock-transfer/experiments/clock.txt"),
    "03-research/phase-789-finite-control-synthesis/checks/mesh.py": ("ac6384da165772ddf7aa4d1fd0baf62cb0454954666922752e764df4256c9b38", "03-research/phase-789-finite-control-synthesis/experiments/mesh.txt"),
    "03-research/phase-788-adaptive-harmonic-readout/checks/readout.py": ("87627999b909aae62349dae69b1b71f2c1af5ae231174f2ce4e091dee29c4328", "03-research/phase-788-adaptive-harmonic-readout/experiments/readout.txt"),
    "03-research/phase-787-harmonic-information/checks/harmonic.py": ("4895e73e6e3dcbc163b94f424b1e6522c806989e05bc2fa85d7916e135251a74", "03-research/phase-787-harmonic-information/experiments/harmonic.txt"),
    "03-research/phase-786-mask-information/checks/masks.py": ("63d5993175657cfcd9128ebf05a630ad150db4cf68912e94b6830a0270f012e6", "03-research/phase-786-mask-information/experiments/masks.txt"),
    "03-research/phase-785-common-burst/checks/burst.py": ("a3403df92f1c982354dc03961f6a9be4020a54c21d48848e8adedb7a864a8958", "03-research/phase-785-common-burst/experiments/burst.txt"),
    "03-research/phase-784-false-occupancy/checks/flags.py": ("e9b21a2afe56051ab1f36e9eaf59937004d6e4d0d074edc983f8d0ba572bd0c4", "03-research/phase-784-false-occupancy/experiments/flags.txt"),
    "03-research/phase-783-noisy-survivor-frontier/checks/background.py": ("afb0ff3552494889bd60dbb81e8dbb0d6ff82122b46a5f5dae42d7897a2fb556", "03-research/phase-783-noisy-survivor-frontier/experiments/background.txt"),
    "03-research/phase-782-survivor-frontier/checks/sectors.py": ("b8052658db94154e326e2f8f04f50e812f6d460a037d6ea9622b37e4de4aa3a9", "03-research/phase-782-survivor-frontier/experiments/sectors.txt"),
    "03-research/phase-781-loss-during-control/checks/speed.py": ("e3819778e4c223a8891689e5d86eb71f845e944721640cdf9d44d2b59f79c292", "03-research/phase-781-loss-during-control/experiments/speed.txt"),
    "03-research/phase-780-before-attenuation/checks/loss.py": ("5f75b10bbad2c56b0677088267b09bbd3fdc9aec0cc83087d9db8c01bd0ffd6b", "03-research/phase-780-before-attenuation/experiments/loss.txt"),
    "03-research/phase-779-local-pair-minimax/checks/risk.py": ("46a8f4a0a9ba221eb05a9ccbd6b65cbe57e021d5cada25ba08ae5678af0e3e84", "03-research/phase-779-local-pair-minimax/experiments/risk.txt"),
    "03-research/phase-778-drift-quotient/checks/quotient.py": ("631ec6c18423cb7ef9da785ad53c9c50b0fdf9775e26d817debfa5d96e594c5d", "03-research/phase-778-drift-quotient/experiments/quotient.txt"),
    "03-research/phase-777-adaptive-phase-reference/checks/align.py": ("baaba28d1f1809b10559e0d59e2e57cac1c4f688cbb1fcdf1f885ec0b7421f18", "03-research/phase-777-adaptive-phase-reference/experiments/align.txt"),
    "03-research/phase-776-shared-phase-record/checks/frame.py": ("ff183573499c95d26d2625af54dd6ca5ff6184efa692eff20c5d743c15dea51e", "03-research/phase-776-shared-phase-record/experiments/frame.txt"),
    "03-research/phase-775-paid-switch-audit/checks/switch.py": ("cbfc9787c150f5c29122202ad3fa10c245ee51d2c8aa21d2977c52cf98d2ed2e", "03-research/phase-775-paid-switch-audit/experiments/switch.txt"),
    "03-research/phase-774-symmetrized-analyzers/checks/twirl.py": ("ae23f227d2e3da99ca6b9ed4290a93140c45fcc76bfd98a66052b931b5c27276", "03-research/phase-774-symmetrized-analyzers/experiments/twirl.txt"),
    "03-research/phase-773-loss-witness/checks/witness.py": ("5532a1726256900db63db60f46404176b5e091729a26ea78526e0295b382d9df", "03-research/phase-773-loss-witness/experiments/witness.txt"),
    "03-research/phase-772-noisy-exchange/checks/noise.py": ("a225fd1ee2935241f3235778c1206006c1400e34cc10053067dfa41cef71d695", "03-research/phase-772-noisy-exchange/experiments/noise.txt"),
    "03-research/phase-771-exchange-storage/checks/storage.py": ("07a80c5bf2651b1248b9d653930b98c90a6e02e0050ce5b340df1076740f3449", "03-research/phase-771-exchange-storage/experiments/storage.txt"),
    "03-research/phase-770-resonant-orbital-exchange/checks/exchange.py": ("74aa55efbea35175fcc3171eee2abcc30b06fbd595ca55213ee46ffd0e79db6b", "03-research/phase-770-resonant-orbital-exchange/experiments/exchange.txt"),
    "03-research/phase-769-axial-capacitance/checks/axial.py": ("e9e425cf1cae716a5a427c4d6479a8ffbf4a65e35b4abe088acc60cb437df076", "03-research/phase-769-axial-capacitance/experiments/axial.txt"),
    "03-research/phase-768-energy-shift-frontier/checks/energy.py": ("e41a42a91728b0b22c0552ddf9de9e348331024d899124b34a4fd4449e34f1a1", "03-research/phase-768-energy-shift-frontier/experiments/energy.txt"),
    "03-research/phase-767-smooth-contact/checks/lobes.py": ("d52794bf2d2c2dbf86820511bb3b4d74de5a7720af76808e3243f0cf1dd0f36f", "03-research/phase-767-smooth-contact/experiments/lobes.txt"),
    "03-research/phase-766-multimode-loss-stability/checks/stability.py": ("e663b66bee41857719dc8510a1c60397439f8ba7f98b357e04c55e0afc444f44", "03-research/phase-766-multimode-loss-stability/experiments/stability.txt"),
    "03-research/phase-765-detuning-reversal/checks/reverse.py": ("cdb282fb1c830088d3f50556ea672b0e1c71f34f8d83c1f25c593d59af688e77", "03-research/phase-765-detuning-reversal/experiments/reverse.txt"),
    "03-research/phase-764-resonant-local-contact/checks/contact.py": ("0968360eb471d17775a68b040d743feffa10dfce4907fa78f58613d10f3a8f35", "03-research/phase-764-resonant-local-contact/experiments/contact.txt"),
    "03-research/phase-763-matched-orbital-ports/checks/ports.py": ("1f9bb9f9d842ecc6fcb266b5f4af6010af2607db955d4fc09d455570efaeab90", "03-research/phase-763-matched-orbital-ports/experiments/ports.txt"),
    "03-research/phase-762-exceptional-modes/checks/rank.py": ("ad08428982a7120e270b4db5f282921917b6ea763d70344711b38375a4a0c4e7", "03-research/phase-762-exceptional-modes/experiments/rank.txt"),
    "03-research/phase-761-moment-envelope/checks/moment.py": ("6a05740d8485bd659958d60373f3f4ad9d93fc062252756732a328da52fd06fe", "03-research/phase-761-moment-envelope/experiments/moment.txt"),
    "03-research/phase-760-accepted-pilot-audit/checks/audit.py": ("dc08b9551e6dd258ee2431a2c99b796f68e328607b05c55d4a484e1e0dc4b4b7", "03-research/phase-760-accepted-pilot-audit/experiments/audit.txt"),
    "03-research/phase-759-fading-access/checks/fading.py": ("74d0e0c86fd4c81195d5959cf7c0d0563951bd30cf95558c426ac678dc6ff345", "03-research/phase-759-fading-access/experiments/fading.txt"),
    "03-research/phase-758-unmasked-disk-risk/checks/risk.py": ("618919a8bb164dcc94022c525bb926edfaffbbb3d823d7a2b2cb55eb5d1b66a7", "03-research/phase-758-unmasked-disk-risk/experiments/risk.txt"),
    "03-research/phase-757-spectator-array/checks/array.py": ("cc1c1b45cca95ba96f9fee826e8527d8ebd73b482c28dde654b4c8ff716d5f99", "03-research/phase-757-spectator-array/experiments/array.txt"),
    "03-research/phase-756-confined-collisions/checks/dots.py": ("4422de5cbd3d8079f763685f99cc18edc3904580799631cc065708d346151f70", "03-research/phase-756-confined-collisions/experiments/dots.txt"),
    "03-research/phase-755-collision-frontier/checks/frontier.py": ("609b54e57be82f086ff8f158d4afddff0e79d90c8cccd05b675a809af1dad48f", "03-research/phase-755-collision-frontier/experiments/frontier.txt"),
    "03-research/phase-754-interacting-loss-budget/checks/car.py": ("2ceceed9066663578ea9910dc608ea2f3800549e0e919a3bc27803eb91e3a7f1", "03-research/phase-754-interacting-loss-budget/experiments/car.txt"),
    "03-research/phase-753-quadratic-sea-law/checks/order.py": ("75fa8066a76f163f28c4f4a0cccf087a621fb964342ea0a261185702cbcaddf0", "03-research/phase-753-quadratic-sea-law/experiments/order.txt"),
    "03-research/phase-752-sea-loss-order/checks/sea.py": ("3473e8aef02359d9fccc7dcc303feb5f674d135afcb3b5828c0bd430c44e98db", "03-research/phase-752-sea-loss-order/experiments/sea.txt"),
    "03-research/phase-751-background-budget/checks/budget.py": ("8891a7a608eda13b42811990c8637e8691a8498423a3d253750c27f084dde776", "03-research/phase-751-background-budget/experiments/budget.txt"),
    "03-research/phase-750-exchange-ceiling/checks/ceiling.py": ("5fcc18d62ffa48a9e4ab1cc17a3aac7889bd1c88fdd29bd687a446fcb806510c", "03-research/phase-750-exchange-ceiling/experiments/ceiling.txt"),
    "03-research/phase-749-dephased-counts/checks/dephase.py": ("9961d8574afa65f9c15a0fd8715111e08e3b9c950fcff228fe5e008c42c12985", "03-research/phase-749-dephased-counts/experiments/dephase.txt"),
    "03-research/phase-748-complex-sea-reference/checks/complex.py": ("78c0fb839d8b2de126a9fc1377fd6c9fff264a72315264a239f13ead57a844ae", "03-research/phase-748-complex-sea-reference/experiments/complex.txt"),
    "03-research/phase-747-signed-memory-algebra/checks/algebra.py": ("850d0f0cff1117554f67967102c125891345c8a56ed375eef72bf118a2ce776e", "03-research/phase-747-signed-memory-algebra/experiments/algebra.txt"),
    "03-research/phase-746-sea-calibrated-buffer/checks/sea.py": ("79bbcdbc0f08129592ead43b33107eba26213ded48fe3b8a9db63beeaa7169c2", "03-research/phase-746-sea-calibrated-buffer/experiments/sea.txt"),
    "03-research/phase-745-buffer-calibration/checks/calibrate.py": ("bce37d6dcb50832c36174b815265143322d9dc7c876b8f89c3e621e355be86c6", "03-research/phase-745-buffer-calibration/experiments/calibrate.txt"),
    "03-research/phase-744-coherent-mode-buffer/checks/buffer.py": ("f7bfedae6bcea0de502564ebee0194c76c063902dcbc0b861bf2475e0ce5c232", "03-research/phase-744-coherent-mode-buffer/experiments/buffer.txt"),
    "03-research/phase-743-temporal-routing/checks/router.py": ("ab04ddede8034f8f5c477a2aecd1b5ec1e67cdc2f4bc8dd3607854a31e885848", "03-research/phase-743-temporal-routing/experiments/router.txt"),
    "03-research/phase-742-vacuum-split-information/checks/split.py": ("47a403f46f101c7b9c7252b0d334f39b1082e84a7f0d99af4bc5f013a2e17471", "03-research/phase-742-vacuum-split-information/experiments/split.txt"),
    "03-research/phase-741-adaptive-information/checks/info.py": ("61f772654d10765dadd9b9a428020b5e18553b6b86a3123271834a29e86aee0c", "03-research/phase-741-adaptive-information/experiments/info.txt"),
    "03-research/phase-740-trine-response/checks/response.py": ("9124f5b4a70e5afcabe6827c7344dc3ae387b055b1ec504cef16ef8eb21dd069", "03-research/phase-740-trine-response/experiments/response.txt"),
    "03-research/phase-739-trine-synthesis/checks/load.py": ("00a0cf4deb748284f3b63076ddb52d3e8bd6948d7af88ad9a7fa1e5e75d2e4b6", "03-research/phase-739-trine-synthesis/experiments/load.txt"),
    "03-research/phase-738-matched-plane-risk/checks/plane.py": ("01e20982edd09056319ddfde0e6f7189a5135b1471ae02cd3cbffdae43b14fb8", "03-research/phase-738-matched-plane-risk/experiments/plane.txt"),
    "03-research/phase-737-finite-band-risk/checks/atom.py": ("3cc76c1e14b2d0dca10abad3001d641ab41a44a4bed67c3e11c27fa6445ba320", "03-research/phase-737-finite-band-risk/experiments/atom.txt"),
    "03-research/phase-737-finite-band-risk/checks/cross.py": ("22ad22ad8c503296375051c401a78d597f96d28169faeed52d8ef8bec64616de", "03-research/phase-737-finite-band-risk/experiments/cross.txt"),
    "03-research/phase-737-finite-band-risk/checks/streams.py": ("0609067d3ace9d74c10e854b7badf31fcb6811441c717a4da469eed3eedcadd1", "03-research/phase-737-finite-band-risk/experiments/streams.txt"),
    "03-research/phase-737-finite-band-risk/checks/strip.py": ("e3afde713a2ddc838cd238d283ed09b4b783f2672a741d024c7735e947a2dd7f", "03-research/phase-737-finite-band-risk/experiments/strip.txt"),
    "03-research/phase-737-finite-band-risk/checks/horizon.py": ("adc039b733423847730978620fc1951aa9aef2e4a2f99654d47b80a114466a95", "03-research/phase-737-finite-band-risk/experiments/horizon.txt"),
    "03-research/phase-737-finite-band-risk/checks/tree.py": ("60c55bbf414528acafaa4e60d66b78fa2f50f9763e03cb5352e16cb307d9fed1", "03-research/phase-737-finite-band-risk/experiments/tree.txt"),
    "03-research/phase-737-finite-band-risk/checks/record.py": ("b3e159190e8c1be941f4929e828979062431c8f1d3a1a2859b672d9db622bf26", "03-research/phase-737-finite-band-risk/experiments/record.txt"),
    "03-research/phase-737-finite-band-risk/checks/field.py": ("c5d99a86cba23be4795ed5be4879a8b1d09af911396c333b232a5591f3d65e3f", "03-research/phase-737-finite-band-risk/experiments/field.txt"),
    "03-research/phase-737-finite-band-risk/checks/smooth.py": ("7095b7c71c78e4cc2b49a16a334c5115d87c9955649d96b4bc4bad032b09e142", "03-research/phase-737-finite-band-risk/experiments/smooth.txt"),
    "03-research/phase-737-finite-band-risk/checks/dual.py": ("5d39b2a2fd9ee2457d7f6f2cbe1958fa30c738498871a1639e6109eec215a981", "03-research/phase-737-finite-band-risk/experiments/dual.txt"),
    "03-research/phase-737-finite-band-risk/checks/chain.py": ("3d6de0069a9d6f9117ae33e79c34ee82575126ead1105c93126a1b45fab1f8e4", "03-research/phase-737-finite-band-risk/experiments/chain.txt"),
    "03-research/phase-737-finite-band-risk/checks/chord.py": ("54ac062ccca9acc4a63e7de3e89d7f9bb70c523ef72627384dd9c949b2b75b35", "03-research/phase-737-finite-band-risk/experiments/chord.txt"),
    "03-research/phase-737-finite-band-risk/checks/order.py": ("5709c5f88008597b5cdd635a527cb781d5499f9ae5658e470be948c4e20a3ee8", "03-research/phase-737-finite-band-risk/experiments/order.txt"),
    "03-research/phase-737-finite-band-risk/checks/edges.py": ("89cc77402491f3ae8344ae9f6992946ddb7da642d58f2f95349bb67752a49efe", "03-research/phase-737-finite-band-risk/experiments/edges.txt"),
    "03-research/phase-737-finite-band-risk/checks/mix.py": ("ec53d7cf291d42aa669fc64c2e94a8833789b04a2ddfb3f656453d54e4383623", "03-research/phase-737-finite-band-risk/experiments/mix.txt"),
    "03-research/phase-737-finite-band-risk/checks/four.py": ("d289f257aaee1b844707ede7487a0fddbdeeaede6368de44be81254c04aeb607", "03-research/phase-737-finite-band-risk/experiments/four.txt"),
    "03-research/phase-737-finite-band-risk/checks/risk.py": ("38a8389acaf3ffb38934a259a93bc08422ed4e651cccb1adb91885f89b601363", "03-research/phase-737-finite-band-risk/experiments/risk.txt"),
    "03-research/phase-736-fixed-detuning-band/checks/band.py": ("d80669d9cf00809bdbba6602e0e0f797a08680567dc01f360e6e74ea9d665fe0", "03-research/phase-736-fixed-detuning-band/experiments/band.txt"),
    "03-research/phase-735-mixed-frequency-design/checks/menu.py": ("10b59fae8eead13f478fbc3c75672fa6f858abc9a43573a29e7e29f1392b8912", "03-research/phase-735-mixed-frequency-design/experiments/menu.txt"),
    "03-research/phase-734-signal-only-risk/checks/order.py": ("7cf3faec1ae475f87d8c8a87a57f65728b56d10ec2011be0daf18036bbdfc974", "03-research/phase-734-signal-only-risk/experiments/order.txt"),
    "03-research/phase-734-signal-only-risk/checks/cost.py": ("dfca452c5483f4bde6b5442bd96be88f92d189eba21e0374ef2d657eba13c716", "03-research/phase-734-signal-only-risk/experiments/cost.txt"),
    "03-research/phase-733-sequential-gauge/checks/rank.py": ("bcdd203388617e15fdb52944acae29b9275cef461964c02203c9516d192ccf15", "03-research/phase-733-sequential-gauge/experiments/rank.txt"),
    "03-research/phase-732-disturbed-reference-order/checks/disturb.py": ("50ca01b301d2d0eb16144fe821b146b9b425b04cd9f06837203b5a5c8e2886a4", "03-research/phase-732-disturbed-reference-order/experiments/disturb.txt"),
    "03-research/phase-731-paired-standard-order/checks/pair.py": ("1e7cf13334bddbe72c60f5a5323c56bf7426e31a085af587e1c7fbb03a003ca7", "03-research/phase-731-paired-standard-order/experiments/pair.txt"),
    "03-research/phase-727-continuous-command-comparison/checks/menu.py": ("bf6a2e1557735af94fba123dea8576b69d4ca63ed5d9a2b35f96cb646321c662", "03-research/phase-727-continuous-command-comparison/experiments/menu.txt"),
    "03-research/phase-727-continuous-command-comparison/checks/scan.py": ("541a1e30967c3a5d170cf43ed6bc5e4c18a959bdb2f748be4b684acd9e6f978d", "03-research/phase-727-continuous-command-comparison/experiments/scan.txt"),
    "03-research/phase-726-interleaved-drift/checks/interleave.py": ("37290695f077216a8a3adc176b3e69308f396f586c5ad817267873353ffc0912", "03-research/phase-726-interleaved-drift/experiments/interleave.txt"),
    "03-research/phase-725-charged-readout/checks/charged.py": ("f492b6ab89a13ebfec371a51d3e3c5e36f28f5bf03e4994557fc3a21dd199255", "03-research/phase-725-charged-readout/experiments/charged.txt"),
    "03-research/phase-724-adaptive-resonance-bound/checks/adaptive.py": ("27e2f3747c7f08db0dd9f4c47fc6ee48b41887c3de85fed14d688806cb28e3ae", "03-research/phase-724-adaptive-resonance-bound/experiments/adaptive.txt"),
    "03-research/phase-723-mirror-detuning/checks/mirror.py": ("8e7d5196bd777aa7473de9d2ff17a5c6ad6bf599474b16166a64024f51b3eef1", "03-research/phase-723-mirror-detuning/experiments/mirror.txt"),
    "03-research/phase-721-local-signal-comparison/checks/sea.py": ("12ce31e34a1375d5e9cfde6d2e86126e6aa1238a0de8eb586fd719db53123f62", "03-research/phase-721-local-signal-comparison/experiments/sea.txt"),
    "03-research/phase-720-low-carrier-disk/checks/disk.py": ("3a361906a96759699365008e3f4e9c295ed80da7cc22e73fb02df03c201ffa75", "03-research/phase-720-low-carrier-disk/experiments/disk.txt"),
    "03-research/phase-720-low-carrier-disk/checks/search.py": ("1960b63e4a13e5fb5830ed7d3579ea29218059ea925ce368991ab5232097d2bf", "03-research/phase-720-low-carrier-disk/experiments/search.txt"),
    "03-research/phase-719-finite-shot-obstruction/checks/budget.py": ("1a7ea2f8734c56aeff2f1dd74d7d5c3a4d92e206abde78a92a1f36479843f722", "03-research/phase-719-finite-shot-obstruction/experiments/budget.txt"),
    "03-research/phase-710-coherence-order/checks/order.py": ("c9cb8822bb20dc946942450262f936f557401a9bb4c54a34eeac1639070662c6", "03-research/phase-710-coherence-order/experiments/order.txt"),
    "03-research/phase-709-phase-relocation/checks/relocate.py": ("16e5d3a01a103b5025359e58e4a2650079951306ccea150e68a9fa4accbd5050", "03-research/phase-709-phase-relocation/experiments/relocate.txt"),
    "03-research/phase-708-matched-access-test/checks/access.py": ("e2381941616cbe88ab74d78f90fb2816b59f1512e4f8882d1bf77faa459299c9", "03-research/phase-708-matched-access-test/experiments/access.txt"),
    "03-research/phase-707-randomized-drift/checks/drift.py": ("e5b1f5a25c31f90037bf58087c7852981be05f8d44c9d8590f0b08362a089295", "03-research/phase-707-randomized-drift/experiments/drift.txt"),
    "03-research/phase-706-imperfect-routing/checks/route.py": ("b065b8986b6d27fa9baa095440a49652aa5ae0c633d200fdd27965b493dd22b3", "03-research/phase-706-imperfect-routing/experiments/route.txt"),
    "03-research/phase-705-blind-port-lock/checks/blind.py": ("1c0714386dd0519af292779832137bcf32caa2dac96fce1a643e091386a0103e", "03-research/phase-705-blind-port-lock/experiments/blind.txt"),
    "03-research/phase-704-thermal-threshold/checks/thermal.py": ("4f4d41d023312d7e4a093dc31e93e65d5762982e7f77e50105056d0064c73103", "03-research/phase-704-thermal-threshold/experiments/thermal.txt"),
    "03-research/phase-703-finite-strength-loader/checks/load.py": ("cfa5cecb22edf327a18ec437e7cbd2efdb430a928cdfb2e03d2e1e32df50fde9", "03-research/phase-703-finite-strength-loader/experiments/load.txt"),
    "03-research/phase-702-finite-mode-buffer/checks/rank.py": ("9b055252d560efeaf717c1a2b6a388517cdfb9521971654e8f80f3af0cfc60b4", "03-research/phase-702-finite-mode-buffer/experiments/rank.txt"),
    "03-research/phase-701-finite-sea-filter/checks/filter.py": ("83f3d8507695b1ad5951d6ce0cc560f7d100883e2beaec71d83ba3a705e8b016", "03-research/phase-701-finite-sea-filter/experiments/filter.txt"),
    "03-research/phase-700-filled-rail-score/checks/sea.py": ("b8e75762e1514b1706ffce892d9d096d2221be47d80f5108106732856b725d10", "03-research/phase-700-filled-rail-score/experiments/sea.txt"),
    "03-research/phase-699-moving-spill/checks/moving.py": ("85f56ac1a6a2798a260c88e3c92c5364bd95252b9ef796c52404c5b0eeb72e2f", "03-research/phase-699-moving-spill/experiments/moving.txt"),
    "03-research/phase-698-causal-phase-line/checks/line.py": ("32d638bccf12d13e6bb318b7b4025b4d18bf7434401e1bbdd023f53867a2e8a5", "03-research/phase-698-causal-phase-line/experiments/line.txt"),
    "03-research/phase-697-finite-ramp-synthesis/checks/synthesis.py": ("059b4bff37673a11072e81f3dd4d10010a81ec9ed8a0f92afb1c4745d73512e7", "03-research/phase-697-finite-ramp-synthesis/experiments/synthesis.txt"),
    "03-research/phase-696-finite-clock-lock/checks/lock.py": ("6a2713d7754329049b49add8adaaa16e520ffbe3a0356e9fdcc16fd6f00b2126", "03-research/phase-696-finite-clock-lock/experiments/lock.txt"),
    "03-research/phase-693-local-phase-feedback/checks/feedback.py": ("8064d367b8c5efd1f202a12c5fae7c897d2f762764e1343137a59010f5d5ba4c", "03-research/phase-693-local-phase-feedback/experiments/feedback.txt"),
    "03-research/phase-692-schedule-distance/checks/distance.py": ("194be91e0e3c52cb95adfc4490ee0f199316fb78d91175d6ac38e98ab07fa9c6", "03-research/phase-692-schedule-distance/experiments/distance.txt"),
    "03-research/phase-691-hidden-probes/checks/randomized.py": ("69c92a10a261f013c8e6fe6fd8c752345f32d65ed80b21e8c7758d9b974c4336", "03-research/phase-691-hidden-probes/experiments/randomized.txt"),
    "03-research/phase-690-coherence-budget/checks/budget.py": ("c29f875e532ab51a7d1910d55f3c475e3b8a57425ec69f5b5d3035c01110b030", "03-research/phase-690-coherence-budget/experiments/budget.txt"),
    "03-research/phase-689-pointer-leakage/checks/leak.py": ("09296664d61f7ce5b4ee01c04b24e040b448aea88e99dda47c95d5f6f064bd17", "03-research/phase-689-pointer-leakage/experiments/leak.txt"),
    "03-research/phase-688-delayed-tags/checks/late.py": ("ca0785afd7a3f6961a291f5c55f164454e594b3e3c662dc285808d322b09c2ed", "03-research/phase-688-delayed-tags/experiments/late.txt"),
    "03-research/phase-687-spectator-ready/checks/ready.py": ("a7f5809a2762a558597239878815fb7e6d98973f5d93c55f9f5b134a45dec7c5", "03-research/phase-687-spectator-ready/experiments/ready.txt"),
    "03-research/phase-686-continuous-record/checks/record.py": ("8d4c6d33e08cc3f855601ce7c1314ebc49436a8b574b6a8d3db1af3064a64a15", "03-research/phase-686-continuous-record/experiments/record.txt"),
    "03-research/phase-685-raw-pilot-limit/checks/raw.py": ("323fe55f115f5622044ff6ea06ed9127ca751d702751d80cd121ab34ca2fea57", "03-research/phase-685-raw-pilot-limit/experiments/raw.txt"),
    "03-research/phase-684-parity-ceiling/checks/ceiling.py": ("768b8ffde92e50cea4bf0cd94e5dc307d4cce878b922015dd5839f93130df24d", "03-research/phase-684-parity-ceiling/experiments/ceiling.txt"),
    "03-research/phase-683-parity-tracker/checks/track.py": ("cb50e055fe81f1d155f30741b909d8f3af9666d81bc4f29bf1af1fb9a29d943e", "03-research/phase-683-parity-tracker/experiments/track.txt"),
    "03-research/phase-682-blind-bell-clock/checks/clock.py": ("90134bff5cd10a23c9bc6f1cd9a50e805d21c0f6f8d0bbaaafaa97fa8349072b", "03-research/phase-682-blind-bell-clock/experiments/clock.txt"),
    "03-research/phase-681-renewal-witness/checks/witness.py": ("7fc98dc85b82ca2bf39a749397a78952d034ac0fdabf00ebd2f706e5682c9ca6", "03-research/phase-681-renewal-witness/experiments/witness.txt"),
    "03-research/phase-680-waiting-basis/checks/basis.py": ("1b3374b6630f7e007be4693ff02286f95f0a9affeeb4b5e9be5b4f93a78bfa83", "03-research/phase-680-waiting-basis/experiments/basis.txt"),
    "03-research/phase-679-renewal-source/checks/renewal.py": ("008a50f85870f0f3d7db4cb706394dfebcd7d8b46c7cf3d8c1eb6a3d4cf2dca2", "03-research/phase-679-renewal-source/experiments/renewal.txt"),
    "03-research/phase-678-correlated-pair/checks/swap.py": ("57ee79bc9fdd7f2cd4b86e98757cb1380c9d7e23304d538e0d2331e228ae8e7c", "03-research/phase-678-correlated-pair/experiments/swap.txt"),
    "03-research/phase-677-unknown-flags/checks/flags.py": ("b11809be20f96b787af603cd80d94d3f140110702ee1c7956810a9f309aaf02c", "03-research/phase-677-unknown-flags/experiments/flags.txt"),
    "03-research/phase-676-finite-ball/checks/ball.py": ("2428822b403ff0c323a1dfba32a30fab31e8fc1e3927ef0a86a5b3c35bdd5eba", "03-research/phase-676-finite-ball/experiments/ball.txt"),
    "03-research/phase-675-anisotropic-clock/checks/tolerance.py": ("c37a7a34e02553ca200eb560232162d2803b0b1ef5c87b29b3775edead9fd6dd", "03-research/phase-675-anisotropic-clock/experiments/tolerance.txt"),
    "03-research/phase-674-xor-pair-clock/checks/xor.py": ("51d5d39e400b14649927e5fe7661a6bc735684d626b2dd124cb981ad403f9b15", "03-research/phase-674-xor-pair-clock/experiments/xor.txt"),
    "03-research/phase-673-compressed-pair/checks/pair.py": ("730da52adb5425d1098be2c54f115ed937e835ed78b2ca30acef11f58dd34c28", "03-research/phase-673-compressed-pair/experiments/pair.txt"),
    "03-research/phase-672-binary-extraction/checks/binary.py": ("bae1b8ccbec56e2f5beec511c35d6ffdfd3ceccd3bd069f81e2dbaa9ceede3aa", "03-research/phase-672-binary-extraction/experiments/binary.txt"),
    "03-research/phase-671-collective-extraction/checks/pair.py": ("21fd91cb3b0ad9bc5f9c2652ac4760b4e0d6d4cc205fcaa197c9bd0284463519", "03-research/phase-671-collective-extraction/experiments/pair.txt"),
    "03-research/phase-670-interface-tangents/checks/tangent.py": ("e89c1e7da44517e3d67f4d79740a83b8e70f95d14b8bc53a85e747e92e6760cf", "03-research/phase-670-interface-tangents/experiments/tangent.txt"),
    "03-research/phase-669-persistent-memory/checks/interface.py": ("f2c797a352a342a22ed56d6955eb981c989af05f24513a9c250293242f219ad8", "03-research/phase-669-persistent-memory/experiments/interface.txt"),
    "03-research/phase-668-collective-clock/checks/clock.py": ("8a66fd677c653533474a511180d117387626c4c8dedcf0efc6599b1b329d5d0f", "03-research/phase-668-collective-clock/experiments/clock.txt"),
    "03-research/phase-667-streaming-matchings/checks/stream.py": ("70deaac0f38e3295d6383f6156d1bb532846cc86f43318114b6927897c8c7c4c", "03-research/phase-667-streaming-matchings/experiments/stream.txt"),
    "03-research/phase-666-growing-aperture/checks/blocks.py": ("5677d8655590ed2ff62a9ff9a1ef4af6f849e9bd556b6907674a841688a25a77", "03-research/phase-666-growing-aperture/experiments/blocks.txt"),
    "03-research/phase-665-parallel-exchange/checks/parallel.py": ("06d8b535b363e2e6ac2ab30a678768b5aff7f5b7bf65c4f73ccb8c3448a4787f", "03-research/phase-665-parallel-exchange/experiments/parallel.txt"),
    "03-research/phase-664-raw-pointer-calibration/checks/raw.py": ("e0daf9730fd09b94a1f51d07f1dafe63eb1b6f7cc09a3ca23c0e8992d42ac410", "03-research/phase-664-raw-pointer-calibration/experiments/raw.txt"),
    "03-research/phase-663-leakage-radius/checks/radius.py": ("e8e7f656842e6aebacbc7b69f27fb949d359a9acb9d5ee073d91148473180dbc", "03-research/phase-663-leakage-radius/experiments/radius.txt"),
    "03-research/phase-662-blind-drift/checks/drift.py": ("e456dc209261080a18fcb4e293af036c566c98b50077d96f6f000317f123ca11", "03-research/phase-662-blind-drift/experiments/drift.txt"),
    "03-research/phase-661-reversal-clock/checks/reversal.py": ("56f5e0d9d5c3c0f72d4f2b5e77aafaca8eb6b59aa05aa64ccd6e542c5a013752", "03-research/phase-661-reversal-clock/experiments/reversal.txt"),
    "03-research/phase-660-coherent-memory-response/checks/exchange.py": ("9c97f27ad428d855485c33a019d7e924bf1f236c03254601a1e42d8a406a4faf", "03-research/phase-660-coherent-memory-response/experiments/exchange.txt"),
    "03-research/phase-659-collision-reset-clock/checks/clock.py": ("aa75f70cde28b6b8125114fe0e804efeb1c9f4f6a852dd780fab42b8ffdccdf9", "03-research/phase-659-collision-reset-clock/experiments/clock.txt"),
    "03-research/phase-658-memory-reset-law/checks/reset.py": ("54e972a12bf7bee593afeb25b3e7638dfd2592dc4454b2fac05025737580b18a", "03-research/phase-658-memory-reset-law/experiments/reset.txt"),
    "03-research/phase-657-source-memory-frontier/checks/source.py": ("69497d8df712b9bd1f5164cd599f89424c030924b0c92bc26cc44eba5054f0e5", "03-research/phase-657-source-memory-frontier/experiments/source.txt"),
    "03-research/phase-656-correlated-input-audit/checks/input.py": ("aa8961d091ca207dd5171e452495c200c6c6b61ce0861969727f64e91f2bcd83", "03-research/phase-656-correlated-input-audit/experiments/input.txt"),
    "03-research/phase-655-persistent-bath-record/checks/bath.py": ("a73e14bc747bd06794704f2b2284575a55d1174dd1c805315b9dd5f325cbe9d8", "03-research/phase-655-persistent-bath-record/experiments/bath.txt"),
    "03-research/phase-654-matrix-loss-tomography/checks/matrix.py": ("00dff24815cd7a8d8be24d739c21192e2e859c535fff4fe9535b8cab7e062981", "03-research/phase-654-matrix-loss-tomography/experiments/matrix.txt"),
    "03-research/phase-653-lossy-causal-companions/checks/loader.py": ("5b2aadeff66a56b03ebb4a1ee35215e835c2689b5f8592264644f35a7d18e061", "03-research/phase-653-lossy-causal-companions/experiments/loader.txt"),
    "03-research/phase-652-finite-companion-controls/checks/harmonics.py": ("ed92f0bb47233ff39dd4df360e9d0233549aa800599135262cb9bf6d7106915c", "03-research/phase-652-finite-companion-controls/experiments/harmonics.txt"),
    "03-research/phase-651-complex-record-recovery/checks/complex.py": ("cbcb856b5558dcb657ce7d730c1c7d6b6cfae0ef1cc665c9879b89ade875ed04", "03-research/phase-651-complex-record-recovery/experiments/complex.txt"),
    "03-research/phase-650-complete-compatible-record/checks/record.py": ("945ee0e5549a48070a5abb60a642fce2d1f5c48ab6cbccbebddffe34a56e282d", "03-research/phase-650-complete-compatible-record/experiments/record.txt"),
    "03-research/phase-649-continuous-pair-risk/checks/risk.py": ("a75d063176f1f2cc144122089fcd93ad14c14d42d97ac9860d70c9b95a5de337", "03-research/phase-649-continuous-pair-risk/experiments/risk.txt"),
    "03-research/phase-648-absolute-passive-gain/checks/absolute.py": ("e7fb71269cb63df525e69eb0742aabb240657a71d325b32d299ad06c7e760eca", "03-research/phase-648-absolute-passive-gain/experiments/absolute.txt"),
    "03-research/phase-647-passive-amplification/checks/passive.py": ("61f5f7f3811573f61dffbb1d6efaf340bb23d9d5d7b3c940bc7bfd3d88572896", "03-research/phase-647-passive-amplification/experiments/passive.txt"),
    "03-research/phase-646-passive-record-criterion/checks/patterns.py": ("026438a060322b6844aa8dc976797f413346326cf519cd2028397f909c8b015e", "03-research/phase-646-passive-record-criterion/experiments/patterns.txt"),
    "03-research/phase-645-conditional-counter-gain/checks/rotation.py": ("70b51b8ccea3db4f1dd2639df87f269886a3b89f54717ef0de2c4fe10f060cb8", "03-research/phase-645-conditional-counter-gain/experiments/rotation.txt"),
    "03-research/phase-644-causal-response-optimum/checks/response.py": ("b39ab2dcaba2f6fad40f1fefc89e4f9b0bfb23b90fc76414576eca8e448dd85e", "03-research/phase-644-causal-response-optimum/experiments/response.txt"),
    "03-research/phase-643-filled-sea-diameter/checks/sea.py": ("cd8ed0782e44b91cf2a8282224dad44aab9a4f960fab75b6413fd6222bf5aa94", "03-research/phase-643-filled-sea-diameter/experiments/sea.txt"),
    "03-research/phase-642-gapless-window-leakage/checks/window.py": ("f3f5fb8c22c501ae6c6b9d40a6a42906a740b74cd6cf8f473bad5c13c11ddce6", "03-research/phase-642-gapless-window-leakage/experiments/window.txt"),
    "03-research/phase-641-additive-port-leakage/checks/add.py": ("3822ae0812a6e5817f581b28241ef899fd43e3fc93a0a5bf8703b1adde04ebb7", "03-research/phase-641-additive-port-leakage/experiments/add.txt"),
    "03-research/phase-640-leaky-memory-audit/checks/leak.py": ("ffb2b8b28d5aeb2065675537b06b8d6288845b804f575091a10bdb213bf09b18", "03-research/phase-640-leaky-memory-audit/experiments/leak.txt"),
    "03-research/phase-639-memory-safe-audit/checks/memory.py": ("29db022dff0f3034e92f9559c89fe02fa39903797378b6c24cebb561f3534a71", "03-research/phase-639-memory-safe-audit/experiments/memory.txt"),
    "03-research/phase-638-causal-port-audit/checks/ports.py": ("4555a9abad98ec99a6fb41b0b1f55611739a3cf3b7949a174cc6a6eb8511e860", "03-research/phase-638-causal-port-audit/experiments/ports.txt"),
    "03-research/phase-637-audited-issuance/checks/audit.py": ("416d53c127a3bdac73f51f869b6c72e8d369fd4318d49b64f70e43841e6e70da", "03-research/phase-637-audited-issuance/experiments/audit.txt"),
    "03-research/phase-636-burst-resistant-calibration/checks/burst.py": ("f0e545e58b9ce7db7cf47ccb5023b0d06949ddbfe1807e4a72acb609e83326e0", "03-research/phase-636-burst-resistant-calibration/experiments/burst.txt"),
    "03-research/phase-635-correlated-transmission/checks/drift.py": ("a3c8e723d0b737b20c6c17ae42c631ed20324f444a84443ec6de0c178233e8ce", "03-research/phase-635-correlated-transmission/experiments/drift.txt"),
    "03-research/phase-634-finite-risk-gap/checks/finite.py": ("5ed6be5acae4d0f2c7257c286fe5d435e8f154149dde770ba54d4d8ce7c5c8f1", "03-research/phase-634-finite-risk-gap/experiments/finite.txt"),
    "03-research/phase-633-uniform-estimation-risk/checks/risk.py": ("7d2c5b826bea27bca2a2a098c4d0955e69f66b75b57546bb01a53a2fb206977e", "03-research/phase-633-uniform-estimation-risk/experiments/risk.txt"),
    "03-research/phase-632-randomized-loss-standards/checks/marks.py": ("5e91aa0cb3e8b93ddf8c653a1573d279fa641b49d3084e371043c17c60627d38", "03-research/phase-632-randomized-loss-standards/experiments/marks.txt"),
    "03-research/phase-631-split-loss-frontier/checks/split.py": ("7bb3a7ca4f89737d6fa51346a4c23affaf3b65ae852fed5e94c09d522043687e", "03-research/phase-631-split-loss-frontier/experiments/split.txt"),
    "03-research/phase-630-self-calibrated-frontier/checks/learn.py": ("3d2374f4b39effa3ebaa3c20c9ae818a2379694df119e645ab482bd7a4cbef74", "03-research/phase-630-self-calibrated-frontier/experiments/learn.txt"),
    "03-research/phase-629-signal-bath-frontier/checks/frontier.py": ("3d32fb20d3679cd316f372a74ed31151916126140724f77b9d18f30b702e69d3", "03-research/phase-629-signal-bath-frontier/experiments/frontier.txt"),
    "03-research/phase-628-connected-port-law/checks/connected.py": ("ab6d61291eb9634264afcc701970a9dba9c713e210018661cd6a7daabb254632", "03-research/phase-628-connected-port-law/experiments/connected.txt"),
    "03-research/phase-627-adaptive-port-equivalence/checks/ports.py": ("61be1cd562ca9fddb0ad81ce60ccc8681031dc4c47c099b5358a1f9c2e66ff54", "03-research/phase-627-adaptive-port-equivalence/experiments/ports.txt"),
    "03-research/phase-626-thermal-aperture/checks/thermal.py": ("5a81fb024b105764f91e0bc5a3b2893d3d416d56f4261fc8094301d0bb7734a5", "03-research/phase-626-thermal-aperture/experiments/thermal.txt"),
    "03-research/phase-625-hole-access/checks/access.py": ("e7398a978838fd512a32dcbdb9db7d741b57b1f593b77b469d61bbe8a67b628c", "03-research/phase-625-hole-access/experiments/access.txt"),
    "03-research/phase-624-intralead-sea/checks/sea.py": ("492a37f3f94172a994dd0775252b7e4a25d01b956daf44a02d80ac3bd6ad5e15", "03-research/phase-624-intralead-sea/experiments/sea.txt"),
    "03-research/phase-623-occupied-bell-capture/checks/bath.py": ("c8fee21c891ca824bf64bbd2cf26e486a7e8b72e1278161233a761f66dc4bad2", "03-research/phase-623-occupied-bell-capture/experiments/bath.txt"),
    "03-research/phase-622-adaptive-bell-acquisition/checks/acquire.py": ("42a3b20b291d6a01f5b00327fef4f8d3c4641e65747a4f909195c4a875ac65be", "03-research/phase-622-adaptive-bell-acquisition/experiments/acquire.txt"),
    "03-research/phase-621-same-state-saturation/checks/quartet.py": ("a0ed0d66002fe6c3b7acb049a14301dd5c87de7cf8d7216696337cb231cae3bd", "03-research/phase-621-same-state-saturation/experiments/quartet.txt"),
    "03-research/phase-620-bell-information-cost/checks/bell.py": ("561cfa72bf3ac797b3cd8e6e8daf8221a07fc1cb4211282325007479515efa82", "03-research/phase-620-bell-information-cost/experiments/bell.txt"),
    "03-research/phase-619-reciprocal-fringes/checks/fringes.py": ("2e17d2873b9bf72f836348080c19a8d0b4b8b3308b086f90b18439bbb81f6a12", "03-research/phase-619-reciprocal-fringes/experiments/fringes.txt"),
    "03-research/phase-618-collision-contrast/checks/collision.py": ("75564c05de170541be1db305da0daf19dd07fe04bd744343f3cd56b0a746578f", "03-research/phase-618-collision-contrast/experiments/collision.txt"),
    "03-research/phase-617-chiral-reversal/checks/reversal.py": ("71d9bf69e342c5153dd8ab6a41048f2692e2c26503bef408dec4f9ad1e29aa3d", "03-research/phase-617-chiral-reversal/experiments/reversal.txt"),
    "03-research/phase-616-calibrated-circle/checks/calibration.py": ("3874fb5d9bb4d87fc47934c3b93dc6670d6b62d7f4bb9330998e74952b4e26bf", "03-research/phase-616-calibrated-circle/experiments/calibration.txt"),
    "03-research/phase-615-joint-circle-optimum/checks/circle.py": ("0744c61a0a97b587724794cbb918dc34dacb5eb829c2ac9872b8a7eb399c7839", "03-research/phase-615-joint-circle-optimum/experiments/circle.txt"),
    "03-research/phase-614-storage-price/checks/price.py": ("bcfcd079e54c8cf33e52b1765f00df0019df8a31bd30e54ace582b439a564883", "03-research/phase-614-storage-price/experiments/price.txt"),
    "03-research/phase-613-heralded-phase-fusion/checks/fusion.py": ("f59e9566e14fe485c1b2118ae8bbc4ad9cd025561e63cc2994fadd00851bc248", "03-research/phase-613-heralded-phase-fusion/experiments/fusion.txt"),
    "03-research/phase-612-paired-phase-witness/checks/pairs.py": ("f4ba98bb44db6253fedf3113805d86cafe7269875c7e0544f4ea8e75f81d0100", "03-research/phase-612-paired-phase-witness/experiments/pairs.txt"),
    "03-research/phase-611-coherent-mask-witness/checks/mask.py": ("3a3175d915945cba16cb7ad4700be69d03d65a2becf98177bdd3ebff6e040a54", "03-research/phase-611-coherent-mask-witness/experiments/mask.txt"),
    "03-research/phase-610-detuned-information/checks/leak.py": ("48d5341865eaa73227a6acf2865a5253baf858118dd090c7fb5d68adf34a97cd", "03-research/phase-610-detuned-information/experiments/leak.txt"),
    "03-research/phase-609-interaction-counter-depth/checks/depth.py": ("aeee819826f3730c20cfaad85664f87cd19ea4a1715817c07850ff79c56b4123", "03-research/phase-609-interaction-counter-depth/experiments/depth.txt"),
    "03-research/phase-608-dispersive-train/checks/guards.py": ("84a10e9589db1fb86e4737e9aca74d9381ba02b84c2d92df43845835e3a307df", "03-research/phase-608-dispersive-train/experiments/guards.txt"),
    "03-research/phase-607-local-gibbs-chain/checks/chain.py": ("1ec96ee9918edbdffad2f6d098c441c5f0e400637b089c95e18fda0e37431388", "03-research/phase-607-local-gibbs-chain/experiments/chain.txt"),
    "03-research/phase-606-joint-hole-law/checks/holes.py": ("af9ddb56327b5847459c8d72920d6017ff76f346bd1ff99ef6e44d4cec3116b7", "03-research/phase-606-joint-hole-law/experiments/holes.txt"),
    "03-research/phase-605-live-sea-minimax/checks/sea.py": ("bd66a6ad834eb757d0ed2370e6dfade1f4beb506efde2a829e94e25af6af4632", "03-research/phase-605-live-sea-minimax/experiments/sea.txt"),
    "03-research/phase-604-vanishing-weights/checks/frame.py": ("37231b94071826790b68dd769a512af736eca83731e4fcdab5a80a71966bd69a", "03-research/phase-604-vanishing-weights/experiments/frame.txt"),
    "03-research/phase-603-timing-budget/checks/timing.py": ("89b131d3e0e788581fa6520ce1de4c9b175a0ebd1ad56f1950843c1bf05ebcc4", "03-research/phase-603-timing-budget/experiments/timing.txt"),
    "03-research/phase-602-fixed-delay-rate/checks/line.py": ("8c4d9d027fe99de212ecaa8db0ac0f4de834cc50581c1e6997f66b8f9ecf612d", "03-research/phase-602-fixed-delay-rate/experiments/line.txt"),
    "03-research/phase-601-moment-minimax/checks/moment.py": ("49ad0231e941995582da2c91cb4fd76fe5aff0a136973532c9919d7ccddf3890", "03-research/phase-601-moment-minimax/experiments/moment.txt"),
    "03-research/phase-600-finite-rank-packet/checks/packet.py": ("3a3c338aca72bd8d4ed7a5304687f4772ed52048af896bdf5d23ce4fc52f1ba7", "03-research/phase-600-finite-rank-packet/experiments/packet.txt"),
    "03-research/phase-599-phase-information-loop/checks/phase.py": ("16011dde948cf87cfcd8982a56533448bf0c64a47a5df8c215d50fcda18e8073", "03-research/phase-599-phase-information-loop/experiments/phase.txt"),
    "03-research/phase-598-blind-port-twirl/checks/twirl.py": ("28d84ebf7ffec80aba39ea3451ba8733f067e7d6c881b7506e8d7e87b666d6e3", "03-research/phase-598-blind-port-twirl/experiments/twirl.txt"),
    "03-research/phase-597-lossy-rank-audit/checks/loss.py": ("303ae0cb12f0765faf20f190ff74044d0f087c0d5025dad4e052ef1c57feacc4", "03-research/phase-597-lossy-rank-audit/experiments/loss.txt"),
    "03-research/phase-596-coherent-rank-test/checks/rank.py": ("afcf1470e83eebf9ca4ef2e9fc0b78b287f8786f5fa9e990011cb1bfae399beb", "03-research/phase-596-coherent-rank-test/experiments/rank.txt"),
    "03-research/phase-595-sector-loop-witness/checks/sector.py": ("e488a4590828224f54f318d9ba84da7d8f7f44add8f43a3fd93f266c113961a6", "03-research/phase-595-sector-loop-witness/experiments/sector.txt"),
    "03-research/phase-594-chiral-fringe-network/checks/rail.py": ("8b4d447f7eb26e7332809e06675da5287eff1381c633eb61337aafd8eb939f53", "03-research/phase-594-chiral-fringe-network/experiments/rail.txt"),
    "03-research/phase-593-finite-fringe-witness/checks/witness.py": ("5bd29da1c93b9243fc6c1718c9f95996ab62f1f17545a320e7edf5b5a97994a5", "03-research/phase-593-finite-fringe-witness/experiments/witness.txt"),
    "03-research/phase-592-weighted-loop-deficit/checks/weight.py": ("7d9ab56cd5dfcd1c1a9400df531229beb474c21f066a2a9e4594a6dcda2c45f0", "03-research/phase-592-weighted-loop-deficit/experiments/weight.txt"),
    "03-research/phase-591-simultaneous-visibility/checks/triangle.py": ("bf11f9b1acf63100c8d5a4d462d630a6a02b378031540324a7807237cc8aec7a", "03-research/phase-591-simultaneous-visibility/experiments/triangle.txt"),
    "03-research/phase-590-coexposed-reference/checks/reference.py": ("a611ea287a7760a5d6fc6c9d18d02d74b83f2b946572867e299a7b0c4abd8a5a", "03-research/phase-590-coexposed-reference/experiments/reference.txt"),
    "03-research/phase-589-redundant-transfer/checks/floor.py": ("1951fae2bbf2e89589d3fb4b0f7b8438016270a716f37653b006193bedb247cd", "03-research/phase-589-redundant-transfer/experiments/floor.txt"),
    "03-research/phase-588-affine-tap-balance/checks/balance.py": ("989d1d71257c5517d699ff67bc93b6ea0436d87c633df56f9932d46421cbbf23", "03-research/phase-588-affine-tap-balance/experiments/balance.txt"),
    "03-research/phase-587-frequency-distortion/checks/distortion.py": ("8802f24fe7a86723bbbcea6cf0be870f65d6043ccfb7496ec5133e345f5864c7", "03-research/phase-587-frequency-distortion/experiments/distortion.txt"),
    "03-research/phase-586-bounded-phase-monitor/checks/bounded.py": ("b0acc785a54ff3bb1e9c55b0d2631a1f055dfdec80cfcedfb0f01bd92554eb1e", "03-research/phase-586-bounded-phase-monitor/experiments/bounded.txt"),
    "03-research/phase-585-differential-pointer/checks/pointer.py": ("b3f92f5f77f55ad43c187f7eef0d2887a7770681b42b50d137d2e083c210297a", "03-research/phase-585-differential-pointer/experiments/pointer.txt"),
    "03-research/phase-584-observed-area-monitor/checks/monitor.py": ("1b324d3c22e1cb4482493381fa091a5716d0491e09222b328be9ae829cf105fd", "03-research/phase-584-observed-area-monitor/experiments/monitor.txt"),
    "03-research/phase-583-adaptive-area/checks/tree.py": ("d0dc35b9979fa0c2630b3257f116932dbe06754be5e8e349706c9e9732ac231b", "03-research/phase-583-adaptive-area/experiments/tree.txt"),
    "03-research/phase-582-differential-area/checks/area.py": ("f756af3dd71358f6c9b719a7a72e17caeda7fb8197703bd662ecb3bf52198500", "03-research/phase-582-differential-area/experiments/area.txt"),
    "03-research/phase-581-dispersion-slew/checks/slew.py": ("b8c57fc5ddf584338402d64a130d282a42c0accff17617cf569b42169838999d", "03-research/phase-581-dispersion-slew/experiments/slew.txt"),
    "03-research/phase-580-two-pulse-confinement/checks/pulse.py": ("b3723c3a5feb1d4bbef9d60b4e4cf4d4776b2e061e7e4ca57091fdd4eb7a7f4c", "03-research/phase-580-two-pulse-confinement/experiments/pulse.txt"),
    "03-research/phase-579-local-dispersion-window/checks/window.py": ("0be885dfb66ee67cd811e2b6a70cf9f7551d3c8be90683c0b5ae37368c76c1c8", "03-research/phase-579-local-dispersion-window/experiments/window.txt"),
    "03-research/phase-578-scalar-entrance-screen/checks/scalar.py": ("d4939f6812ceb48d89d8cd687e5bdbe53e4c47b3121854c038a8892a1b6395f4", "03-research/phase-578-scalar-entrance-screen/experiments/scalar.txt"),
    "03-research/phase-577-finite-aperture-drive/checks/drive.py": ("37c8f7de7d8f76dd4957fd32771dd57eb9a70e9549c9972adb952454c15f979d", "03-research/phase-577-finite-aperture-drive/experiments/drive.txt"),
    "03-research/phase-576-entrance-aperture/checks/entrance.py": ("b140165f732596b6c52e433285d96dae6d7ad7c9fd4c879a6a1eee0e10a75039", "03-research/phase-576-entrance-aperture/experiments/entrance.txt"),
    "03-research/phase-575-one-sided-localization/checks/split.py": ("58a8ef459cb8c6c12b16c2b571de9a560f8954f44227f03101939ab37182e0d7", "03-research/phase-575-one-sided-localization/experiments/split.txt"),
    "03-research/phase-574-frequency-separated-terminal/checks/separation.py": ("62f8c9e9a699d33acc6aea8ca60aaf5c9e3611bc145224843be48d6073e34ba1", "03-research/phase-574-frequency-separated-terminal/experiments/separation.txt"),
    "03-research/phase-573-backward-terminal-localization/checks/terminal.py": ("b7b4407f7c5cb1a74a1edea158a049a261bbf29b4fab198a2a169949f8bc2c50", "03-research/phase-573-backward-terminal-localization/experiments/terminal.txt"),
    "03-research/phase-572-charge-parity-query/checks/parity.py": ("56da7c68a7a266bb9247e255a1c34866ba96c3b31b53d2d4b59e7809a4bd2e3b", "03-research/phase-572-charge-parity-query/experiments/parity.txt"),
    "03-research/phase-571-exchange-carry-control/checks/exchange.py": ("6221e5cdfd0ddb94bf55eebcf786585e3f1318c625c02d2a7b0e3a908a7645b0", "03-research/phase-571-exchange-carry-control/experiments/exchange.txt"),
    "03-research/phase-570-passive-spin-carry/checks/passive.py": ("123e29809eafa98db3e822f8150795fc734e30ede955a4c4bd53b4dae59bb131", "03-research/phase-570-passive-spin-carry/experiments/passive.txt"),
    "03-research/phase-569-leakage-symmetrization/checks/symmetry.py": ("a7127b197e1a6ee9be5f994b268586148c40641e21964860627a95ce7b56ed83", "03-research/phase-569-leakage-symmetrization/experiments/symmetry.txt"),
    "03-research/phase-568-heralded-memory-audit/checks/herald.py": ("d25dba21c6e196fd5c868626fb927f2650128568065a2175ce83ac0592c10553", "03-research/phase-568-heralded-memory-audit/experiments/herald.txt"),
    "03-research/phase-567-streaming-clock-budget/checks/clockbudget.py": ("fb99ad51cf18f86712c4211c567557cdbb1ba7c83b46a2a269990d5f008b361f", "03-research/phase-567-streaming-clock-budget/experiments/clockbudget.txt"),
    "03-research/phase-566-streaming-spectral-audit/checks/streamaudit.py": ("b6e6ea010e068e2918c3df27f455da0f21e4d51658c4ba09c9756848c18b7219", "03-research/phase-566-streaming-spectral-audit/experiments/streamaudit.txt"),
    "03-research/phase-565-absorptive-alias-rejection/checks/absorber.py": ("548ee3e3110f9d5171589f7d8101c084c9d21a00f32c3343b1ca460f33c16f4a", "03-research/phase-565-absorptive-alias-rejection/experiments/absorber.txt"),
    "03-research/phase-564-thermal-delay-calibration/checks/thermal.py": ("dd8a882b692150b1e2949d07e0fe43475ef69bf810ff0f6cfbef6a583b83aadf", "03-research/phase-564-thermal-delay-calibration/experiments/thermal.txt"),
    "03-research/phase-563-blind-delay-screen/checks/screen.py": ("0362539edf478a1eb9a1b5f1e3427d4aed0d5cf5f3fc0859b45d6e9c8d37760d", "03-research/phase-563-blind-delay-screen/experiments/screen.txt"),
    "03-research/phase-562-random-delay-audit/checks/randomscale.py": ("12acce9177de3fd206641cb7dcd3b1188a270012aea75c3d5d5880b65819feae", "03-research/phase-562-random-delay-audit/experiments/randomscale.txt"),
    "03-research/phase-561-finite-spectral-pointer/checks/pointer.py": ("656cae17b4d6ab6be836eeac3e4ff5063056631d28d83fce11319ee6084afc22", "03-research/phase-561-finite-spectral-pointer/experiments/pointer.txt"),
    "03-research/phase-560-calibrated-sector-witness/checks/audit.py": ("63f4c2fa6612de4243380885f3bc57071a49ef7e2ec7ae2559891bc39d1e0d8b", "03-research/phase-560-calibrated-sector-witness/experiments/audit.txt"),
    "03-research/phase-559-sector-coherence-window/checks/sector.py": ("91ee4373f6e397186926928ec7f50cf43ac417a330cf43e31f07020e59b0ee0f", "03-research/phase-559-sector-coherence-window/experiments/sector.txt"),
    "03-research/phase-558-comb-window-occupation/checks/window.py": ("cca3d82f60db2c0cbda437e2b12db3729729a6a2c5b27c985090ee852b399c7d", "03-research/phase-558-comb-window-occupation/experiments/window.txt"),
    "03-research/phase-557-spectral-dwell-action/checks/dwell.py": ("3cc04d00ef5ff9ebe4e0b3e05c68381a0f8a8a883f3caa3e477703f4d4dc6694", "03-research/phase-557-spectral-dwell-action/experiments/dwell.txt"),
    "03-research/phase-556-transit-field-action/checks/action.py": ("d8d4a55e2dea3746edea5c9ff8afd8529458589f236ed105872fde4de6ca1b22", "03-research/phase-556-transit-field-action/experiments/action.txt"),
    "03-research/phase-555-adaptive-flux-guard/checks/guard.py": ("f58dbb55876baf85d8ca42d80e7b6965d2774e79d82a763ac4f22b807064babc", "03-research/phase-555-adaptive-flux-guard/experiments/guard.txt"),
    "03-research/phase-554-spatial-flux-contrast/checks/flux.py": ("79eb4d81b3173a072fa04d36ea5f6b7dc5728b2f170a79dc6faaeba938b983c8", "03-research/phase-554-spatial-flux-contrast/experiments/flux.txt"),
    "03-research/phase-553-winding-contrast/checks/winding.py": ("9092887eca7e881a33a5553a53a285cecc9b7f367cb080f0dc6d8f33c0bedd9e", "03-research/phase-553-winding-contrast/experiments/winding.txt"),
    "03-research/phase-552-reciprocal-delay-pairs/checks/pairs.py": ("c0d5592b25c29b0e6502689bbcaa9937ffc3333fffd30dc43df2fbe3e0a93988", "03-research/phase-552-reciprocal-delay-pairs/experiments/pairs.txt"),
    "03-research/phase-551-drifted-click-law/checks/click.py": ("5ec214ed6a308f317b61d754f9535d12c2393f7d779ddc91fa532e4567eb5756", "03-research/phase-551-drifted-click-law/experiments/click.txt"),
    "03-research/phase-550-balanced-router-drift/checks/balance.py": ("bbb531327dee16700781141176e1c44e058a9ef7413f4fdd4f3e8ad312764543", "03-research/phase-550-balanced-router-drift/experiments/balance.txt"),
    "03-research/phase-549-serial-control-errors/checks/control.py": ("f4a7073d2a9bac80b3dc2e2c1f4d2763e32fb84a6927ffcb021dfaadb70c3ca1", "03-research/phase-549-serial-control-errors/experiments/control.txt"),
    "03-research/phase-548-serial-label-routing/checks/serial.py": ("cf7e4cece767ac0516f1706c057e702d8140f4b5f41b200cad120ed82a4f0af5", "03-research/phase-548-serial-label-routing/experiments/serial.txt"),
    "03-research/phase-547-momentum-cell-router/checks/cells.py": ("499371a19c3a5dd7bb3f29d14840ec1780e72b0d82069367f1531e13dadc91b1", "03-research/phase-547-momentum-cell-router/experiments/cells.txt"),
    "03-research/phase-546-matched-click-window/checks/match.py": ("7378e7829432119f7744d2bce2bde4134c322cf26bcc5b6ed074900d22aced85", "03-research/phase-546-matched-click-window/experiments/match.txt"),
    "03-research/phase-545-terminal-absorption/checks/terminal.py": ("eee32b8f2bab8654fd41cec6c1ba6e5bd3044419b571bf86547178eacec0a0b8", "03-research/phase-545-terminal-absorption/experiments/terminal.txt"),
    "03-research/phase-544-finite-graph-flight/checks/composition.py": ("5c451d4dd3e406c846fa9ca6dec3b261aa7f94a8ea0541953ad64e2b0ad40609", "03-research/phase-544-finite-graph-flight/experiments/composition.txt"),
    "03-research/phase-543-graph-delay/checks/graph.py": ("24a9ab08590c919b213bb03046ac048d9703ac9419314d3e5efbf4d9c294fd97", "03-research/phase-543-graph-delay/experiments/graph.txt"),
    "03-research/phase-542-flight-command/checks/flight.py": ("3a9e65075b97004727d3c933375952bbfa73eeb74a69a05dfff0af03b8119b25", "03-research/phase-542-flight-command/experiments/flight.txt"),
    "03-research/phase-541-local-gauge-probe/checks/local.py": ("17ca1c6bd336a3a89e7573cca473272819aa190e9250273477b47e4f083b9e2d", "03-research/phase-541-local-gauge-probe/experiments/local.txt"),
    "03-research/phase-540-charge-herald/checks/probe.py": ("e8ac4177c788b1aba7e880110710bbfb3fec913818854396ee54a588e185c06a", "03-research/phase-540-charge-herald/experiments/probe.txt"),
    "03-research/phase-539-delayed-assignment/checks/quota.py": ("027451b858dc62440b2764ae9a5ba51a3668a30963a88687c1065bd44a9473ec", "03-research/phase-539-delayed-assignment/experiments/quota.txt"),
    "03-research/phase-538-unmarked-erasure/checks/erasure.py": ("889f5f000137cb9cfe992d5a9510c4fb06d46d83ebb28b6273c86b6dfb86a69c", "03-research/phase-538-unmarked-erasure/experiments/erasure.txt"),
    "03-research/phase-537-weighted-null-evidence/checks/weighted.py": ("f1ddb837861e1f354ac59dc69fec9a659def192d5c45e5226fa68dc5ad9afdbd", "03-research/phase-537-weighted-null-evidence/experiments/weighted.txt"),
    "03-research/phase-536-randomized-null-guard/checks/guard.py": ("68b849714d551bf1cd8c58e90fcb4ff3ce721980f7e94d899ed04403e3edb34e", "03-research/phase-536-randomized-null-guard/experiments/guard.txt"),
    "03-research/phase-535-contrast-free-certificate/checks/arcs.py": ("9c5c3014ffbdb24f6ad8d98ec046f5955423ead42b121f73b67ea195afefaa58", "03-research/phase-535-contrast-free-certificate/experiments/arcs.txt"),
    "03-research/phase-534-paired-circle-median/checks/median.py": ("4c6c50718d0566ade1fe63fff0fa299c9104309ca14709b58b93ffa3b73c3fff", "03-research/phase-534-paired-circle-median/experiments/median.txt"),
    "03-research/phase-533-causal-phase-bank/checks/bank.py": ("1808aee2eb697fb9a1155d6958baa74526843ccd4942cb82effa229b92a74366", "03-research/phase-533-causal-phase-bank/experiments/bank.txt"),
    "03-research/phase-532-multipass-reference/checks/passages.py": ("f4bd74656e47bb9168f6cb2812ca9e250010a7cf24562f048ca68cc7ed4f3b30", "03-research/phase-532-multipass-reference/experiments/passages.txt"),
    "03-research/phase-531-paired-clock-calibration/checks/pairs.py": ("9e22de157844b2319f0a2fab0d0da8144d476df49bf7a359c9d661550df48a13", "03-research/phase-531-paired-clock-calibration/experiments/pairs.txt"),
    "03-research/phase-530-masked-arrival/checks/masked.py": ("4aa1ff603617db72d683195869d4b48068ef583911872b0f55e95d8ba70d059b", "03-research/phase-530-masked-arrival/experiments/masked.txt"),
    "03-research/phase-529-affine-clock-code/checks/clock.py": ("c28f3ab8034874e0ca48f40b1e64c0e5dd7707c23b2e2ca94bc48f5fbafaec18", "03-research/phase-529-affine-clock-code/experiments/clock.txt"),
    "03-research/phase-528-one-bit-beat/checks/beat.py": ("c379559ac116f5244c8549173a67bf33daafc24670c1464b1fb2f7b081f22318", "03-research/phase-528-one-bit-beat/experiments/beat.txt"),
    "03-research/phase-527-timestamp-slew/checks/tags.py": ("d21a87bc6fd1d603f8559bbbc8a7b2ea73c23875d762dc603c041c7f2f82a149", "03-research/phase-527-timestamp-slew/experiments/tags.txt"),
    "03-research/phase-526-trigger-slew-frontier/checks/slew.py": ("84d9fafd8c95979a9c4825fcff4297be2a4f6f7136511ec3622c1e0f81e1bf76", "03-research/phase-526-trigger-slew-frontier/experiments/slew.txt"),
    "03-research/phase-525-triggered-port-readout/checks/trigger.py": ("516d0d8f5c1fc89dd94ba331e9e933d2461ebbbf9ed3589b4c27c18e9bf2c8d3", "03-research/phase-525-triggered-port-readout/experiments/trigger.txt"),
    "03-research/phase-524-windowed-exchange/checks/window.py": ("350d384e03b852b442b1c5944d936c2bc7c7123b4dc575a75c7ffce58e386697", "03-research/phase-524-windowed-exchange/experiments/window.txt"),
    "03-research/phase-523-coded-energy-comb/checks/comb.py": ("b878a3742db7c3f90ee13cdd9685cda9c355818571d1a29a4ce13deb88c11197", "03-research/phase-523-coded-energy-comb/experiments/comb.txt"),
    "03-research/phase-522-timing-moment-test/checks/moments.py": ("8118291aefd820c6be08d722e22074fd6902260db4299db1c7933534d75c90eb", "03-research/phase-522-timing-moment-test/experiments/moments.txt"),
    "03-research/phase-521-passive-timing-bound/checks/passive.py": ("e4ef30baa3d6204c7221c80c6c06b14e648d5232c03b3f1a7c6596d2ee451630", "03-research/phase-521-passive-timing-bound/experiments/passive.txt"),
    "03-research/phase-520-relative-time-deficit/checks/deficit.py": ("f262a739c440c50b8819a4dcb161ad43dcb7a246fdfa5a523d2e31c929ac4450", "03-research/phase-520-relative-time-deficit/experiments/deficit.txt"),
    "03-research/phase-519-relative-arrival/checks/arrival.py": ("497249b83b79ce45e74d2847b1aeafde628213df3e24ff84eaf1858f7841f361", "03-research/phase-519-relative-arrival/experiments/arrival.txt"),
    "03-research/phase-518-energy-fibre-control/checks/arc.py": ("404c9244370e2de8e78c5bb13c0703f5c02eb8c4b33502ab01fe4ec5af685ae0", "03-research/phase-518-energy-fibre-control/experiments/arc.txt"),
    "03-research/phase-517-coherent-control/checks/control.py": ("389bb39306abb8579df245960e90aa94eae77d3ca3404ea17383625e449488a1", "03-research/phase-517-coherent-control/experiments/control.txt"),
    "03-research/phase-516-paid-pauli-separation/checks/paid.py": ("df49df5af94d274df28588c8eb4144c537db0e2549e3ebab622eadf6e6f95f44", "03-research/phase-516-paid-pauli-separation/experiments/paid.txt"),
    "03-research/phase-515-internal-loss/checks/contrast.py": ("c7ab09749b0c3f02f90f98a42ced78125681e35ddd05395f60f1f1b1b9de4a01", "03-research/phase-515-internal-loss/experiments/contrast.txt"),
    "03-research/phase-514-dispersive-three-port/checks/triangle.py": ("7719811d49aa1e128161d8ed6532f25998fcc6f8f7e24efde3d26057b17e1fcf", "03-research/phase-514-dispersive-three-port/experiments/triangle.txt"),
    "03-research/phase-513-reference-calibration-rate/checks/shift.py": ("bfd773121e236f66aaa50428977e5638ada275cadd9ebde9e7a159a37e2c0b4b", "03-research/phase-513-reference-calibration-rate/experiments/shift.txt"),
    "03-research/phase-512-three-port-reference/checks/linear.py": ("f301fc5783cc33ebb40fa5357454575ab2878d845e2abef8dcfce0231f034fe6", "03-research/phase-512-three-port-reference/experiments/linear.txt"),
    "03-research/phase-511-exchange-gap-regression/checks/gap.py": ("faa7b4fd14416d48dd85885ef02b6b563be3e90bae56f5a4a4fbcf615a1e92cb", "03-research/phase-511-exchange-gap-regression/experiments/gap.txt"),
    "03-research/phase-510-exchange-clock-diagnostic/checks/exchange.py": ("b667a7eba8aeee0a7ee6c1fb489d4fc16aae3d3b90231ab8dc68b868634b750b", "03-research/phase-510-exchange-clock-diagnostic/experiments/exchange.txt"),
    "03-research/phase-509-clock-smearing/checks/smear.py": ("3e071b787e34c1a8f4acb15121d35b76bac0c1b211e301c093013d0d0463f907", "03-research/phase-509-clock-smearing/experiments/smear.txt"),
    "03-research/phase-508-digital-gated-ports/checks/gate.py": ("bb32f757ad6790dda09051c3053dd3caf75fd5138bddb10d4b5ed5332cd36a2f", "03-research/phase-508-digital-gated-ports/experiments/gate.txt"),
    "03-research/phase-507-dual-port-calibration/checks/ports.py": ("5311b2ac63498c96459a3fa01497d0d910e86113107e5a2889e8d7b0179a5cdf", "03-research/phase-507-dual-port-calibration/experiments/ports.txt"),
    "03-research/phase-506-calibration-coverage/checks/probe.py": ("e863df927746a21cc080c93f0cb6b41e582223d30a947e53b2ae23e7548392d2", "03-research/phase-506-calibration-coverage/experiments/probe.txt"),
    "03-research/phase-504-blind-phase-sampling/checks/blind.py": ("a9a8d9bedb31e3ba7e93a9bc9e5c6a5cba973e38a5815c3c0fad5219c9e27e63", "03-research/phase-504-blind-phase-sampling/experiments/blind.txt"),
    "03-research/phase-503-delay-complexity/checks/scale.py": ("2c463232266de6cb1b7a219bbd4d08bc58396ca7cfef69b7701888c2687080c1", "03-research/phase-503-delay-complexity/experiments/scale.txt"),
    "03-research/phase-502-carrier-cancellation/checks/carrier.py": ("1100b7f0dc332c7aa875ac1b90d87e6d8299fb1ebf577e43b73a09aaa2630fb4", "03-research/phase-502-carrier-cancellation/experiments/carrier.txt"),
    "03-research/phase-501-continuous-pauli-disk/checks/disk.py": ("952fe2c2bc28efa5ac28a42d135fcaf2bf136cb7da94c87a3295e57221dde80d", "03-research/phase-501-continuous-pauli-disk/experiments/disk.txt"),
    "03-research/phase-500-trimmed-registration/checks/rank.py": ("7603f5bdd0e4bda1e10a273cae4fe5ccb5a1319298a8f75e67f06bfd17bf5de8", "03-research/phase-500-trimmed-registration/experiments/rank.txt"),
    "03-research/phase-499-port-timing/checks/ports.py": ("28082b05186366b2f46bfdc7080ba547e527f764b351cf4cf6398ecd2a24d9ee", "03-research/phase-499-port-timing/experiments/ports.txt"),
    "03-research/phase-498-edge-registration/checks/edge.py": ("1a3cb03745cfb3fa7d716be0a9564f8c5dc0b6adc55b303283835d9a5bb67cf8", "03-research/phase-498-edge-registration/experiments/edge.txt"),
    "03-research/phase-497-registration-gauge/checks/skew.py": ("ed09665820e5e7e542201d1a013c105251e0d3bf408178dd5b1e935a5b29c805", "03-research/phase-497-registration-gauge/experiments/skew.txt"),
    "03-research/phase-496-paired-time-bins/checks/bins.py": ("2c7d265d88559eddd93f7f1b2471c4780d4214981dc24d807cfc901d44f8b8fb", "03-research/phase-496-paired-time-bins/experiments/bins.txt"),
    "03-research/phase-495-continuous-drift-rate/checks/jump.py": ("5970bd8845de84e3ed81a5500931f42bddd9c03af2052962d83218f46824b99d", "03-research/phase-495-continuous-drift-rate/experiments/jump.txt"),
    "03-research/phase-494-affine-gate-phase/checks/affine.py": ("5ca0afda83d8f67c5faaf332dc23ea107a92710710f0e6d877cb42746ba72f94", "03-research/phase-494-affine-gate-phase/experiments/affine.txt"),
    "03-research/phase-493-single-delay-phase/checks/same.py": ("10653eeac4f8f5e37efddf381c322a92f4ef9d5f9f998d8e69ee9bf9022c7f70", "03-research/phase-493-single-delay-phase/experiments/same.txt"),
    "03-research/phase-492-conjugate-phase-readout/checks/angle.py": ("bd266c9f820f87f75cd9c02d4b9d1e0ce8cddb67a938d7194d358bd1463f70a5", "03-research/phase-492-conjugate-phase-readout/experiments/angle.txt"),
    "03-research/phase-491-shared-tag-witness/checks/fit.py": ("c895c1cfe28fda509c284a2aa66f03f9eaf03ccf6cc21c0c7a87ace4d40562ec", "03-research/phase-491-shared-tag-witness/experiments/fit.txt"),
    "03-research/phase-491-shared-tag-witness/checks/shared.py": ("b0fa17c4970ef8652ad19fe43e936a2052715797c43d2ebfecd88f74b22e0387", "03-research/phase-491-shared-tag-witness/experiments/shared.txt"),
    "03-research/phase-490-random-delay-witness/checks/delay.py": ("dfe019e0615c849b05ff22c0fd998306cf2384836d929cfc59a3c8bd50acedd5", "03-research/phase-490-random-delay-witness/experiments/delay.txt"),
    "03-research/phase-489-phase-shielding/checks/phase.py": ("698700643a27cf5f8dfbf5263d77d5aa657057722137a15c5ebe212837460f92", "03-research/phase-489-phase-shielding/experiments/phase.txt"),
    "03-research/phase-488-static-drive-mixing/checks/static.py": ("02acf01fb27e6707a8167b1475c586c4734cd3a077ecf87be593c9237ca7ab7a", "03-research/phase-488-static-drive-mixing/experiments/static.txt"),
    "03-research/phase-487-permuted-drives/checks/ports.py": ("378bc2fab72a685dae1252e086840d7443010cde36426d74fb4d6a10646ba180", "03-research/phase-487-permuted-drives/experiments/ports.txt"),
    "03-research/phase-486-common-gain-frontier/checks/fit.py": ("95c31df7b779590102d0e0ca994399586b205534661e364a1656976248851140", "03-research/phase-486-common-gain-frontier/experiments/fit.txt"),
    "03-research/phase-486-common-gain-frontier/checks/gain.py": ("770fb9a09a32a853c02f933092fabc3822df4a86ea25fbd3a3445f927496174b", "03-research/phase-486-common-gain-frontier/experiments/gain.txt"),
    "03-research/phase-485-cascade-retuning/checks/retune.py": ("6f655d393c01c92daadc6ccdaf95a3df5df32d1adfe8a1b36792e74e7d74ba28", "03-research/phase-485-cascade-retuning/experiments/retune.txt"),
    "03-research/phase-484-cascade-action/checks/search.py": ("189a01942f6fa7caef6a3af18a30eeaf343063ef62ee54a1e94db6d2e0537587", "03-research/phase-484-cascade-action/experiments/search.txt"),
    "03-research/phase-484-cascade-action/checks/action.py": ("763c79d1a71ce424737fd28fe6189daefedd37113af141b61c39a28696fde2e5", "03-research/phase-484-cascade-action/experiments/action.txt"),
    "03-research/phase-483-passive-tag-cascade/checks/cascade.py": ("bc03263dd201ee941623bacee815a57bfb418e465319eca70c06431b1839f959", "03-research/phase-483-passive-tag-cascade/experiments/cascade.txt"),
    "03-research/phase-482-causal-tag-supply/checks/supply.py": ("1d8c25a9a1a024de598eca5227a6031b63dadb2528686cd885628ba1e3c4bcec", "03-research/phase-482-causal-tag-supply/experiments/supply.txt"),
    "03-research/phase-481-lossy-balanced/checks/loss.py": ("3ee3f9ff2bea97d23fa3b76c361584c803332e7417e09d67ff310b56bd57f43a", "03-research/phase-481-lossy-balanced/experiments/loss.txt"),
    "03-research/phase-480-bounded-clock-drift/checks/drift.py": ("31a354641649f51d201da40c7d3712222b5fd66610a8855c88286bfc191e24cd", "03-research/phase-480-bounded-clock-drift/experiments/drift.txt"),
    "03-research/phase-479-continuous-alignment/checks/align.py": ("8137a5c2520d45b39ba05b60ba60dbc0cd95e52abddb90d8f043893d2347f109", "03-research/phase-479-continuous-alignment/experiments/align.txt"),
    "03-research/phase-478-core-scan/checks/scan.py": ("1020ba0fad5814b61670165ab4d6ed8c1872b037d63b78f1073666a5aa17157d", "03-research/phase-478-core-scan/experiments/scan.txt"),
    "03-research/phase-477-intensity-certification/checks/certify.py": ("77605d8010cb177c19c7588f19659080a172b60a399bc1f5e7fe6042e9866678", "03-research/phase-477-intensity-certification/experiments/certify.txt"),
    "03-research/phase-476-noisy-intensity-core/checks/core.py": ("d9020be4ef7274c67477984128f1026e6e93517deffa93c8a4acd9e7da44c167", "03-research/phase-476-noisy-intensity-core/experiments/core.txt"),
    "03-research/phase-475-intensity-cut/checks/cut.py": ("fef4ae30db37a73d4120bde02082299213c7d48eef30311b7d52e7e54b71d168", "03-research/phase-475-intensity-cut/experiments/cut.txt"),
    "03-research/phase-474-thermal-slew-order/checks/order.py": ("52e863c2bf85195bfad44228448d1ea4180b4a3025925dd5c682e17ebce008ca", "03-research/phase-474-thermal-slew-order/experiments/order.txt"),
    "03-research/phase-473-known-intensity/checks/signs.py": ("16f8602db7efc2ba28aff0864c6f47b200a4722587f0844f212579880ef6a9e6", "03-research/phase-473-known-intensity/experiments/signs.txt"),
    "03-research/phase-472-joint-monitor-budget/checks/joint.py": ("a70004763f02730257f864c297d0a86fcc56f54607ede311b11dd7fd323a1fbd", "03-research/phase-472-joint-monitor-budget/experiments/joint.txt"),
    "03-research/phase-471-complete-balanced-counts/checks/bits.py": ("3522fb6af4a2cf6ac4c8cdd6696837222eba137524e12d969780b2b298805208", "03-research/phase-471-complete-balanced-counts/experiments/bits.txt"),
    "03-research/phase-470-adaptive-monitor-limit/checks/limit.py": ("57b808454e1e31157854f4162db4f39e4c01caa4472ec5511ba923e906972697", "03-research/phase-470-adaptive-monitor-limit/experiments/limit.txt"),
    "03-research/phase-469-random-field-score/checks/random.py": ("a86ad089864d5923f91eea9641f47045760508d2eae54618445fa163fee94e2b", "03-research/phase-469-random-field-score/experiments/random.txt"),
    "03-research/phase-468-blind-monitor-bank/checks/bank.py": ("06359325495c48505b537a943ce6150f6e800465d9b7fe3210b2f177d3c4624d", "03-research/phase-468-blind-monitor-bank/experiments/bank.txt"),
    "03-research/phase-467-field-witness/checks/witness.py": ("88595eb6d27d109cafcd2875e40266e00fbc0d8cae161b980e697c25be4f13bb", "03-research/phase-467-field-witness/experiments/witness.txt"),
    "03-research/phase-466-hidden-thermal-cost/checks/twins.py": ("ff7cf75aac1d5f22751ecbdefceeea551c3c9f0a21055462b44dbc2559618bd6", "03-research/phase-466-hidden-thermal-cost/experiments/twins.txt"),
    "03-research/phase-465-mismatch-scale/checks/scale.py": ("1e509cab9c588530c73d48871a7984591dc47904748afecb8fc0e0b497adc1d3", "03-research/phase-465-mismatch-scale/experiments/scale.txt"),
    "03-research/phase-464-unmatched-interface/checks/unmatched.py": ("8b763a1b2b0bc7e2c287c39ce44b03a925cf2284ca51100be7ef6b794b371976", "03-research/phase-464-unmatched-interface/experiments/unmatched.txt"),
    "03-research/phase-463-reader-threshold/checks/threshold.py": ("d665ece2e3fba73b92fa3e56cca12a13856070a4e56afe6c73f8cf1fca4be9b1", "03-research/phase-463-reader-threshold/experiments/threshold.txt"),
    "03-research/phase-462-occupied-resonance/checks/occupied.py": ("64caa744407255f512870a9d98a2fef5de3172248e87e13af942c0e3160f5b36", "03-research/phase-462-occupied-resonance/experiments/occupied.txt"),
    "03-research/phase-461-thermal-optimum/checks/thermal_series.py": ("2e1140647ac02711f640cf5cd019fd97a7e20c6553c90570e6121319bb8ab6c2", "03-research/phase-461-thermal-optimum/experiments/thermal_series.txt"),
    "03-research/phase-460-thermal-deficit/checks/thermal.py": ("d5713e94d09eccf76f519bd7b4fde41659bc4af503ba671bd8efc52c0e6b3228", "03-research/phase-460-thermal-deficit/experiments/thermal.txt"),
    "03-research/phase-459-spectral-tightness/checks/tail.py": ("e692fe036c59546f45711d5aee8ce1564e2ddb151db45904944798feebc97992", "03-research/phase-459-spectral-tightness/experiments/tail.txt"),
    "03-research/phase-458-uniform-edge-floor/checks/floor.py": ("bdd02c69a28ed85d43caeeacf5d72624fec1f38b7373f308202abab06eb66486", "03-research/phase-458-uniform-edge-floor/experiments/floor.txt"),
    "03-research/phase-457-modular-scattering/checks/modular.py": ("d2c00417f9c03e3306f5e4bcdcc38e2ef3b1f1e69d47874168c6541bbedfa61d", "03-research/phase-457-modular-scattering/experiments/modular.txt"),
    "03-research/phase-456-transfer-spectrum/checks/spectrum.py": ("b35670af9e3d9628f7a79db6cfefe5b357efd61656f3834d135070151c32a78e", "03-research/phase-456-transfer-spectrum/experiments/spectrum.txt"),
    "03-research/phase-455-sharp-edge-price/checks/price.py": ("1b2f0645d6238fff586aeb1919e8783e07d5594abc679ddf23df3b27a9b1e999", "03-research/phase-455-sharp-edge-price/experiments/price.txt"),
    "03-research/phase-454-edge-scattering/checks/edge.py": ("1983108bb1bcc39759acd9bfc7a383c81c3b9bf52c90ae7b6dbd67c9205b9aa8", "03-research/phase-454-edge-scattering/experiments/edge.txt"),
    "03-research/phase-453-local-scattering/checks/local.py": ("1534b5e28e467d51291fd591506f6cf14add8aa6bf0ad5c6f755c48df255ec40", "03-research/phase-453-local-scattering/experiments/local.txt"),
    "03-research/phase-452-sea-exchange/checks/sea.py": ("6c90590418fe2158cc95e850e3e3a3d1c8f5734321f9afce8e586581b985a19e", "03-research/phase-452-sea-exchange/experiments/sea.txt"),
    "03-research/phase-451-causal-code/checks/guard.py": ("233d63e69d7b5f06040e1f244e54ac287b164697f576fdbcd247c62f03ac661d", "03-research/phase-451-causal-code/experiments/guard.txt"),
    "03-research/phase-450-adaptive-counts/checks/feedback.py": ("f2bec0e1f22e8e0bd817fe8dd69e19f48cb2c6d7b9d090548c55e9afd3da8986", "03-research/phase-450-adaptive-counts/experiments/feedback.txt"),
    "03-research/phase-449-schedule-information/checks/schedule.py": ("04a80fefc982ac05da245faf43c8c6acb2fc30cc7fe6e251115f34581dd54b97", "03-research/phase-449-schedule-information/experiments/schedule.txt"),
    "03-research/phase-448-timed-blocks/checks/blocks.py": ("efc72e5dc4f8f613630db9cd73b690ad8069de894b9ebc59d985058cd4af5290", "03-research/phase-448-timed-blocks/experiments/blocks.txt"),
    "03-research/phase-447-unpaired-counts/checks/shuffle.py": ("af5eecd0da18d31cfa86c50d96b3a881e8b8e357be88cfe34eeae2a1fc76597f", "03-research/phase-447-unpaired-counts/experiments/shuffle.txt"),
    "03-research/phase-446-pooled-energy/checks/pooled.py": ("0b014b2ef9ae1d844995bdf534817daf6e4eb2e6d16287c3d5d2187ed8677963", "03-research/phase-446-pooled-energy/experiments/pooled.txt"),
    "03-research/phase-445-quota-calibration/checks/quota.py": ("2f1ba13656e78449c44c72ec58696d70ea0570258a616ac4dd123992f6f2c2a2", "03-research/phase-445-quota-calibration/experiments/quota.txt"),
    "03-research/phase-444-heterogeneous-fanout/checks/hetero.py": ("b337a7cd7bdba3d77f12f8cde1b16b4d9f66a3f9daa548dc726891e2b561c1d5", "03-research/phase-444-heterogeneous-fanout/experiments/hetero.txt"),
    "03-research/phase-443-balanced-fanout/checks/fan.py": ("fd5abd0c36c5ed27d93b4b5630a914110cbadb15a3243b84e5617b7bcf7f5671", "03-research/phase-443-balanced-fanout/experiments/fan.txt"),
    "03-research/phase-442-backward-reset/checks/reset.py": ("cb7a14deeb880b621f4dd9e754833d4b1cf1786a1a2b0f47dfba7ab8e3548d1a", "03-research/phase-442-backward-reset/experiments/reset.txt"),
    "03-research/phase-441-predictable-detector/checks/memory.py": ("1c6d4706196c70aa27b21e2a99427c568c9da8eaee0b96883930d9660b70f689", "03-research/phase-441-predictable-detector/experiments/memory.txt"),
    "03-research/phase-440-local-train-risk/checks/local.py": ("f4176b09500c31b84f0b7558105b375fac948b75d927b7eed2b621b3af175f4e", "03-research/phase-440-local-train-risk/experiments/local.txt"),
    "03-research/phase-439-exchange-train/checks/train.py": ("074e6941c292d05ba3a3ad39b6aee68a643142486e4cd4514644fdfa6d408446", "03-research/phase-439-exchange-train/experiments/train.txt"),
    "03-research/phase-438-nyquist-exchange/checks/pulse.py": ("a802fdf96fd04f6bf8a787fd82e702db9ce515936f6487d18d77a01b9636ff76", "03-research/phase-438-nyquist-exchange/experiments/pulse.txt"),
    "03-research/phase-437-pure-contrasts/checks/pure.py": ("14c80200630572a27d257c529879912d17c20d6c9097e791b1580576b35dd938", "03-research/phase-437-pure-contrasts/experiments/pure.txt"),
    "03-research/phase-436-complement-probe/checks/complement.py": ("3c994b79fe684a2961df8bad1acbe3a6b8876b384d44527fe3f9caae3f3f32ec", "03-research/phase-436-complement-probe/experiments/complement.txt"),
    "03-research/phase-435-crossed-controls/checks/crossed.py": ("a280d141c4dfdac8fd8c299b9d5631f0bfff2cb23a28cc587dbca84505ac3248", "03-research/phase-435-crossed-controls/experiments/crossed.txt"),
    "03-research/phase-434-twirled-audit/checks/audit.py": ("d561946f2d16ac48410cb1e350d89b8730ba122d6b9e9c3a8af5d2a552ad80a1", "03-research/phase-434-twirled-audit/experiments/audit.txt"),
    "03-research/phase-433-routing-channel/checks/channel.py": ("f6909ec873a1c40d86717c9d6a84f97c509362048aa293a14e22099847bb84de", "03-research/phase-433-routing-channel/experiments/channel.txt"),
    "03-research/phase-432-private-routing/checks/routes.py": ("13331dc5f42f976e6ba02dc758d1656a8270d9b9c747c5340aa1e3a3b815ce9b", "03-research/phase-432-private-routing/experiments/routes.txt"),
    "03-research/phase-431-factorized-loss/checks/gains.py": ("9ac8244ab0f88de991bd6d08f639e9a2ac301f70ba6cfe565079e8dbc0a56e72", "03-research/phase-431-factorized-loss/experiments/gains.txt"),
    "03-research/phase-430-binary-ports/checks/binary.py": ("71c656f1398a3c1fddee9d4310d1c678a9a22cb135de5132eac1fe7aa6d2bc01", "03-research/phase-430-binary-ports/experiments/binary.txt"),
    "03-research/phase-429-finite-exchange-router/checks/router.py": ("907fb930781e85245b922749ef7f1e88d4c46d73e6721969755ea29a25f9c1b2", "03-research/phase-429-finite-exchange-router/experiments/router.txt"),
    "03-research/phase-428-energy-exchange-reference/checks/reference.py": ("c457ad63a2ac01dd75c3ec75b7147512bb0a2a572ad3c1a18653781709e8d0cb", "03-research/phase-428-energy-exchange-reference/experiments/reference.txt"),
    "03-research/phase-427-drift-identification/checks/drift.py": ("8631a6943b599b837f22059c4e591dee48a8abc3492812e3edbcecc4601280bd", "03-research/phase-427-drift-identification/experiments/drift.txt"),
    "03-research/phase-426-internal-reference/checks/pilot.py": ("6a7e2cb96ab67fa6c3aee44131d14f9a0cd48857c45d38507d4fc8e098f66538", "03-research/phase-426-internal-reference/experiments/pilot.txt"),
    "03-research/phase-425-exchange-scores/checks/scores.py": ("9a278e67f7180e48864e9b8988ed1dc3faea8088a0fde6a81aa7fb606f7477e6", "03-research/phase-425-exchange-scores/experiments/scores.txt"),
    "03-research/phase-424-exchange-inversion/checks/invert.py": ("b633d2564324aff460006c6d1bc85fcac59090730304cca951edbc347ab50ed6", "03-research/phase-424-exchange-inversion/experiments/invert.txt"),
    "03-research/phase-423-train-blindness/checks/blind.py": ("a515a1dd66ad8fa23f2a93dc88388885a66638a0b5986969f53d7135e939baf9", "03-research/phase-423-train-blindness/experiments/blind.txt"),
    "03-research/phase-422-exchange-train/checks/train.py": ("eb26b8c107835b7246045db67c661c3b0730e38f23c9efec134819e175b372a3", "03-research/phase-422-exchange-train/experiments/train.txt"),
    "03-research/phase-421-timing-order/checks/jitter.py": ("ae31b369e677b0b682fd3909e4ea0e57fdaafc9eba452ffd1991e4f3ab286bc7", "03-research/phase-421-timing-order/experiments/jitter.txt"),
    "03-research/phase-420-digital-thinning/checks/ticks.py": ("90275e05176ef7fbf2c7c3d492b4af94c5b2e51d4fd1a6ea1d56d7ae0d9ce313", "03-research/phase-420-digital-thinning/experiments/ticks.txt"),
    "03-research/phase-419-click-decoder/checks/decode.py": ("b2159ded5360807d58f60a68ae97be85a8dfeb72a5cafe1e650639d598f75b68", "03-research/phase-419-click-decoder/experiments/decode.txt"),
    "03-research/phase-418-splitter-design/checks/split.py": ("7dd1dd4d24dd9b237a211ed2726907e9b971d1c673f0b45eceac634c4e29c48d", "03-research/phase-418-splitter-design/experiments/split.txt"),
    "03-research/phase-417-diameter-trimming/checks/diameter.py": ("2bb98596cf124c098db1397bb471edebd90e78439b99deb36c1fef8e6b7da958", "03-research/phase-417-diameter-trimming/experiments/diameter.txt"),
    "03-research/phase-416-trimmed-anchors/checks/trim.py": ("cbd53bab6a98e67d14f3fb05ea1b43206bcdecad2b9aaac68bdc329eb7824e78", "03-research/phase-416-trimmed-anchors/experiments/trim.txt"),
    "03-research/phase-415-pooled-orbits/checks/pooled.py": ("2d41e3fbbebbe0fd91754781c7a205ea37541c1545737fafce4aa05641f820c5", "03-research/phase-415-pooled-orbits/experiments/pooled.txt"),
    "03-research/phase-414-growing-phase-blocks/checks/budget.py": ("760a41f65e0bdfd0e046b7898c129b5c58c8ddd588174903e23a14fdc3b4ba5e", "03-research/phase-414-growing-phase-blocks/experiments/budget.txt"),
    "03-research/phase-413-phase-blocks/checks/blocks.py": ("f7ca9062bd628b85ba52794d25a79563e0d3958dd3cfa47a7d7a140101a45cc9", "03-research/phase-413-phase-blocks/experiments/blocks.txt"),
    "03-research/phase-412-band-reference/checks/reference.py": ("8625fa47fea5ac11a9228a103b8c2529b3144ba948235068be4e13b644f09850", "03-research/phase-412-band-reference/experiments/reference.txt"),
    "03-research/phase-411-matched-calibration/checks/matched.py": ("cafdf80470c26b5514b43b198707339b58febe45a95f8d4f53ce4c13c55b6710", "03-research/phase-411-matched-calibration/experiments/matched.txt"),
    "03-research/phase-410-causal-band-router/checks/causal.py": ("013393f6db908dc545008fabfcace6cabfb67107f6f6cd6cdf4f7ac50cae314d", "03-research/phase-410-causal-band-router/experiments/causal.txt"),
    "03-research/phase-409-passive-band-tomography/checks/bands.py": ("cee33dc26c63e27e111889246820d6162c2cd9de96930564faa06bea8445ff49", "03-research/phase-409-passive-band-tomography/experiments/bands.txt"),
    "03-research/phase-408-curved-records/checks/curve.py": ("463c21d446a32fc767996557b36ffde9e7aa79dc00365c66b7dbe6bf3697d231", "03-research/phase-408-curved-records/experiments/curve.txt"),
    "03-research/phase-407-dependent-alphabet/checks/dependent.py": ("65643375611080470a37cf829f4d5b5cfe48a7aa8a0f383df249b40cad647e8a", "03-research/phase-407-dependent-alphabet/experiments/dependent.txt"),
    "03-research/phase-406-sharp-alphabet/checks/midpoint.py": ("9c18c166e2608a61c3c12dfb66e85158656226ee34754d7198f96c01c2d054f6", "03-research/phase-406-sharp-alphabet/experiments/midpoint.txt"),
    "03-research/phase-405-finite-repreparation/checks/alphabet.py": ("4e8818c96b83cde63b2ad88967b1ec52e367446e0798ccb025c83c8630d06c1a", "03-research/phase-405-finite-repreparation/experiments/alphabet.txt"),
    "03-research/phase-404-entropy-sharing/checks/sharing.py": ("2c6ddfae407afe7a2a4a9d378fe757dbfbff62e841b851c031b7290ccbf7d17c", "03-research/phase-404-entropy-sharing/experiments/sharing.txt"),
    "03-research/phase-403-uniform-tag-stability/checks/stability.py": ("34e41b80f82eb3f9c0ef0c89685c949b9f85ab73cc887ef214a63f2f775d1026", "03-research/phase-403-uniform-tag-stability/experiments/stability.txt"),
    "03-research/phase-402-shared-tags/checks/shared.py": ("737e0acd1d39b3316059054832910acf7e4849b5035a188cd3990636756b33c5", "03-research/phase-402-shared-tags/experiments/shared.txt"),
    "03-research/phase-401-tagged-recovery/checks/tag.py": ("062f56b3d0c61e87666435c8b1998841f9d4d9f39ab3a0ef5d37057733cba6f8", "03-research/phase-401-tagged-recovery/experiments/tag.txt"),
    "03-research/phase-400-finite-rotation/checks/rotation.py": ("d3b036ae6f3ac980a07bbc528f62c3ce958e77150fcd63d00fb37238e4fdd141", "03-research/phase-400-finite-rotation/experiments/rotation.txt"),
    "03-research/phase-399-record-fibers/checks/radius.py": ("8a6e9735af3c33e6c5cd9880248ad8f5936db06b849af38470d7b6117444982f", "03-research/phase-399-record-fibers/experiments/radius.txt"),
    "03-research/phase-398-robust-disk/checks/robust.py": ("d9163bdd2d4f5955eb0934698e551bf6b3ad4f12d7550b772280f69eb3b5c1c3", "03-research/phase-398-robust-disk/experiments/robust.txt"),
    "03-research/phase-397-loss-partition/checks/partition.py": ("02a584f675c1f5b48235eaeaf77f48a6a17affcb1509a169454360ef96ff8b8f", "03-research/phase-397-loss-partition/experiments/partition.txt"),
    "03-research/phase-396-pointer-calibration/checks/harmonic.py": ("ef7704af86e435fce7f5b9d981fad074a1275f7331c2b7387e3b1d2ff117f154", "03-research/phase-396-pointer-calibration/experiments/harmonic.txt"),
    "03-research/phase-395-shared-misses/checks/misses.py": ("bee117a1c297135bdae29b521cad990c87cdd3c5b26f56c98e596eebd48b2a7c", "03-research/phase-395-shared-misses/experiments/misses.txt"),
    "03-research/phase-394-count-independent/checks/count.py": ("a9aa055ec15f9a35bcd671a4dd1347f5506921df300c42c6ee9074eb1e5a21e4", "03-research/phase-394-count-independent/experiments/count.txt"),
    "03-research/phase-393-curved-control/checks/curved.py": ("0a25e4a1cba36df1a701f05a465fee2fdbb71e8283f89f32ebcc6e9ea90ae7e9", "03-research/phase-393-curved-control/experiments/curved.txt"),
    "03-research/phase-392-balanced-drift/checks/drift.py": ("945aabff74dc8f2398aa340b35b357893c25c23cef4256976d94a1e7fd90c7bd", "03-research/phase-392-balanced-drift/experiments/drift.txt"),
    "03-research/phase-391-composite-exchange/checks/exchange.py": ("a7ab218e3596ce2ce8b4e9999632979806117709a000627488c11c8046c2582b", "03-research/phase-391-composite-exchange/experiments/exchange.txt"),
    "03-research/phase-390-prefix-rotation/checks/prefix.py": ("e2cbe3abc4079011f2815cc12ea4048612484a6fb3767c3d80b7ce11d4bc7731", "03-research/phase-390-prefix-rotation/experiments/prefix.txt"),
    "03-research/phase-389-protected-carry/checks/carry.py": ("d9bf549b5a2141899dc83d0ea20ad1125abf5746b469c1132cdeb2b91cd14a3b", "03-research/phase-389-protected-carry/experiments/carry.txt"),
    "03-research/phase-388-common-phase/checks/common.py": ("aff2c6e6ce3d394b159c0ddc8ab9bc1cd7785a5d5be2d9189749b4fb99204dac", "03-research/phase-388-common-phase/experiments/common.txt"),
    "03-research/phase-387-streaming-pointer/checks/register.py": ("5af62fcd8bea7af51a3da2edc91ce8c4828c62b814b6c09ef6da20e4e9a06603", "03-research/phase-387-streaming-pointer/experiments/register.txt"),
    "03-research/phase-386-joint-envelope/checks/joint.py": ("9fd06f7c618a06ba6c6fe0f48e02f1216757647e33b0399499d089a3c554e78e", "03-research/phase-386-joint-envelope/experiments/joint.txt"),
    "03-research/phase-385-collective-pointer/checks/pointer.py": ("abdc3266988da37316bb128fe1db9f9111acd3a1a1de3ee20c360c74081bea9d", "03-research/phase-385-collective-pointer/experiments/pointer.txt"),
    "03-research/phase-384-radial-record/checks/radial.py": ("596c385425dbf6df3205f91661fd4bcf60719536be78535dcdc253f484712ae3", "03-research/phase-384-radial-record/experiments/radial.txt"),
    "03-research/phase-383-biased-loss/checks/disk.py": ("9f545819ccd00d29362e9a7c63565b101bb3d5e8e2051302865c3c5b08ac5510", "03-research/phase-383-biased-loss/experiments/disk.txt"),
    "03-research/phase-382-loss-envelope/checks/loss.py": ("e24600f3fdd983dfc5883ba187015e0bfbde9c5291e3cb67fe1617991e3fc335", "03-research/phase-382-loss-envelope/experiments/loss.txt"),
    "03-research/phase-381-pooled-information/checks/information.py": ("5300aac196e47aec09ccb1aa674797e236e3460d683748c54dc97c98ea9ef392", "03-research/phase-381-pooled-information/experiments/information.txt"),
    "03-research/phase-380-matched-drive/checks/drive.py": ("76df80937395ca2aeed7ffc21ed8beaa739652daa6b33b22915d4a53d99d887c", "03-research/phase-380-matched-drive/experiments/drive.txt"),
    "03-research/phase-379-pooled-release/checks/pooled.py": ("c344d58a1759b601f7878412d18cdac6723701e33d167417b16e0ef87eac50f3", "03-research/phase-379-pooled-release/experiments/pooled.txt"),
    "03-research/phase-378-source-phase/checks/freedom.py": ("163efeba859a2c58478f3e8c35e10b9729c4a54802ce0cade0d9fa751d53f4d2", "03-research/phase-378-source-phase/experiments/freedom.txt"),
    "03-research/phase-377-causal-emission/checks/emission.py": ("7b94025795912be5782e14c4cf3dea67226fa970a10b0ae1e32b834fc8fc3e15", "03-research/phase-377-causal-emission/experiments/emission.txt"),
    "03-research/phase-376-swapped-calibration/checks/swap.py": ("210f02919a15df4b6c072018fa7a8a5aabd3069c4081ec9d3dfbc7cb0af60626", "03-research/phase-376-swapped-calibration/experiments/swap.txt"),
    "03-research/phase-375-quiet-port/checks/port.py": ("a2dc013b8f7c846e3009f37e20f3e0701176cc68a2d4f9e472f1b540f1be6626", "03-research/phase-375-quiet-port/experiments/port.txt"),
    "03-research/phase-374-hybrid-angle/checks/hybrid.py": ("5ea61be6116b538a3a11b1ebe70985a877a6ed49653fe5f084a45df540f9abc0", "03-research/phase-374-hybrid-angle/experiments/hybrid.txt"),
    "03-research/phase-373-channel-coherences/checks/risk.py": ("141cf4b121c55237bddb90fc74c568e3f3d82999e934ce8c21e796fffe0380ce", "03-research/phase-373-channel-coherences/experiments/risk.txt"),
    "03-research/phase-371-positive-band/checks/lift.py": ("19141006cd597c7b0809b50711d79055f4f59caf56d91cd3f66278a2d1b32ad6", "03-research/phase-371-positive-band/experiments/lift.txt"),
    "03-research/phase-370-differential-pauli/checks/pauli.py": ("dc92f1039716c36c7bf70d73b1039adb651a195e02dc21c137797afbc7bc0f37", "03-research/phase-370-differential-pauli/experiments/pauli.txt"),
    "03-research/phase-369-reference-drift/checks/drift.py": ("e6bf1313a6f533cf4c7a54d46d5673d9dcc6d27cae3b6362e163973c71e1e0af", "03-research/phase-369-reference-drift/experiments/drift.txt"),
    "03-research/phase-368-passive-score/checks/budget.py": ("a08feda5ae2df37715d0e90ee1684fd2264016f1644a6bfe639bac1a4ece0d6a", "03-research/phase-368-passive-score/experiments/budget.txt"),
    "03-research/phase-364-switch-curvature/checks/curvature.py": ("a8ae0e12a5c3665d10f039dbb613eba730d12bb01d8573c17557fedd0572e3fc", "03-research/phase-364-switch-curvature/experiments/curvature.txt"),
    "03-research/phase-361-degenerate-gradients/checks/jets.py": ("f464e893fca270d647d7c2c79b4e496d894e931420ea127a5068b6dadd6b91d7", "03-research/phase-361-degenerate-gradients/experiments/jets.txt"),
    "03-research/phase-360-switch-accumulation/checks/switches.py": ("ddece16a2c001765b3d21a23c08d387804806a07de6eb5e313f30c1de7c80a81", "03-research/phase-360-switch-accumulation/experiments/switches.txt"),
    "03-research/phase-359-forced-saturation/checks/deletion.py": ("7796f6231c1067b1cee70cb7484547df428e0727a3f2c85c0a7b0637cc5d3a0a", "03-research/phase-359-forced-saturation/experiments/deletion.txt"),
    "03-research/phase-358-signal-splitting/checks/split.py": ("9392bdfb4b1afbc5514da6530386cb50eccb4a3562b48b3edcc5acc22607ac2c", "03-research/phase-358-signal-splitting/experiments/split.txt"),
    "03-research/phase-357-decision-span/checks/span.py": ("de1d02e3c79a574c7508bf1b97210061205a705127b86329823c2c2761a78e41", "03-research/phase-357-decision-span/experiments/span.txt"),
    "03-research/phase-356-joint-conflicts/checks/joint.py": ("7d8c31cbd430a60b6d8bafde7644ea8789d9896bd8221486aa8c79953cf0c455", "03-research/phase-356-joint-conflicts/experiments/joint.txt"),
    "03-research/phase-355-paired-tails/checks/paired.py": ("76964c6ca8d7174b71cff8cf74866c1b3f119425f8695d1546bbc45e678e3c7a", "03-research/phase-355-paired-tails/experiments/paired.txt"),
    "03-research/phase-354-global-constellations/checks/grid.py": ("5df831c7f3733703e3bf4507bb21d530ff090df68374da957bb828ad544c9e30", "03-research/phase-354-global-constellations/experiments/grid.txt"),
    "03-research/phase-353-triangle-reward/checks/triangle.py": ("ba4d89693aead4cb314ce25641e6cbd5e59c4f7cb2f573a7398a3613f1031d1d", "03-research/phase-353-triangle-reward/experiments/triangle.txt"),
    "03-research/phase-352-multiple-waveforms/checks/ternary.py": ("32273bc4b5be46b82db3a50a2cd4176db888c4c8284c4870039f9d36eec79d8c", "03-research/phase-352-multiple-waveforms/experiments/ternary.txt"),
    "03-research/phase-351-decision-leakage/checks/reward.py": ("823cb75396f96bd307ca948b2ca625d69f1c018c0da2f6fe30720406339c4113", "03-research/phase-351-decision-leakage/experiments/reward.txt"),
    "03-research/phase-350-commitment-window/checks/window.py": ("c9119f2dc3ad4e8f52f569f5cb1ddd41a5ce56d6d3aeb6c75ef0e6395ad8ba00", "03-research/phase-350-commitment-window/experiments/window.txt"),
    "03-research/phase-349-continuous-drive/checks/drive.py": ("9ed9a75bcb95c3e99d1422bf5029cf50d33a121c445c5662f176c7d33ab6653c", "03-research/phase-349-continuous-drive/experiments/drive.txt"),
    "03-research/phase-348-slew-bank/checks/slew.py": ("bdb2abcf1029eaecc7c28d27e8df5b7d90c076ff92defa18fdf2d6ff6afb1a4a", "03-research/phase-348-slew-bank/experiments/slew.txt"),
    "03-research/phase-347-causal-leakage/checks/pole.py": ("c68f981db4270f31d9c5dd0b041888e7dbe871271236b1952c923d699e78e53b", "03-research/phase-347-causal-leakage/experiments/pole.txt"),
    "03-research/phase-346-monitor-memory/checks/memory.py": ("00c111fdf9b189e0062c9fb9003baa88444d1786a5328887d1637e02d8391977", "03-research/phase-346-monitor-memory/experiments/memory.txt"),
    "03-research/phase-345-source-energy/checks/monitor.py": ("d72dbf5a9cc2da8ae78ac01ae6e1200ebd697d7b2d2c690ecac64f23237d0339", "03-research/phase-345-source-energy/experiments/monitor.txt"),
    "03-research/phase-344-matched-leakage/checks/matched.py": ("08de42479919ac2c7671f91c2beaed10957d8f650ce383ed941322c16f70eb64", "03-research/phase-344-matched-leakage/experiments/matched.txt"),
    "03-research/phase-343-dual-audit/checks/dual.py": ("1f8831239c19fe0f114a6254fd43a02209312e6c986d008c43cf620b47f13551", "03-research/phase-343-dual-audit/experiments/dual.txt"),
    "03-research/phase-342-sparse-leakage/checks/leak.py": ("ea2fbd12a350e498534a5277884723538b9755ebdaa728cd5fe990268d6031f5", "03-research/phase-342-sparse-leakage/experiments/leak.txt"),
    "03-research/phase-341-sparse-audit/checks/targets.py": ("4c4e4e1b31d293427ce90dd20e73547deb6359322afec1d7e2608620fde85bec", "03-research/phase-341-sparse-audit/experiments/targets.txt"),
    "03-research/phase-340-sparse-ceiling/checks/ceiling.py": ("544f8bdfecf05b712797681174084d060533c15a93217e12364cd0200d91be4f", "03-research/phase-340-sparse-ceiling/experiments/ceiling.txt"),
    "03-research/phase-339-missing-contexts/checks/support.py": ("080b3f1a419057ebe2a4e97491c891c341d6f0606fb9cf57745f2ce5fa5ec9fe", "03-research/phase-339-missing-contexts/experiments/support.txt"),
    "03-research/phase-338-known-settings/checks/known.py": ("7ec872b14e383d47ba99feb1b4f4f3fb710ee2b477e2601298dbff5773e88147", "03-research/phase-338-known-settings/experiments/known.txt"),
    "03-research/phase-337-setting-dependence/checks/bias.py": ("95cd1f15d1c01ddbb51f49426d18ec5aae851d4bcc8a9550165f6502bc47ca63", "03-research/phase-337-setting-dependence/experiments/bias.txt"),
    "03-research/phase-336-binary-claim/checks/fixed.py": ("0ec33f0e2bdac3250d847924208cc7ba2b71948cfe4c2986c2f15fb5159f2657", "03-research/phase-336-binary-claim/experiments/fixed.txt"),
    "03-research/phase-336-binary-claim/checks/binary.py": ("c2973a9452ecc2d50444efb19d2b640a8bf5c2cc27370f7d0e7c013c5a847641", "03-research/phase-336-binary-claim/experiments/binary.txt"),
    "03-research/phase-335-mixed-access/checks/mixed.py": ("9dd1e65589bb18a0f8527f1e444fa6d3b52481e444047ee861df3e608d6269c3", "03-research/phase-335-mixed-access/experiments/mixed.txt"),
    "03-research/phase-334-local-cover/checks/cover.py": ("61d3795532ee1f7e9b6e9eafea3c54653272612ab7e17281c5c356dea30c08cb", "03-research/phase-334-local-cover/experiments/cover.txt"),
    "03-research/phase-333-selective-audit/checks/retrieval.py": ("3a4118e3ea7838ac4526794418f022d914553e3de94f40dc94ee3725d8be182d", "03-research/phase-333-selective-audit/experiments/retrieval.txt"),
    "03-research/phase-332-private-parity/checks/challenge.py": ("3fb8fa1e86708cf8884a98a854c4195ab922bf06c03648efeacc02c4a34ae3c2", "03-research/phase-332-private-parity/experiments/challenge.txt"),
    "03-research/phase-331-ordered-effects/checks/order.py": ("9ce32dcbfba0cf4ec3af3fe0b768c58f8530dab2dd828683c2f42a61f02d07d3", "03-research/phase-331-ordered-effects/experiments/order.txt"),
    "03-research/phase-330-blind-parity/checks/parity.py": ("63bf880da5b630093a9e1d137bac4e6e5ede3475a186d3c91d5947381315b851", "03-research/phase-330-blind-parity/experiments/parity.txt"),
    "03-research/phase-329-blind-wick/checks/twins.py": ("09a60a18120e32f4d16d7a31656e68c3f06ff40707bb58aae98f9a034c75afea", "03-research/phase-329-blind-wick/experiments/twins.txt"),
    "03-research/phase-328-upstream-assignment/checks/pilots.py": ("d1e0f30ec6be00d93367bb5104ad053bcaaa1ac325531c7b1bfaaf11e0698e51", "03-research/phase-328-upstream-assignment/experiments/pilots.txt"),
    "03-research/phase-327-transfer-ambiguity/checks/transfer.py": ("bc3d9e89cf3467ce4ccda1de12a5a99d9ed2521413cf3ed8b15eeae692758c02", "03-research/phase-327-transfer-ambiguity/experiments/transfer.txt"),
    "03-research/phase-326-shared-phase-cost/checks/single.py": ("96fe2a4d031d4ece70790f74093ca0c44b066641639ef7fbcc46e9a21a8cd9e3", "03-research/phase-326-shared-phase-cost/experiments/single.txt"),
    "03-research/phase-326-shared-phase-cost/checks/shared.py": ("5c2431042e4f43b3df88f2104ab3dee6835bb77e2c6d13a79b0273371a0deef0", "03-research/phase-326-shared-phase-cost/experiments/shared.txt"),
    "03-research/phase-325-aperture-mixing/checks/mixer.py": ("3cd7f48d4037c217ffa66e28390108ca06b1c8ab430cabd67fd44858913d579e", "03-research/phase-325-aperture-mixing/experiments/mixer.txt"),
    "03-research/phase-324-switch-budget/checks/guard.py": ("8ab4812a4af4dbc39afba15afdbfb23578e0820abfac7131e299a0ad2888d508", "03-research/phase-324-switch-budget/experiments/guard.txt"),
    "03-research/phase-323-port-randomization/checks/swap.py": ("1fc8556a170ca5acc9e6bfa4dc9bf20d9428003d1979a0a3d5bce988fd642259", "03-research/phase-323-port-randomization/experiments/swap.txt"),
    "03-research/phase-322-paid-calibration/checks/paid.py": ("ec6e5aa31cecd8e079a5c527bcffece2feda43ab78df73a45f3cecdf85dcd1a6", "03-research/phase-322-paid-calibration/experiments/paid.txt"),
    "03-research/phase-321-finite-price/checks/price.py": ("1a92a2b4ccf62822af225191ec6f72356138a272a2d7fe1eaca6c985ee838379", "03-research/phase-321-finite-price/experiments/price.txt"),
    "03-research/phase-320-return-pruning/checks/returns.py": ("360ff3f189822f82ea64746d472fa3d7a47239c7a0cdbdddaef02348062467c1", "03-research/phase-320-return-pruning/experiments/returns.txt"),
    "03-research/phase-319-local-lift/checks/lift.py": ("a025e16b2f2e8f8b0f57b436420742ca123e63a4e4c5249915f4a80a263a477d", "03-research/phase-319-local-lift/experiments/lift.txt"),
    "03-research/phase-318-shared-slack/checks/slack.py": ("159666f7975d56522933a398fa09f3149221ccc1db627f8a364c330d9b092e0e", "03-research/phase-318-shared-slack/experiments/slack.txt"),
    "03-research/phase-317-layer-obstruction/checks/layers.py": ("b4d6877357db06b5440e8b4133fc3de04201d2790c70e6f6167fb61fbc441434", "03-research/phase-317-layer-obstruction/experiments/layers.txt"),
    "03-research/phase-316-adaptive-cuts/checks/cuts.py": ("3365fe086f13acbfccc65de214a504c89016a1b180b0aa0c60ab3abf7113517f", "03-research/phase-316-adaptive-cuts/experiments/cuts.txt"),
    "03-research/phase-315-four-scores/checks/cost.py": ("979c61afa8604923a08212aca7976e7ccafab76b1394fe3543e996fd154b1075", "03-research/phase-315-four-scores/experiments/cost.txt"),
    "03-research/phase-314-finite-memory/checks/route.py": ("a0faeb16a625f04092ebbbd2f40e5fbd396a61c7024dcc45b3e57990aa38272a", "03-research/phase-314-finite-memory/experiments/route.txt"),
    "03-research/phase-313-singular-memory/checks/metrics.py": ("9d0d02a8607eabcd9e8a46ccb02b2cf6464e870d72014ea39d337da380e6885f", "03-research/phase-313-singular-memory/experiments/metrics.txt"),
    "03-research/phase-312-score-memory/checks/score.py": ("1630e32f6d479b28602f9ae8d089d5f7d783f0af3af55fd1ac9a43f1ee819062", "03-research/phase-312-score-memory/experiments/score.txt"),
    "03-research/phase-311-passive-bits/checks/passive.py": ("5494246564ebeaf1ce50e313af4f6c6945644fde7a483f05b4b4f170a444474e", "03-research/phase-311-passive-bits/experiments/passive.txt"),
    "03-research/phase-310-matched-reads/checks/matched.py": ("6bffb3634f29c13f968aee9bbc964c7d4a305c7ae7fd2eb0fa01b1ad70ad73fe", "03-research/phase-310-matched-reads/experiments/matched.txt"),
    "03-research/phase-309-binary-aperture/checks/binary.py": ("99831f118e9921a09f73cf8751d967a81bd4794271f76cac57d0db1a9ff9c2f3", "03-research/phase-309-binary-aperture/experiments/binary.txt"),
    "03-research/phase-308-equal-bits/checks/bit.py": ("2fecb5d3f4a2171b528836621a3863b1527ad8356202d2bb94fed15ec67d8b4e", "03-research/phase-308-equal-bits/experiments/bit.txt"),
    "03-research/phase-307-joint-slope/checks/joint.py": ("7ebd24e145641cde8edacbd861826008d775f771ac016e4ba9de3e339b7825bc", "03-research/phase-307-joint-slope/experiments/joint.txt"),
    "03-research/phase-306-drifting-modes/checks/drift.py": ("22e86859836f3bbb37c9f7463b6c1d1c4e3cf0b2113594df8a654caa9a779a9a", "03-research/phase-306-drifting-modes/experiments/drift.txt"),
    "03-research/phase-305-finite-resolution/checks/finite.py": ("e348860c3b62e0982f22698d5a83e75ab40481d2f511449073bf76ad0cbeb364", "03-research/phase-305-finite-resolution/experiments/finite.txt"),
    "03-research/phase-304-noisy-scan/checks/resolution.py": ("56164e308fa1ce22eb663dfeaad7773a6628625b3caab9e86cbc4eb1709edd05", "03-research/phase-304-noisy-scan/experiments/resolution.txt"),
    "03-research/phase-303-merging-windows/checks/ratio.py": ("40e6ea57be47f5f614afb431913aca59db46cdcf71c52fea1ea7ae4bcf0c3dde", "03-research/phase-303-merging-windows/experiments/ratio.txt"),
    "03-research/phase-302-boundary-modes/checks/crossing.py": ("e5dbe3c7b0449bb9d5d180167bd67d2f0691d6bdac2134ec845ff6f2be54fe95", "03-research/phase-302-boundary-modes/experiments/crossing.txt"),
    "03-research/phase-301-notch-law/checks/notch.py": ("58d743883749d99a74f45352dddd288b739cbdde43d531eacfb40f44946b8bc1", "03-research/phase-301-notch-law/experiments/notch.txt"),
    "03-research/phase-300-blind-aperture/checks/aperture.py": ("0716363cc13baf23a8d241414028f5100677dc6030d56b631cdf64ae6d255a79", "03-research/phase-300-blind-aperture/experiments/aperture.txt"),
    "03-research/phase-299-spectral-monitor/checks/band.py": ("724f58a795fbee661b7a23135ebe9d95a5d1c0b29cf0e424ecb639cb5214c06e", "03-research/phase-299-spectral-monitor/experiments/band.txt"),
    "03-research/phase-298-isolation-monitor/checks/tap.py": ("40021c4168653b455c22ab142fa8ab84631eb45d911984cb438b8e52d6b1a2c5", "03-research/phase-298-isolation-monitor/experiments/tap.txt"),
    "03-research/phase-297-soft-pilots/checks/soft.py": ("697de9cba44aa5fbf665ed21eb8bf9ab068ccd1ba6c2e73f17af5e152f92ac07", "03-research/phase-297-soft-pilots/experiments/soft.txt"),
    "03-research/phase-296-private-pilots/checks/private.py": ("4452ae253e657dc2c56eb771f811499e23fa8b864574dd1e6fdc992889510bee", "03-research/phase-296-private-pilots/experiments/private.txt"),
    "03-research/phase-295-mask-twirl/checks/joint.py": ("79531c2307c95294dd939b5b6650da7d20d6114c07b1009c36c13014885141b4", "03-research/phase-295-mask-twirl/experiments/joint.txt"),
    "03-research/phase-294-probe-calibration/checks/shutter.py": ("3268208786288edd78554d2e7b3a751d852fe8f7db65c3ac427eeb952a1bea16", "03-research/phase-294-probe-calibration/experiments/shutter.txt"),
    "03-research/phase-293-probe-risk/checks/risk.py": ("775635a6c7319b1620ba7ff3c748cf3e353510c3cfa5e5bf770b75ac21fe013a", "03-research/phase-293-probe-risk/experiments/risk.txt"),
    "03-research/phase-292-probe-score/checks/score.py": ("010df0c7f655c25f86652d2017a67dfb9da41d455745f0b362c7e809024eb799", "03-research/phase-292-probe-score/experiments/score.txt"),
    "03-research/phase-291-lossy-probe/checks/loss.py": ("084bdab23afb30c691ac757eae81494044803007d581dc0e213175ca6a969825", "03-research/phase-291-lossy-probe/experiments/loss.txt"),
    "03-research/phase-290-probe-rank/checks/ports.py": ("643c8cd99756e68b36fde7bc7183b2a6a2dfbb7710289ae2ba7e87f1771ec67e", "03-research/phase-290-probe-rank/experiments/ports.txt"),
    "03-research/phase-289-thermal-response/checks/thermal.py": ("1994b4b3690d60876736680c5cfc30875e18729a766d8ce66e6bdbeddd668424", "03-research/phase-289-thermal-response/experiments/thermal.txt"),
    "03-research/phase-288-occupied-plate/checks/occupied.py": ("ead5efecfe4718269bd24c0d7746b5e47e48dbf399bfce1a35ed1e2f02792da3", "03-research/phase-288-occupied-plate/experiments/occupied.txt"),
    "03-research/phase-287-tied-transmission/checks/tied.py": ("18097fe0bcbe2ffcbc4dcb758155d2e10d68283d2a7941ea439cf066dbf75874", "03-research/phase-287-tied-transmission/experiments/tied.txt"),
    "03-research/phase-286-loss-balancing/checks/balance.py": ("bd1f08a3dfe81b9ebc324f171b64efdb6b8df1ef0ccb4aa4e8a4f1764deb9c0b", "03-research/phase-286-loss-balancing/experiments/balance.txt"),
    "03-research/phase-285-lossy-router/checks/loss.py": ("d0c171b366c0bb31394d8f7c8aabbf0737607cd3bd151c3a04a4eb8e080f3786", "03-research/phase-285-lossy-router/experiments/loss.txt"),
    "03-research/phase-284-three-path-router/checks/router.py": ("39645c4e6395e65fedcaf0278ddcc745f900765d0f1f5b27429663cbe6b311d7", "03-research/phase-284-three-path-router/experiments/router.txt"),
    "03-research/phase-283-packet-emission/checks/emitter.py": ("e288481ccc876a3685e2136795eef861c8a7ee87d887d2347ab90698da4c2599", "03-research/phase-283-packet-emission/experiments/emitter.txt"),
    "03-research/phase-282-preparation-action/checks/source.py": ("c40f89ab7190a21b040dda02d4a750736a9bdc544ca9e1593ab905a436441219", "03-research/phase-282-preparation-action/experiments/source.txt"),
    "03-research/phase-281-contrast-robustness/checks/robust.py": ("3cded4134b3ac7d152b20aa3d2abc19e5eb596c92299fd1beddcd1ba2643e287", "03-research/phase-281-contrast-robustness/experiments/robust.txt"),
    "03-research/phase-280-exchange-risk/checks/mixture.py": ("f47366c121ece47c7c3ff4a85c1e889c305712888a8dedb78bc4f3c13b4b2bcf", "03-research/phase-280-exchange-risk/experiments/mixture.txt"),
    "03-research/phase-279-exchange-metric/checks/metric.py": ("0f941da1f06aaf5a38638c458f11b12bcd9f54852095f9c30312235e0b4ba229", "03-research/phase-279-exchange-metric/experiments/metric.txt"),
    "03-research/phase-278-strong-exchange/checks/strong.py": ("620420b023349722c579e873e9bca14e2552c95c1698c324e2cff07c201c506f", "03-research/phase-278-strong-exchange/experiments/strong.txt"),
    "03-research/phase-278-strong-exchange/checks/search.py": ("19f1bf360e0a1f64e06d2f67323a4a7a5130861bfe4a25ca760af3cc0e3bd758", "03-research/phase-278-strong-exchange/experiments/search.txt"),
    "03-research/phase-277-exchange-information/checks/exchange.py": ("acee074c6fb85ba0c436a06a2d483c1fc26acad5dcc70629ccce722ca335ef10", "03-research/phase-277-exchange-information/experiments/exchange.txt"),
    "03-research/phase-276-separable-readout/checks/phasebound.py": ("aa611c32a28fa4bf4ca84f256855139ef94957efe2cbbcc6a5a24bda42e4a8ad", "03-research/phase-276-separable-readout/experiments/phasebound.txt"),
    "03-research/phase-275-decoder-controls/checks/decoder.py": ("9753bc9e44f4a7d059160082eca0cc6c217b140b02fa50eb0db3b7bca7467042", "03-research/phase-275-decoder-controls/experiments/decoder.txt"),
    "03-research/phase-274-packet-interface/checks/interface.py": ("71302357f5e7f6a88d84e6eedd668f0556cb88e9ed3d0c54f3e0570366fbe077", "03-research/phase-274-packet-interface/experiments/interface.txt"),
    "03-research/phase-273-control-envelope/checks/envelope.py": ("1163c2386261ea38ab8db67f075c738aebf2c3a1869120679ea19afcae8597d6", "03-research/phase-273-control-envelope/experiments/envelope.txt"),
    "03-research/phase-272-unequal-risk/checks/unequal.py": ("d0566600e54e6bd9b80b4f0a4359247e3e845e63d09614138d5ec62d55004f9d", "03-research/phase-272-unequal-risk/experiments/unequal.txt"),
    "03-research/phase-271-phase-risk/checks/risk.py": ("772473981189fc14e9bcc4fc8e771bf9a352ca2bf2ad2c71bac219234720b4ed", "03-research/phase-271-phase-risk/experiments/risk.txt"),
    "03-research/phase-270-continuous-phases/checks/phase.py": ("6d271a1cfcd643cf72c544d0d908b1febbac867bc82f5c8483fb60b0eb9e48ad", "03-research/phase-270-continuous-phases/experiments/phase.txt"),
    "03-research/phase-269-reference-probe/checks/reference.py": ("c6a0bc29c63b5ff6054859390f97ba94af64d66ddc42cadb340c4680bda4428f", "03-research/phase-269-reference-probe/experiments/reference.txt"),
    "03-research/phase-268-coherent-record/checks/coherent.py": ("ba6a914bc542dcdbb2842b840968529015889111530bdd489f9fdce430d0a4fa", "03-research/phase-268-coherent-record/experiments/coherent.txt"),
    "03-research/phase-267-axis-record/checks/axis.py": ("8b789c69637407c2e3f006dd9a1cb187e19fa94608c4a2df58399029e9440ed8", "03-research/phase-267-axis-record/experiments/axis.txt"),
    "03-research/phase-266-probe-mismatch/checks/mismatch.py": ("37d821b872f47d55531321014a0bb6a79e2a8e124e7164c24757486c27e61469", "03-research/phase-266-probe-mismatch/experiments/mismatch.txt"),
    "03-research/phase-265-calibrated-tails/checks/tails.py": ("9d6cd1e59ca2ac55041997e234ee98f4503ef4300d3f8cfb8a9372ae10cecebe", "03-research/phase-265-calibrated-tails/experiments/tails.txt"),
    "03-research/phase-264-calibration-test/checks/calibrate.py": ("993f0480c327c76772eab8a033eb3723aea45c85ac91abbde73e66408112ac47", "03-research/phase-264-calibration-test/experiments/calibrate.txt"),
    "03-research/phase-263-noisy-frame/checks/noisy.py": ("54ff063a1c8f40eef41fb99bac36bd3e280370f5d037bf8a3f0ac0eeddb02dd4", "03-research/phase-263-noisy-frame/experiments/noisy.txt"),
    "03-research/phase-262-late-erasure/checks/delay.py": ("2a9cc18be871aba8fc072f72f2e2eff5d4e5232417be1e9c5cf4b10bf28c59c8", "03-research/phase-262-late-erasure/experiments/delay.txt"),
    "03-research/phase-261-swap-transfer/checks/swap.py": ("d0f156277eb01cee1e49981ea8e427133a76a6a5ab557b00cd2d1f5786f232d2", "03-research/phase-261-swap-transfer/experiments/swap.txt"),
    "03-research/phase-260-unequal-rails/checks/rails.py": ("ffb09fb02f942d979dd9358cba4c1dd3b095ef4f94a2b20481a65137ed1da066", "03-research/phase-260-unequal-rails/experiments/rails.txt"),
    "03-research/phase-259-dispersive-link/checks/link.py": ("5387c1d474437e1b3e300d7af6ba45fad12c407a72359d2e37df348c53ec13bd", "03-research/phase-259-dispersive-link/experiments/link.txt"),
    "03-research/phase-258-causal-source/checks/cascade.py": ("26283a7e877f4522fac04e576f76d5492db4ba0e18cace511d651505d1ae5a9e", "03-research/phase-258-causal-source/experiments/cascade.txt"),
    "03-research/phase-257-thermal-band/checks/band.py": ("6711fc6b529c48633c4d234f4aa152914b4e1acd58164d63ec0dfcab61fbd792", "03-research/phase-257-thermal-band/experiments/band.txt"),
    "03-research/phase-256-sea-disturbance/checks/sea.py": ("c1d5885e65f825252b865566be4f3b1e0ea492717a036113ddf539ce726f8cf4", "03-research/phase-256-sea-disturbance/experiments/sea.txt"),
    "03-research/phase-255-disturbance-frontier/checks/frontier.py": ("cd1dcb62d3dec97cf0cc05c80b93b28a9c0d0b600cf357b9fe53f9f3e89a83f6", "03-research/phase-255-disturbance-frontier/experiments/frontier.txt"),
    "03-research/phase-254-spectator-law/checks/spectatorlaw.py": ("5fe6d131cf2946b4e5c1d6a35766782129b5b738f72c1c6b37aad6ed1466c9e7", "03-research/phase-254-spectator-law/experiments/spectatorlaw.txt"),
    "03-research/phase-253-local-covariance/checks/radius.py": ("928c298ea3afd37a89a9539912175cb6d1f192ec5ea2dfa8186307b929fc5f50", "03-research/phase-253-local-covariance/experiments/radius.txt"),
    "03-research/phase-252-encoder-response/checks/response.py": ("4511217255beb2d8baa1a39fb04710bcfff3c6735a009591bc810392d5dbbc6e", "03-research/phase-252-encoder-response/experiments/response.txt"),
    "03-research/phase-251-reflection-envelope/checks/reflection.py": ("c875e39243d678a1def246901c423e8465bef52e766b1360f07935bfd015d9a4", "03-research/phase-251-reflection-envelope/experiments/reflection.txt"),
    "03-research/phase-250-rare-effect/checks/rare.py": ("8e6f4340acf546283fe94d15aebdd373932031005d6247e32ce12e322422a173", "03-research/phase-250-rare-effect/experiments/rare.txt"),
    "03-research/phase-249-joint-price/checks/jointprice.py": ("9b40f88e68d3224ef3067526c91d03bfeed8fa5256f69dc6efc8f5fdeb24029c", "03-research/phase-249-joint-price/experiments/jointprice.txt"),
    "03-research/phase-248-paired-dual/checks/dual.py": ("e562aef337a95326ec884d9266fb1230783131c3cc0ae58b51a7eb69a7566d5d", "03-research/phase-248-paired-dual/experiments/dual.txt"),
    "03-research/phase-247-fourier-readout/experiments/search.py": ("964f4d5206155c66c44d892d36936b9c7eec1abb9302fb89aceae42654377879", "03-research/phase-247-fourier-readout/experiments/search.txt"),
    "03-research/phase-247-fourier-readout/checks/crossing.py": ("2da95dd9fd5c16e98ae181470120522a7803b918c3cde87e7eee4d82f20c660a", "03-research/phase-247-fourier-readout/experiments/crossing.txt"),
    "03-research/phase-246-effective-plateau/checks/plateau.py": ("1bf890ff590582ac8091b044254031ba20af5cdcf5dfc15843cea56e83ccacd7", "03-research/phase-246-effective-plateau/experiments/plateau.txt"),
    "03-research/phase-245-dephasing-price/checks/dephasing.py": ("2ca3f8534b5fa84a09aae68b1906b7577fb8bddfcf4951b52fcf90b4b8c14335", "03-research/phase-245-dephasing-price/experiments/dephasing.txt"),
    "03-research/phase-244-memory-algebra/checks/memory.py": ("010e41518696d37ebea60d0ede7834f6fab3c774d07af69a0712c8c1302ad976", "03-research/phase-244-memory-algebra/experiments/memory.txt"),
    "03-research/phase-243-three-symbol-optimum/checks/alphabet.py": ("47be56b970c57d0db972a36bd645853cef1476d9278e77ddafc151c75956423f", "03-research/phase-243-three-symbol-optimum/experiments/alphabet.txt"),
    "03-research/phase-242-trine-crossing/checks/trine.py": ("2b9cf46f5c662c1fd5c42eb10ec1996effc463f5dcf7def898042c3d99a26f92", "03-research/phase-242-trine-crossing/experiments/trine.txt"),
    "03-research/phase-241-polar-price/checks/price.py": ("367f75295adc41ec6b98e80b48354df1c4681f4a508cf23537b024eb25d00e43", "03-research/phase-241-polar-price/experiments/price.txt"),
    "03-research/phase-240-tilt-overlap/checks/overlap.py": ("d79ef8061ac75382ac5afc45c2c4f209973195bf39bea64d286ddf4b5d695b46", "03-research/phase-240-tilt-overlap/experiments/overlap.txt"),
    "03-research/phase-239-tilted-flags/checks/tilt.py": ("c07148ebc6eda9a7a5f092e56724de5e13cf18111ed1c9aaa4ead326de2f8585", "03-research/phase-239-tilted-flags/experiments/tilt.txt"),
    "03-research/phase-238-outer-envelope/checks/envelope.py": ("77bcdd785373ab04b7366b71bacd3177286e56f51c65980284bc7f8f9c44b3e8", "03-research/phase-238-outer-envelope/experiments/envelope.txt"),
    "03-research/phase-237-common-polar/checks/polar.py": ("f21d67e374ec93c10e6495b11293a3a6c2780bb5f5e4310972b6528b8e98dd58", "03-research/phase-237-common-polar/experiments/polar.txt"),
    "03-research/phase-236-shared-sender/checks/shared.py": ("03268b6702584fcd3909552bd44eb7a73f6dea5140e52cefe4d4ac74c1e5cf7a", "03-research/phase-236-shared-sender/experiments/shared.txt"),
    "03-research/phase-235-block-phases/checks/phases.py": ("cea39bba0f50ccf5ddcc3d7e9d6897d7142e461100e671791a0f9abc93cc335f", "03-research/phase-235-block-phases/experiments/phases.txt"),
    "03-research/phase-234-second-rotation/checks/rotation.py": ("6b06b55dca42ee1bad301c085338ad3ac7ee09e4bec4df7bbcb310b785b52bc4", "03-research/phase-234-second-rotation/experiments/rotation.txt"),
    "03-research/phase-233-global-switch/checks/switch.py": ("7432cce9a4236b4d5e4d9a6e2878da83fc17fe257ecf1236d38fab45dc3f585c", "03-research/phase-233-global-switch/experiments/switch.txt"),
    "03-research/phase-232-central-spectrum/checks/spectrum.py": ("43b5e3465dbd08991ab0a7582c290500c01774f098b9492270e144935e88598b", "03-research/phase-232-central-spectrum/experiments/spectrum.txt"),
    "03-research/phase-231-uniform-rigidity/checks/scales.py": ("7b4bbd08594986abefaf9837023f22854de992c8c5a58d6808da3cb3ace5a6cc", "03-research/phase-231-uniform-rigidity/experiments/scales.txt"),
    "03-research/phase-230-saturation-rigidity/checks/rigidity.py": ("5c00afee13d482eb94ad480de4c82eaf4bfe07eefb24d44ce5e30664c3cc43d3", "03-research/phase-230-saturation-rigidity/experiments/rigidity.txt"),
    "03-research/phase-229-joint-deficit/checks/joint.py": ("528457730008505373b204b6f19c56ffe9ca9317b417b5193649bd38bae8cace", "03-research/phase-229-joint-deficit/experiments/joint.txt"),
    "03-research/phase-228-decoder-deficit/checks/price.py": ("8851adcf3eb72cc2195cea3d058a060538ba9684dc091f241c976288751795b8", "03-research/phase-228-decoder-deficit/experiments/price.txt"),
    "03-research/phase-227-entangled-exclusion/checks/exclusion.py": ("5798e44aadcaf7273453ef9cd680248d78ffeeb2e6425d79d45fb7e4e26278ec", "03-research/phase-227-entangled-exclusion/experiments/exclusion.txt"),
    "03-research/phase-226-channel-polar/checks/channel.py": ("be6301975bd8b37016c685c1f8d845080c52046d420bccf8574eddcf84ddaf2d", "03-research/phase-226-channel-polar/experiments/channel.txt"),
    "03-research/phase-225-coherent-encoder/checks/rotation.py": ("a232f42901f6f44c4f858bfd8cf1379eb6ca9d8bb78e7dec12b04dbccc3cf316", "03-research/phase-225-coherent-encoder/experiments/rotation.txt"),
    "03-research/phase-224-joint-flag-decoding/checks/crossing.py": ("7d7e6f758d64636e847d6137ea426c22f15be3970e735d73d27eb9565a0ff1c7", "03-research/phase-224-joint-flag-decoding/experiments/crossing.txt"),
    "03-research/phase-224-joint-flag-decoding/checks/search.py": ("4644046e6889ae52f8e8a8a29aebba5535389dd7941fe89744af31671ab35355", "03-research/phase-224-joint-flag-decoding/experiments/search.txt"),
    "03-research/phase-224-joint-flag-decoding/checks/threshold.py": ("2550f070ecc269e7c0d76c5df1eb4dac3045a61818932fcef943a93c1350a633", "03-research/phase-224-joint-flag-decoding/experiments/threshold.txt"),
    "03-research/phase-223-mirror-peak/checks/mirror.py": ("1f6fcaa67d79b074365422e1f995d164a040b35556aec59272fcb0654ee30a25", "03-research/phase-223-mirror-peak/experiments/mirror.txt"),
    "03-research/phase-222-finite-phase-test/checks/phase_test.py": ("d10aa4f97fabd683184db8a82744ce3f0a8a0c3e71d6acd2747f61eeeba181f8", "03-research/phase-222-finite-phase-test/experiments/phase_test.txt"),
    "03-research/phase-211-logarithmic-apertures/checks/scale.py": ("78be02ede861dbc69c29123bc2b54980b9ebdf35f232103d61164e441a040532", "03-research/phase-211-logarithmic-apertures/experiments/scale.txt"),
    "03-research/phase-210-approximate-reference/checks/gaps.py": ("348c40597cd86c648f57c1b5c485b47c591c27f8d62ab325d7fdee0120a21dbc", "03-research/phase-210-approximate-reference/experiments/gaps.txt"),
    "03-research/phase-209-reflection-memory/checks/reflection.py": ("8a438dbd22fe07d06714efe206c4897d567176681fcaa080055d002691dd63f9", "03-research/phase-209-reflection-memory/experiments/reflection.txt"),
    "03-research/phase-207-continuous-handoff/checks/handoff.py": ("0d024c0b972e03e2fcdf6b5c3b3fb9afedda70253a301360ba2ed7ef16d43226", "03-research/phase-207-continuous-handoff/experiments/handoff.txt"),
    "03-research/phase-206-overlapping-couplers/checks/leak.py": ("ba4e6af1c93beab766d66381141d317f0df2a69a0d967e7a3a40f7b300c73848", "03-research/phase-206-overlapping-couplers/experiments/leak.txt"),
    "03-research/phase-205-braked-loading/checks/brake.py": ("d0338016c3c1404b93e4cf834970c6985402924d62c9d36bc1a2d00fd733bd81", "03-research/phase-205-braked-loading/experiments/brake.txt"),
    "03-research/phase-204-thermal-peak-limit/checks/peak.py": ("15f3545305f68dd36ae0aa12549bde9f6029d53827ffe133bf6ec1158952ddd0", "03-research/phase-204-thermal-peak-limit/experiments/peak.txt"),
    "03-research/phase-203-thermal-device-audit/checks/device.py": ("a16fb2245e32b2d7d29b0e6afcc6296aec80c36e78c091a5e0babc60c3477af9", "03-research/phase-203-thermal-device-audit/experiments/device.txt"),
    "03-research/phase-202-finite-slew-test/checks/slew.py": ("f6da7eae59947bfec819af5bfc5d07db623794c60e070318d0983d2c7a52e931", "03-research/phase-202-finite-slew-test/experiments/slew.txt"),
    "03-research/phase-201-single-sea-test/checks/line.py": ("ed47461c52c3bad8474b43322ce99d5f3c13ed064ce7db2ac1049a6332831cad", "03-research/phase-201-single-sea-test/experiments/line.txt"),
    "03-research/phase-199-sea-correlation-test/checks/sea.py": ("38e42fbf22526a39f3084d6b28ba9cd39a995413c98a83d7077f37a8938c3dea", "03-research/phase-199-sea-correlation-test/experiments/sea.txt"),
    "03-research/phase-198-compact-sea-witness/checks/compact.py": ("78d62b1d17ef49f33fc1300b564234b55dc74902b46c5d2656b8ec54d883eefb", "03-research/phase-198-compact-sea-witness/experiments/compact.txt"),
    "03-research/phase-197-live-fermi-bath/checks/live.py": ("8db17518034047a0641cd43760e3c66ea1cf3d9fc8500de006069b0ad624533e", "03-research/phase-197-live-fermi-bath/experiments/live.txt"),
    "03-research/phase-196-persistent-bath/checks/bath.py": ("73e857dd38605fc7a67e76977f785164028bf30f58fa31e0b9355731bb29132b", "03-research/phase-196-persistent-bath/experiments/bath.txt"),
    "03-research/phase-195-signed-chain/checks/signed.py": ("9766c8a0f175d596c263000b84bc685af78a9a0815aaedf592cfe9b74bba853f", "03-research/phase-195-signed-chain/experiments/signed.txt"),
    "03-research/phase-194-interacting-chain/checks/chain.py": ("210ab30f75c3c86300d6ae70a663445635d7f5be2b36f098c8a4f6988b8c39dd", "03-research/phase-194-interacting-chain/experiments/chain.txt"),
    "03-research/phase-193-smooth-rail-echo/checks/echo.py": ("4568986f93042fe1b557456d5e0b868ee40e58ac989f8f5eece284393127badb", "03-research/phase-193-smooth-rail-echo/experiments/echo.txt"),
    "03-research/phase-192-colored-storage/checks/colored.py": ("6d9af68d669286146ecbfd911a1dc68eb0e29e69ac067599fb9fa2764f872ef7", "03-research/phase-192-colored-storage/experiments/colored.txt"),
    "03-research/phase-191-trajectory-calibration/checks/trajectory.py": ("188ee9b9f2f5e59387d817b4e9b90ad33ff72e9d0c66378f5fefc3c614ec5834", "03-research/phase-191-trajectory-calibration/experiments/trajectory.txt"),
    "03-research/phase-187-redundant-storage/checks/packing.py": ("bba2790db9009f87efa23e033a62ea675bfd8f313959ddaf88a060a15512f2b6", "03-research/phase-187-redundant-storage/experiments/packing.txt"),
    "03-research/phase-185-contrast-shells/checks/shells.py": ("9658631c2b0a3af96f2f03300a6e286dffea93e12e56d55f3b902de9d5936e9c", "03-research/phase-185-contrast-shells/experiments/shells.txt"),
    "03-research/phase-181-unsigned-memory/checks/unsigned.py": ("92514165dfd56294d098ea213c00c18e5652a32ccd677fa55008d7825901cce5", "03-research/phase-181-unsigned-memory/experiments/unsigned.txt"),
    "03-research/phase-179-flat-slater/checks/flatcost.py": ("243ad8f97ee4fa2463c365af6355ba5329402d55aea1eec57e990f8d8dcf4afb", "03-research/phase-179-flat-slater/experiments/flatcost.txt"),
    "03-research/phase-177-joint-parity/checks/jointcost.py": ("d86fa6712f5316f1a2e0f204861c4b65a34b45a94f81591f47b791c3be07fc91", "03-research/phase-177-joint-parity/experiments/jointcost.txt"),
    "03-research/phase-176-paired-routing/checks/pairedcost.py": ("0bfce25c77238dc248d99e3d8e9f57f04bcec7ca7e70e5d5243fa84b666336c3", "03-research/phase-176-paired-routing/experiments/pairedcost.txt"),
    "03-research/phase-175-spectator-calibration/checks/spectator.py": ("b0093a766aaabac60caf4f1ff963b9b556216edaebb2ce8f87fbb6a5a539d249", "03-research/phase-175-spectator-calibration/experiments/spectator.txt"),
    "03-research/phase-174-dephased-anchors/checks/anchorcost.py": ("d25bf8cccc03176a88009537cba962e086864f866b8006f449720d90f8a62818", "03-research/phase-174-dephased-anchors/experiments/anchorcost.txt"),
    "03-research/phase-173-touching-windows/checks/touchcost.py": ("41cb1f58f458ee634a91acb3d5b88795593174549bfb82a85d2505d291db47f2", "03-research/phase-173-touching-windows/experiments/touchcost.txt"),
    "03-research/phase-172-thermal-output/checks/outputcost.py": ("13b35c86c02e344c5df9c3bcc4dc6efaba88beb1a979a28695aa48392b209527", "03-research/phase-172-thermal-output/experiments/outputcost.txt"),
    "03-research/phase-171-thermal-stream/checks/thermalstream.py": ("529802005b918d0cae8d35d5c34077ca687c123784c26bdfd40430b8ae888b3c", "03-research/phase-171-thermal-stream/experiments/thermalstream.txt"),
    "03-research/phase-170-repeated-stream/checks/streamcost.py": ("bf7a1874af683e7857dc33812e4e67a50faecd44b54bf09c9b4267d26bc1cd74", "03-research/phase-170-repeated-stream/experiments/streamcost.txt"),
    "03-research/phase-169-smooth-heralds/checks/gateleak.py": ("86b7ae5a7c41dc2a9922f73d6bb197b9b48f4975b9f4a71047ff88a32fcfb8cb", "03-research/phase-169-smooth-heralds/experiments/gateleak.txt"),
    "03-research/phase-168-bracketed-retries/checks/retryrisk.py": ("95eeeee937dd07118f6e7ea7d904169e59edc8bde3f16b90d09c6fe0310b5784", "03-research/phase-168-bracketed-retries/experiments/retryrisk.txt"),
    "03-research/phase-165-jump-guard/checks/guardrisk.py": ("40d04d776f6b12d45718451dbef47762b95d9e91fbc068cb8493b72d62ecbdd5", "03-research/phase-165-jump-guard/experiments/guardrisk.txt"),
    "03-research/phase-164-drifting-masks/checks/driftmask.py": ("9ba676f669b876fc624a63fae6133b8b9820b6509fb513f9411fc82d5e7e07a5", "03-research/phase-164-drifting-masks/experiments/driftmask.txt"),
    "03-research/phase-163-adaptive-masks/checks/alignrisk.py": ("563dd1cbcd9bca440c3d8fcb437e5ecc04257bea3de8b298f38fb31f690d9688", "03-research/phase-163-adaptive-masks/experiments/alignrisk.txt"),
    "03-research/phase-162-phase-demodulation/checks/maskrisk.py": ("97b16e842788e23bb8e592cf2ab3ca298995ca16a4cb48a4745bfbe4378e379e", "03-research/phase-162-phase-demodulation/experiments/maskrisk.txt"),
    "03-research/phase-159-bypass-calibration/checks/bypassrisk.py": ("8464e1e052e6e17d4109a2bb2db8265b06cadc004cd276786adc29c87b5b1de1", "03-research/phase-159-bypass-calibration/experiments/bypassrisk.txt"),
    "03-research/phase-157-phase-tolerant-tags/checks/tagbudget.py": ("162c3d1cff775d743ceeddb460278cb6a9d645fff278d460937daf7378f43ef6", "03-research/phase-157-phase-tolerant-tags/experiments/tagbudget.txt"),
    "03-research/phase-154-destructive-certificate/checks/destrisk.py": ("55aa55219144d48502ee0e1db8e96ebe6e6cbb909b4b475b649c840ee0267b0c", "03-research/phase-154-destructive-certificate/experiments/destrisk.txt"),
    "03-research/phase-152-priced-abstention/checks/issuance.py": ("8212d8f4df780e1cd7b3c7a8fe4c8e39fe8a5e20749486405c6fdfed97c399e0", "03-research/phase-152-priced-abstention/experiments/issuance.txt"),
    "03-research/phase-151-observed-transfer/checks/passrisk.py": ("a1e91b92946132dbdd8f4fd454abdc52e304d7dfce54b45f4ad37d62fe9b6eb0", "03-research/phase-151-observed-transfer/experiments/passrisk.txt"),
    "03-research/phase-150-joint-transfer-test/checks/transfer.py": ("17e1bea9ca82af16d901420f8a2ed9cee534be05e09f366897fc722fd660d958", "03-research/phase-150-joint-transfer-test/experiments/transfer.txt"),
    "03-research/phase-148-hidden-rail-probe/checks/tagrisk.py": ("d9acfea3b3674a810078a1d1ab1f658575fe8b57981b91522a2828212bb6e91d", "03-research/phase-148-hidden-rail-probe/experiments/tagrisk.txt"),
    "03-research/phase-147-destructive-probe/checks/taprisk.py": ("6194765d357ae3cb63f04b68ac2f51cfb599dcf81a26028d15ed9c8538042a4a", "03-research/phase-147-destructive-probe/experiments/taprisk.txt"),
    "03-research/phase-145-protected-drift/checks/protectedrisk.py": ("66fec31f520136a54d0711073192ecf53e1986c932f04d1d54149bc3a8f8e381", "03-research/phase-145-protected-drift/experiments/protectedrisk.txt"),
    "03-research/phase-142-predictable-memory/checks/driftbudget.py": ("cee2497ab740a466ccf4900e803946f51c608602ba28748c32067ddfd0b1e15c", "03-research/phase-142-predictable-memory/experiments/driftbudget.txt"),
    "03-research/phase-141-complex-memory/checks/anglebudget.py": ("c31b4c7e3ec232a27b620538a94715cfcf4ac517355bf4ddb5d73160e1f0b4fa", "03-research/phase-141-complex-memory/experiments/anglebudget.txt"),
    "03-research/phase-140-internal-memory-probe/checks/internalprobe.py": ("14f2f72b634f7b6896771c3e800f16872ca74a984c58af50a12018cb9cfa868a", "03-research/phase-140-internal-memory-probe/experiments/internalprobe.txt"),
    "03-research/phase-139-priced-memory-standard/checks/pilotgap.py": ("d2b2bc8c27b3b5d712141897afb03c4f628efff26e471e321766a69f13d46d1f", "03-research/phase-139-priced-memory-standard/experiments/pilotgap.txt"),
    "03-research/phase-138-finite-memory-gap/checks/memorygap.py": ("ea092895cdd4704b90b327741b378f9a47f85d21299a126165d86ed917f57b30", "03-research/phase-138-finite-memory-gap/experiments/memorygap.txt"),
    "03-research/phase-135-port-calibration/checks/portrisk.py": ("e29ca366f2a8629466456c7306c3c0f69220d259d3ee6d3f67f1429c255d1022", "03-research/phase-135-port-calibration/experiments/portrisk.txt"),
    "03-research/phase-134-relative-disk/checks/pairrisk.py": ("20724838dd52f53b08611a9d163f001c334e830ae37a93099fa0f8f78d74d392", "03-research/phase-134-relative-disk/experiments/pairrisk.txt"),
    "03-research/phase-132-unflagged-disk/checks/diskrisk.py": ("ccd6e1071879fb997e7b8249a7b819cf9bce625752fdd8e336c7d332f5c0936d", "03-research/phase-132-unflagged-disk/experiments/diskrisk.txt"),
    "03-research/phase-125-quartic-loading/checks/pumpgain.py": ("96eb73cfb44f35d74cf927a26a353432952c82a0f17fac84bae3d9e15168d084", "03-research/phase-125-quartic-loading/experiments/pumpgain.txt"),
    "03-research/phase-122-reference-compression/checks/public.py": ("377a8d039d25b065a00f8f93c1e4efc1f8bf52d296ddabb48679695a7f66f897", "03-research/phase-122-reference-compression/experiments/public.txt"),
    "03-research/phase-121-detuned-windows/checks/detuned.py": ("f05ac7f1ec433c67efc68e1b1f05e3462cc8d6515411ae277ea6f65b3406201e", "03-research/phase-121-detuned-windows/experiments/detuned.txt"),
    "03-research/phase-120-digital-drive/checks/dacwords.py": ("63bc46c6a1ab303be9152e72bdd06e7dfdaa684b6de03e0166d4612361e19cb4", "03-research/phase-120-digital-drive/experiments/dacwords.txt"),
    "03-research/phase-119-sampled-register/checks/clock.py": ("b0f2a50dcbc85087da25c31d652d6f7649ed4da6d89ced0888ecbc5c30540b28", "03-research/phase-119-sampled-register/experiments/clock.txt"),
    "03-research/phase-118-pole-certificate/checks/pole.py": ("e46ac09307cb9e0e8db32e00356831ee7150275d5414ecb2f80710941756a256", "03-research/phase-118-pole-certificate/experiments/pole.txt"),
    "03-research/phase-116-uncertain-register/checks/mismatch.py": ("ca9349364c4591bd561d3cbe6ab6a035d62762db7c35e4d75f243249c0cd688f", "03-research/phase-116-uncertain-register/experiments/mismatch.txt"),
    "03-research/phase-115-thermal-rate-floor/checks/scale.py": ("7a9e6b6ecc263645e8ed4dd3cc9b741a8925179f40ea0aebabb0449e5c54dd52", "03-research/phase-115-thermal-rate-floor/experiments/scale.txt"),
    "03-research/phase-114-switch-response/checks/floors.py": ("4f134ea2cad9ebe32ffd364d19146b90c2fd62929ba6cfc6eb6f16c25c2efc79", "03-research/phase-114-switch-response/experiments/floors.txt"),
    "03-research/phase-111-weak-gain-calibration/checks/gain.py": ("b6ea4e60e913a81a7ae31f4bde4aa9f0472db2bfc50e8317e1b5512138161afc", "03-research/phase-111-weak-gain-calibration/experiments/gain.txt"),
    "03-research/phase-110-causal-phase-swap/checks/switch.py": ("1f50cfa187e1da8df5d92b3903e2f919bd2454ddf0e70ebe4e62cce56c25b669", "03-research/phase-110-causal-phase-swap/experiments/switch.txt"),
    "03-research/phase-108-weak-shot-cost/checks/weak.py": ("aff00823940caa607599b6d4225b9ce420cd737ab59ed0da2b22d7f37290a8c9", "03-research/phase-108-weak-shot-cost/experiments/weak.txt"),
    "03-research/phase-105-steering-receipt/checks/test.py": ("a1d3431871e0dfc863dd7692e7d66939fbceb2584f1c91036b698fbf5ac7e326", "03-research/phase-105-steering-receipt/experiments/test.txt"),
    "03-research/phase-103-stored-interaction/checks/stored.py": ("11016925e2d74f053385b47c2e6004b47cb3c53f50c2f30f817d71952fa9a4a7", "03-research/phase-103-stored-interaction/experiments/stored.txt"),
    "03-research/phase-101-leaky-capture/checks/port.py": ("342040df800378084932aad0b24040c1dc1b105cd96e86a8270f8fe51aa4db12", "03-research/phase-101-leaky-capture/experiments/port.txt"),
    "03-research/phase-100-single-bath-counter/checks/single.py": ("b22fa408e72ba19f93fa969911fad1aa8367c7ca55ea576e310e895f9ff8f7e2", "03-research/phase-100-single-bath-counter/experiments/single.txt"),
    "03-research/phase-099-thermal-delay/checks/thermal.py": ("168de5b4b49ba28d1979e012065fe931a9f1e095c1e7a8e9d511a871cf252f6e", "03-research/phase-099-thermal-delay/experiments/thermal.txt"),
    "03-research/phase-098-delayed-bath-record/checks/delay.py": ("bd3add3f6db4bab7290d07368d3506490163d9e92f206afc4d47f40f8349a3fe", "03-research/phase-098-delayed-bath-record/experiments/delay.txt"),
    "03-research/phase-093-chiral-interaction/checks/range.py": ("4e3f709c89dacefbc695edbf1849184951ae946822a91e8c0ed5a8431b639021", "03-research/phase-093-chiral-interaction/experiments/range.txt"),
    "03-research/phase-092-local-record-test/checks/local.py": ("e2e3c3efdefb7ad38644dd3988fb57d3c0193284a7ed3ed816b653153228d0e4", "03-research/phase-092-local-record-test/experiments/local.txt"),
    "03-research/phase-091-paired-mixture-witness/checks/gaussian.py": ("f687bf8932049155e22aa64f9992a5021ceb2613e8cb8cc5e8180c903d912c9e", "03-research/phase-091-paired-mixture-witness/experiments/gaussian.txt"),
    "03-research/phase-090-drifting-complex-gain/checks/drift.py": ("48acf59b613b12e7ea444fa2c352df9cb683b94a1cb0abccb8e00c5d38022028", "03-research/phase-090-drifting-complex-gain/experiments/drift.txt"),
    "03-research/phase-089-phase-cycled-risk/checks/cycle.py": ("48355d68c37b73e888c6434409b4d1daa8a2fe84a4f50d29fa6724aefc218b0c", "03-research/phase-089-phase-cycled-risk/experiments/cycle.txt"),
    "03-research/phase-088-matched-attenuation/checks/threshold.py": ("91004bf693c917881dfe4a293ec176f3d5acf705d4169ca53ca76c70218c0ca3", "03-research/phase-088-matched-attenuation/experiments/threshold.txt"),
    "03-research/phase-087-blind-interleaving/checks/interleave.py": ("cf19b305abd880be598c8b5d4b0d01c8f7e45f60f937dee022d4864730082472", "03-research/phase-087-blind-interleaving/experiments/interleave.txt"),
    "03-research/phase-086-smooth-converter/checks/speed.py": ("d93b33aa2c23f500b61234a2121a7563cc66da37a236bc9de38f9126fa295af9", "03-research/phase-086-smooth-converter/experiments/speed.txt"),
    "03-research/phase-084-cross-calibration/checks/cross.py": ("13a13b6653bc7124030d1c4082812489eafaaf64360011f87200b7a5e06ff3dd", "03-research/phase-084-cross-calibration/experiments/cross.txt"),
    "03-research/phase-083-correlation-disk/checks/disk.py": ("7434e9f947c11a63acc0803dc1e44450f20bed61cd0890446268a2fbb9e003f7", "03-research/phase-083-correlation-disk/experiments/disk.txt"),
    "03-research/phase-081-four-rail-correlation/checks/rails.py": ("8eaf6c9af7f2b3855ed9cf5a71e921a868b110677a2fb4f85b5669ede29dac04", "03-research/phase-081-four-rail-correlation/experiments/rails.txt"),
    "02-foundations/damped-pole.py": ("859b48d34e8bd8deb0e3bbfd9eb0eec43e194c85451b8ee2effba3020598dae8", "02-foundations/damped-pole.txt"),
    "02-foundations/orbital-action.py": ("7bfe62a128c34d91bdd71cbb4e80727d7f4793b899056da873050e016b7f4558", "02-foundations/orbital-action.txt"),
    "02-foundations/exact-refinement.py": ("0c40536d00e7bda12f8ed9e27b00d3b2be2cdc9354930889b54010b276ec4f2a", "02-foundations/exact-refinement.txt"),
    "02-foundations/joint-sensing.py": ("60a2ddc32457922c8f2797a685f5fb2f7d003e1248ebad5a440bec63503478fd", "02-foundations/joint-sensing.txt"),
    "02-foundations/finite-sectors.py": ("11b38ea3508b3c1d530c752dc5a0508986a9088840b4d3ac69e67457bd388d90", "02-foundations/finite-sectors.txt"),
    "02-foundations/sectors.py": ("46f479311f45f753e61b21a1d21362f5e268667da448eff03b7a454d12a0777d", "02-foundations/sectors.txt"),
    "02-foundations/three-reports.py": ("8a426fbdf723071949854825ceb9dac5414ba17fab3bde3a5fc8ce0166ec763d", "02-foundations/three-reports.txt"),
    "02-foundations/phase-mask.py": ("0875a4023b62690418eb3e1f8aa2d2a9d6f146a5305e9c5bb578479a334d7fce", "02-foundations/phase-mask.txt"),
    "02-foundations/spatial-noise.py": ("4e4379f7783f30ca17c950f4b56aa44586ec26c09a817cca8325fec7f3ae7700", "02-foundations/spatial-noise.txt"),
    "02-foundations/split.py": ("c7ab0b01f4f586ba62760f67bc2c474d0868de7023ac472bd7607b80a1995f50", "02-foundations/split.txt"),
    "02-foundations/critical.py": ("ccc5244e9abef1b1d39a5504b1a470ebf830500036ee0c82ec5775475dbac192", "02-foundations/critical.txt"),
    "02-foundations/onset.py": ("32a6f92f4df723f4d1183684a586da6d5582da07c95013e220e2cf0a11d86abd", "02-foundations/onset.txt"),
    "02-foundations/two-outputs.py": ("96d2c1d35f9213dcc5f443098a10dbb99266091d178495ce33bb24313e6d5a2c", "02-foundations/two-outputs.txt"),
    "02-foundations/eight-paths.py": ("2960002826e58cdb7a25aeec059181b05ccadf93df12037b5eb593a4107b0c57", "02-foundations/eight-paths.txt"),
    "02-foundations/path-noise.py": ("535b8971f84479cf1a3fd5e2a1b36b766a2f536ab7e9603abb88a9d24f002235", "02-foundations/path-noise.txt"),
    "02-foundations/shift-games.py": ("20d85498fa627a469077611b603c7a7050b065e680376f7f07a1b80819659d9f", "02-foundations/shift-games.txt"),
    "02-foundations/raw-sign.py": ("d6df882f3496da201047c50f9d843cb13a2adba0b6cbcabf6e9e0145af4f57be", "02-foundations/raw-sign.txt"),
    "02-foundations/sign-law.py": ("da151715de0a797469596831880a8f8141da6959f2ad0525a26103dfdcec5bd9", "02-foundations/sign-law.txt"),
    "02-foundations/table-bounds.py":
        ("19f24b7f61c944d44e6c344fb05146f440d47e395542422719efeca08d7f5bfa", "02-foundations/table-bounds.txt"),
    "02-foundations/probe-cost.py":
        ("a7f1db12fd5b264f4c25ace0a31a232830a2587a733edd6ff0c8146f38841608", "02-foundations/probe-cost.txt"),
    "02-foundations/late.py":
        ("29ee755aef0f393a2346831525e56bd1dc42fa5f299cad75a37ba16e6f9b8437", "02-foundations/late.txt"),
    "02-foundations/cycle.py":
        ("d5e0bb42fb087821030c03147fea760aa747c4ae4affcef0aaa5b7a632c129c4", "02-foundations/cycle.txt"),
    "02-foundations/weak.py":
        ("3f7c73755438e833b28faef30534f1270098d44d3c7653085efa7027bfefc50a", "02-foundations/weak.txt"),
    "02-foundations/third.py":
        ("38c4e5274eb2a7a02419c825d5b3a85ca3cc89fdb2ff0699a187ea93b189f27d", "02-foundations/third.txt"),
    "02-foundations/dimension.py":
        ("13aef45fde89790af7ca80c6b3839273331cff0db985947fe4c216ccc7d2e8e7",
         "02-foundations/dimension.txt"),
    "02-foundations/thermal.py":
        ("ced53c5a3531ea57050d02e0a2d45d938b8410f776f43ef02cef14e478964008",
         "02-foundations/thermal.txt"),
    "03-research/phase-039-training-cost/checks/ellipsoid.py":
        ("02d44d1fe64e6b5d0bb824d71d8f51760d03f21aa76f65abae6e824c97cb1681",
         "03-research/phase-039-training-cost/experiments/ellipsoid.txt"),
    "03-research/phase-039-training-cost/checks/capped.py":
        ("9687f23c2d6c1d9cbc99b636d092752e19d77ee98afca0decbcb97356fa8e1c4",
         "03-research/phase-039-training-cost/experiments/capped.txt"),
    "02-foundations/recovery.py":
        ("78dd2450c105ac2236354951bd90a6c6090fcb704f60547afa74002bf731ada9",
         "02-foundations/recovery.txt"),
    "02-foundations/pole.py":
        ("967b243f32e7b891f4809db88a834030f086b0a15bfc0c53e72766d5d989c1fe",
         "02-foundations/pole.txt"),
    "03-research/phase-039-training-cost/checks/columns.py":
        ("46d01dcab8d85b19188534ea64e042363d7530d8e52537c4962e6d8aad42714c",
         "03-research/phase-039-training-cost/experiments/columns.txt"),
    "03-research/phase-039-training-cost/checks/radial.py":
        ("fb120db50329a486800b0ef2b1dac8972b9514c5c30d3afcd18fc46c3a35f34a",
         "03-research/phase-039-training-cost/experiments/radial.txt"),
    "02-foundations/cross.py":
        ("80ea11e5e776875ac4e79d6b4bb4ad80d3597ca06387efc27885700953aab020",
         "02-foundations/cross.txt"),
    "03-research/phase-039-training-cost/checks/triplet.py":
        ("632806f85a61ae6c0ea2953f18ecf475d06edb1a32f09c749262c1c24d35879f",
         "03-research/phase-039-training-cost/experiments/triplet.txt"),
    "03-research/phase-039-training-cost/checks/quartic.py":
        ("d638557f7e749f1adf600af462d83b36faa2990cdf5a4cbb86381b9e7cdcf26c",
         "03-research/phase-039-training-cost/experiments/quartic.txt"),
    "03-research/phase-039-training-cost/checks/full.py":
        ("777098b36cb738fa558e794197a584bde7c80aa0730a8aa199a825e37539fab6",
         "03-research/phase-039-training-cost/experiments/full.txt"),
    "03-research/phase-039-training-cost/checks/windows.py":
        ("302b6a7cbf21263c2bc06901a5dbff2078aace9cf64321f65e0dab3bce1d6941",
         "03-research/phase-039-training-cost/experiments/windows.txt"),
    "03-research/phase-039-training-cost/checks/centers.py":
        ("9c09d401e759d9080ac07c8476d5d75d4cbb3f2d1e685845250a0e2cdb1d41ff",
         "03-research/phase-039-training-cost/experiments/centers.txt"),
    "03-research/phase-039-training-cost/checks/tighten.py":
        ("87f87fb843804ffe1ee49e95c39276cd027c07a9cfbfdf9f0d2811546f6eddc8",
         "03-research/phase-039-training-cost/experiments/tighten.txt"),
    "03-research/phase-039-training-cost/checks/geometry.py":
        ("fdfc0143a37686ddcd82b20d1a4d439b1705c049fa396f95c1a0308526b03035",
         "03-research/phase-039-training-cost/experiments/geometry.txt"),
    "03-research/phase-039-training-cost/checks/margin.py":
        ("159c8dcbcbd7a499a892cb3bc1ec6441d56a9657e15362d61b8c2ce1c4db1f42",
         "03-research/phase-039-training-cost/experiments/margin.txt"),
    "03-research/phase-039-training-cost/checks/region.py":
        ("61bbb005e36c182db6756c37a4976f28d77ef2eed3679cc97038d2f927cd2772",
         "03-research/phase-039-training-cost/experiments/region.txt"),
    "03-research/phase-039-training-cost/checks/endpoint.py":
        ("2a0ce3bb2b62251a31fa074d1a6211088285a3b95676b083af78c14ecda9d01d",
         "03-research/phase-039-training-cost/experiments/endpoint.txt"),
    "03-research/phase-039-training-cost/checks/volume.py":
        ("e693beb10d399b795f07f50a7b49768306f28acbfc32bb80ecb1ed189bcf1d46",
         "03-research/phase-039-training-cost/experiments/volume.txt"),
    "03-research/phase-039-training-cost/checks/alternative.py":
        ("f6a21446c2e9c5f90669c640303ebff58bf0972cf3c12caf2cbdceedf68007df",
         "03-research/phase-039-training-cost/experiments/alternative.txt"),
    "03-research/phase-039-training-cost/checks/split.py":
        ("acb84cd8a845cc2f79c732d826abc960bb97c585b381519881606b39b7a5b9b9",
         "03-research/phase-039-training-cost/experiments/split.txt"),
    "03-research/phase-039-training-cost/checks/polynomial.py":
        ("5e565242f149f18523ac21eda16a074ab399c1038979cbaf6e81504221047227",
         "03-research/phase-039-training-cost/experiments/polynomial.txt"),
    "03-research/phase-039-training-cost/checks/flags.py":
        ("9c8980b009ee38d06ea0b734955d256379882fef74d30cb269750b6dcc2d160e",
         "03-research/phase-039-training-cost/experiments/flags.txt"),
    "03-research/phase-039-training-cost/checks/segment.py":
        ("bd7fc8a8b207b2d812d4f3ef439b4aa6d686844ea3e53f9092c1e983f3a2a6f3",
         "03-research/phase-039-training-cost/experiments/segment.txt"),
    "03-research/phase-039-training-cost/checks/frontier.py":
        ("7d9184e654b1b838adbd2753bb3c54eb63ebab6b3bbb4bd8d25b37b0c240dda3",
         "03-research/phase-039-training-cost/experiments/frontier.txt"),
    "03-research/phase-039-training-cost/checks/transport.py":
        ("1468d5027e0b97765d9acbec16c684a064796103e35beecb546b3b35cafaa38a",
         "03-research/phase-039-training-cost/experiments/transport.txt"),
    "03-research/phase-039-training-cost/checks/trace.py":
        ("9026b5162473ef5f90e5a85d53ab86fc0e8a0b8653c6e4c44027b3054513f52b",
         "03-research/phase-039-training-cost/experiments/trace.txt"),
    "03-research/phase-039-training-cost/checks/finite.py":
        ("42b338219d58ac5ee8a687a622937081a34cdf879f6db76d7bd491603bd3c833",
         "03-research/phase-039-training-cost/experiments/finite.txt"),
    "03-research/phase-039-training-cost/checks/payoffs.py":
        ("39ab94f77cd427cbcd87d180d9031e2bf947abf746503681ad4da321e1f3c749",
         "03-research/phase-039-training-cost/experiments/payoffs.txt"),
    "03-research/phase-039-training-cost/checks/angular.py":
        ("85ab785aa78664325d2388d23cdda99e4114a93620c37ed2851a8a35b6c9244b",
         "03-research/phase-039-training-cost/experiments/angular.txt"),
    "03-research/phase-039-training-cost/checks/signed.py":
        ("75ac188bef8d9770c31e3683b8da6f1c2ff481a0d26ee6d528034da74ffbc4d7",
         "03-research/phase-039-training-cost/experiments/signed.txt"),
    "03-research/phase-039-training-cost/checks/auxiliary.py":
        ("e775d7431286d4ccfbb8edc580059477788f7af5086c5a2c5881b93e178926d0",
         "03-research/phase-039-training-cost/experiments/auxiliary.txt"),
    "03-research/phase-039-training-cost/checks/words.py":
        ("d4a8779b66b8aafe4e9ee54c0292017032e77869c28e1eeb0efc45a0e085468d",
         "03-research/phase-039-training-cost/experiments/words.txt"),
    "03-research/phase-039-training-cost/checks/loss.py":
        ("00ba868829cd0bf85d33c952f3ec0c8fb01974a639b2c2a70e81b85d41a6a99f",
         "03-research/phase-039-training-cost/experiments/loss.txt"),
    "03-research/phase-039-training-cost/checks/envelope.py":
        ("718260592ad615020233cb1fe6ba2efb26b111813133dc9bb03f8e5f51e302bf",
         "03-research/phase-039-training-cost/experiments/envelope.txt"),
    "03-research/phase-039-training-cost/checks/laws.py":
        ("7a0c7c55b5f04b403e604df9ce9bcce4d835ade79cfc6e5e3cb1e45fff86514d",
         "03-research/phase-039-training-cost/experiments/laws.txt"),
    "03-research/phase-039-training-cost/checks/coherent.py":
        ("2d861cc18bf5e87af18d0b997692872f3f3c867d2f69550f8215dcc4318871b7",
         "03-research/phase-039-training-cost/experiments/coherent.txt"),
    "03-research/phase-039-training-cost/checks/paired.py":
        ("5159a67cd2ca8a9c3ea91ca297fcbc839aea497f8f86f9d4dabae584bfb28f56",
         "03-research/phase-039-training-cost/experiments/paired.txt"),
    "03-research/phase-039-training-cost/checks/consistency.py":
        ("d364904d27f00c714edbad7e2e24254b5407d81b01f7eae0f65b5f739f126bf0",
         "03-research/phase-039-training-cost/experiments/consistency.txt"),
    "03-research/phase-039-training-cost/checks/share.py":
        ("7b12e6f66f43ecd976c93c82c4f529d2abb5fac73072cb91f991cf9b0c322153",
         "03-research/phase-039-training-cost/experiments/share.txt"),
    "03-research/phase-039-training-cost/checks/packing.py":
        ("045bb8ead41dd3c8a726b6d19bd4fd48b595d3cc513b8a35219289ba2a183ddd",
         "03-research/phase-039-training-cost/experiments/packing.txt"),
    "03-research/phase-039-training-cost/checks/angles.py":
        ("e3a829c1eb36b1c2092eab1cfa298dea1c32c34d714ea5311e79d619632fd7ad",
         "03-research/phase-039-training-cost/experiments/angles.txt"),
    "03-research/phase-039-training-cost/checks/price.py":
        ("9dab49a106cc286e7b96611879d7ada6f32426feb3342d929c296b57c63de9dd",
         "03-research/phase-039-training-cost/experiments/price.txt"),
    "03-research/phase-039-training-cost/checks/tighter.py":
        ("43b4c703e1c22bc2c6e8cf7c9458091ae5cfe1a1ed6d1fa19d28ac597073b526",
         "03-research/phase-039-training-cost/experiments/tighter.txt"),
    "03-research/phase-039-training-cost/checks/attacks.py":
        ("a145e411e72f9b435dd8ac374074405ca09dcf1a879e53d67c43ccc7ad325187",
         "03-research/phase-039-training-cost/experiments/attacks.txt"),
    "03-research/phase-039-training-cost/checks/learn.py":
        ("8136bfb4dc654d01e45581329c3e09d6e5eab78144c4de3fa5cdaa596d776187",
         "03-research/phase-039-training-cost/experiments/learn.txt"),
    "03-research/phase-038-common-accuracy/checks/common.py":
        ("db1a87af31280d6101bdb6c3e968dfe96c1715b9c0553af22046377c14ce8ef3",
         "03-research/phase-038-common-accuracy/experiments/common.txt"),
    "03-research/phase-037-marginal-error/checks/eight.py":
        ("8c06e12d9223b1a0140eb9a303010da708711f3f22d2d56b332b5761b3d729b4",
         "03-research/phase-037-marginal-error/experiments/eight.txt"),
    "03-research/phase-037-marginal-error/checks/digital.py":
        ("013eeafb00bf935b63d904ae839ca535679cccf7d108389998a87d8e5a05c301",
         "03-research/phase-037-marginal-error/experiments/digital.txt"),
    "03-research/phase-037-marginal-error/checks/error.py":
        ("c337f60b38798911b77ec5e0efd86d739ecb66bfcbc2ef2e2067f1e4d589107c",
         "03-research/phase-037-marginal-error/experiments/error.txt"),
    "03-research/phase-036-early-request/checks/et.py":
        ("d13955fa40e47836e01f35585c19baae8b83867093997ccfb858a79f5d60ed73",
         "03-research/phase-036-early-request/experiments/et.txt"),
    "03-research/phase-036-early-request/checks/px.py":
        ("a500965c794cc7e62371674e7e8dfc8b130e3d88c66d1230a4b2938db88d414b",
         "03-research/phase-036-early-request/experiments/px.txt"),
    "03-research/phase-035-alphabet/checks/robust.py":
        ("5337e8029e09452916bdfbd45aac274adfcc4d78ae11612ca4503f02248da732",
         "03-research/phase-035-alphabet/experiments/robust.txt"),
    "03-research/phase-035-alphabet/checks/table.py":
        ("5527c6f7361ef358bfcab4a421651f1150e622f4780b4419f0d4f5472d98a286",
         "03-research/phase-035-alphabet/experiments/table.txt"),
    "03-research/phase-035-alphabet/checks/spectra.py":
        ("c1c4927f3943fab8715fc0ac09d34f55b1351b0a7a0c16b48d26a0ecafb46981",
         "03-research/phase-035-alphabet/experiments/spectra.txt"),
    "03-research/phase-035-alphabet/checks/assignment.py":
        ("724cb0b542f3f1d6fbd3009a99dee46c6274eafa37751b73f5bafd21af03fcc8",
         "03-research/phase-035-alphabet/experiments/assignment.txt"),
    "03-research/phase-035-alphabet/checks/lower.py":
        ("465e204beeb0e5cb0a4e9f18b490bca3322d6c388a2d2b4fd98d841438f1c760",
         "03-research/phase-035-alphabet/experiments/lower.txt"),
    "03-research/phase-034-full-record/checks/channel.py":
        ("b755bcb5a536a4d79f0fac0420cab45b5f72b4aa0265221b97730a57ff5d476d",
         "03-research/phase-034-full-record/experiments/channel.txt"),
    "03-research/phase-034-full-record/checks/upper.py":
        ("3e3efa0c1c20dd521d7b6d8613ca291560ff9f45920893b05a6c08b3a14ff5d9",
         "03-research/phase-034-full-record/experiments/upper.txt"),
    "03-research/phase-033-single-shot/checks/free.py":
        ("48b7a647d5e0ae96727fc6e72b242c3eceba369588860f812afcd7ace45784b8",
         "03-research/phase-033-single-shot/experiments/free.txt"),
    "03-research/phase-033-single-shot/checks/tails.py":
        ("08d1b8f50d441204de2bb89be9ac658b2ae509fba3c8422adecd8150e5589be8",
         "03-research/phase-033-single-shot/experiments/tails.txt"),
    "03-research/phase-033-single-shot/checks/visibility.py":
        ("fbbe3a4c8484ff1a70f7522f1cafb52884c5abcc7d59794feaff733164ff166a",
         "03-research/phase-033-single-shot/experiments/visibility.txt"),
    "03-research/phase-032-three-packets/checks/calibration.py":
        ("06033c2d0533273ccd8a61f38ff341c0444c35fc1c1fc6ccc6d98b3a3dd7512a",
         "03-research/phase-032-three-packets/experiments/calibration.txt"),
    "03-research/phase-032-three-packets/checks/converse.py":
        ("39627ab8a7d3d6d74c0240a37dc696cfede3adad1bacb212b6294304de15ea5f",
         "03-research/phase-032-three-packets/experiments/converse.txt"),
    "03-research/phase-032-three-packets/checks/marginals.py":
        ("5c61ebae68af6e6561367e723c1bbee4879b25bb387928f8b9bd85ab06dd87c8",
         "03-research/phase-032-three-packets/experiments/marginals.txt"),
    "03-research/phase-032-three-packets/checks/nine.py":
        ("eb5b94022d52ae89aa295ac0e2e371b9766505f5f66ad2e2361495cdcf0da946",
         "03-research/phase-032-three-packets/experiments/nine.txt"),
    "03-research/phase-031-code-union/checks/geometry.py":
        ("8d7ea322d045fca8a48d19a9aaea56da3e55420ab5a6d8dc3dff68edebf873ac",
         "03-research/phase-031-code-union/experiments/geometry.txt"),
    "03-research/phase-031-code-union/checks/seven.py":
        ("0be6d71f490cbcf9182d00b9b87361c127658bba166f0295263618fd4cb77832",
         "03-research/phase-031-code-union/experiments/seven.txt"),
    "03-research/phase-031-code-union/checks/six.py":
        ("e8821a4e5cb66cdbb858ce50038007f665c745c6aa54480055ebf9c640d5ecd9",
         "03-research/phase-031-code-union/experiments/six.txt"),
    "03-research/phase-030-local-readout/checks/filter.py":
        ("b343bf5aff9a41df44531ed85b27b0cee171069e250531df8b9522e0c37c6c2e",
         "03-research/phase-030-local-readout/experiments/filter.txt"),
    "03-research/phase-030-local-readout/checks/necessary.py":
        ("06eb5210ffcb9b0864a04509552a433ae7c6110407d557d13b90c1477791efd4",
         "03-research/phase-030-local-readout/experiments/necessary.txt"),
    "03-research/phase-030-local-readout/checks/separation.py":
        ("1980e77ec579886198f6b2c45a5dcdb93dfd657ed6e23c3c393ad9c638f24d51",
         "03-research/phase-030-local-readout/experiments/separation.txt"),
    "03-research/phase-029-finite-collection/checks/evolve.py":
        ("8cf646c29e91ea13608e264ecd9ca61f37f8dec7d2e4849ba3aa87756ca14f42",
         "03-research/phase-029-finite-collection/experiments/evolve.txt"),
    "03-research/phase-029-finite-collection/checks/interface.py":
        ("bf8ff3076736791daa1fb39fc9c62a84feaa5778e99fe26e1226751cdd0e5d46",
         "03-research/phase-029-finite-collection/experiments/interface.txt"),
    "03-research/phase-029-finite-collection/checks/passive.py":
        ("0e7318f472e52f4e41916fb48881f6e4c15b5b85e024bc2ed806ed7aa3ef2523",
         "03-research/phase-029-finite-collection/experiments/passive.txt"),
    "03-research/phase-028-orbital-readout/checks/finite.py":
        ("d6b87858414b88cd7607a8ad64241b1e2ec8e08469efd3d3fa99b26f4136ce00",
         "03-research/phase-028-orbital-readout/experiments/finite.txt"),
    "03-research/phase-028-orbital-readout/checks/known.py":
        ("c33994c3c3ab7581286ff4d858f9e55532f04dbf29a3ea9dd8dea9a60d1e07f6",
         "03-research/phase-028-orbital-readout/experiments/known.txt"),
    "03-research/phase-028-orbital-readout/checks/range.py":
        ("0739bfbf62e12ccbea1a2c5ea71558775c2768a129027d086692bc8fb9f50680",
         "03-research/phase-028-orbital-readout/experiments/range.txt"),
    "03-research/phase-028-orbital-readout/checks/recovery.py":
        ("4b32b03efd2147eb508796a2579c29f8ae9a88a16b8ffbaab71fe4e7eb478a29",
         "03-research/phase-028-orbital-readout/experiments/recovery.txt"),
    "03-research/phase-027-memory-witness/checks/asymmetry.py":
        ("7900c11c3e29b560ca5d51ecdeaed9ca642e2121debf06ed327a1411e8e0ab80",
         "03-research/phase-027-memory-witness/experiments/asymmetry.txt"),
    "03-research/phase-027-memory-witness/checks/clock.py":
        ("9d842acce97f28278cf4205aedcac88379b8b40914148c10787dbde1586e96df",
         "03-research/phase-027-memory-witness/experiments/clock.txt"),
    "03-research/phase-027-memory-witness/checks/witness.py":
        ("d235b8b0479e219c14740fb06e5a80cd3b3442860a8aef378a2e0d050c6ec0e3",
         "03-research/phase-027-memory-witness/experiments/witness.txt"),
    "03-research/phase-026-shared-standard/checks/remnant.py":
        ("65a2d8bd7aa303890367c0c858f80336a8507372694a04c2163392aa831e5b52",
         "03-research/phase-026-shared-standard/experiments/remnant.txt"),
    "03-research/phase-026-shared-standard/checks/shared.py":
        ("296cf23b4ba056b1d44fc25cb6bc18b2e57f7adf25c197388a5f6dda75fbf121",
         "03-research/phase-026-shared-standard/experiments/shared.txt"),
    "03-research/phase-026-shared-standard/checks/temporal.py":
        ("0cdfef71942cd5cb197d6c2372ed9f7a1621d18b70cab0d8428b9aaae97afae1",
         "03-research/phase-026-shared-standard/experiments/temporal.txt"),
    "03-research/phase-025-coherent-record/checks/charged.py":
        ("b712637d5953b96c302214de9713978b59e9e84bde7abe787faa6ca056b41144",
         "03-research/phase-025-coherent-record/experiments/charged.txt"),
    "03-research/phase-025-coherent-record/checks/temporal.py":
        ("a02fa438af10d26f956b249813b27c5c893b3bc8d2cea05c9678b12100f32fa8",
         "03-research/phase-025-coherent-record/experiments/temporal.txt"),
    "03-research/phase-025-coherent-record/checks/token.py":
        ("671e5a0875537f594f2a9ad3de1754d2839cf2e4bff75fa901ffa154fc9006f7",
         "03-research/phase-025-coherent-record/experiments/token.txt"),
    "03-research/phase-024-delayed-axis/checks/matched.py":
        ("336f1bee6657b126baaa03a00d27e9068f7dbd0128c8aa9290ccf7e18810f74c",
         "03-research/phase-024-delayed-axis/experiments/matched.txt"),
    "03-research/phase-024-delayed-axis/checks/pure.py":
        ("d57411aee2129931668f3d3f960fdb83fb3a5b5446f7d5dcab56724fa73a2fb3",
         "03-research/phase-024-delayed-axis/experiments/pure.txt"),
    "03-research/phase-024-delayed-axis/checks/temporal.py":
        ("421c900c29d04d078976dc65072ba15b7cf876e25e523c0b59c15962faa1b9cb",
         "03-research/phase-024-delayed-axis/experiments/temporal.txt"),
    "03-research/phase-023-reference-limits/checks/ladder.py":
        ("15b9e29a61e993d9f1cbd2ffa1ce4cc710d2aaf7f7e1687fc4ca4f7709a81cb1",
         "03-research/phase-023-reference-limits/experiments/ladder.txt"),
    "03-research/phase-022-positive-kernels/checks/cells.py":
        ("736101cbe8e9601831e906ef9b2b6e2f80ba27b8c5e9f954af17bd9ccfba1ccf",
         "03-research/phase-022-positive-kernels/experiments/cells.txt"),
    "03-research/phase-022-positive-kernels/checks/displacement.py":
        ("8e1b34bf883ec4972d1e1d303bd84feedbedb6d41f7caf6a242b567f0bbcf67c",
         "03-research/phase-022-positive-kernels/experiments/displacement.txt"),
    "03-research/phase-021-finite-probes/checks/probes.py":
        ("5eabf7ed9c6173099d14bc2b05d51bcd93698c0668b1da0f78e70955dfcb0499",
         "03-research/phase-021-finite-probes/experiments/probes.txt"),
    "03-research/phase-021-finite-probes/checks/spatial_probe.py":
        ("0682c4a8ba5b6bfdbd0d2d3d0345c4e46fcc96fcbf8acb7e623443d312956004",
         "03-research/phase-021-finite-probes/experiments/spatial_probe.txt"),
    "03-research/phase-020-fixed-marginals/checks/conditional.py":
        ("904b740ff2da39049171d5403800f54708144954bb42c7d9f9329a5f23dbec73",
         "03-research/phase-020-fixed-marginals/experiments/conditional.txt"),
    "03-research/phase-020-fixed-marginals/checks/coupling.py":
        ("dcc93f0ff1736df5ac6564a39c6e74812b8ceac36f3bc96f30b07da6843eba37",
         "03-research/phase-020-fixed-marginals/experiments/coupling.txt"),
    "03-research/phase-020-fixed-marginals/checks/spatial_control.py":
        ("7a6ec20bd6485c2f88233817641e7623297f6b3620e0c648b3de12f1bf511888",
         "03-research/phase-020-fixed-marginals/experiments/spatial_control.txt"),
    "03-research/phase-019-optimal-reconstruction/checks/precision.py":
        ("523792f964f19ebf9b29d8957733392c86ae138a092bc450ab23759af16f26e3",
         "03-research/phase-019-optimal-reconstruction/experiments/precision.txt"),
    "03-research/phase-019-optimal-reconstruction/checks/rotor.py":
        ("492806d38bdea0c51d53208a5b399e260976ab2b703dbd2d278d169a28edf8e7",
         "03-research/phase-019-optimal-reconstruction/experiments/rotor.txt"),
    "03-research/phase-018-receiver-dependence/checks/independent.py":
        ("a08375e804dd8a9d2d8fdc0445b07b3ad125d332e26ce99dcdbd26b010fde15c",
         "03-research/phase-018-receiver-dependence/experiments/independent.txt"),
    "03-research/phase-018-receiver-dependence/checks/receiver.py":
        ("0c85f675b024c85c48679786764d4e044a19eee250a100823f8588776ee651c9",
         "03-research/phase-018-receiver-dependence/experiments/receiver.txt"),
    "03-research/phase-017-asymmetric-records/checks/calibrated.py":
        ("b3f86bb81de0fa2257e89d7866d241cbf58d7f0294cb8be9f2fcd3f4e2e3def2",
         "03-research/phase-017-asymmetric-records/experiments/calibrated.txt"),
    "03-research/phase-017-asymmetric-records/checks/independent.py":
        ("a7fcda9a06dd06e9065619f7ec1512fc7132133b2a425b4883a87dfa3c401388",
         "03-research/phase-017-asymmetric-records/experiments/independent.txt"),
    "03-research/phase-017-asymmetric-records/checks/rays.py":
        ("39d76f9685b387150211abbcabab1741f41170260d4b733300cdb03d3bc45980",
         "03-research/phase-017-asymmetric-records/experiments/rays.txt"),
    "03-research/phase-016-matched-encodings/checks/azimuth.py":
        ("3450bcb31f54272e8dd023e7f4244e8b0930b87d94577d2dd6744322ecfbf98c",
         "03-research/phase-016-matched-encodings/experiments/azimuth.txt"),
    "03-research/phase-016-matched-encodings/checks/matched.py":
        ("e0a3e7954567115de14d306d4be13db3707086562b9e89f28e9d6110bedf29ef",
         "03-research/phase-016-matched-encodings/experiments/matched.txt"),
    "03-research/phase-015-spatial-scores/checks/spatial.py":
        ("441dff7891ce87285ddeeec2e342868f40f5946418b06485b7d1920ecd173589",
         "03-research/phase-015-spatial-scores/experiments/spatial.txt"),
    "03-research/phase-015-spatial-scores/checks/direct.py":
        ("368615551ef1075ed4defc069d8b1ea3dd7ed983a87314da8b83f6907d4a0a57",
         "03-research/phase-015-spatial-scores/experiments/direct.txt"),
    "03-research/phase-014-background-floor/checks/search.py":
        ("c6ef347382e95c4d1821eeaae8a5d069fc28f383fd7e5bd053bde0b429bf5d3f",
         "03-research/phase-014-background-floor/experiments/search.txt"),
    "03-research/phase-014-background-floor/checks/fixed.py":
        ("273c587ccd8611e4b92ffc4c6f9c45e63c7c132658d101da54a3175290c5821a",
         "03-research/phase-014-background-floor/experiments/fixed.txt"),
    "03-research/phase-014-background-floor/checks/certificate.py":
        ("9c01b16ec9767ebf286bb561c6cc9987eb8eeeba4814d119230beb08f5225e3f",
         "03-research/phase-014-background-floor/experiments/certificate.txt"),
    "03-research/phase-014-background-floor/checks/direct.py":
        ("caabb7d36c3e4dd6341c725b665fa5d4a9e8ee89a4c37bcb323f69b48d813acc",
         "03-research/phase-014-background-floor/experiments/direct.txt"),
    "03-research/phase-014-background-floor/checks/rotation.py":
        ("93f4512862a8bc3ab7a031e8b6c75f65b8af8c45320ac726dfbda363205bd615",
         "03-research/phase-014-background-floor/experiments/rotation.txt"),
    "03-research/phase-013-charged-record/checks/screen.py":
        ("fa61075d93866382950e0c2e756ce41d093ebf8e516af5d67da61396719d7f0a",
         "03-research/phase-013-charged-record/experiments/screen.txt"),
    "03-research/phase-013-charged-record/checks/extend.py":
        ("5816d51a0f1118c087db4db824a202beb3241489e981d12ae1603e2a1d8f6d60",
         "03-research/phase-013-charged-record/experiments/extend.txt"),
    "03-research/phase-013-charged-record/checks/mixed.py":
        ("be53ec17628c99fac3f17e9a806d716d79cdaa4ea194ee16755df9538cc1a879",
         "03-research/phase-013-charged-record/experiments/mixed.txt"),
    "03-research/phase-013-charged-record/checks/temporal.py":
        ("bb4024b641aaf5599a8bcd1982dc56ffb1bbdfc83028373838db784776e0455e",
         "03-research/phase-013-charged-record/experiments/temporal.txt"),
    "03-research/phase-012-joint-register/checks/target.py":
        ("df1668f671f7f79f38e15498a4e846f9a82ad83d8d83891b6b5674eda6ba7ce4",
         "03-research/phase-012-joint-register/experiments/target.txt"),
    "03-research/phase-012-joint-register/checks/visibility.py":
        ("3f4de788b5536526a4323034ae67137cadb25f43b4507e57716acc00aedf89d6",
         "03-research/phase-012-joint-register/experiments/visibility.txt"),
    "03-research/phase-012-joint-register/checks/search.py":
        ("8ef1523a1f1c95d21ff52cdecde576bf9a339f4abc9ea434cc798b740a3a5f69",
         "03-research/phase-012-joint-register/experiments/search.txt"),
    "03-research/phase-012-joint-register/checks/witness.py":
        ("e39202449a6f0f4fb607dc6e7eeedec3ef0322d386e4ffe83649f07dedeb1e06",
         "03-research/phase-012-joint-register/experiments/witness.txt"),
    "03-research/phase-012-joint-register/checks/outer.py":
        ("00333877a25e7f3387e5457ba450678293dcb1f88b621a8d5a1a46bfa345b200",
         "03-research/phase-012-joint-register/experiments/outer.txt"),
    "03-research/phase-012-joint-register/checks/direct.py":
        ("1b5a26879b3c564d92e061b425e22142dac4874aaaa7a8eda0bbf5413a0cd4dd",
         "03-research/phase-012-joint-register/experiments/direct.txt"),
    "03-research/phase-012-joint-register/checks/event.py":
        ("3e2a6240e949c5bc0b751484a9479bec64862e6a4d4a5ec60d32a55bdeb21ddf",
         "03-research/phase-012-joint-register/experiments/event.txt"),
    "03-research/phase-011-temporal-aperture/checks/cell.py":
        ("374c8b1636f55fd36929a0be4d5f9ac895d6981314ccebb32b32c6582df6c9e6",
         "03-research/phase-011-temporal-aperture/experiments/cell.txt"),
    "03-research/phase-011-temporal-aperture/checks/resolution.py":
        ("66454d5aeebf07157407c2384129114048dc1d8446938003843e8f51a38b01db",
         "03-research/phase-011-temporal-aperture/experiments/resolution.txt"),
    "03-research/phase-010-oriented-calibration/checks/recover.py":
        ("e48ae402c09b901822b8d1fbdc1f272bed6955eac15a3557f3caf4812c990f4f",
         "03-research/phase-010-oriented-calibration/experiments/recover.txt"),
    "03-research/phase-010-oriented-calibration/checks/precision.py":
        ("afc773acbf71d3faf946cd00fef23fec00c80b74bfd153aaee1f433b33b0832c",
         "03-research/phase-010-oriented-calibration/experiments/precision.txt"),
    "03-research/phase-010-oriented-calibration/checks/separate.py":
        ("5c27626068baaee34e600753b3d9f6795ba1e4300c1d3dd2bf585ca99b59f068",
         "03-research/phase-010-oriented-calibration/experiments/separate.txt"),
    "03-research/phase-009-information-disturbance/checks/third.py":
        ("2ed274181d6e981049f6c6b0c64bc41a5298be664cc91a74f90e2718696df26e",
         "03-research/phase-009-information-disturbance/experiments/third.txt"),
    "03-research/phase-009-information-disturbance/checks/moments.py":
        ("f5e12758e528a35b0d2ef2c4a45e227624e44a403426368a57636f714c777bb1",
         "03-research/phase-009-information-disturbance/experiments/moments.txt"),
    "03-research/phase-009-information-disturbance/checks/plane.py":
        ("ffebecdb1ba0c05f0a879ebb1d7d1dd4ab3bf9ec4983a57e6a70ce6c33fa2cd7",
         "03-research/phase-009-information-disturbance/experiments/plane.txt"),
    "03-research/phase-009-information-disturbance/checks/temporal.py":
        ("1df99b699a528db99fba93ca41d1de9a5f92f35b7ec6f3d3ef86e6353762ac7d",
         "03-research/phase-009-information-disturbance/experiments/temporal.txt"),
    "03-research/phase-008-canonical-noise/checks/direct.py":
        ("94cbf9ecce93154bf592b6fbc8505ae35650d072f8f2b7a13bfd7dec43f73ba9",
         "03-research/phase-008-canonical-noise/experiments/direct.txt"),
    "03-research/phase-008-canonical-noise/checks/enclose8.py":
        ("729737cf5d2952ce4dbe3c058a771992563c256c7c691b8e02a33b608e7179ee",
         "03-research/phase-008-canonical-noise/experiments/enclose8.txt"),
    "03-research/phase-007-finite-reference/checks/reference.py":
        ("cf615de43f379798c682fdfa8505b1d5a881e9ff25111118b80fbf04ce28700a",
         "03-research/phase-007-finite-reference/experiments/reference.txt"),
    "03-research/phase-007-finite-reference/checks/bounds.py":
        ("b92b90088826acc1e29d77120f236eb3a8d6241f1c7bf6cc8ad323475b214f6a",
         "03-research/phase-007-finite-reference/experiments/bounds.txt"),
    "03-research/phase-007-finite-reference/checks/retention.py":
        ("5cdeab40fc2a7fd7e6d92dfcb2fab771ec91330a543e6704274c0f88122071c3",
         "03-research/phase-007-finite-reference/experiments/retention.txt"),
    "03-research/phase-006-modular-reconstruction/checks/modular.py":
        ("6024fbb9afd66ac32614ace05590a7635c1dafbaf0b8f0d364fb0c922183645b",
         "03-research/phase-006-modular-reconstruction/experiments/modular.txt"),
    "03-research/phase-005-detector-response/checks/converse.py":
        ("6b7e9fcdfc55d8200524b34837e596deb4109ac0ac968a24a51e610df63b28c8",
         "03-research/phase-005-detector-response/experiments/converse.txt"),
    "03-research/phase-005-detector-response/checks/endpoint.py":
        ("3c422592a1f2de03d783e03f055742779b079e22bcc7ca0b3c9b936c46df43ad",
         "03-research/phase-005-detector-response/experiments/endpoint.txt"),
    "03-research/phase-005-detector-response/checks/pulses.py":
        ("6b4e8b558a0df9a64d07776fce18fc9267ad63c268187b9a101235d78eb915dc",
         "03-research/phase-005-detector-response/experiments/pulses.txt"),
    "03-research/phase-005-detector-response/checks/wide.py":
        ("e396e3f8dd74f76c614c9b921c2590299db8807a8da580c004502087805b09ee",
         "03-research/phase-005-detector-response/experiments/wide.txt"),
    "03-research/phase-005-detector-response/checks/price.py":
        ("0ef756b259a218f57d275a70609d802922782a243fe6cc3445179062a4f85335",
         "03-research/phase-005-detector-response/experiments/price.txt"),
    "03-research/phase-005-detector-response/checks/independent5.py":
        ("71c533b1b8d84a27e9017d0a9426dee35bf62d5b89fdf36b38dec00d6fe17eb4",
         "03-research/phase-005-detector-response/experiments/independent5.txt"),
    "04-papers/02-optimal-capture-modes/profiles.py":
        ("96555c1dbbc356034e00b099d0b7320cc7e50057a9f006e85443bc61bc2b01e1",
         "04-papers/02-optimal-capture-modes/profiles.txt"),
    "03-research/phase-004-global-modes/checks/certificate.py":
        ("3416cefe5f32ec2cd5b03921de2a211da80319e76920724c011cbf919ed38292",
         "03-research/phase-004-global-modes/experiments/certificate.txt"),
    "03-research/phase-004-global-modes/checks/independent.py":
        ("2d16ca880d46ab6a7d1242eb309a371de6028ad87eb7f6c8659639a61c85dee0",
         "03-research/phase-004-global-modes/experiments/independent.txt"),
    "03-research/phase-003-fermionic-readout/checks/enclose.py":
        ("063d0988d1c6e4c15a69df0e078bad6109c1ec49cf2d43acb7c9ef6f35a3a2f1",
         "03-research/phase-003-fermionic-readout/experiments/enclosure.txt"),
    "03-research/phase-003-fermionic-readout/checks/readout.py":
        ("8cb9f56b5742326581d6493c4547a033673fc8e51fa435f438a9eeb3ae71f186",
         "03-research/phase-003-fermionic-readout/experiments/readout.txt"),
    "03-research/phase-002-excess-contrast/checks/contrast.py":
        ("41eb93b45ed62590b31eb6384db0a7021e598d4b45925b5c864f35453a36f8ca",
         "03-research/phase-002-excess-contrast/experiments/contrast.txt"),
    "03-research/phase-001-fermi-leakage/checks/leakage.py":
        ("e9ee8abd5d39c2bd75ec9013805eb0a1fa482f8bb8127f019941650453d45e4c",
         "03-research/phase-001-fermi-leakage/experiments/leakage.txt")
}
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"


def need(condition, detail):
    if not condition:
        raise ValueError(str(detail))


def read(path):
    return path.read_text(encoding="utf-8")


def owned(folder):
    for item in sorted(folder.iterdir()):
        if item.name in IGNORE or item.name == ".DS_Store":
            continue
        need(not item.is_symlink(), f"unexpected symbolic link: {item}")
        yield item
        if item.is_dir():
            yield from owned(item)


def section(doc, title):
    match = re.search(r"^## " + re.escape(title) + r"\s*\n(.*?)(?=^## |\Z)", doc, re.M | re.S)
    need(match and match[1].strip(), f"missing or empty section: {title}")
    return match[1].strip()


def structure(files):
    for name in ("README.md", "GUIDELINES.md", ".gitignore", "00-references/papers-nuevos/README.md",
                 "01-context/RESEARCH-BRIEF.md", "02-foundations/README.md", "03-research/README.md",
                 "04-papers/README.md", "04-papers/guidelines.md", "05-meta-and-planning/ROUTES-INDEX.md",
                 "05-meta-and-planning/01-PLAN-quantum-uncertainty.md", "05-meta-and-planning/02-STATUS.md",
                 "05-meta-and-planning/CLAIMS.md", "05-meta-and-planning/03-GOAL.md",
                 "05-meta-and-planning/04-GOAL.md", "05-meta-and-planning/05-GOAL.md",
                 "05-meta-and-planning/verify.py"):
        need((ROOT/name).is_file(), name)
    dirs = [ROOT] + [p for p in files if p.is_dir()]
    for folder in dirs:
        page = folder/"README.md"
        need(page.is_file() and read(page).strip(), page)
    original = read(ROOT/"01-context/RESEARCH-BRIEF.md").split("\n---\n", 1)[0].strip()
    need(section(read(ROOT/"README.md"), "Original objective") == original, "objective drift")
    need("## 7. Prepublication verification" in read(PAPERS/"guidelines.md"), "editorial section 7")
    print(f"Structure: {len(dirs)} indexed directories, objective and editorial rules OK")


def links(files):
    # The notebook uses inline Markdown links and ordinary ATX headings.
    docs = [p for p in files if p.suffix == ".md"]
    count = 0
    for doc in docs:
        body = re.sub(r"(?ms)^\x60\x60\x60.*?^\x60\x60\x60\s*$", "", read(doc))
        for link in re.findall(r"\]\(([^)\n]+)\)", body):
            url = urlsplit(link)
            if url.scheme in {"https", "http", "mailto"}:
                continue
            name = unquote(url.path)
            need(not (url.scheme or url.netloc or Path(name).is_absolute()), (doc, link))
            dest = (doc.parent/name).resolve() if name else doc
            need(dest.is_relative_to(ROOT) and dest.exists(), (doc, link))
            if dest.is_dir():
                dest = dest/"README.md"
            need(dest.is_file(), (doc, link))
            if url.fragment:
                need(dest.suffix == ".md", (doc, link))
                titles = re.findall(r"^#{1,6} (.+)$", read(dest), re.M)
                ids = {re.sub(r"[^\w\s-]", "", t.lower()).strip().replace(" ", "-") for t in titles}
                need(unquote(url.fragment) in ids, (doc, link))
            count += 1
    print(f"Links: {len(docs)} Markdown files, {count} local targets including fragments OK")


def rows(index, header):
    lines = [s for s in read(index).splitlines() if s.startswith("|")]
    need(len(lines) >= 2 and lines[0] == header, index)
    result = []
    for line in lines[2:]:
        row = [cell.strip() for cell in line.strip("|").split("|")]
        need(len(row) == header.count("|")-1 and all(row), (index, line))
        result.append(row)
    return result


def phase_index():
    entries = rows(PHASES/"README.md", "| Phase | Question | Status | Outcome |")
    folders = sorted((p for p in PHASES.iterdir() if p.name not in {"README.md", ".DS_Store"}),
                     key=lambda p: int(p.name.split("-")[1]))
    need(len(entries) == len(folders) > 0, "phase count differs")
    states = {}
    for i, (folder, row) in enumerate(zip(folders, entries), 1):
        n = f"{i:03}"
        need(folder.is_dir() and re.fullmatch("phase-"+n+"-"+SLUG, folder.name), folder)
        need(row[0] == f"[{n}]({folder.name}/)", (folder, row))
        for name in ("DESIGN.md", "bibliography/README.md", "checks/README.md", "experiments/README.md"):
            need((folder/name).is_file(), folder/name)
        page = read(folder/"README.md")
        need(section(page, "Question").splitlines()[0] == row[1], f"{n}: question")
        for title in ("Closing criterion", "Starting point", "Reading order"):
            section(page, title)
        section(read(folder/"DESIGN.md"), "Record check")
        status = section(page, "Status").splitlines()[0]
        need(status == row[2] and status in ("OPEN", "CLOSED"), f"{n}: inconsistent status")
        states[n] = status
        if status == "CLOSED":
            memo = folder/"FINAL-MEMO.md"
            need(memo.is_file() and "CLOSED" in read(memo), memo)
            outcome = re.search(r"^\*\*Outcome\*\* (.+)$", page, re.M)
            need(outcome and row[3] == f"[{outcome[1]}]({folder.name}/FINAL-MEMO.md)", f"{n}: outcome")
        for note in folder.glob("*.md"):
            if note.name != "README.md":
                section(read(note), "Record check")
                need(f"]({note.name})" in page, f"unindexed memo: {note}")
    latest = list(states)[-1]
    active = {n for n, state in states.items() if state == "OPEN"}
    for path in (ROOT/"README.md", META/"02-STATUS.md"):
        body = read(path)
        row = re.search(r"^\*\*Latest phase\*\* \[(\d{3,})\]\((.*?)\) (OPEN|CLOSED)$", body, re.M)
        need(row and row[1] == latest and row[3] == states[latest] and
             (path.parent/row[2]).resolve() == folders[-1]/"README.md", f"latest phase in {path}")
        line = re.search(r"^\*\*Active phase\*\* (.*)$", body, re.M)
        need(line and (set(re.findall(r"\b\d{3,}\b", line[1])) == active if active else
                       line[1].startswith("None.")), f"active phase in {path}")
    statuses = []
    for path in (ROOT/"README.md", META/"02-STATUS.md", META/"01-PLAN-quantum-uncertainty.md"):
        found = re.search(r"^\*\*Program status\*\* (OPEN|CLOSED)\b", read(path), re.M)
        need(found, f"program status in {path}")
        statuses.append(found[1])
    need(len(set(statuses)) == 1, "program status mismatch")
    print("Phases:", states, "program", statuses[0])
    return states


def routes_and_papers(states):
    parts = re.split(r"^### ", section(read(META/"ROUTES-INDEX.md"), "Entries"), flags=re.M)
    nums = dict.fromkeys(states, 0)
    keys = ["Target", "Idea", "Outcome", "Why it stops", "Reopens if", "Where"]
    for part in parts[1:]:
        head, *lines = part.strip().splitlines()
        route = re.fullmatch(r"(\d{3,})-([1-9]\d*) — .+", head)
        need(route and route[1] in states, head)
        nums[route[1]] += 1
        need(int(route[2]) == nums[route[1]], head)
        fields = [re.fullmatch(r"- \*\*([^*]+)\*\* (\S.*)", l) for l in lines if l.strip()]
        need(all(fields) and [f[1] for f in fields] == keys, head)
        need(fields[2][2].split()[0].rstrip(".") in LABELS and "](" in fields[-1][2], head)
        need(2 <= len(re.findall(r"[.!?](?:\s|$)", fields[1][2])) <= 3, head)
    need(all(nums[n] for n in nums if states[n] == "CLOSED"), "closed phase without routes")
    claims = rows(META/"CLAIMS.md", "| ID | Statement and scope | Evidence | Priority | Basis |")
    for claim in claims:
        need(claim[2] in LABELS and claim[3] in ("KNOWN", "DERIVED", "NOVEL CANDIDATE", "KILLED")
             and "](" in claim[4], claim)
    papers = rows(PAPERS/"README.md", "| No. | Title | Result | Phases | Pages | Review status |")
    folders = sorted(p for p in PAPERS.iterdir() if p.is_dir())
    need(len(papers) == len(folders), "paper index mismatch")
    for i, (p, row) in enumerate(zip(folders, papers), 1):
        need(re.fullmatch(f"{i:02}-"+SLUG, p.name) and p.name in row[0], p)
        need((p/"main.tex").is_file() and (p/"main.pdf").is_file(), p)
        need(row[4].isdigit() and row[4] in read(p/"README.md") and row[5] in read(p/"README.md"), row)
        ids = re.findall(r"\[(\d{3,})\]", row[3])
        need(ids and all(n in states for n in ids), row)
        for n in ids:
            phase = next(PHASES.glob("phase-"+n+"-*"))
            need(p.name in read(phase/"README.md") and phase.name in read(p/"README.md"), row)
    print(f"Indices: {sum(nums.values())} routes, {len(claims)} claim rows, {len(papers)} papers OK")


def paper_one():
    """Check the draft table against the reviewed phase output, offline."""
    folder = PAPERS/"01-two-mode-discrimination"
    tex = read(folder/"main.tex")
    run = read(PHASES/"phase-003-fermionic-readout"/"experiments"/"readout.txt")
    expected = [line.split() for line in run.splitlines()
                if re.match(r"^0\.[48] (signal|tilted|reverse)\s", line)]
    settings = {"0": "signal", r"\theta_*": "tilted", r"-\theta_*": "reverse"}
    actual = []
    eta = None
    for line in tex.splitlines():
        if " & " not in line or not re.search(r"\d+\.\d{8}", line):
            continue
        cells = [t.strip().strip("$") for t in line.rstrip("\\").split("&")]
        need(len(cells) == 7 and cells[1] in settings, line)
        eta = cells[0].rstrip("0") if cells[0] else eta
        need(all(re.fullmatch(r"0\.\d{8}", v) for v in cells[3:]), line)
        need(abs(sum(int(v[2:]) for v in cells[3:]) - 10**8) <= 2, line)
        actual.append([eta, settings[cells[1]], *cells[2:]])
    need(len(actual) == 12 and actual == expected, "Paper 01 count table differs from phase 003")
    cited = set(re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", tex))
    refs = re.findall(r"\\bibitem\{([^}]+)\}", tex)
    need(cited == set(refs) and len(cited) == len(refs) == 13, "Paper 01 citation mismatch")
    need(not re.search(r"\b(?:PROVED|CITED|CONDITIONAL|NO-GO|NOVEL CANDIDATE)\b", tex),
         "internal labels in manuscript")
    print("Paper 01: 48 probabilities, normalization and 13 citation keys OK")


def global_modes():
    """Cross-check the two displayed phase 004 tables against the archived intervals."""
    from decimal import Decimal
    folder = PHASES/"phase-004-global-modes"
    log = read(folder/"experiments"/"certificate.txt").splitlines()
    def endpoints(line):
        return re.findall(r"\[(0\.\d{19}), (0\.\d{19})\]", line)
    score = [endpoints(line) for line in log if line.startswith("f ")]
    gap = endpoints(log[-1])
    need(len(score) == 2 and all(len(row) == 2 for row in score) and len(gap) == 1, "G7 output")
    expected = [score[0][0], score[1][0], score[0][1], score[1][1], gap[0]]
    printed = re.findall(r"^\| [^|\n]+ \| (0\.\d{19}) \| (0\.\d{19}) \|$",
                         read(folder/"SPECTRAL-CHECK.md"), flags=re.M)
    need(printed == expected and gap[0][0] > "0.0000000000000000000", "G7 score table")
    laws = [(line[0], endpoints(line)) for line in log if line[0:1] in {"+", "-"}]
    printed = [line.split("|")[1:-1] for line in read(folder/"ELECTRONIC-TEST.md").splitlines()
               if line.startswith(("| Retain e |", "| Free |"))]
    need(len(printed) == len(laws) == 4, "G12 table size")
    for i, (row, (sign, bounds)) in enumerate(zip(printed, laws)):
        name, label, *cells = [c.strip() for c in row]
        need(name == ("Retain e" if i < 2 else "Free") and label.replace("−","-") == sign, row)
        need(len(bounds) == len(cells) == 4, row)
        for cell, (lo, hi) in zip(cells, bounds):
            need(all(format(Decimal(v), ".8f") == cell for v in (lo,hi)), row)
    print("Phase 004: five global intervals and 16 count probabilities match the certificate")


def paper_two():
    """Match all three tables and the plotted trial samples to the archived computations."""
    from decimal import Decimal as D
    folder = PAPERS/"02-optimal-capture-modes"
    tex = read(folder/"main.tex")
    p4 = PHASES/"phase-004-global-modes"
    lines = read(p4/"experiments"/"certificate.txt").splitlines()
    def numbers(line):
        return [(D(lo), D(hi)) for lo, hi in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]", line)]
    f = [numbers(s)[1:] for s in lines if s.startswith("f ")]
    expected = [f[0][0], f[1][0], f[0][1], f[1][1], numbers(lines[-1])[0]]
    actual = re.findall(r"& (0\.\d{19}) & (0\.\d{19})"+r"\\\\",tex)
    need([(D(a),D(b)) for a,b in actual] == expected, "Paper 02 interval transcription")
    def rounded(bounds,prec):
        a,b = (format(v,prec) for v in bounds)
        need(a==b,"enclosure spans a rounding boundary")
        return a
    d = numbers(lines[0])[0]
    inc = numbers(read(PHASES/"phase-003-fermionic-readout"/"experiments"/"enclosure.txt").splitlines()[-1])[0]
    signal = [(1+D("0.8")*v)/2 for v in d]
    witness = [x+y for x,y in zip(signal,inc)]
    perc = ["50.000"]+[rounded([100*x for x in bounds],".3f")
                       for bounds in (signal,witness,expected[2],expected[3])]
    need(re.findall(r"& (?:\\textbf\{)?(\d{2}\.\d{3})\}?\\\\",tex)==perc, "Paper 02 percentages")
    laws = [numbers(s) for s in lines if s.startswith(("+ 11","- 11"))]
    actual = [row for row in tex.splitlines() if row.startswith(("Retained &", "Free &"))]
    need(len(laws)==len(actual)==4,"Paper 02 count table length")
    for i,(row,law) in enumerate(zip(actual,laws)):
        name,sign,*cells = row.rstrip("\\").split(" & ")
        need(name == ("Retained" if i<2 else "Free") and sign==("$+$" if i%2==0 else "$-$"),row)
        need(cells==[rounded(b,".8f") for b in law],row)
    for i in (0,2):
        first, second = laws[i], laws[i+1]
        for law in (first,second):
            a,b,c,_=law
            connected = (a[0]-(a[1]+b[1])*(a[1]+c[1]),a[1]-(a[0]+b[0])*(a[0]+c[0]))
            need(rounded(connected,".8f") in tex, "connected rate")
        for bounds in ([second[0][j]-first[0][1-j] for j in (0,1)],
                       [sum(first[k][j]-second[k][1-j] for k in (0,1)) for j in (0,1)]):
            need(rounded(bounds,".8f") in tex, "contrast mismatch")
    samples=read(folder/"profiles.txt").splitlines()
    need(len(samples)==4 and all(len(s.split())==199 and tex.count(s)==1 for s in samples),"profile plot")
    need(tex.count("2*\\x-\\x*\\x")==2,"normalized threshold curve")
    cited=set(re.findall(r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}",tex))
    cited={s for group in cited for s in group.split(",")}
    refs=re.findall(r"\\bibitem\{([^}]+)\}",tex)
    need(cited==set(refs) and len(cited)==len(refs)==24,"Paper 02 bibliography")
    need(not re.search(r"\b(?:PROVED|CITED|CONDITIONAL|NO-GO|NOVEL CANDIDATE)\b",tex),
         "Paper 02 evidence labels")
    print("Paper 02: 3 tables, connected rates, contrasts, both figures and 24 citation keys OK")


def source_audit():
    """Check the recorded search inventory, without fetching or trusting search hits."""
    papers = PHASES/"phase-004-global-modes"/"bibliography"
    queries = read(papers/"ARXIV-REVIEW.md").split("## Full-text search log",1)[1]
    lines = re.findall(r"^   - (.*)",queries,re.M)
    hits = [v for line in lines for v in re.findall(r"\x60([a-z-]*/?[0-9.]+)\x60",line)]
    need((len(lines),len(hits),len(set(hits)))==(40,339,285),"arXiv search inventory")
    names = {p.name for p in REFERENCES.rglob("*.pdf")}
    for kind,count in (("ARXIV",36),("NATURE",11)):
        doc = read(papers/(kind+"-REVIEW.md"))
        ids = set(re.findall(r"arxiv.org/(?:abs|pdf)/([a-z-]*/?[0-9.]+v\d+)",doc))
        need(len(ids)==count,kind+" version count")
        for identifier in ids:
            name = identifier.replace("/","-")+".pdf"
            if identifier=="1901.10985v2":
                name = "1901.10985.pdf"
            need(name in names,"missing archived preprint "+name)
    print("Search inventory: 285 arXiv identifiers, all 36 and 11 cited preprint versions archived")


def integrity(files):
    registered = set()
    for manifest in (REFERENCES/"SHA256SUMS", META/"SHA256SUMS"):
        for line in read(manifest).splitlines():
            digest, name = line.split("  ", 1)
            path = ROOT/name
            need(path.resolve().is_relative_to(ROOT) and path.is_file() and path not in registered, name)
            need(sha256(path.read_bytes()).hexdigest() == digest, f"digest mismatch: {name}")
            registered.add(path)
            if path.suffix == ".pdf":
                raw = path.read_bytes()
                need(raw.startswith(b"%PDF-") and b"%%EOF" in raw[-1024:], name)
                need(f"]({path.name})" in read(path.parent/"README.md"), f"unlisted PDF: {name}")
    for path in files:
        if not path.is_file() or path.name in {"README.md", "SHA256SUMS"}:
            continue
        if path.is_relative_to(REFERENCES) or path.is_relative_to(ROOT/"01-context") or (
                (path.is_relative_to(PHASES) or path.is_relative_to(PAPERS)) and path.suffix != ".md") or "data" in path.parts:
            need(path in registered, f"unregistered input or output: {path}")
        if (path.is_relative_to(PHASES) or path.is_relative_to(PAPERS)) and path.suffix == ".py":
            need(path.relative_to(ROOT).as_posix() in REPLAYS, f"review required: {path}")
    drive = PHASES/"phase-120-digital-drive"/"experiments"
    need((drive/"dacwords.txt").read_bytes().split(b"\n", 3)[-1] == (drive/"commands.csv").read_bytes(), "digital command table")
    print(f"Integrity: {len(registered)} SHA-256 digests OK")


def detector():
    """Tie the decoded integer pulses, independent data and response test together."""
    import ast
    import json
    from decimal import Decimal
    base = PHASES/"phase-005-detector-response"
    def held(filename, label):
        tree = ast.parse(read(base/"checks"/filename))
        obj = next(t.value for t in tree.body if isinstance(t, ast.Assign) and
                   isinstance(t.targets[0], ast.Name) and t.targets[0].id == label)
        return ast.literal_eval(obj)
    def plain(v):
        return json.loads(json.dumps(v))
    lines = read(base/"experiments"/"wide.txt").splitlines()
    pairs = [json.loads(s[2:]) for s in lines if s.startswith(("x ", "y "))]
    need(len(pairs)==6 and all(len(p)==160 for p in pairs), "missing 160-sine coefficients")
    c = held("independent5.py", "CASES")
    w = held("price.py", "WITNESSES")
    need(plain([p for row in c for p in row[3:5]]) == pairs, "independent pulse mismatch")
    need(plain([p for row in w for p in row[1:3]]) == pairs, "price pulse mismatch")
    need(held("converse.py", "DATA")==pairs[:4], "dual pulse mismatch")
    def intervals(s):
        return [(Decimal(a), Decimal(b)) for a,b in re.findall(r"\[([0-9.]+), ([0-9.]+)\]", s)]
    scores = [intervals(l)[0][0] for l in lines if l.startswith("p [")]
    floors = [intervals(l)[0][0] for l in read(base/"experiments"/"converse.txt").splitlines()
              if l.startswith("GHz ")]
    price = read(base/"experiments"/"price.txt").split("reflected\n")[2:]
    ceilings = [intervals(section.split("min_3dB_GHz ")[1])[0][1] for section in price]
    for sequence, bounds, sign in ((scores,[".664868861680539",".666801537024585",".6675"],1),
                                   (floors,["20.903","32.877"],1),
                                   (ceilings,["60.678","84.234","109.822"],-1)):
        need(len(sequence)==len(bounds) and all(sign*(x-Decimal(y))>0 for x,y in zip(sequence,bounds)),
             "detector threshold comparison")
    print("Phase 005: 1,920 integer coordinates, dual inputs, 3 witnesses and 2 response brackets OK")


def finite_reference():
    """Check the previous two interval sources against both downstream receipts."""
    from decimal import Decimal
    work = PHASES/"phase-007-finite-reference"
    cert = read(PHASES/"phase-004-global-modes"/"experiments"/"certificate.txt")
    wide = read(PHASES/"phase-005-detector-response"/"experiments"/"wide.txt")
    results = re.findall(r" success \[([0-9.]+), ([0-9.]+)\]", cert)
    pulses = re.findall(r"^p \[([0-9.]+), ([0-9.]+)\]", wide, re.M)
    need(len(results)==2 and len(pulses)==3, "reference inputs")
    for a, b in results + pulses[-1:]:
        need(Decimal(b)-Decimal(a)==Decimal("1e-19"), "reference interval width")
        for f in ("bounds.py", "retention.py"):
            need(read(work/"checks"/f).count('"'+a+'"')==1, f"unmatched endpoint in {f}")
    bounds = read(work/"experiments"/"bounds.txt")
    need(re.findall(r"first d (\d+)", bounds)==["14", "20", "17", "31"], "ladder thresholds")
    need("PASS finite witness" in read(work/"experiments"/"retention.txt"), "partial record")
    print("Phase 007: G7 and detector inputs, 4 ladder thresholds and partial record OK")


def canonical():
    """Couple two independent risk calculations, the interval table and finite estimates."""
    from decimal import Decimal as D
    base = PHASES/"phase-008-canonical-noise"
    direct = read(base/"experiments"/"direct.txt")
    cert = read(base/"experiments"/"enclose8.txt")
    table = read(base/"PAIRED-SEEDS.md")
    need(cert.endswith("PASS\n") and "PASS. Absolute tolerance 1e-8" in direct, "CN11-CN13")
    bounds = re.findall(r"(?: R |^gap )\[([0-9.]+), ([0-9.]+)\]", cert, re.M)
    need(len(bounds)==3 and all(f"| {a} | {b} |" in table for a,b in bounds), "CN11 enclosure")
    need(all(D(0)<D(b)-D(a)<D("1e-8") and D(a)>0 for a,b in bounds), "CN11 width")
    for section in direct.split("\nN ")[1:]:
        lines = section.splitlines()
        values = [lines[i].split()[3] for i in (1,2)] + [lines[6].split()[-1]]
        for val, (a,b) in zip(values,bounds):
            need(max(abs(D(val)-D(endpoint)) for endpoint in (a,b))<D("1e-7"), "CN13 mismatch")
    need(direct.count("\nN ")==2, "CN13 grids")
    for prefix in ("R=4 + overflow","full plane"):
        data = direct.split("Octants "+prefix+"\n")[1].splitlines()
        for name,line in zip(("++","+-"),data[1:3]):
            words = line.split()
            a,b,o,e,_,_,risk = map(D,words[1:])
            need(words[0]==name and abs(4*(a+b)+o+e-1)<D("1e-9"), "CN12 normalization")
            need(str(risk) in read(base/"INDEPENDENT.md"), "CN13 table")
        need(D(data[2].split()[-1])>D(data[1].split()[-1]), "CN12 sign")
    print("Phase 008: interval and posterior risks, two grids and two eight-sector laws OK")


def information():
    """Bind the signed trial C inputs and two independent qubit calculations."""
    import ast
    from decimal import Decimal as D
    work = PHASES/"phase-009-information-disturbance"
    def literal(program, key):
        tree = ast.parse(read(work/"checks"/program))
        values = [ast.literal_eval(node.value) for node in tree.body if
                  isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name)
                  and node.targets[0].id == key]
        need(len(values)==1, key)
        return values[0]
    wide = read(PHASES/"phase-005-detector-response"/"experiments"/"wide.txt")
    pair = [ast.literal_eval(t[2:]) for t in wide.splitlines() if t.startswith(("x ","y "))][-2:]
    time = literal("temporal.py","CASE")
    need(len(pair)==2 and all(len(g)==160 for g in pair), "C lengths")
    need(pair==literal("plane.py","PAIR")==[[list(z) for z in v] for v in time[-2:]],"C integers")
    plane = read(work/"experiments"/"plane.txt")
    probes = read(work/"experiments"/"temporal.txt")
    exact = read(work/"experiments"/"moments.txt")
    def bounds(line):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?[\d.]+), (-?[\d.]+)\]",line)]
    direct = [bounds(line) for line in plane.splitlines()[1:5]]
    need(len(direct)==4 and all(len(x)==4 for x in direct),"four effects")
    sectors = [bounds(r) for r in plane.splitlines() if r.startswith(("no extra ", "two extra "))]
    need(len(sectors)==2 and all(len(z)==4 for z in sectors),"occupation sectors")
    for e,x,y in zip(direct,*sectors):
        det = e[0][0]**2 - sum(z[0]**2 for z in e[1:])
        need(abs(det-x[0]*y[0])<D("1e-18"),"calibration determinant")
    gram = bounds(next(r for r in plane.splitlines() if r.startswith("sector Gram")))
    need(gram[0][0]>D("7.97e-9") and gram[2][0]>D("0.88980206"),"calibration spectrum")
    grids = probes.split("\nfilled\n")[1:]
    need(len(grids)==2,"quadrature orders")
    for grid in grids:
        for k,row in enumerate(grid.splitlines()[:6]):
            nums = row.split()
            need(nums[0]==("+x","-x","+y","-y","+z","-z")[k] and len(nums)==5,"probe order")
            for e,observed in zip(direct,nums[1:]):
                est = e[0][0]+(-1)**k*e[1+k//2][0]
                need(abs(est-D(observed))<D("1e-8"),"independent probability")
    scores = [bounds(r) for r in plane.splitlines() if r.startswith("p ")]
    need(len(scores)==3 and all(s[0][0]>D("0.666801537024585") for s in scores),"C cap")
    need(scores[1][1][0]>D("0.000819342659") and scores[2][1][0]>D("0.00058752"),"rotation")
    rotated = re.findall(r"^(Edge|Reserve) reflected p ([\d.]+) least ([\d.]+)",probes,re.M)
    need(len(rotated)==4 and sum(k=="Edge" for k,p,j in rotated)==2,"secondary grids")
    for k,p,j in rotated:
        cert = scores[1 if k=="Edge" else 2]
        need(abs(D(p)-cert[0][0])<D("1e-12") and abs(D(j)-cert[1][0])<D("1e-12"),"rotated checks")
    dual = bounds(next(r for r in plane.splitlines() if r.startswith("upper ")))
    need(len(dual)==4 and dual[0][1]==D("0.000819342661") and
         all(a>0 for a,b in dual[1:]),"C dual")
    need("first distinct Fisher order 5" in exact and "success difference 1/448" in exact and
         "success 3/4 squared survival parameter 1/2" in exact and exact.endswith("PASS\n"),"ID7/13")
    three = read(work/"experiments"/"third.txt")
    signs = [line.split()[-1].startswith("-") for line in three.splitlines()
             if line.startswith("leading minors at 42259/50000000 ")]
    need(signs==[True,False] and "288389/74741666807808000" in three,
         "three counter separation")
    print("Information: C integers, 48 probes, rotations, primal and dual, sectors and third counter OK")


def orientations():
    """Cross-check source tables, sector calibration, exact thresholds and error boxes."""
    import ast
    from fractions import Fraction as Q
    base = PHASES/"phase-010-oriented-calibration"
    def literal(name,key):
        tree = ast.parse(read(base/"checks"/(name+".py")))
        found = [ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign)
                 and isinstance(n.targets[0],ast.Name) and n.targets[0].id == key]
        need(len(found)==1, key)
        return found[0]
    prior = read(PHASES/"phase-009-information-disturbance"/"experiments"/"third.txt")
    old = [list(map(int,re.findall(r"-?\d+",r)))[1:]
           for r in prior.splitlines() if re.match(r"^[01]{3} ",r)]
    data = read(base/"experiments"/"separate.txt")
    tables = []
    for block in data.split("\nscale ")[1:]:
        lines = block.splitlines()
        scale = int(lines[0].split()[0])
        rows = [list(map(int,line.split()[1:])) for line in lines[1:9]]
        need([line[:3] for line in lines[1:9]]==[format(k,"03b") for k in range(7,-1,-1)],
             "counter ordering")
        need(all(len(z)==9 and z[3]==z[1]+z[4] for z in rows),"positive x")
        for col in range(9):
            need(sum(z[col] for z in rows)==(scale if col<4 else 0),"normalization")
        tables.append([scale,rows])
    need(len(tables)==2 and literal("recover","TABLES")==tables and
         literal("precision","TABLE")==tables[1],"oriented calibration inputs")
    need(len(old)==8 and all([4*x for x in z[:3]+z[4:7]+[z[4]]+z[7:]]==u
         for z,u in zip(tables[0][1],old)) and tables[0][0]==2048,"ID21 witness")
    need("gap times 10^15 15688859426777 15688859426779" in data,"selected gap")
    output = read(base/"experiments"/"recover.txt")
    need(output.count("above threshold True")==4 and output.count("above threshold False")==4 and
         "2025/1048576" in output and "PASS." in output, "recovery")
    for sign,pred in ((1,Q(739,4096)),(-1,Q(559,4096))):
        mass,rows = tables[1]
        need(sum(Q(2*z[1]+z[5 if sign==1 else 7],2*mass) for z in rows[:2])==pred and
             ("visibility 1/2 p_y(11*) "+str(pred)) in output,"finite orientation")
    results = read(base/"experiments"/"precision.txt")
    need("radius 1/100000 plus certified minus certified" in results and
         "radius 3/100000 plus certified minus minors" in results and
         "230554965883" in results and "floor 2/125" in results and
         results.endswith("PASS\n"),"error boxes")
    print("Phase 010: ID21, both probability tables, base rank, Gram, visibility and error boxes OK")


def aperture():
    from fractions import Fraction as Q
    base = PHASES/"phase-011-temporal-aperture"
    cell = read(base/"experiments"/"cell.txt")
    def interval(label):
        m = re.search(r"^"+label+r" \[([0-9.]+), ([0-9.]+)\]$",cell,re.M)
        need(m,label)
        lo,hi = Q(m[1]),Q(m[2])
        need(0<lo<=hi<1 and hi-lo<=Q(2,10**16),label)
        return lo,hi
    fixed = interval("fixed excess")
    uniform = interval("uniform excess")
    gap = interval("fixed minus uniform excess")
    need(fixed[0]-uniform[1]<=gap[0]<=gap[1]<=fixed[1]-uniform[0] and
         Q(389,10000)<gap[0] and gap[1]<Q(395,10000) and gap[0]>2*Q(14,1000),
         "capture contrast")
    for label in ("fixed", "uniform"):
        a,b=interval(label+" off")
        c,d=interval(label+" excess")
        e,f=interval(label+" on")
        need(a+c<=f and b+d>=e,label+" on/off")
        if label=="fixed":
            need(e<=Q(2,5)<=f,"matched mode")
    out = read(base/"experiments"/"resolution.txt")
    ratio=(1-9*Q(1,1512))/(1-Q(1,1512))
    need("upper bound "+str(Q(4,9)*ratio)+" ratio "+str(ratio) in out
         and "third variance in cell units: 9/16" in out and ratio<1,"erasure price")
    tv = [Q(line.split()[-1]) for line in out.splitlines() if line.startswith("Gaussian")]
    need(len(tv)==5 and all(a>b>0 for a,b in zip(tv,tv[1:])) and
         Q(122,1000)<tv[2]<Q(123,1000) and out.endswith("PASS\n"),"folded response")
    print("Phase 011: calibration classes, Gaussian screens, common cell and contrast receipts OK")


def joint():
    """Bind the two representations of C and J, and the finite decoder inputs."""
    import ast
    from decimal import Decimal as D
    w = PHASES/"phase-012-joint-register"
    def literal(prog, key):
        body = ast.parse(read(w/"checks"/(prog+".py"))).body
        found = [ast.literal_eval(row.value) for row in body if isinstance(row, ast.Assign)
                 and isinstance(row.targets[0], ast.Name) and row.targets[0].id == key]
        need(len(found) == 1, key)
        return found[0]
    def lines(name, head):
        return [t for t in read(w/"experiments"/(name+".txt")).splitlines()
                if t.startswith(head)]
    def boxes(line):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?[\d.]+), (-?[\d.]+)\]", line)]
    def match(box, value, eps="1e-12"):
        need(box[0] <= box[1] and max(abs(v-D(value)) for v in box) < D(eps),
             ("joint input disagreement", box, value))
    ref = literal("../../phase-009-information-disturbance/checks/plane", "PAIR")
    need(ref == literal("visibility","PAIR") ==
         [[list(t) for t in g] for g in literal("direct","PAIR")], "joint C coefficients")
    trial = literal("witness","SELECTED")
    need(trial == [list(g) for g in literal("direct","SELECTED")] ==
         ast.literal_eval(lines("search","selected ")[-1][9:]), "joint J coefficients")
    need(list(map(len,trial)) == [32,32], "J dimension")
    for pair, val in zip(boxes(lines("target","row 0 ")[0]), sum(literal("event","rows"),[])):
        match(pair,val)
    need(len(boxes(lines("target","row 0 ")[0]))==4, "rotor inputs")
    words = lines("witness","word ")
    inv = lines("witness","inverse ")
    need([t.split()[1] for t in words] == ["11","10","01","00"] and len(inv)==4, "words")
    for i in range(4):
        row = boxes(words[i])
        match(row[0],literal("event","weights")[i])
        match(row[2],literal("event","dy")[i])
        for j in range(3):
            match(boxes(inv[i])[j],literal("event","inverse")[i][j])
    c = lines("visibility","sign ")
    need(len(c)==5 and boxes(c[-1])[0][0]>D("0.66680153702458455"), "Rim feasibility")
    actual = lines("direct","sign ")
    need(len(actual)==8, "direct replays")
    bounds = [lines("witness","sign ")[0], c[0], c[-2], c[-1]]
    for row, diag in zip(bounds*2,actual):
        for pair,value in zip(boxes(row),diag.split()[1:4:2]):
            match(pair,value,"1e-10")
    need(boxes(bounds[0])[1][0] > D("0.11555427286562727")
         and boxes(lines("witness","drive RMS upper ")[0])[0][1] < D("1.963")
         and lines("outer","PASS global 0.1325 real 0.09"), "joint bracket")
    test = read(w/"ELECTRON-TEST.md")
    cuts = lines("event","binary cutoffs ")[0].split()[6:10]
    need("| Cutoff | " + " | ".join(cuts) + " |" in test, "20-bit cutoffs")
    for t in lines("event","label "):
        need(format(D(t.split()[-1]), ".8f") in test, "event table")
    print("Phase 012: C, J, rotor inputs, 4 inverse rows, 8 independent tests, bounds and cutoffs OK")


def charged():
    """Link pulse discovery, the interval proof, independent quadrature and the protocol."""
    import ast
    from decimal import Decimal as D
    w = PHASES/"phase-013-charged-record"
    def literals(name):
        ans = {}
        for a in ast.parse(read(w/"checks"/(name+".py"))).body:
            if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name):
                try:
                    ans[a.targets[0].id] = ast.literal_eval(a.value)
                except (ValueError,TypeError):
                    continue
        return ans
    def lines(name,head):
        return [s for s in read(w/"experiments"/(name+".txt")).splitlines() if s.startswith(head)]
    def boxes(t):
        return [(D(a), D(b)) for a,b in re.findall(r"\[(-?[\d.]+), (-?[\d.]+)\]", t)]
    a,b = literals("mixed"),literals("temporal")
    seed = ast.literal_eval(lines("screen","final (3, 2) ")[0].split(") ")[1])
    need(literals("extend")["start"]==seed, "screen to extension")
    ext = [ast.literal_eval(s.split(") ")[1]) for s in lines("extend","final (3, 2) ")]
    need(len(ext)==5,"three-level search path")
    results = lines("temporal","third ")
    need(len(results)==6,"time controls")
    for i,(name,t,idx) in enumerate((("PULSES","THIRD",3),("REFLECTED","SECOND_T",2),("MIXED","MIXED_T",4))):
        need(a[name] == [list(row) for row in b[name]] and
             all(len(row)==21 for row in a[name]) and
             sum(a[name],[])+[a[t]] == ext[idx][:-1] and a[t]==b[t],name)
        for s in results[i::3]:
            need(int(s.split()[1])==a[t] and (D(s.split()[-1])>2)==(i==0), "power diagnostic")
    jt=PHASES/"phase-012-joint-register"/"experiments"/"target.txt"
    for key,head in (("GINT","aperture Gram "),("RINT","row 0 ")):
        bounds=boxes(next(s for s in read(jt).splitlines() if s.startswith(head)))
        need(bounds==[(D(x)/10**16,D(x+1)/10**16) for x in a[key]],key)
    need(len(lines("mixed","word "))==8 and len(lines("mixed","dual "))==4,"charged rows")
    for j,tag in enumerate(("REFLECTED","MIXED")):
        exact=boxes(lines("mixed","radii ")[j])
        for s in lines("temporal","radii ")[1+j::3]:
            for k,f in enumerate(s.split()[1:]):
                need(abs(D(f)-exact[k][0])<D("1e-9"),tag)
    need(boxes(lines("mixed","cells 16 ")[-1])[-1][1]<D("1.999"),"drive ceiling")
    need(boxes(lines("mixed","radii ")[-1])[0][0]>D(".13390104")
         and boxes(lines("mixed","endpoint loads")[0])[-1][1]<D(".996")
         and boxes(lines("mixed","spatial switch ")[0])[-1][0]>D(".53762")
         and boxes(lines("mixed","temporal capacity ")[0])[-1][1]<D(".96772"),"frontiers")
    need(boxes(lines("mixed","off floor ")[0])[0][0]>D(".378143")
         and boxes(lines("mixed","aperture vector ")[0])[-1][0]>D(".286365"),"off tests")
    doc=read(w/"SOURCE-OFF.md")
    line=lines("mixed","event cutoffs ")[-1].split()
    for i in range(4):
        need("| "+line[2+i]+" | "+line[7+i]+" |" in doc,"charged cutoffs")
    for tag in ("plus full","minus full","off full"):
        for low,high in boxes(lines("mixed",tag)[-1])[-2:]:
            need(format(low,".8f")==format(high,".8f") and format(low,".8f")[1:] in doc,tag)
    print("Phase 013: 3 pulse triples, 6 time grids, target inputs, loaded faces and digital tests OK")


def background():
    """Cross-check parents, signals, orientations, capacities and off-control thresholds."""
    import ast
    from decimal import Decimal as D
    p = PHASES/"phase-014-background-floor"
    old = PHASES/"phase-013-charged-record"
    def data(folder,name):
        out = {}
        for a in ast.parse(read(folder/"checks"/(name+".py"))).body:
            if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name):
                try:
                    out[a.targets[0].id] = ast.literal_eval(a.value)
                except (ValueError,TypeError):
                    continue
        return out
    def lines(name,head,folder=p):
        return [s for s in read(folder/"experiments"/(name+".txt")).splitlines()
                if s.startswith(head)]
    def boxes(t):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?[\d.]+), (-?[\d.]+)\]",t)]
    src = data(old,"mixed")
    ref = data(p,"certificate")
    need(data(p,"search")["start"]==sum(src["MIXED"],[])+[src["MIXED_T"]],"MIXED seed")
    for const in ("GINT","RINT"):
        need(ref[const]==src[const],const)
    trial = lines("search","final (3, 2) ")
    need(len(trial)==3 and ast.literal_eval(trial[-1].split(") ")[1])==
         sum(ref["TABLE"],[])+[ref["TAU"]],"pulse discovery")
    for name in ("direct","rotation"):
        inp = data(p,name)
        need(ref["TABLE"]==list(map(list,inp["TABLE"])) and ref["TAU"]==inp["TAU"]==491479,name)
    prev = data(p,"fixed")["RAW"]
    for key,w in zip(prev,("111","110","101","100","001")):
        for k,(a,b) in zip(key,boxes(lines("mixed","word "+w,old)[-1])):
            if k:
                need((a,b)==(D(k)/10**19,D(k+1)/10**19),"fixed parent "+w)
            else:
                need(a<=0<=b and b-a<D("1e-17"),"even contrast")
    off = lines("direct","off 000")
    need(len(off)==2,"two time orders")
    for i in range(8):
        word = format(i,"03b")
        exact = boxes(lines("certificate","word "+word)[0])
        for j,s in enumerate(lines("direct",word+" w ")):
            values = list(map(D,s.split()[-4:]))+[D(off[j].split()[4+i])]
            need(len(exact)==5 and all(abs(values[k]-a)<D("1e-10")
                 for k,(a,b) in zip([0,1,3,2,4],exact)),"off/Pauli "+word)
    def cert(head):
        return boxes(lines("certificate",head)[0])
    b0,b1 = boxes(lines("fixed","exact-law minimum")[0])[0]
    a0,a1 = cert("full minimum")[0]
    need(b0-a1>D(".0086318") and a1<D(".369512") and a0>D(".3695117"),"fixed gap")
    need(all(abs(D(s.split()[-1])-a0)<D("1e-10")
             for s in lines("direct","off report")),"angle integral")
    need(cert("cells 56")[1][1]<D("1.999633") and cert("B supply")[0][0]>1
         and cert("A average")[0][1]<D(".011464"),"pulse constraints")
    need(boxes(lines("rotation","box ")[0])[-1][-1]<D(".0444")
         and all(boxes(s)[-1][0]>1 for s in lines("rotation","alpha ")),"readout rotations")
    memo = read(p/"RECEIVER.md")
    prev = boxes(lines("fixed","achieved F C G")[0])
    for arr in (prev+[boxes(lines("fixed","mandatory A")[0])[0]],cert("A average")[1:]+cert("A average")[:1]):
        for a,b in arr:
            m,n = (int(t*(2**20)+D("0.5")) for t in (a,b))
            need(m==n and str(m) in memo,"report cutoff")
    print("Phase 014: calibrated optima, discovery, full word laws, rotations and off thresholds OK")


def spatial():
    """Tie the continuum calculation to BR2, the unrestricted sweep and both event tests."""
    import ast
    from decimal import Decimal as D
    root=PHASES/"phase-015-spatial-scores"
    out=root/"experiments"
    src=read(PHASES/"phase-014-background-floor"/"experiments"/"certificate.txt")
    def const(filename,what):
        for a in ast.parse(read(root/"checks"/filename)).body:
            if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and a.targets[0].id==what:
                return ast.literal_eval(a.value)
        raise ValueError(what)
    def lines(log,head):
        return [s for s in log.splitlines() if s.startswith(head)]
    def boxes(line):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?[\d.]+), (-?[\d.]+)\]",line)]
    tab=const("spatial.py","RAW")
    need(tab==const("direct.py","CENTRAL") and len(tab)==5,"spatial input agreement")
    for row,word in zip(tab,("111","110","101","100","001")):
        bounds=boxes(lines(src,"word "+word)[0])
        need(len(bounds)==len(row)==5,word)
        for j,(k,(a,b)) in enumerate(zip(row,bounds)):
            if k:
                need(a==D(k)/10**19 and b==D(k+1)/10**19,"BR2 "+word)
            else:
                need(j==3 and a<=0<=b and b-a<D("1e-17"),"symmetry")
    exact,other=(read(out/(name+".txt")) for name in ("spatial","direct"))
    def val(label):
        return boxes(lines(exact,label)[0])
    def close(t,y):
        return y[0]-D("1e-11")<=D(t)<=y[1]+D("1e-11")
    prob=boxes(lines(read(PHASES/"phase-012-joint-register"/"experiments"/"target.txt"),
                     "centre nonfailure mass")[0])[0]
    need(prob==(D(".4478144847856633"),D(".4478144847856634")),"spatial centre control")
    cuts=val("yield thresholds")
    coeff=[boxes(s) for s in lines(exact,"dual slope")]
    need(len(coeff)==len(cuts)==3 and cuts[2][0]>D(".75252583"),"spatial branches")
    for sweep in (lines(other,"32 "),lines(other,"72 "),lines(other,"dual ")[-3:]):
        need(len(sweep)==3,"sweep")
        for row,x,(a,b),prev in zip(sweep,cuts,coeff,[(D(0),D(0))]+cuts):
            nums=row.split()[1:]
            need(len(nums)==4 and all(close(t,y) for t,y in zip(nums,[prev,x,b,a])),row)
    need(close(lines(other,"single recession")[0].split()[-1],val("one-score transition")[1]),
         "total-only endpoint")
    curve=[boxes(s) for s in lines(exact,"at q ")]
    loads=[boxes(s) for s in lines(exact,"loads F A B C G")]
    checks=other.split("q  primal  pair  single   loads F A B C G\n")[1].splitlines()[1:7]
    need(len(checks)==6 and len(curve)==len(loads)==7,"spatial comparison count")
    for row,i in zip(checks,(0,2,3,4,5,6)):
        q,price,single,gap=curve[i]
        need(gap[0]>0 and len(row.split())==9 and
             all(close(t,y) for t,y in zip(row.split(),[q,price,price,single]+loads[i])),row)
    for name in ("optimal","rival","active cap"):
        pairs=ast.literal_eval(lines(exact,name+" counts ")[0].split("counts ")[1])
        memo=read(root/("CERTIFICATE.md" if name=="active cap" else "ELECTRON.md"))
        for pair in pairs:
            needle="| %d | %d |"%pair if name=="active cap" else str(pair)
            need(needle in memo,"spatial event "+needle)
    html=read(out/"frontier.html")
    params=re.search(r"const end=([\d.]+), first=([\d.]+), second=([\d.]+), single=([\d.]+)",html)
    need(params and all(close(n,b) for n,b in zip(params.groups(),
         [cuts[2],cuts[0],cuts[1],val("one-score transition")[0]])),"display cuts")
    for index,name in enumerate(("slopes","offsets")):
        values=re.search(name+r"=\[([^\]]+)\]",html).group(1).split(",")
        need(len(values)==3 and all(close(t,x[index]) for t,x in zip(values,coeff)),name)
    print("Phase 015: BR2 inputs, spatial frontiers, 6 cross-checks, event tables and display OK")


def matched():
    """Validate BR2 inputs, independent comparison, thresholds and visual summary."""
    import ast
    import json
    from decimal import Decimal as D
    prev=PHASES/"phase-015-spatial-scores"
    root=PHASES/"phase-016-matched-encodings"
    out=root/"experiments"
    doc=read(root/"DIGITAL.md")
    def const(folder,script,name):
        for x in ast.parse(read(folder/"checks"/script)).body:
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id==name:
                return ast.literal_eval(x.value)
        raise ValueError(name)
    need(const(prev,"spatial.py","RAW")==const(root,"matched.py","RAW")==
         const(root,"azimuth.py","RAW"),"matched BR2 table")
    def boxes(line):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?[\d.]+), (-?[\d.]+)\]",line)]
    def close(x,b,tol="1e-11"):
        return b[0]-D(tol)<=D(str(x))<=b[1]+D(tol)
    old=read(prev/"experiments"/"spatial.txt").splitlines()
    scores=[boxes(s) for s in old if s.startswith("score ")]
    alt=const(root,"azimuth.py","L")
    need(len(scores)==len(alt)==5 and all(len(x)==len(y)==3 and
         all(close(k,b,"1e-15") for k,b in zip(x,y)) for x,y in zip(alt,scores)),"dual vectors")
    lines=read(out/"matched.txt").splitlines()
    direct=read(out/"azimuth.txt").splitlines()
    def which(prefix,src=lines):
        vals=[s for s in src if s.startswith(prefix)]
        need(len(vals)==1,prefix)
        return vals[0]
    def val(prefix):
        return boxes(which(prefix))
    _,k,ceil=val("energy extra")
    need(k[1]<D("39.256")<ceil[0] and lines[-1]=="PASS","common energy")
    need([s.split()[-4:] for s in lines if s.startswith("partial cuts ")]==
         [list("1111"),list("1000"),list("0000")],"latitude kernels")
    gap,endpoint=val("compact gaps")
    x,early,late,high=val("crossing")
    need(gap[0]>0 and endpoint[0]>0 and early[0]>0>late[1] and high[1]<0 and
         D(".5077006307651")<x[0]<=x[1]<D(".5077006307655"),"cost crossing")
    a,b=which("dual 4096 ",direct).split()[-2:]
    need(close(a,gap,"1.4e-10") and close(b,high,"1e-12") and
         close(which("root 4096 ",direct).split()[-1],x,"6e-9"),"azimuth comparison")
    html=read(out/"crossing.html")
    labels=json.loads(re.search(r"const records=(.*?);",html)[1],parse_float=D)
    need(len(labels)==2 and close(re.search(r"const cross=([\d.]+)",html)[1],x),"display")
    for data,name in zip(labels,("base","compact")):
        u,v,last,p,q,r=data
        def cost(t):
            return p*min(t,u)+q*max(0,min(t,v)-u)+r*max(0,t-v)
        cuts=val(name+" t breaks")
        need(all(close(z,b) for z,b in zip(data[:3],cuts)) and
             close(cost(D(".44")),val(name+" price")[0]) and close(cost(last),cuts[4])
             and abs(q*u-p*u-D(".0135143323112558"))<D("1e-11")
             and abs(r*last-cost(last)-D(".01935655678183"))<D("1e-11"),"curve "+name)
    sequences=[]
    for name in ("plus","minus"):
        price,mask=which("sectors "+name,direct).split()[-2:]
        need(close(price,val(name+" price")[0]) and
             abs(D(mask)-D(".2556774664" if name=="plus" else ".2433754758"))<D("3e-10"),
             "sector quadrature")
        for key in ("cap counts","counts"):
            seq=list(map(int,which(name+" "+key).split()[-4:]))
            need(len(seq)==4,"digital loads")
            sequences.append(seq)
    for word,seq in zip(("110","101 or 011","100 or 010","001"),zip(*sequences)):
        need("| "+word+" | "+" | ".join(map(str,seq))+" |" in doc,"event row "+word)
    a,b,c,d=sequences
    need(all(0<=h<=w<=2**20 for pair in ((a,b),(c,d)) for h,w in zip(*pair)) and
         [m-n for m,n in zip(b,d)]==[36942,-57741,1903,49523],"off contrast")
    need(val("sector gaps")[0][0]>D(".00123") and val("sector gaps")[1][1]<D("-.0235"),
         "opposite signs")
    print("Phase 016: effects, moment cuts, crossing, two quadratures, thresholds and curves OK")


def asymmetric():
    """Bind the separate-word LP and the finite discrimination counts to BR2."""
    import ast
    from decimal import Decimal as D
    root=PHASES/"phase-017-asymmetric-records"
    out=root/"experiments"
    def constant(path,name):
        for x in ast.walk(ast.parse(read(path))):
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id==name:
                return ast.literal_eval(x.value)
        raise ValueError(name)
    raw=constant(PHASES/"phase-015-spatial-scores/checks/spatial.py","RAW")
    for f in ("calibrated","independent","rays"):
        need(constant(root/"checks"/(f+".py"),"RAW")==raw,"BR2 rows "+f)
    src=root/"checks/calibrated.py"
    jt=read(PHASES/"phase-012-joint-register/experiments/target.txt")
    for key in ("gram","central"):
        for n in constant(src,key):
            need(f"[{D(n).scaleb(-16):.16f}, {D(n+1).scaleb(-16):.16f}]" in jt,"JT4 "+key)
    need(constant(src,"gram")==constant(root/"checks/independent.py","gram"),"LP gram")
    need("A average [0.0114633409995250023, 0.0114633409995370761]" in
         read(PHASES/"phase-014-background-floor/experiments/certificate.txt") and
         "R(114633409995250023*10**101,114633409995370761*10**101)" in read(src),"rotor load")
    cal=read(out/"calibrated.txt").splitlines()
    lp=read(out/"independent.txt").splitlines()
    def line(lines,key):
        z=[s for s in lines if s.startswith(key+" ")]
        need(len(z)==1,key)
        return z[0][len(key)+1:]
    def cells(key):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",line(cal,key))]
    def compare(bounds,values):
        need(len(bounds)==len(values)>0 and all(a-D("1e-13")<=D(x)<=b+D("1e-13")
             for (a,b),x in zip(bounds,values)),"separate word LP")
    bounds=cells("AP masses")
    need(bounds[5][1]<D("0.6")<bounds[6][0],"asymmetric endpoint")
    for name,indices in (("paired",(0,2,5)),("reflected",(1,4,6))):
        compare([bounds[i] for i in indices],[s.split()[-3] for s in lp if s.startswith("AP "+name+" right")])
    for name in ("AP trial","AP peak"):
        compare(cells(name+" prices"),line(lp,name+" t costs gap").split()[1:])
    compare(cells("JT4 mass mean")[:1]+cells("AT skew cost")+cells("AT mirror cost")+cells("AT gap"),
            line(lp,"AT4 t costs gap").split())
    a,b=cells("rotor gap")[0]
    need(D("0.00009938729")<a<=b<D("0.00010242460"),"rotor gap")
    for tag in ("AP","AT skew","AT mirror"):
        doc=read(root/("CERTIFICATE.md" if tag=="AP" else "TEMPORAL.md"))
        lo,hi=[list(map(int,line(cal,tag+" "+s).split())) for s in ("first","total")]
        need(len(lo)==len(hi)==7 and all(0<=a<=b<=2**20 for a,b in zip(lo,hi)),"digital "+tag)
        for row in (lo,hi):
            need(all(str(n) in doc for n in row),"cutoff table "+tag)
    rays=read(out/"rays.txt").splitlines()
    menu=read(root/"MENU.md")
    kept={s.split()[1]:s.split()[-1].split(",") for s in rays if s.startswith("ray ")}
    need(len(kept)==13 and line(rays,"linear binary ternary")=="3 5 5","support inventory")
    for i,labels in kept.items():
        need("| "+i+" | "+", ".join(labels)+" |" in menu,"supports "+i)
    counts=[len(v) for k,v in kept.items() if k not in ("0145","2345")]
    need([counts.count(i) for i in (1,2,3)]==[3,4,4] and "AM5" in menu,"reduced menu")
    import json
    page=read(out/"signs.html")
    curves=json.loads(re.search(r"^const curves=(.*);$",page,re.M)[1])
    expected=[[[0,0]]+[[float(v) for v in row.split()[-3:-1]] for row in lp
             if row.startswith("AP "+k+" right")] for k in ("paired","reflected")]
    need(curves==expected,"sign comparison plot")
    print("Asymmetric records: six LP knots, temporal prices, digital cutoffs and 4+4 tests OK")


def receiver_dependence():
    """Compare independent physical conventions, hull, labels, policies and rates."""
    import ast
    from decimal import Decimal as D
    from itertools import product
    root=PHASES/"phase-018-receiver-dependence"
    def const(script,key):
        for node in ast.parse(read(root/"checks"/script)).body:
            if isinstance(node,ast.Assign) and getattr(node.targets[0],"id",None)==key:
                return ast.literal_eval(node.value)
        raise ValueError(key)
    jt=read(PHASES/"phase-012-joint-register/experiments/target.txt")
    for n in const("receiver.py","GRAM"):
        need(f"[{D(n).scaleb(-16):.16f}, {D(n+1).scaleb(-16):.16f}]" in jt,"018 Gram")
    h=const("receiver.py","H")
    ordinary=tuple(tuple(complex(a,-b)*(1j if k%2 else 1) for k,(a,b) in enumerate(row)) for row in h)
    need(ordinary==const("independent.py","GATES"),"018 phased gates")
    cert=read(root/"experiments/receiver.txt").splitlines()
    direct=read(root/"experiments/independent.txt").splitlines()
    doc=read(root/"PARITY.md")
    def values(data,key):
        matches=[l[len(key)+1:] for l in data if l.startswith(key+" ")]
        need(matches,key)
        need(len(set(matches))==1,"ambiguous "+key)
        return matches[0]
    def cells(key):
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",values(cert,key))]
    def nums(key):
        return list(map(D,values(direct,key).split()))
    def compare(a,b,key):
        need(len(a)==len(b)>0 and all(l-D("6e-11")<=v<=u+D("6e-11") for (l,u),v in zip(a,b)),key)
    compare(cells("drive m C U2 peaks")[2:3],nums("order 160 m C RMS CD2-squared")[-1:],"command")
    words="111 110 101 011 100 010 001 000".split()
    for word in words:
        compare(cells("word "+word),nums(word+" w x z y off"),"word "+word)
    for ids in ("0123","0124","0234","1234"):
        c=cells("face "+ids)
        compare(c[:4]+[min(c[4:])],nums("incident "+ids+" offset gradient gap"),"face "+ids)
    for bits in map("".join,product("01",repeat=4)):
        compare(cells("point "+bits)[:3],nums(bits+" x z y price")[:3],"parity "+bits)
    for law,alias,delta,width in (("spatial","center","0.0000066","0.008"),("temporal","rotor","0.0000312","0.038")):
        for i,side in enumerate(("even","odd")):
            tag=law+" "+str(i)
            lookup=alias+" "+side
            c=cells(tag+" price")
            compare(c[:1],nums(lookup+" t cost peak-load")[1:2],"parity price")
            compare(c[1:],nums(lookup+" loads"),"parity loads")
            ticks=values(cert,tag+" ticks").split()
            need(len(ticks)==7 and "| "+law.capitalize()+" "+side+" | "+" | ".join(ticks)+" |" in doc,"24-bit ticks")
        a,b=cells(law+" gap")[0]
        need(a<=D(delta)<=b and D(delta)==nums(alias+" odd minus even")[0],"exact gap")
        need(cells(law+" rounded gap range")[1][1]<D(width),"off range")
    # Re-evaluate HP1 and HP4 on the saved lower endpoints, independently of the generating code.
    from fractions import Fraction as F
    rows=cert
    def get(key):
        s=next(r for r in rows if r.startswith(key+' '))
        return [F(a) for a in re.findall(r'\[(-?\d+\.\d+),',s)]
    planes=[get('face '+x)[:4] for x in ['0123','0124','0234','1234']]
    points=[[1]+get('point '+f'{n:04b}')[:3] for n in range(16)]
    scores=[[sum(a*b for a,b in zip(v,p)) for v in planes] for p in points]
    for k in range(1,16):
        diff=sum((-1 if f'{i:04b}'.count('1')%2==0 else 1)*max(v[j] for j in range(4) if k & 1<<j) for i,v in enumerate(scores))/8
        need(abs(diff-(F(6,10000) if k==15 else 0))<F(1,10**17),'parity maximum '+str(k))

    for k,law,t,a in [(0,'spatial',F(11,100),F(1,10)),(1,'temporal',F(65,1000),F(4,5))]:
        targ=t*a*F(6,10000)
        words='111 110 101 011 100 010 001'.split()
        off=[get('word '+w)[4] for w in words]
        ticks=[list(map(int,next(r for r in rows if r.startswith(law+' '+side+' ticks')).split()[3:])) for side in ['0','1']]
        changes=[F(j-i,2**24) for i,j in zip(*ticks)]
        actual=sum(x*y for x,y in zip(changes,off))
        need(abs(targ-actual)<F(1,2**24),'off rounding')
        R=max(changes+[0])-min(changes+[0])
        e=[F(25,10**7),F(12,10**6)][k]
        budget=e+R/20000+F(1,2**24)
        need(2*10**8*(e/R)**2>F(192,10) and budget<[F(3,10**6),F(14,10**6)][k]<targ/2,'HP4 margin')
    print("Receiver dependence: phased gates, raw pulse and words, four faces, 16 points, 15 maxima, four policies and gaps OK")


def reconstruction():
    """Cross-check the designs against BR2 and JT4 before isolated replay."""
    import ast
    import re
    from decimal import Decimal as D
    root=PHASES/"phase-019-optimal-reconstruction"
    out=root/"experiments"
    def literal(path,name):
        for x in ast.walk(ast.parse(read(path))):
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id==name:
                return ast.literal_eval(x.value)
        raise ValueError(name)
    src=root/"checks/precision.py"
    raw=literal(src,"RAW")
    need(raw==literal(PHASES/"phase-017-asymmetric-records/checks/calibrated.py","RAW"),"BR2 precision")
    jt=read(PHASES/"phase-012-joint-register/experiments/target.txt")
    for key in ("gram","CENTRAL"):
        for n in literal(src,key):
            need(f"[{D(n).scaleb(-16):.16f}, {D(n+1).scaleb(-16):.16f}]" in jt,"JT4 frame "+key)
            need(str(n) in read(root/"checks/rotor.py"),"JT4 Haar "+key)
    need("adjacent full TV [0.1064525828232124, 0.1064526712054905]" in jt and
         "1064525828232124*10**104,1064526712054905*10**104" in read(src),"rotor TV input")
    lines=read(out/"precision.txt").splitlines()
    def line(name):
        return next(z for z in lines if z.startswith(name+" "))
    def bounds(z):
        return [(D(x),D(y)) for x,y in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",z)]
    def inside(x,a,b):
        need(D(a)<x[0]<=x[1]<D(b),f"precision range {x}")
    cs,ct,c0=bounds(line("risks"))[:3]
    inside(cs,"1136.16417","1136.16418")
    inside(ct,"1345.53816","1345.53817")
    inside(c0,"1235.53","1235.54")
    rotor=read(out/"rotor.txt").splitlines()
    lo,hi=bounds([z for z in rotor if z.startswith("coefficient lower, upper")][-1])
    inside((lo[0],hi[1]),"2133.29743058","2133.29743065")
    need(1-ct[1]/lo[0]>D(".3692") and 1599.75/(1+480*1599.75/5000000)>1386,"rotor improvement")
    inside(bounds(line("rotor grouped"))[2],"1654.90938","1654.90939")
    cf,cl,cm,ci=[bounds(line("active "+k))[2] for k in ("floor","low","middle","isotropic")]
    need(cf[0]>cl[1]>cl[0]>cm[1]>cm[0]>ci[1],"active spatial prices")
    knot=[bounds(z) for z in lines if z.startswith("latitude knot ")]
    need(len(knot)==2 and knot[0][-2][1]<knot[0][-1][0]<knot[1][-1][0]<D(".32"),"latitude switches")
    free,high=bounds(line("sign temporal free"))
    pct,c90=bounds(line("sign temporal 90"))
    need(bounds(line("sign rotor diluted"))[0][1]<free[0]<free[1]<pct[0]<pct[1]<high[0]
         and ct[1]<c90[0]<c90[1]<lo[0],"discrimination versus risk")
    # Re-evaluate grouped events directly from individual word probabilities.
    rows=[]
    for i,w in enumerate(raw):
        for sign in ((1,-1) if i in (2,3) else (1,)):
            rows.append([x*1e-19*(sign if j==3 else 1) for j,x in enumerate(w)])
    spec=read(root/"TEST.md")
    for index,(name,q,pred) in enumerate((
        ("spatial",(-.69134932,-.14844565,-.70710678),(.24110054,.20671395,.21071572,.41451599)),
        ("temporal",(0,0,1),(.23812671,.20968778,.18472870,.36945741)))):
        cut,top=[list(map(int,line(name+" "+s).split()[2:])) for s in ("event","total")]
        need(len(cut)==len(top)==7,"threshold count")
        for j,(l,h) in enumerate(zip(cut,top)):
            word=f"{(7,6,5,3,4,2,1)[j]:03b}"
            entry=next(z for z in spec.splitlines() if z.startswith("| "+word+" |"))
            need(0<=l<=h<=2**24 and entry.split("|")[index+2].strip()==str((l,h)),"integer table "+word)
        for s in (1,-1,0):
            prob=[w[0]+s*sum(x*y for x,y in zip(w[1:4],q)) if s else w[4] for w in rows]
            for trial,ref in ((cut,pred[{1:0,-1:1,0:2}[s]]),(top,.447814485 if s else pred[3])):
                need(abs(sum(a*b for a,b in zip(trial,prob))/2**24-ref)<4e-8,"rounded "+name)
    need(lines[-1]==rotor[-1]=="PASS","optimum output")
    print("Reconstruction: BR2 and JT4 inputs, minimax bounds, budgets, tradeoff and 28 event cutoffs OK")


def marginal_design():
    """Trace the exposure and receiver data and test the two distinct calibrations."""
    import ast
    from decimal import Decimal as D
    import re
    import math
    root=PHASES/"phase-020-fixed-marginals"
    checkdir=root/"checks"
    exp=root/"experiments"
    def literal(path,key):
        for x in ast.walk(ast.parse(read(path))):
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name) and x.targets[0].id==key:
                return ast.literal_eval(x.value)
        raise ValueError(key)
    def row(lines,key,n=0):
        raw=[z for z in lines if z.startswith(key+" ")][n]
        return [(D(a),D(b)) for a,b in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",raw)]
    def inside(x,a,b):
        need(D(a)<x[0]<=x[1]<D(b),"marginal bound "+str(x))
    ref=PHASES/"phase-019-optimal-reconstruction/checks/precision.py"
    src=checkdir/"coupling.py"
    gram=literal(src,"GRAM")
    central=literal(src,"CENTRAL")
    need(gram==literal(ref,"gram") and central==literal(ref,"CENTRAL"),"JT4 joint data")
    need(all(str(n) in read(checkdir/"conditional.py") for n in gram),"conditional Gram")
    need(literal(checkdir/"spatial_control.py","RAW")==literal(ref,"RAW"),"BR2 spatial data")
    need("nw=512" in read(src) and "n=256" in read(src) and "range(2,63)" in read(src),"Fejer degree")
    witness,dual,spatial=[read(exp/(f+".txt")).splitlines() for f in
                          ("coupling","conditional","spatial_control")]
    need(witness[-1]==dual[-1]=="PASS","joint output")
    R,delta=row(witness,"cover visits")
    inside(R,D(4)/9,4)
    inside(delta,"-.1",".1")
    old,new,diff=row(witness,"joint event")
    # Independent closed-form central effect check, using JT4 midpoints.
    a,c,b,d=[(n+.5)*1e-16 for n in central]
    q=(a*a+c*c+b*b+d*d)/2
    x=a*b+c*d
    z=(a*a+c*c-b*b-d*d)/2
    event=.4*(q/72+(x+z)/16)/math.pi
    for pair,x0 in zip((old,new,diff),(.4*q,.4*q+event,event)):
        inside(pair,str(x0-2e-11),str(x0+2e-11))
    need(diff[0]>D(".00533308") and 4*math.exp(-14.4)<2.3e-6,"event rejection")
    start,finish=row(witness,"correct old")
    need(start[1]<finish[0] and finish[1]<D(".5071298"),"marginal sign gain")
    inside(row(witness,"tH tZ")[-1],".36945",".369692")
    lo,hi=row(witness,"witness lower")
    inside((lo[0],hi[1]),"2104.62995","2104.63003")
    el=row(dual,"A, j, sqrt")[-1]
    eh=row(dual,"energy design global")[-1]
    inside((el[0],eh[1]),"1861.84829650","1861.84830084")
    inside(row(dual,"H and tZ")[-1],".36945",".369924")
    both=row(dual,"additional variance")[-1][0]
    need(both-eh[1]>D("47.69737") and both>D("1909.54567"),"joint converse")
    need(D(".013438")<1-hi[1]/D("2133.29743058")<1-both/D("2133.29743065")<D(".10489"),
         "joint bracket")
    t,floor=row(spatial,"t and spatial")
    inside(floor,".41451599",".414516")
    inside(row(spatial,"coefficient optimum")[0],"1136.16417","1136.16418")
    for i in range(2):
        h,price,contrast=row(spatial,"H price event",i)
        inside(price,".4145",".416")
        ideal=t[0]*D(".133")*(D(1)/3 if i==0 else D(2).sqrt()/4)
        inside(contrast,ideal-D("1e-14"),ideal+D("1e-14"))
    print("Marginal designs: inputs, positivity, contrast and sign, two prices, risk bounds and spatial controls OK")


def finite_probes():
    """Trace the finite calibration certificate back to JT4, RC3 and MX6."""
    import ast
    import re
    from decimal import Decimal as D
    p = PHASES / "phase-021-finite-probes"
    def lines(path):
        return read(PHASES / path).splitlines()
    def pairs(s):
        r = [(D(a), D(b)) for a,b in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",s)]
        need(r and all(a <= b for a,b in r), "probe bounds: " + s)
        return r
    def get(rows, key):
        values = [s for s in rows if s.startswith(key+" ")]
        need(len(values)==1, "probe receipt " + key)
        return pairs(values[0])
    def inside(u, a,b):
        need(D(a)<u[0]<=u[1]<D(b), "probe interval "+str(u))
    prior = lines("phase-019-optimal-reconstruction/experiments/rotor.txt")
    i = prior.index("selected rational parameter -141705 / 1000000")
    need(prior[i+2].startswith("pooled xx,xz,zz,yy "), "probe support")
    src = ast.parse(read(p/"checks/probes.py"))
    raw = [ast.literal_eval(n.value) for n in ast.walk(src) if isinstance(n,ast.Assign)
           and isinstance(n.targets[0],ast.Name) and n.targets[0].id=="row"]
    need(len(raw)==1 and [D(n)/10**11 for n in raw[0]]==[b for a,b in pairs(prior[i+2])],
         "probe upper endpoints including signed cross term")
    need(pairs(prior[i+3])[-1][1]==D(".00000229523"), "probe tail")
    inside([pairs(s) for s in prior if s.startswith("coefficient lower, upper")][-1][1],
           "2133.29743058","2133.29743065")
    jt = lines("phase-012-joint-register/experiments/target.txt")
    a,b,c,d = get(jt,"row 0")
    for el,lo,hi in [(a,".948",".949"),(b,".058",".059"),(c,".184",".185"),(d,"-.268","-.267")]:
        inside(el,lo,hi)
    temporal = lines(p/"experiments/probes.txt")
    for j in ("-1","0","1"):
        mass,err,rms = get(temporal,"mode "+j+" norm squared,")
        center = j=="0"
        inside(mass,"9" if center else "561.3","9.40" if center else "562")
        inside(err,0,".130" if center else "1.033")
        inside(rms,0,"420.215" if center else "6702.501")
        for value in get(temporal,"success bounds "+j):
            inside(value,".08511" if center else ".001425",".08512" if center else ".001426")
    floor = get(temporal,"lock, one row, coefficient floor")[-1]
    ceiling = get(temporal,"gain ceiling, target floor")[0]
    inside(floor,"2116.85311","2116.85312")
    inside(ceiling,".00770840",".00770841")
    need(ceiling[0]<=1-floor[0]/D("2133.29743065")<=ceiling[1],"gain formula")
    leak,rej,acc = get(temporal,"passed leakage norm, false reject, false accept")
    inside(leak,0,"1e-10")
    inside(rej,0,".00086")
    inside(acc,0,".000019445")
    need("total incidents "+str(7*6*10**26+4*4*10**24) in temporal,"probe incident accounting")
    inside(get(temporal,"ideal serial years")[0],"1.335e10","1.337e10")
    t = get(lines("phase-020-fixed-marginals/experiments/spatial_control.txt"),"t and spatial floor")[0]
    inside(t,".447814",".447815")
    spatial = lines(p/"experiments/spatial_probe.txt")
    for key,limit in [("relative gain ceiling [",".00925"),
                      ("relative gain ceiling without",".00988"),("false acceptance ideal",".00726"),
                      ("false rejection with",".00250"),("false rejection from",".00807"),
                      ("false acceptance with",".00349")]:
        values = [s for s in spatial if s.startswith(key)]
        need(len(values)==1 and pairs(values[0])[0][1]<D(limit),"probe spatial limit "+key)
    inside(get(spatial,"rotated relative gain")[0],".01027",".01028")
    for n in ("730000","400000"):
        need(get(spatial,"affinity after "+n)[0][0]>D(".2"),"probe affinity")
    print("Finite probes: normalized inputs, signed rotor bound, calibration costs and spatial sensitivity OK")


def positive_kernels():
    """Reconstruct digital reporting and check displacement and source constraints."""
    import ast
    from decimal import Decimal as D
    from fractions import Fraction
    p = PHASES/"phase-022-positive-kernels"
    def literal(path,key):
        for n in ast.walk(ast.parse(read(path))):
            if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id==key:
                return ast.literal_eval(n.value)
        raise ValueError(key)
    old = PHASES/"phase-019-optimal-reconstruction/checks/precision.py"
    new = p/"checks/cells.py"
    raw = literal(new,"RAW")
    for name in ("RAW","gram"):
        need(literal(old,name)==literal(new,name),"kernel input "+name)
    rec = read(p/"experiments/cells.txt").splitlines()
    shift = read(p/"experiments/displacement.txt").splitlines()
    def line(lines,prefix):
        hits=[s[len(prefix)+1:] for s in lines if s.startswith(prefix+" ")]
        need(len(hits)==1,"kernel receipt "+prefix)
        return hits[0]
    def pair(lines,prefix,index=0):
        a,b=re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",line(lines,prefix))[index]
        need(D(a)<=D(b),"kernel interval order")
        return D(a),D(b)
    def inside(u,a,b):
        need(D(a)<u[0]<=u[1]<D(b),"kernel bound "+str(u))
    lo,hi=pair(shift,"product before loss in hbar")
    x=3-2*D(2).sqrt()
    need(lo<=x<=hi,"Hermite product")
    lo,hi=pair(shift,"product after loss in hbar")
    need(lo<=x*5/4<=hi,"Hermite erasure")
    need(pair(shift,"single-mode Gaussian floor in hbar")==(D("1.25"),D("1.25")),"Gaussian floor")
    inside(pair(shift,"finite non-Gaussian lower"),"1.32519","1.32520")
    inside(pair(shift,"finite Gaussian upper"),".74340",".74341")
    l,h=pair(shift,"gap after allowances")
    need(l<D("1.03")<h and h-l>D(".14"),"displacement decision")
    need(pair(shift,"error upper")[1]<D(".0074") and line(shift,"incident count")=="960000",
         "finite trials")
    need("orthogonality and score diagnostic PASS" in shift,"unitary diagnostic")
    base=2**24
    for key,sy,limit,c0,c1 in (("time",[2,-1,-1],".370","1345.53","1345.54"),
                               ("space",[1,-1,-1,1],".42","1136.16","1136.17")):
        def integers(name):
            vals=list(map(int,line(rec,key+" "+name).split()))
            need(len(vals)==7,"digital words")
            return vals
        n=len(sy)
        signs=sy+[-x for x in sy]
        steps=integers("digital steps")
        before=[integers("base "+str(i)) for i in range(2*n)]
        after=[[b+s*d for b,d in zip(row,steps)] for row,s in zip(before,signs)]
        need(steps[0]==steps[1]==steps[-1]==steps[2]+steps[3]==steps[4]+steps[5]==0,"paired steps")
        for j in range(7):
            for part in [range(n),range(n,2*n)]+[[i,i+n] for i in range(n)]:
                need(sum(before[i][j]-after[i][j] for i in part)==0,"word marginal drift")
        for table in (before,after):
            need(min(map(min,table))>=0,"negative counter")
            need(all(sum(col)==total<=base for col,total in zip(zip(*table),integers("digital total"))),
                 "counter total")
        # Recompute contrasts from the two actual raw half-differences and signed event counts.
        rows=[raw[j] for j in (0,1,2,2,3,3,4)]
        for active,tab in enumerate((before,after)):
            sums=[sum(v if s>0 else -v for v,s in zip(col,signs)) for col in zip(*tab)]
            y=(sums[2]-sums[3])*raw[2][3]+(sums[4]-sums[5])*raw[3][3]
            lo,hi=pair(rec,key+" digital contrast "+str(active))
            need(Fraction(lo)<=Fraction(y,base*10**19)<=Fraction(hi),"digital raw contrast")
            need(lo>D(".025") if active else lo==hi==0,"digital separation")
        num=sum(row[-1]*cnt for row,cnt in zip(rows,integers("digital total")))
        lo,hi=pair(rec,key+" digital price")
        need(Fraction(lo)<=Fraction(num,base*10**19)<=Fraction(hi),"digital price")
        need(hi<pair(rec,key+" price")[0]<D(limit),"background cap")
        vals=[D(re.findall(r"\[(-?\d+\.\d+),",z)[1]) for z in rec if z.startswith(key+" inverse attenuation ")]
        inside((vals[0],vals[0]),c0,c1)
        need(len(vals)==3 and abs(vals[2]-vals[0]-5*(vals[1]-vals[0]))<D("1e-9"),
             "inverse square sensitivity")
    print("Positive kernels: displacement, Hermite benchmark, both raw tables, tag margins and digital decisions OK")


def reference_limits():
    """Cross-check the numerical thresholds by angular bracketing on one parity."""
    from decimal import Decimal as D
    import math
    p=PHASES/"phase-023-reference-limits"
    lines=read(p/"experiments/ladder.txt").splitlines()
    def bounded(name):
        hits=[s for s in lines if s.startswith(name+" [")]
        need(len(hits)==1,"missing ladder receipt "+name)
        a,b=map(D,hits[0].split("[")[1][:-1].split(", "))
        need(0<=a<=b and b-a<=D("2.1e-11"),"ladder enclosure width "+name)
        return a,b
    def check(name,x):
        lo,hi=bounded(name)
        need(lo<=x<=hi,"ladder cross-check "+name)
    root=D(2).sqrt()
    free=3+2*root
    check("balanced D2 precision",free/2)
    check("balanced D2 product",D("2.5")/free)
    u=D(".005")
    slope=D(".4")*(-u).exp()*(1-u)*(1+(2-u)/root)
    check("finite minimum singular value",slope)
    need("incidents 7000000" in lines,"ladder incident count")
    test=D(16)*(-D("7.875")).exp()
    risk=[x for x in lines if x.startswith("test risk upper [")]
    need(len(risk)==1 and risk[0].startswith("test risk upper [0.00000000000, ") and
         test<=D(risk[0].split(", ")[1][:-1])<D(".006083"),"ladder test risk")
    prior=read(PHASES/"phase-022-positive-kernels/experiments/displacement.txt")
    g=D(re.search(r"finite Gaussian upper \[.*?, (.*?)\]",prior)[1])
    gap=[x for x in lines if x.startswith("decision interval [")]
    need(len(gap)==1,"response decision")
    a,b=map(D,gap[0].split("[")[1][:-1].split(", "))
    need(g+D(".08")<=a==D(".82341")<D(".85")<b and abs(b-slope+D(".08"))<D("1e-11"),
         "response margin")
    vals=[]
    for d in range(1,33):
        m=d//2
        if d%2:
            low,high=math.pi/(m+2),math.pi/(m+1)
            for _ in range(50):
                t=(low+high)/2
                if math.sin((m+2)*t)+math.sin((m+1)*t)/math.sqrt(2)>0:
                    low=t
                else:
                    high=t
            angle=(low+high)/2
        else:
            angle=math.pi/(m+1)
        val=3+2*math.sqrt(2)*math.cos(angle)
        vals.append(val)
        if d<=6 or d in (8,10,12,28,30,32):
            for key,x in (("tagged ",val),("rms ",1.25/val)):
                lo,hi=bounded(key+str(d))
                need(float(lo)-1e-14<=x<=float(hi)+1e-14,"ladder spectrum "+str(d))
    for pct,expected in ((90,8),(99,29)):
        first=next(i for i,v in enumerate(vals,1) if v>float(free)*pct/100)
        need(first==expected and f"first strictly above {pct} {first}" in lines,"ladder threshold")
    need(lines[-3:]==["three-port diagnostic PASS","two-level reference and rare-label diagnostics PASS",
                      "PASS"],"reference diagnostic")
    need(len(list((REFERENCES/"reference-limits").glob("*.pdf")))==21,"reference study inventory")
    print("Reference limits: parity spectra, finite displacement, Gaussian control and counts OK")


def delayed_axis():
    """Compare three independent receipts and the earlier gate data."""
    from decimal import Decimal as D, localcontext
    import itertools
    import math
    p=PHASES/"phase-024-delayed-axis"
    def vals(txt,key):
        v=[r for r in txt.splitlines() if r.startswith(key+" [")]
        need(len(v)==1,"ambiguous sign record "+key)
        return [tuple(map(D,z)) for z in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",v[0])]
    def get(txt,key):
        l,h=vals(txt,key)[0]
        need(l<=h and h-l<D(".0000000001"),"sign width "+key)
        return (l+h)/2
    def close(x,y,tol="2e-11"):
        need(abs(x-y)<D(tol),"sign audit mismatch "+str(x)+" versus "+str(y))
    a=read(p/"experiments/pure.txt")
    blocks=a.split("probe ")
    need(len(blocks)==3 and a.endswith("PASS\n"),"probe blocks")
    for b in blocks[1:]:
        for tag,pop in (("balanced",D(".5")),("uniform",D(1)/3),("weak",D(".000001"))):
            keys=("two","three","four","early Q","early P","early")
            t=[get(b,tag+" "+k) for k in keys]
            need(D(".5")<t[0]<t[1]<t[2]<t[5],"ordered delayed tests")
            close(t[5],(t[3]+t[4])/2)
            for key,z in zip(keys,t):
                close(z-D(".5"),(get(b,"balanced "+key)-D(".5"))*2*(pop*(1-pop)).sqrt())
    close(get(blocks[1],"balanced three"),D(".52618302967"))
    close(get(blocks[2],"balanced three"),D(".52309783009"))
    close(get(blocks[2],"balanced four"),D(".52362255902"))
    m=read(p/"experiments/matched.txt")
    with localcontext() as ctx:
        ctx.prec=48
        for i,(h,t) in enumerate(((".04",".13"),(".8",".02"))):
            block=m.split("h "+("1/25" if i==0 else "4/5")+" first t")[1].split("\nh ")[0]
            v=D(h)**2/2
            f=[((n-v)**2*v**(n-1)/math.factorial(n)*(-v).exp()).sqrt() for n in range(54)]+[D(0)]
            J=sum(x*y for x,y in zip(f,f[1:]))
            def C(r):
                return sum(f[n]*(r*f[n+1]**2+(1-r)*f[n-1]**2).sqrt() for n in range(53))
            t=D(t)
            u,w=vals(block,"other t")[0]
            need(D(".5")<u<w<1 and w-u<=D("2e-15") and C(u)>C(t)>C(w),"other root signs")
            close(get(block,"J"),J,"1e-15")
            close(get(block,"C common"),C(t),"1e-15")
            close(get(block,"separate success"),D(".5")+D(".8")*C(t)/D(8).sqrt(),"1e-15")
            close(get(block,"two-report success"),D(".5")+C(t)/5,"1e-15")
            def gain(q):
                return J*(q.sqrt()+(1-q).sqrt())/5
            for nm,q in (("first",t),("other",(u+w)/2)):
                close(get(block,"four-report "+nm),D(".5")+gain(q),"2e-15")
            close(get(block,"other - first"),gain((u+w)/2)-gain(t),"2e-15")
            if i==0:
                close(get(blocks[1],"balanced four"),D(".5")+D(".4")*J)
    need("incidents per reference 200000 exponent 45/4" in m and
         get(m,"worst-case lower endpoint floor at h=4/5")>D(".00052"),"sign margin")
    raw=read(PHASES/"phase-009-information-disturbance/experiments/plane.txt").split("maximum p ")[0]
    src=read(p/"checks/temporal.py")
    for row in (raw.splitlines()[1],raw.splitlines()[4]):
        for l,h in re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",row)[1:3]:
            need('hull("'+l.replace('0.','.')+'", "'+h.replace('0.','.')+'")' in src,"gate inputs")
    d=read(PHASES/"phase-004-global-modes/experiments/certificate.txt").splitlines()[0]
    for row in (d,raw.splitlines()[8]):
        l,h=re.search(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",row).groups()
        need('hull("'+l[1:]+'", "'+h[1:]+'")' in src,"gate spectral inputs")
    out=read(p/"experiments/temporal.txt")
    seg=out.split("X prior ")
    need(len(seg)==3,"delayed temporal priors")
    for i,keys in enumerate(((".61452436104211",".61895245705643",".61895245705643"),
                             (".62402198146885",".62854511565858",".63183188605016")),1):
        for j,y in enumerate(keys,2):
            close(get(seg[i],"k "+str(j)),D(y),"2e-14")
        close(get(seg[i],"delay loss"),get(seg[i],("1/2" if i==1 else "4/5")+" separate")-
              get(seg[i],"k 4"),"3e-14")
    need(get(out,"dual violation 1/2 1 1")>D(".031") and get(out,"dual slack 4/5 -1 -1")>D(".0019")
         and get(out,"dual slack 4/5 1 -1")>D(".0019"),"sign dual slack")
    # Internal record, deterministic orthogonal address model, no oscillator loss yet.
    for reveal,expected in ((False,12),(True,16)):
        records={}
        for a,j,k,s in itertools.product((-1,1),repeat=4):
            z=(a,j+s if a==1 else j,k+s if a==-1 else k,(j,k) if reveal else ())
            records.setdefault(z,[0,0])[int(s==1)]+=1
        need(sum(max(row) for row in records.values())==expected,"internal record")
    print("Delayed axis: label order, spectral matches, temporal inputs, dual tests and internal control OK")


def coherent_record():
    """Check four-axis displacement, block order and the independent temporal input."""
    import math
    import itertools
    p = PHASES/"phase-025-coherent-record"
    def val(txt, name):
        matches = [s for s in txt.splitlines() if s.startswith(name+" [")]
        need(len(matches)==1, "ambiguous memory value "+name)
        l,h = map(float, re.search(r"\[([0-9.]+), ([0-9.]+)\]", matches[0]).groups())
        need(0<l<=h<1 and h-l<1.01e-12, name)
        return (l+h)/2

    def check(txt, name, expected, tol=4e-14):
        need(abs(val(txt,name)-expected)<tol, "memory comparison "+name)

    charged = read(p/"experiments/charged.txt").split("step ")
    zero = read(p/"experiments/token.txt").split("h=")
    need(len(charged)==len(zero)==3 and charged[-1].endswith("PASS\n"), "memory inputs")
    for i,h in enumerate((.04,.8),1):
        # Generate the three real columns by repeated creation after displacement.
        x = h/math.sqrt(2)
        a = [math.exp(-x*x/2)]
        for n in range(1,44):
            a.append(a[-1]*x/math.sqrt(n))
        def create(f):
            return [math.sqrt(n)*f[n-1]-x*z for n,z in enumerate(f)]
        b = create(a)
        c = [z/math.sqrt(2) for z in create(b)]
        for j,f in enumerate((a,b,c)):
            for k,g in enumerate((a,b,c)):
                need(abs(sum(s*t for s,t in zip(f,g))-int(j==k))<1e-14, "column Gram")
        X = [abs(t*(s+u)) for s,t,u in zip(a,b,c)]
        Y = [abs(t*(s-u)) for s,t,u in zip(a,b,c)]
        factor = .8/math.sqrt(32)
        q = factor*sum(map(math.hypot,X,Y))
        r = factor*math.hypot(sum(X),sum(Y))
        check(zero[i],"rank 2 quantum success (2 labels)",.5+q,6e-13)
        check(zero[i],"rank 2 classical success (4 labels)",.5+r,6e-13)
        check(zero[i],"rank 2 gap",q-r,6e-13)
        # Fold the column angles directly and compare with spectral tests
        # on both imaginary-phase flags. Compute the other order by a
        # numerical minimization of the single-sector affine upper support.
        four = early = cl = adaptive = bare = binary = .5
        for n in range(1,len(a)):
            j = n-1
            def angle(k):
                return 2*math.atan2(min(a[k],abs(c[k])),max(a[k],abs(c[k])))
            u,w = angle(n),angle(j)
            z = .2*math.hypot(a[n],c[n])*math.hypot(a[j],c[j])
            early += z
            binary += z*math.sqrt((1+math.sin(u)*math.sin(w))/2)
            four += z*math.cos(max(0,math.pi/2-u-w)/2)
            if n in (1,3,5,8):
                check(charged[i],"through "+str(n),four)
            L,M = a[n]*a[j],c[n]*c[j]
            bare += factor*abs(L+M)
            gain = 0
            for im in (-1j,1j):
                Q = (a[n]+im*c[n])*(a[j]-im*c[j])/4
                P = 1j*(a[n]-im*c[n])*(a[j]+im*c[j])/4
                gain += .2*max(abs(Q+P),abs(Q-P))
            cl += gain
            if n<=2:
                d = abs(c[n]*a[j]-c[j]*a[n])
                def support(t):
                    return max(sign*(L+M)+math.hypot(sign*(L-M)-t,d) for sign in (-1,1))
                left,right = -4.,4.
                for unused in range(100):
                    g,k = (2*left+right)/3,(left+2*right)/3
                    if support(g)<support(k):
                        right=k
                    else:
                        left=g
                adaptive += factor*support(left)
            else:
                adaptive += gain
        for key,expected in (("early",early),("two",binary),("four",four),("classical",cl),
                             ("block first",adaptive),("ignored",bare),("gap over classical",four-cl),
                             ("gap over block first",four-adaptive)):
            check(charged[i],key,expected)
        need(four>adaptive-1e-15>=cl-2e-15 and four<early and binary<cl, "memory order")
    src = read(p/"checks/temporal.py")
    inp = read(PHASES/"phase-009-information-disturbance/experiments/plane.txt").split("edge axis")[0]
    def endpoints(row):
        return [v.replace("0.","",1) for v in re.findall(r"\[(-?0\.\d{19}),",row)]
    words = []
    for tag,row in zip("DBCE",inp.splitlines()[1:5]):
        z = endpoints(row)[1:]
        need(len(z)==3 and tag+" = vec("+", ".join(str(int(a)) for a in z)+")" in src, "memory plane")
        words.append([int(a)*1e-19 for a in z])
    need("PY = raw("+endpoints(inp.split("maximum p ")[1])[0]+")" in src,"memory spectrum")
    out = read(p/"experiments/temporal.txt")
    orig,rot = out.split("original C\n")[1].split("classical optimizer\n")
    check(out,"sharp classical cap, success",val(rot,"classical four"))
    need(val(rot,"coherent two")>val(rot,"classical four")+.00187 and
         val(rot,"four minus four")>.00371 and val(out,"uniform fixed-basis success gap floor")>.00230766,
         "temporal memory gain")
    # Direct norm support on the unrotated charge words.
    choices = [[(-z*j/2,z*i/2,(x*j-y*i)/2) for i,j in itertools.product((-1,1),repeat=2)]
               for x,y,z in words]
    check(orig,"coherent four",.5+.5*sum(max(math.hypot(*v) for v in w) for w in choices))
    check(orig,"classical four",.5+.5*max(math.hypot(*map(sum,zip(*t))) for t in itertools.product(*choices)))
    # A common drift in both printed ceilings should also fail before
    # the digest and clean replay. Rebuild the achieving split from ID4.
    D,B,C,E = words
    vec = [x-y for x,y in zip(D,E)]
    py = int(endpoints(inp.split("maximum p ")[1])[0])*1e-19
    delta = (2*py-1+D[1]+E[1])**2-vec[1]**2
    check(out,"delta",delta)
    w = [(vec[0]-vec[1])/2,(vec[1]-vec[0])/2,vec[2]]
    length = math.hypot(*w)
    high = math.sqrt(delta+length**2)
    check(out,"sharp classical cap, success",.5+(length+high)/math.sqrt(8))
    y = [(delta*u+length**2*v)/(length*high) for u,v in zip(w,vec)]
    pairs = re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",out.split("split vector ")[1].splitlines()[0])
    need(len(pairs)==3 and all(float(l)-2e-15<=z<=float(h)+2e-15
                                  for z,(l,h) in zip(y,pairs)), "rotated temporal split")
    d10 = [(-xx-yy+zz)/2 for xx,yy,zz in zip(D,E,y)]
    d01 = [(-xx-yy-zz)/2 for xx,yy,zz in zip(D,E,y)]
    gains = [[math.sqrt(2*z*z+(x+sign*y0)**2)/2 for sign in (-1,1)]
             for x,y0,z in (D,d10,d01,E)]
    check(rot,"coherent two",.5+.5*max(map(sum,zip(*gains))))
    check(rot,"coherent four",.5+.5*sum(map(max,gains)))
    check(rot,"four minus four",val(rot,"coherent four")-val(rot,"classical four"))
    print("Coherent record: displaced columns, block order, zero-reference witness and charge laws OK")


def shared_standard():
    """Independent controls for the charged remnant and the spent energy reference."""
    import math
    import itertools
    p = PHASES/"phase-026-shared-standard"
    def readout(text, label, i=0):
        lines = [l for l in text.splitlines() if l.startswith(label+" ")]
        need(len(lines)==1,"ambiguous standard value "+label)
        values = re.findall(r"\[(-?\d+\.\d+), (-?\d+\.\d+)\]",lines[0])
        need(i<len(values),"absent standard value "+label)
        a,b = map(float,values[i])
        need(a<=b and b-a<2e-12, "standard width "+label)
        return (a+b)/2
    def same(a,b):
        need(abs(a-b)<1.8e-12,"standard values "+str(a)+" vs "+str(b))
    shared = read(p/"experiments/shared.txt").split("h ")
    residual = read(p/"experiments/remnant.txt").split("h=")
    previous = PHASES/"phase-025-coherent-record"/"experiments"
    charged = read(previous/"charged.txt").split("step ")
    lost = read(previous/"token.txt").split("h=")
    need(len(shared)==len(residual)==len(charged)==len(lost)==3, "standard rows")
    for k,h in enumerate((.04,.8),1):
        row = shared[k]
        for new,old in (("independent flags","classical"),("quantum","four"),
                        ("five active","through 5"),("eight active","through 8")):
            same(readout(row,new),readout(charged[k],old))
        cb = readout(row,"classical ceiling bound")
        same(readout(row,"quantum")-cb,readout(row,"guaranteed gap"))
        same(readout(row,"five active")-cb,readout(row,"five over bound"))
        need(readout(row,"five over bound")>0, "standard margin")
        same(cb, (.52619917365282,.77972634108324)[k-1])
        same(readout(row,"classical attainable"),readout(row,"opposite" if k==1 else "filtered"))
        if k==2:
            need(0<cb-readout(row,"filtered")<.006 and readout(row,"filtered")>readout(row,"opposite"),
                 "standard witness order")
            same(readout(row,"eight after allowances"),readout(row,"eight active")-cb-.0032)
        rr = residual[k]
        for j,label in enumerate(("rank 2 quantum success (2 labels)","rank 2 classical success (4 labels)")):
            ex = readout(rr,"exhausted",j)
            same(ex,readout(lost[k],label))
            same((ex-.5)/math.sqrt(2),readout(rr,"lost",j)-.5)
        xx = h/math.sqrt(2)
        last = (0,0)
        bprev = [0,0]
        odd2=odd4=opposite=filtered=0
        for m in range(36):
            a = math.exp(-xx*xx/2)*xx**m/math.sqrt(math.factorial(m))
            b = a*(m-xx**2)/xx
            c = a*((m-xx**2)**2-m)/(math.sqrt(2)*xx**2)
            u,v = last
            def branch(aa,bb,cc,dd):
                q = (a*aa+c*bb)*(u*cc+v*dd).conjugate()
                r = 1j*(a*aa-c*bb)*(u*cc-v*dd).conjugate()
                return .1*max(abs(q+r),abs(q-r))
            opposite += branch(1,1j,1,-1j)
            ps = (.568,.08356,.24625,.06958)
            for sign in (1,-1):
                g = [math.sqrt(t if sign==1 else 1-t) for t in ps]
                filtered += branch(g[0],1j*g[1],g[2],sign*1j*g[3])
            z = bprev[0]
            score = (a*a+c*c)*(b*b+z*z)
            odd2 += math.sqrt(score/50)
            odd4 += math.sqrt((score+2*abs((a*a-c*c)*b*z))/50)
            bprev = bprev[1],b
            last = a,c
        same(readout(row,"opposite"),.5+opposite)
        same(readout(row,"filtered"),.5+filtered)
        for tag,inc in (("retained k=2",odd2),("retained k=4",odd4)):
            same(readout(rr,tag),.5+inc)
            same(readout(rr,tag)-readout(rr,tag,1),readout(rr,tag,2))
            need(readout(rr,tag,2)>0, "retained gap")
        same(readout(rr,"retained k=2",1),(.52425049956826,.74037010247089)[k-1])

    temp = read(p/"experiments/temporal.txt")
    ct = readout(temp,"continuous classical")
    rt = readout(temp,"classical maximizing cosine")
    same(3-10*rt+8*rt**2-4*rt**3,0)
    s = math.sqrt(1-rt*rt)
    same(ct,.5+.4/math.pi*math.hypot(2/3,s*(1+rt),2*s**3/3))
    # Midpoints on the original rail spectra, independent of the closed primitives.
    bins = [[0.,0.,0.] for i in range(4)]
    total = 0.
    n = 32768
    for i in range(n):
        theta = math.pi*(i+.5)/(2*n)
        a,b = math.cos(theta),math.cos(3*theta)
        mass,x,z = (a*a+b*b)/n,2*a*b/n,(a*a-b*b)/n
        total += math.hypot(mass,z)
        for j,t in enumerate((mass,x,z)):
            bins[4*i//n][j]+=t
    rows = ("8.0 10.5 10.5 13.0","5.5 8.0 13.0 15.5","3.0 5.5 15.5 18.0","0.5 3.0 18.0 20.5")
    for key,values in zip(rows,bins):
        for j,a in enumerate(values):
            need(abs(readout(temp,key,j)-a)<2e-9, "rail integration "+key)
    same(readout(temp,"continuous coherent"),.5+.2*total)
    A = sum(abs(t[2]) for t in bins)
    B = max(math.hypot(*(sum(t[j]*sg for t,sg in zip(bins,signs)) for j in (1,2)))
            for signs in itertools.product((-1,1),repeat=4))
    Q = sum(math.hypot(x,z,z) for _,x,z in bins)
    for name,y in (("four bins classical",math.hypot(A,B)),("four bins coherent",Q)):
        need(abs(readout(temp,name)-(.5+.2*y))<2e-9, "stationary filters")
    same(readout(temp,"four bins over continuous classical"),readout(temp,"four bins coherent")-ct)
    need(readout(temp,"margin after two allowances")>.00298, "temporal calibration")
    print("Shared standard: flag laws, two earlier phase controls, sector values, frequencies and counts OK")


def memory_witness():
    """Cross-check the dimension envelope, charge blocks, asymmetric codes and decision."""
    import math
    p = PHASES/"phase-027-memory-witness"/"experiments"
    w = read(p/"witness.txt").splitlines()
    c = read(p/"clock.txt").splitlines()
    def check(lines, label, x, tol=1e-12):
        vals = [z[len(label)+1:] for z in lines if z.startswith(label+" ")]
        need(len(vals)==1 and abs(float(vals[0])-x) <= tol, "memory "+label)
    check(w,"Fourier rank-budget tests",sum(range(10))*101)
    check(w,"one-percent ceiling",(199+2*math.sqrt(198))/300)
    check(w,"positive",14/27)
    check(w,"negative",25/54)
    check(w,"reused rows",.5+math.sqrt(.125))
    for d in (0,1,2,5,20):
        check(w,"ladder-"+str(d),(1.9+math.sqrt(.72)*math.cos(math.pi/(d+2)))/3)
    m0 = math.sqrt(3)-1+9/2000
    m1 = 62/75-9/2000
    check(w,"null mean",m0)
    check(w,"threshold",.770)
    check(w,"alternative mean",m1)
    check(w,"radius",math.sqrt(math.log(200)/5000))
    need("Taylor lower bound exceeds 200 True" in w and
         all(math.exp(-5000*x*x)<.005 for x in (.77-m0,m1-.77)), "memory tails")
    s2 = 1/3-2/math.pi**2
    for i,x in enumerate([1,1.05,1.05**2+s2]):
        check(c,"matched raw moment "+str(i),x,6e-11)
    check(c,"matched rejection",.5)
    check(c,"timing bound",math.pi*math.sqrt(s2)/5000,6e-11)
    need("delayed successes 5/6 11/15" in c and
         [z.split()[-1] for z in c if z.startswith("conditional projection")] ==
         ["1/2","1/5","1/20"], "clock controls")
    check(c,"binary digit pairs at depth 8",2**16)
    rows = read(p/"asymmetry.txt").splitlines()[1:]
    phase = p.parent
    prices = re.findall(r'^    "(\.\d+)[ ]+([\d. ]+)",$',
                        read(phase/"checks/asymmetry.py"),re.M)
    need(len(rows)==len(prices)==9, "asymmetry rows")
    for row, (key, vals) in zip(rows,prices):
        b,eq,pair,reflected,hi,width = map(float,row.split())
        u,q,w1,z,L = map(float,vals.split())
        need(b==float(key) and 0 < max(pair,reflected)-eq and
             0 <= hi-max(pair,reflected) < .003, "asymmetry bounds")
        fixed = (2-b+math.sqrt(2*b*(1-b)))/3
        need(0<=eq-fixed<1.0001e-9, "equal ceiling")
        lo,up = 0.,1.
        for unused in range(60):
            mid = (lo+up)/2
            if mid+mid*mid-mid**3 < 3*b*(2-3*b):
                lo = mid
            else:
                up = mid
        v = (3*b-u)/2
        y = math.sqrt(1-w1*w1)
        exact = (math.hypot(math.sqrt((1-u)*(1-q))+math.sqrt(u*q),
                            math.sqrt(1-v)*(math.sqrt(q)*w1+y)+math.sqrt(v*(1-q)))**2+
                 1-(1-u)*z*z+(1-v)*(z*w1+y)**2)/6
        need(0 <= exact-reflected < 1.0001e-9 and
             0 <= (4+(1+lo)*math.sqrt(lo))/6-pair < 1.0001e-9, "asymmetric codes")
        def bound(t,x):
            return .5*(1-t+math.hypot(1-t,2*math.sqrt(t*(1-x))))
        # Solve for the stationary point independently of the rational formula.
        a,r = 0.,1.
        for unused in range(60):
            t = (a+r)/2
            if L**2*((L-1)**2-4*(L-2)*t) > (L-2)**2*(1+L*L+2*L*t):
                a = t
            else:
                r = t
        top = (2+3*b*(L-1)+bound(L-2,a)+2*bound(L,(1-a)/2))/6
        need(0<=hi-top<1.0001e-9 and abs(width-(top-max(pair,reflected)))<1.01e-9,
             "asymmetry price")
    print("Memory: calibrated cut, reference, delay, nine price brackets and test tails OK")


def orbital_readout():
    """Independent finite-length price, Fourier filter, charge ports and tomography checks."""
    import math
    from fractions import Fraction as F
    p = PHASES/"phase-028-orbital-readout"/"experiments"
    f = read(p/"finite.txt").splitlines()
    r = read(p/"range.txt").splitlines()
    k = read(p/"known.txt").splitlines()
    x = read(p/"recovery.txt").splitlines()
    def close(a, b, tol=6e-11):
        need(abs(a-b)<tol, f"orbital {a} vs {b}")
    for j in (1,2,3):
        pos = k.index(f"references {j} ports {j+1}")
        need(list(map(F,k[pos+1].split()[2:]))==[0]+[F(1,j)]*j and
             list(map(F,k[pos+2].split()[3:]))==[F(1,j+1)]*(j+1), "Fourier filter")
        for dim in range(max(j,2),4):
            vals=k[pos+3+dim-max(j,2)].split()
            need(int(vals[1])==dim and F(vals[-1])==F(j,dim*(j+1)) and
                 F(vals[-3])+F(vals[-1])==F(1,j+1), "singlet subset")
    need(k[-1].startswith("trials 3000000 threshold 39/50 radius 9/250") and
         math.exp(-6e6*.036**2/38**2)<.005,"known alphabet test")
    h=6.62607015e-34
    kg=.067*9.1093837139e-31
    e0=h/1e-10
    nm=1e9*h/(2*math.pi*math.sqrt(2*kg*e0))
    for j,val in enumerate([1/nm,(math.sqrt(2.05)-math.sqrt(.05))/(2*nm)]):
        a,b=map(float,r[j].split("[")[-1][:-1].split(","))
        need(a<=val<=b and b-a<1.01e-10, "guide wave numbers")
    dt=math.pi*math.sqrt(1/3-2/math.pi**2)*.0002
    for line,dev in zip(r[-3:-1],(.29*.052,.357*.042)):
        bound=(dev+.0005)**2
        need(0 <= float(line.split()[4])-bound < 1.01e-10 and
             0 <= float(line.split()[-1])-(bound+dt)<1.01e-10,"range budget")
    dark=(112*(1+math.sqrt(2))*math.pi**2/(2*120002)+8*math.sqrt(2)/2000)**2/2
    close(float(f[1].split()[-1]),dark,6e-13)
    need(dark<.000141,"length")
    close(float(f[2].split()[-1]),nm/math.sqrt(2),6e-8)
    close(float(f[3].split()[-1]),.24*nm/math.sqrt(2),6e-8)
    for v,b in zip(map(float,f[4].split()[-2:]),[2,2000]):
        close(v,b*e0/1.602176634e-22,6e-8)
    close(float(f[5].split()[-1]),24000/(2*math.pi*math.sqrt(.05*7.95)),6e-8)
    m0,m1 = map(float,f[6].split()[-2:])
    close(m0,math.sqrt(3)-1+.0075)
    close(m1,62/75-.0075-12*.000141)
    rad=float(f[7].split()[-1])
    close(rad,math.sqrt(128*math.log(200)/1e6))
    need(m0+rad<.780<m1-rad,"orbital trial")
    rows=[line.split() for line in f[9:]]
    need(len(rows)==7 and [int(a[0]) for a in rows]==[0,2,6,12,24,40,40],"contact rows")
    for row in rows:
        need(abs(float(row[2])-1)<1e-8 and abs(float(row[3])-float(row[4]))<2e-8,
             "contact convergence")
    q0=float(x[1].split()[-1])
    close(q0,float(rows[-1][-1]))
    need(0<q0<2e-5 and x[-1]=="coherent inverse checks 24","compressed target")
    for j in range(2):
        q,a,b,m1,m2,s=map(float,x[3+2*j].split())
        for num,value in enumerate((m1,m2),1):
            # Composite midpoint quadrature in the original energy measure.
            real=imag=0.
            for t in range(16384):
                u=.05+(t+.5)/8192
                arg=num*(-32*math.sqrt(u) if j else 2*math.pi*u)
                wt=(1+math.cos(math.pi*(u-1.05)))/16384
                real+=wt*math.cos(arg)
                imag+=wt*math.sin(arg)
            close(value,math.hypot(real,imag),8e-11)
        need(q>=.25*(1-m1*m1) and a*a+b*b<=q*q0 and 1-m2-2*m1*m1>.83,
             "four-report conditioning")
        close(s,.5+(q-q0)/4,9e-11)
        need(.62499<s<.625,"short contact scores")
    print("Orbital readout: singlet counts, two ranges, finite length, trial and both encodings OK")


def finite_collection():
    """Cross-check finite propagation, masked leads, the held state and both decisions."""
    from math import exp, sqrt
    p = PHASES/"phase-029-finite-collection"/"experiments"
    a,b,c = [read(p/name).splitlines() for name in ("evolve.txt","interface.txt","passive.txt")]
    need(a[2] == "R=384 M=40 J=2 U=2000 tau=32 t=112 GL=128x16 N=1152", "finite grid")
    lo = list(map(float, re.findall(r"\d+\.\d+", a[1])))
    expected = [sqrt(3)-1+.0075,62/75-.0075-12*.000043,exp(-8e6*.027**2/1024)]
    need(len(lo)==3 and max(abs(x-y) for x,y in zip(lo,expected))<1e-9 and
         lo[0]+.027<.78<lo[1]-.027 and lo[2]<.005, "finite trial")
    need("3079" in b[0] and "0.000147" in b[2], "phase circuit")
    need(c[-1]=="PASS" and float(c[-2].split()[-1])<.000036, "clocked classifier")
    records = [list(map(float,a[j].split()[1:])) for j in (4,5,9)]
    missing = [float(s.split()[-1]) for s in c[:3]]
    for j,(launch,active,free,parity,q,off,contact) in enumerate(records):
        need(abs(launch+(active+free)/2+parity-q)<3e-10 and 0<=contact<=active and
             .5<=off<=.5+launch+free, "finite probability balance")
        need(abs(launch+free-1+(1-missing[0])*(1-missing[j]))<3e-9, "independent free sine check")
    q0=records[0][4]
    need(0<q0<.000042 and records[0][5]>.5, "clocked false alarm")
    for k,j in enumerate((5,9)):
        q=records[k+1][4]
        m,h,z=[complex(x.split("=")[1]) for x in a[j+1].split()]
        need(abs(z)<.00011 and abs(m)<.004 and abs(h)<.0005 and q-q0-.000022>.499,
             "finite compression")
        gain=float(a[j+3].split()[-1])
        need(abs(.5+(q-q0)/4-gain)<2e-10, "orbital decision")
        probe=list(map(float,a[j+2].split()[2:]))
        r=list(map(float,b[5+3*k].split()[1:]))
        norm=1.5+m.real+m.imag
        need(abs(sum(probe)-1)<3e-10 and abs(sum(r)-1)<2e-8 and r[1]-r[2]>.165 and
             abs(2*probe[0]*norm-(q0+.5*q+z.real+z.imag))<5e-10 and
             max(abs(r[i]-2*probe[i]) for i in (1,2))<1e-6,"held coherent input")
        rows=[list(map(float,s.split()[3:])) for s in c[4+5*k:7+5*k]]
        tv=(sum(abs(t[1]) for t in rows)+abs(sum(t[1] for t in rows)))/2
        reported=c[7+5*k].split()
        free=float(reported[3])
        need(abs(float(reported[1])-tv)<5e-9 and abs((1+tv)/2-free)<4e-9 and
             (gain>free+.01 if not k else free>gain+.09), "site grouping")
        held=list(map(float,c[8+5*k].split()[1:]))
        need(abs(sum(held)-1)<5e-9 and max(abs(x+(y+u-v)/(2*norm)-held[i])
             for i,(x,y,u,v) in enumerate(rows))<5e-9, "held site prediction")
    need(float(c[14].split()[-1])<.2261<.25-.005-.0005, "fixed free obstruction")
    print("Finite collection: masks, independent sine check, site reports and phase controls OK")


def local_readout():
    """Compare the two depth certificates, the packet, the two code inverses and their overlap."""
    from math import cosh, acosh
    p=PHASES/"phase-030-local-readout"/"experiments"
    f,n,s=[read(p/name).splitlines() for name in ("filter.txt","necessary.txt","separation.txt")]
    def one(data,start):
        t=[x for x in data if x.startswith(start)]
        need(len(t)==1, "local readout: "+start)
        return t[0]
    deg=list(map(int,f[1].split()[1:]))
    w=list(map(float,f[2].split()[1:]))
    need(deg==list(range(1,50,2)) and len(w)==25 and min(w)>0 and abs(sum(w)-1)<1e-8,
         "local walk settings")
    residual=1/cosh(49*acosh(1/.999637))
    need(residual<.5 and abs(residual-float(f[3].split()[2][:-1]))<2e-10 and
         abs(sum((j+3)*b/2 for j,b in zip(deg,w))-float(f[3].split()[-1]))<2e-7 and
         float(f[4].split()[-1])>.51948 and f[5].endswith("519 520 per thousand") and
         f[6].endswith("491 492 per thousand"),"local spectral margins")
    need(f[8].endswith("2432 3805 2388") and f[-1].startswith("depth 26, positive-control time 13 ps"),
         "local depth and labels")
    no_pair=float(f[7].split()[-1])
    prev=PHASES/"phase-029-finite-collection"/"experiments"
    loss=float(read(prev/"passive.txt").splitlines()[0].split()[-1])
    need(abs(1-(1-loss)**2-no_pair)<2e-9 and no_pair<.000029 and
         abs(float(n[0].split()[-1])-no_pair)<1e-9,"matched capture")
    for k,name in enumerate(("delay","shift")):
        i=f.index(name)
        q=float(f[i+1].split()[1])
        rows=[list(map(float,line.split())) for line in f[i+3:i+7]]
        need(all(abs(sum(t)-u)<4e-10 for t,u in zip(zip(*rows),(1,0,0,0))) and
             abs(sum(rows[-1][:2])-q)<2e-10 and abs(rows[-1][0]-no_pair)<1e-10,
             "local acceptance balance")
        need(int(f[i+7].split()[-1])==(5652692,5481042)[k],"local inverse")
        m=[0j,complex(-.0035020866,.0015356715)][k]
        for j,sign in enumerate((-1,1)):
            norm=1.5+m.real-sign*m.imag
            held=list(map(float,f[i+8+j].split()[2:]))
            need(abs(sum(held)-1)<4e-10 and min(held)>0 and
                 max(abs(a+(b+c+sign*d)/(2*norm)-v) for (a,b,c,d),v in zip(rows,held))<5e-10,
                 "local phase prediction")
        a,b,c,d=map(float,f[i+10].split()[-4:])
        need(a*b>c*c+d*d and abs(a+b+2*(m*complex(c,d)).real-1)<3e-10 and
             max(abs(y*b+z*c+t*d-v) for (_,y,z,t),v in zip(rows,[-1/300]*3+[.01]))<3e-10,
             "cross-code ambiguity")
        need(abs(float(f[i+11].split()[-1])-(1+q-no_pair)/2)<2e-10 and
             abs(q-(.6187995591,.5636257258)[k])<1e-9,"local classification")
    deps=[line.split() for line in n if line.startswith("max depth")]
    need([int(t[2]) for t in deps]==[15,16,17,17] and
         all(float(t[5])>v for t,v in zip(deps,[.008363,.002654,.000274,.000274])) and
         all(float(t[-1])>v for t,v in zip(deps[:2],[.006,.001141])),"local depth exclusions")
    mixtures=[t.split() for t in n if "mixture q" in t]
    need(len(mixtures)==4 and all(float(t[6])<float(t[-1]) for t in mixtures) and
         n[-1]=="PASS" and float(one(n,"cap 0.000043000 action").split()[-1])>.000185,
         "tilt margins")
    need(float(s[1].split()[-1])>.0055 and float(s[2].split()[-1])<.005 and
         "(.00842867,.00842869)" in s[3] and len([t for t in s if "error < 1e-11" in t])==4,
         "local separation controls")
    print("Local readout: spectrum, uniform lower bounds, leakage, two code maps and ambiguity OK")


def code_union():
    """Reconstruct the rounded laws independently and compare both rejection effects."""
    from math import sqrt, exp
    p=PHASES/"phase-031-code-union"/"experiments"
    g,s,t=[read(p/(name+".txt")).splitlines() for name in ("geometry","six","seven")]
    need(len(g)==5 and "gamma < .000092" in g[2] and
         [x.split()[-1] for x in g[3:]]==["14000","2170"] and
         .000092/(.25-.000029)<.000369,"union coherence or rotation")
    def nums(row,start=0):
        return list(map(float,row.split()[start:]))
    def findline(data,prefix):
        a=[x for x in data if x.startswith(prefix)]
        need(len(a)==1,"union receipt "+prefix)
        return a[0]
    need(s[-1]==t[-1]=="PASS" and s[0]=="cell counts 1306 982 2004 2384 1949" and
         "six bin cell counts 792 1128 2105 2040 1185 1375" in t,"union assignment")
    m=nums(findline(t,"Gram fX TX"),3)
    mx=complex(*m[:2])
    need(abs(mx-complex(-.00350208656,.00153567150))<2e-11 and
         abs(complex(*m[2:])-complex(-.00076240288,.00056536657))<2e-11 and
         abs(mx)<.0039 and abs(complex(*m[2:]))<.001,"union Gram matrix")
    i=t.index("matrix f bT rT iT bX rX iX")+1
    A=[nums(x) for x in s[2:8]]
    B=[nums(x) for x in t[i:i+7]]
    def close(u,v,tol=2e-10):
        return len(u)==len(v) and all(abs(a-b)<tol for a,b in zip(u,v))
    for rows in (A,B):
        need(all(len(r)==7 and r[0]>0 for r in rows) and
             close([sum(c) for c in zip(*rows)],[1]+[0]*6) and
             close(rows[-1],[.00002812972,.61877142934,.00002583154,-.00001035956,
                              .56359759609,-.00001248817,-.00017648132]),"union normalization")
    u=nums(findline(s,"kernel "),1)
    need(len(u)==6 and .000146<u[0]<.000147 and .000161<u[3]<.000162 and u[-1]==1 and
         max(abs(sum(x*y for x,y in zip(r[1:],u))) for r in A)<4e-11,"union null line")
    need([int(x.split()[-1]) for x in s if x.startswith("deleted ")]==[28057,28029,24] and
         "ideal 22200 < K < 22330" in s and
         abs(nums(findline(s,"raw contrast TV"),3)[0]-.31063581123)<1e-10 and
         .3108*.000145/(.9988*.1506)<.0003,"six lower bound and relabeling")
    pairs=[x.split() for x in t[i+8:i+29]]
    need([(int(a),int(b)) for a,b,c,d in pairs]==[(a,b) for a in range(2,8) for b in range(1,a)]
         and all(d=="opposite" for a,b,c,d in pairs) and
         max((int(c),a,b) for a,b,c,d in pairs)==(655584,"4","2"),"union inverse pairs")
    # Rebuild the inverse in floating point using partial pivoting, then
    # test the scalar Schur brackets independently of the replay program.
    rows=[r[1:]+[float(k==j) for k in range(6)] for j,r in enumerate(B[:6])]
    for j in range(6):
        k=max(range(j,6),key=lambda k:abs(rows[k][j]))
        rows[j],rows[k]=rows[k],rows[j]
        need(abs(rows[j][j])>.001,"union singular")
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for k in range(6):
            if k!=j:
                rows[k]=[x-rows[k][j]*y for x,y in zip(rows[k],rows[j])]
    cols=list(zip(*(r[6:] for r in rows)))+[(0.,)*6]
    for h,j,c,_ in pairs:
        b,r,v,q,x,y=[a-z for a,z in zip(cols[int(h)-1],cols[int(j)-1])]
        a=-b-q-2*(mx*complex(x,y)).real
        def test(k):
            return k>max(abs(b),abs(q)) and all(
                k+l*a>(r*r+v*v)/(k+l*b)+(x*x+y*y)/(k+l*q) for l in (-1,1))
        cost=int(c)/1e5
        need(b*q<0 and test(cost+.0000101) and not test(cost-.0000001),"union Schur bracket")
    lo=1/(6.56*1.005)-.001048
    need(close([float(findline(t,"lower gain").split()[h]) for h in (2,4)],[lo,lo*.8]) and
         lo>.1506 and 1/lo<6.65 and 1/(lo*.8)<8.32,"union gain margins")
    def law(rows,k,z):
        if z is None:
            return [r[0]+r[3*k+1] for r in rows]
        d=1+abs(z)**2+2*k*(mx*z).real
        return project(rows,k,[abs(z)**2/d,z.real/d,z.imag/d])
    def project(rows,k,v):
        return [r[0]+sum(x*y for x,y in zip(r[1+3*k:],v)) for r in rows]
    old=[]
    for k,v in enumerate(([.0161610435,.000293082,-.0000439897],
                          [.0177429455,-.0008158364,-.0006141865])):
        old.append(project(B,k,v))
        need(close(old[-1],nums(findline(t,"old "+str(k)),2)) and
             close(law(B,k,None),nums(findline(t,"alt "+str(k)),2)) and
             close(law(A,k,.5-.5j),nums([x for x in s if x.startswith("negative phase")][k],2)),
             "union alternative or old control")
        outcomes=[]
        for sign in (-1,1):
            y=law(B,k,complex(.5,sign*.5))
            need(min(y)>0 and abs(sum(y)-1)<1e-9 and
                 close(y,nums(findline(t,f"phase {k} {sign} "),3)),"union phase control")
            outcomes.append(y)
        need(abs(sum(abs(x-y) for x,y in zip(*outcomes))/2-
                 float([z for z in t if z.startswith("phase TV")][k].split()[-1]))<2e-10,
             "union phase gap")
    diff=sum(old[0][:3])-sum(old[1][:3])
    need(abs(diff-.0046362)<1e-9 and abs(diff-nums(findline(t,"old TV"),2)[0])<1e-9 and
         126*exp(-8000000*.00113**2)<.0047,"union ambiguity or sampling")
    z=[.69+.20j,-.65+.64j,-.2-.7j,.07+.81j,-.67-.30j,.57-.40j]
    laws=[law(B,j//3,v) for j,v in enumerate(z)]+[law(B,0,None)]
    diag=[r[j] for j,r in enumerate(laws)]
    need(all(max(c)==d for c,d in zip(zip(*laws),diag)) and
         close(diag[:-1],[float(x.split()[-1]) for x in t if x.startswith("signal ")]),
         "orbital identity assignment")
    score=sum(diag)/7
    excess=score-.00051-2/7
    need(abs(score-.2929628637)<2e-10 and .8*excess>.00539 and
         close([float(t[-3].split()[k]) for k in (2,4)],[score,.8*score+.2/7]) and
         close([float(t[-2].split()[k]) for k in (2,4)],[excess,.8*excess]) and
         exp(-1000000*.00265**2)<.0009 and
         .00006388<(sqrt(5*score/7)-sqrt(2*(1-score)/7))**2<.00006389,
         "orbital score, erasure or isolated bound")
    print("Code union: geometry, kernels, Gram, 21 pairs, mixtures, seven messages and loss OK")


def three_packets():
    """Recheck both responses, the cubic roots, phase laws, calibration and bounds."""
    import ast
    from math import sqrt, exp, hypot
    path=PHASES/"phase-032-three-packets"
    t,a,c,m=[read(path/"experiments"/(name+".txt")).splitlines()
             for name in ("nine","calibration","converse","marginals")]
    def nums(row,k=0):
        return list(map(float,row.split()[k:]))
    def row(data,prefix):
        hits=[x for x in data if x.startswith(prefix)]
        need(len(hits)==1,"three packets "+prefix)
        return hits[0]
    def close(u,v,tol=3e-10):
        return len(u)==len(v) and all(abs(a-b)<tol for a,b in zip(u,v))
    def matrix(start,n):
        i=t.index(row(t,start))+1
        data=[nums(x) for x in t[i:i+n]]
        need(all(len(v)==9 and v[0]>0 for v in data) and
             close([sum(k) for k in zip(*data)],[1]+[0]*8),"three-packet normalization")
        return data
    tables=[ast.literal_eval(x.value) for x in ast.parse(read(path/"checks"/"nine.py")).body
            if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
            and x.targets[0].id=="TABLE"]
    need(len(tables)==1 and len(tables[0])==8625 and
         [tables[0].count(str(i)) for i in range(8)]==nums(row(t,"counts "),1)
         ==[818,1149,1286,1748,1115,596,1122,791],"three-packet lookup counts")
    B=matrix("nine f ",9)
    old=matrix("seven f ",7)
    v=read(PHASES/"phase-031-code-union"/"experiments"/"seven.txt").splitlines()
    start=v.index(row(v,"matrix f "))+1
    need(all(close(r[:7],nums(q)) for r,q in zip(old,v[start:start+7])) and
         close(B[-1],old[-1]) and nums(row(t,"minimum column"),2)[0]>7e-9,
         "three-packet old labels and rejection")
    mx,my,hx,hy=nums(row(t,"Gram fX TX"),3)
    X,H=complex(mx,my),complex(hx,hy)
    G=[[1,0,X],[0,1,H],[X.conjugate(),H.conjugate(),1]]
    need(close([mx,my,hx,hy],nums(row(v,"Gram fX TX"),3)) and abs(X)+abs(H)<.005,
         "three-packet Gram")
    for j,z in enumerate((hx,hy)):
        s=nums(row(t,f"spectral TX {j} "),3)[0]
        need(abs(s-(z*(1-B[-1][0])-(-1)**j*B[-1][7+j]/2))<3e-11,"polarized check")
    def cost(x):
        b,r,l,d,u,w,h,k=x
        a=-b-d-2*(mx*u-my*w+hx*h-hy*k)
        D=[[a,complex(r,-l),complex(u,-w)],
           [complex(r,l),b,complex(h,-k)],[complex(u,w),complex(h,k),d]]
        M=[[sum(x*y for x,y in zip(row,col)) for col in zip(*D)] for row in G]
        p=sum(M[i][j]*M[j][i] for i in range(3) for j in range(3))/2
        det=sum(M[0][i]*(M[1][i-2]*M[2][i-1]-M[1][i-1]*M[2][i-2]) for i in range(3))
        need(p.real>0 and abs(p.imag)+abs(det.imag)<1e-7,"three-packet characteristic")
        low,high=0.,50.
        for _ in range(50):
            l=(low+high)/2
            if l**3>l*p.real+abs(det.real):
                high=l
            else:
                low=l
        return high
    rows=[r[1:]+[float(j==k) for k in range(8)] for j,r in enumerate(B[:8])]
    for i in range(8):
        k=max(range(i,8),key=lambda j: abs(rows[j][i]))
        rows[i],rows[k]=rows[k],rows[i]
        need(abs(rows[i][i])>.001,"qutrit inversion")
        rows[i]=[x/rows[i][i] for x in rows[i]]
        for k in range(8):
            if k!=i:
                rows[k]=[x-rows[k][i]*y for x,y in zip(rows[k],rows[i])]
    cols=list(zip(*(r[8:] for r in rows)))+[(0.,)*8]
    pairs=[nums(s,1) for s in t if s.startswith("pair ")]
    need(len(pairs)==36 and nums(row(t,"max pair"),2)==[8,5,11489201],"qutrit maximum")
    for i in range(9):
        for j in range(i):
            d=cost([x-y for x,y in zip(cols[i],cols[j])])
            k=[a for x,y,a in pairs if (x,y)==(i+1,j+1)]
            need(len(k)==1 and -.01<d*1e6-k[0]<1.01 and k[0]<=11489201,"qutrit cubic")
    lo=1/11.49-.0010001
    need(close([float(t0) for t0 in row(t,"lower gain").split()[2::2]],[lo,lo*.8]) and
         1/lo<11.63 and 1/(lo*.8)<14.54 and 510*exp(-8000000*.00121**2)<.0043,
         "three-packet robustness")
    def apply(data,x):
        return [sum(a*b for a,b in zip(r[1:],x)) for r in data]
    for j,z in enumerate((hx,-hy)):
        fields=row(t,f"blind {j} ").split()
        u=list(map(float,fields[2:10]))
        need(max(map(abs,apply(old,u)))<1e-9 and
             abs(sum(map(abs,apply(B,u)))/2-float(fields[-1]))<1e-9 and
             -.01<cost(u)*1e6-int(fields[-3])<1.01,"earlier blind pair")
        y=[]
        for sign in (-1,1):
            v=[1,0,0,1,0,0,sign*(1-j),sign*j]
            law=[r[0]+x/(2+2*z*sign) for r,x in zip(B,apply(B,v))]
            need(close(law,nums(row(t,f"control {j} {sign} "),3)) and
                 min(law)>0 and abs(sum(law)-1)<1e-10,"TX controls")
            y.append(law)
        diff=[a-b for a,b in zip(*y)]
        gap=sum(map(abs,diff))/2
        need([i+1 for i,x in enumerate(diff) if x>0]==nums(row(t,f"negative larger {j} "),3)
             and abs(gap-nums(row(t,f"contrast {j} "),2)[0])<1e-9 and
             gap-.001001>(.1228,.1258)[j],"TX contrast")
    rhs=nums(row(c,"Q increments "),2)
    need(close(rhs,B[-1][1:]) and
         close([nums(row(c,f"TX variation {j} "),3)[0] for j in (6,7)],
               [.1489212989,.1470285816]) and c[-1]=="PASS","qutrit raw law")
    u,price=map(float,c[4].split()[1::4])
    floor=float(c[3].split()[-1])/(1.00003*(u*sqrt(price/2)+1e-7))
    need(9.062<float(c[5].split()[-1])<9.063 and abs(floor-float(c[5].split()[-1]))<1e-7
         and float(c[6].split()[-1])>6.8848 and sqrt(56/(1.824**2-1.316))>5.27,
         "grouping and subset converse")
    need([int(x.split()[-3]) for x in a[:8]]==[448,454,479,536,702,621,886,473] and
         "physical < 250" in a[8] and nums(a[9],9)==[333,51] and
         250*1e-8<.00002 and 1/11.58-12.5*.00105>1/14 and
         4590*exp(-50000000*.00055**2)<.0013,"three-packet calibration")
    need(close(nums(m[0],1),[0,0,2*mx,-2*my,2*hx,-2*hy]),"spectral means")
    C=[nums(r,1) for r in m[1:7]]
    least=min(2*r[i]-sum(map(abs,r)) for i,r in enumerate(C))
    need(all(close(a,b) for a,b in zip(C,zip(*C))) and least>1.85 and
         abs(least-float(m[7].split()[-1]))<1e-9,"spectral covariance")
    for r in m[8:10]:
        a,b,d,e=map(float,r.split()[2:6])
        det=a*e-b*d
        need(abs(det-float(r.split()[-1]))<1e-9 and det>1 and
             max(hypot(a+s*d,b+s*e) for s in (-1,1))<1.40*det,"Fourier shifts")
    need(len(m)==11 and m[-1]==t[-1]=="PASS" and
         3.8*1.17*2*sqrt(12)/1.85+2.8<20,"marginal stability")
    print("Three packets: two marginal pairs, nine reports, 36 roots, calibration, loss and bounds OK")


def single_shot():
    """Independently contract the 032 reader with the 033 dual and binary decoders."""
    import ast
    from math import exp, pi, sqrt
    path=PHASES/"phase-033-single-shot"
    source=read(path/"checks"/"visibility.py")
    table=[ast.literal_eval(k.value) for k in ast.parse(source).body
           if isinstance(k,ast.Assign) and isinstance(k.targets[0],ast.Name)
           and k.targets[0].id=="table"]
    original=read(PHASES/"phase-032-three-packets"/"experiments"/"nine.txt").splitlines()
    start=next(i for i,v in enumerate(original) if v.startswith("nine f "))+1
    need(table==["\n".join(original[start:start+9])],"reader transfer")
    def numbers(t,k=0): return list(map(float,t.split()[k:]))
    def receipt(n): return read(path/"experiments"/(n+".txt")).splitlines()
    def dot(x,y): return sum(a*b for a,b in zip(x,y))
    data=receipt("visibility")
    def row(name):
        z=[x for x in data if x.startswith(name+" ")]
        need(len(z)==1,"single-shot receipt "+name)
        return z[0]
    B=[numbers(v) for v in original[start:start+9]]
    u,v,w,z=numbers(next(t for t in original if t.startswith("Gram fX")),3)
    P=[1-w*w-z*z,1-u*u-v*v,1,w*u+z*v,z*u-w*v,-u,v,-w,z]
    P=[a/(1-u*u-v*v-w*w-z*z) for a in P]
    dual=[]
    for j in range(9):
        line=numbers(row("dual "+str(j+1)),2)
        a,b,c,d,e,f,g,h,l=line
        need(abs(a+b+c+2*(u*f-v*g+w*h-z*l)-1)<3e-10 and
             all(abs(dot(r,[1,b,d,e,c,f,g,h,l])-(i==j))<2e-10 for i,r in enumerate(B)),
             "single-shot dual")
        dual.append(line)
    need(min(numbers(row("cone"),1))>10 and numbers(row("all rays"),2)==[24.017714,24.017715],
         "single-shot cone")
    need(numbers(row("replacement all"),5)==[.83,23.59,.80,24.72] and
         numbers(row("T replacement"),3)[0]<-2e-7,"hidden loss")
    for i,tag in enumerate(("E","T","X")):
        E=numbers(row(tag+" event"),4 if i else 2)
        bits=numbers(row(tag+" 20-bit"),2)
        mass,gap=numbers(row(tag+" mass and gap"),4)
        need(len(E)==len(bits)==9 and abs(dot(P,E)/3-mass)<2e-10 and
             all(n==int(n) and 0<n<2**20 and abs(n/(2**20)-.959*mass-.041*dot(D,E))<5.1e-7
                 for n,D in zip(bits,dual)),"single-shot binary decoder")
        if not i:
            need(abs(E[3]-2/pi)<1e-9 and abs(E[0]-.5)<1e-9,"spectral bins")
        else:
            A=numbers(row(tag+" certified"),2)
            need(A==([23.643840,23.643842,81,11,0] if i==1 else
                      [23.611498,23.611501,153,9,1081]) and
                 numbers(row(tag+" obstruction"),3)[0]<-5e-7,"continuum margins")
            m,g,n,k=numbers(row(tag+" mixed delayed"),5)
            need(abs(mass-m)<1e-10 and abs(g-E[1])<1e-10 and abs(dot(dual[6],E)-n)<3e-9
                 and abs(1-n/m-k)<2e-8 and k>23.54,"finite obstruction")
        contrast=[(r[2] if i==0 else r[1]-r[4]) for r in B]
        need(abs(dot(contrast,bits)/(2**20)-gap)<1.1e-6 and
             abs(.041*(E[3] if i==0 else E[1]-E[2])-gap)<1e-10 and gap-.00101>.015,
             "finite gap on original reports")
    need("flag interval costs < 8, row 7 > -6" in data and data[-1]=="PASS" and
         .17+.13*(.66-.17*1.26)>.20 and 6*exp(-250000*.0075**2)<5e-6,"flag and sampling")
    shape=receipt("tails")
    need(len(shape)==3 and shape[1].endswith("203 inclusive 204") and
         shape[2].endswith("11873580 at m 203"),"cosine zeros")
    free=receipt("free")
    for j in range(2):
        x=2+6*j
        masses=[int(free[y].split()[-1]) for y in range(x,x+3)]
        p=sum(masses)/3e9-.0002
        top=int(free[x+4].split()[-1])
        need(min(masses)>970000000 and max(masses)<=1000000000 and
             int(p*1e6)==int(free[x+3].split()[-1]) and
             0<top-1e6*(1+sqrt(3))/(1+3*p)<1 and top==[688904,692244][j],
             "free parent witness")
    print("Single shot: parent, duals, tail witnesses, polynomial bounds, flag and three binary trials OK")


def full_record():
    """Cross-check transfers, error budgets, decisions and the signed trial."""
    import ast
    from math import exp, sqrt
    p=PHASES/"phase-034-full-record"
    def rows(path,name): return read(path/"experiments"/(name+".txt")).splitlines()
    def line(r,k): return next(x for x in r if x.startswith(k))
    def num(t,k=0): return list(map(float,t.split()[k:]))
    def close(a,b,t): return len(a)==len(b) and all(abs(x-y)<t for x,y in zip(a,b))
    nine=rows(PHASES/"phase-032-three-packets","nine")
    prev=rows(PHASES/"phase-033-single-shot","visibility")
    f=rows(p,"channel")
    g=rows(p,"upper")
    need(len(f)==27 and len(g)==29 and f[-1]==g[-1]=="PASS","034 receipts")
    gram=[a/1e14 for a in num(f[0],1)]
    j=nine.index(line(nine,"seven f "))
    need(close(gram,num(line(nine,"Gram fX "),3),7e-13) and
         close([a/1e12 for a in num(f[1],1)],num(nine[j-1]),1.1e-12),
         "034 QN1 transfer and aggregate rejection")
    need(f[2].startswith("reports 8626 ") and int(f[2].split()[-1])>1e9 and
         1-2e-12<float(f[3].split()[-1])/1e12<=1, "034 weights and dual")
    constants={k.targets[0].id:ast.literal_eval(k.value)
               for k in ast.parse(read(p/"checks"/"channel.py")).body
               if isinstance(k,ast.Assign) and isinstance(k.targets[0],ast.Name)
               and k.targets[0].id in ("Ztext","EVENTS","IMPULSE")}
    z=[num(t) for t in constants["Ztext"].splitlines()]
    need(len(z)==8 and all(len(t)==9 and sum(map(abs,t))<1 for t in z)
         and abs(sum(t[k+1] for k,t in enumerate(z))-1)<1e-14,"034 score domain")
    upper=float(f[4].split()[4])/1e12
    residual=[v for t in f[6:14] for v in num(t)]
    size=sqrt(sum(v*v for v in residual))
    norm=int(f[14].split()[-1])
    err=1.4e-8+3*.817*5e-9
    need(len(residual)==72 and abs(size-norm)<6 and norm<=13318 and
         .08741578<upper and (upper+sqrt(8)*4.5e-8+1e-18)/(1-1e-14)<.08741630
         and err<2.7e-8,"034 response bracket")
    for base,target,e,d,tau in [(.08741593,.08741578,2.7e-8,2.7e-8,2e-10),
                                (.08741578,.0837,.000817,sqrt(3)*.000817,0)]:
        a=target/base
        q=a*(e+.817*d/base)/(1-d/base)
        need(q+a*tau<(1-a)/3 and (tau==0 or q+(1-a)*.817<1.7e-6),"034 exact repair")
    margin=.005-1e-12-9*1.001*(6*6e-8+9*5e-9)-9*7*2.001*1.7e-6
    need(f[15]=="tensor pivots 51 54 thresholds 1e-6 0.005" and
         margin>.0047>6*sqrt(14)*.0002 and .08761578>.08741630,
         "034 real-product correction")
    a,b,c,d,e,h,k,m,n=num(line(prev,"dual 7 "),2)
    need(num(constants["IMPULSE"])==[a,b,c,d,e,h,k,m,n],"034 dual 7")
    probe=[1,b,d,e,c,h,k,m,n]
    mass=abs(a)+abs(b)+abs(c)+2*sum(map(abs,(d,e,h,k,m,n)))
    need(round(mass*1e6)==int(f[16].split()[-1]) and mass<25 and
         a*a+b*b+c*c+2*1.004**2*sum(i*i for i in (d,e,h,k,m,n))<140
         and 4*exp(-1e6*.045**2/140)<.0000022,"034 probe budget")
    x,y,u,v=gram
    for j,tag in enumerate("ETX"):
        event=num(line(prev,tag+" event "),-9)
        need(event==num(constants["EVENTS"].splitlines()[j]),"034 event source")
        a,b,c,d,e,h,k,m,n=event
        mu=num(line(prev,tag+" mass and gap "),-2)[0]
        target=[.92*mu+.08*a]+[.08*t for t in (b-a,d,e,c-a,h-2*x*a,k+2*y*a,m-2*u*a,n+2*v*a)]
        t=17+3*j
        low,high,rej=map(int,f[t].split()[2:5])
        meas=[s/1e9 for s in num(f[t+1],4)]
        signed=[s/1e9 for s in num(f[t+2],4)]
        need(f[t].startswith(tag+" cutoffs ") and 0<low<=rej<=high<2**20 and
             close(meas,target,1e-6) and close(signed,[sum(a*b for a,b in zip(probe,y0))
             for y0 in (meas,target)],2e-8) and (signed[0]>.5 if j==0 else signed[0]+.0126<-.108),
             "034 bin or witness "+tag)
    caps=[]
    for j in range(9):
        raw,intercept,slope,cost=num(g[2+3*j],2)
        cap=num(g[3+3*j],2)
        reals=[1e6*(raw-intercept+2e-6+eps*cost)/(slope-1e-6) for eps in (0,.0005)]
        need(slope>1e-6 and len(cap)==2 and all(-.003<a-b<1.003 for a,b in zip(cap,reals)),
             "034 decision menu")
        caps.append(cap)
    need(caps[0]==[228871,230561] and all(x[0]>caps[0][0] for x in caps[1:]),"034 spectral cap")
    print("Full record: raw transfer, response, tensor margin, spectral caps and trial OK")


def alphabet():
    """Independently check the discrete transfer, witness and certificate margins."""
    import ast
    from math import exp, sqrt
    p=PHASES/"phase-035-alphabet"
    def receipt(n):return read(p/"experiments"/(n+".txt")).splitlines()
    def constants(n,names):
        return {x.targets[0].id:ast.literal_eval(x.value)
                for x in ast.parse(read(p/"checks"/(n+".py"))).body
                if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
                and x.targets[0].id in names}
    def prefix(r,s):return next(x for x in r if x.startswith(s))
    def num(t,k=0):return list(map(int,t.split()[k:]))
    def dot(a,b):return sum(i*j for i,j in zip(a,b))
    def close(a,b,tol):return len(a)==len(b) and max(abs(x-y) for x,y in zip(a,b))<tol
    m,a,s,b=map(receipt,("table","assignment","spectra","lower"))
    need(all(r[-1]=="PASS" for r in (m,a,s,b)), "035 receipts")
    codes=constants("table",{"TABLE"})["TABLE"]
    need(len(codes)==8625 and sha256(codes.encode()).hexdigest()==m[0].split()[1]
         and [codes.count(str(i)) for i in range(9)]==num(m[1],1),"035 encoder")
    raw=read(PHASES/"phase-034-full-record"/"experiments"/"channel.txt").splitlines()
    need(close(num(m[2],1),[t/100 for t in num(raw[0],1)],.51) and
         close(num(m[13]),num(raw[1],1),5),"035 overlaps and rejection")
    d=constants("assignment",{"data","rays","EVENTS","IMPULSE"})
    need(d["data"].splitlines()==m[4:14] and d["rays"]==constants("spectra",{"TABLE"})["TABLE"],
         "035 rounded input and direction matrices")
    rows=[num(x) for x in m[4:14]]
    null=num(a[0],3)
    need([sum(col) for col in zip(*rows)]==[10**12]+[0]*8 and
         len(null)==10 and min(map(abs,null))>22000000 and
         max(abs(dot(col,null)) for col in zip(*rows))<2*10**12,"035 null")
    pairs=[(i,j)for i,x in enumerate(null)if x>0 for j,y in enumerate(null)if y<0]
    need(len(pairs)==25 and pairs==[tuple(map(int,x.split()[:2])) for x in d["rays"].splitlines()]
         and s[0]=="tests 25 cost 10.99" and [num(x,1)for x in s[2:7]]==
         [[54,2],[56,2],[971,3],[5142,4],[84224,11]],"035 coverage")
    need(max(num(a[1],5))<=150 and max(num(a[2],5))<=150 and
         max(num(a[3],5))<=24 and max(num(a[5],2))<=68 and
         sum(num(a[6],3))<110 and max(num(a[6],3))<=26 and
         int(a[7].split()[-1])<=70,"035 caps")
    for j in range(3):
        l,h,mass=[v/1e9 for v in num(a[9+j],-3)]
        e=.00045 if j==0 else .041+27*(3-mass+.000367+.0000041)
        need(2.99994<mass<3.00001 and min(l,h)-e-.000005>.15,"035 mass budget")
    eta=.01075
    need(sqrt(3)*1.005*(sqrt(150)+3e-10)<21.4 and 21.4*.0005+24*1.1e-9<eta
         and 11.12*(1+eta*6.81/(1-2*eta))<11.96<12,"035 drift bound")
    old=read(PHASES/"phase-033-single-shot"/"experiments"/"visibility.txt").splitlines()
    need(d["IMPULSE"]==" ".join(prefix(old,"dual 7 ").split()[2:]),"035 probe transfer")
    f=list(map(float,d["IMPULSE"].split()))
    weight=[1,f[1],f[3],f[4],f[2],*f[5:]]
    x,y,u,v=[t*1e-12 for t in num(m[2],1)]
    for j,tag in enumerate("ETX"):
        event=prefix(old,tag+" event ").split()[-9:]
        need(event==d["EVENTS"].splitlines()[j].split(),"035 event transfer")
        g,h,k,w,l,i,r,o,t=map(float,event)
        vec=[g,h-g,w,l,k-g,i-2*x*g,r+2*y*g,o-2*u*g,t+2*v*g]
        mu=float(prefix(old,tag+" mass and gap ").split()[-2])
        for z,vis in enumerate((1/12,.08)):
            loc=12+4*j+2*z
            bits=num(a[loc],3)
            measured=[dot(c,bits)/(2**20*1e12) for c in zip(*rows)]
            target=[(1-vis)*mu+vis*g]+[vis*v0 for v0 in vec[1:]]
            signed=[v0/1e9 for v0 in num(a[loc+1],-2)]
            need(min(bits)>0 and max(bits)<2**20 and len(bits)==10 and
                 close(measured,target,2e-6) and close(signed,[dot(weight,z0)for z0 in
                 (measured,target)],2e-9) and (j==0 or signed[0]+.0126<-.108),
                 "035 trial "+tag)
    need(4*exp(-1e6*.045**2/140)<.0000022,"035 sampling budget")
    witness=constants("lower",{"PRICE","CUTS","MATRIX"})
    price=witness["PRICE"]
    mat=witness["MATRIX"]
    norm,base=int(b[1].split()[3]),int(b[1].split()[-1])
    peak=int(b[2].split()[2])
    cap=base/1e12+8*((peak+norm)/1e17+4e-6)
    need(len(price)==8625 and len(mat)==56 and sum(mat[::8][:7])==1000000001000
         and len(witness["CUTS"])==205 and sum(price)==base
         and b[0]=="directions 205 live vertices 259276 total 736523"
         and 0<float(b[3].split()[-1])-cap<2e-10 and cap<1
         and b[4]=="cost > 12.125" and .08<.999/12.1255<8/97<1/12,"035 clipping bound")
    r=receipt("robust")
    w=constants("robust",{"CUTS","MATRIX","PRICE","NEAR"})
    cuts=w["CUTS"]
    bins=[0,4097,24782,26830,47311,49359,49814,54934]
    counts=[sum(lo<=j<hi for j in cuts) for lo,hi in zip(bins,bins[1:])]
    need(len(set(cuts))==len(cuts)==450 and counts==[195,121,6,28,1,47,52]
         and set(w["NEAR"])=={i for i in cuts if 49359<=i<49814},
         "035 calibrated directions")
    norm,base=int(r[1].split()[3]),int(r[1].split()[-1])
    peak=int(r[2].split()[2])
    cap=base/1e12+8*(peak/1e17+1.001e-5*norm/1e12+4e-6)
    need(len(w["PRICE"])==8625 and sum(w["PRICE"])==base and
         len(w["MATRIX"])==56 and sum(w["MATRIX"][::8][:7])==10**12 and
         r[0]=="directions 450 live vertices 1312800 total 3610192" and
         (norm,peak)==(459797917509,2447595062816232) and
         r[2].endswith("trace 1") and 0<float(r[3].split()[-1])-cap<2e-10 and
         cap<.99929 and r[4]=="shifts 0.0214163490 0.0451230056" and
         r[5:]==["common visibility < 0.08 after drift","PASS"],"035 calibrated trace")
    need(720*615000**5*2001000<2**127 and 40320*615000**7*2001000<2**191 and
         5040*615000**6*(2001000*10**8+615000*1000000002)<2**191 and
         2e6*(1.4e-6/10.99+7*2.4e-6/10.99**2)<1 and
         7*10*(.5+1)<=105 and 1/12.500001<.08<1/12,"035 enclosure")
    print("Alphabet: ten necessary and sufficient, 450 calibrated cuts and 25 section tests OK")


def early_request():
    """Separate the two alphabets and recompute the numerical decision margins."""
    import ast
    from fractions import Fraction as F
    p=PHASES/"phase-036-early-request"
    def receipt(name):
        return read(p/"experiments"/(name+".txt")).splitlines()
    def constants(name,keys):
        return {x.targets[0].id:ast.literal_eval(x.value)
                for x in ast.parse(read(p/"checks"/(name+".py"))).body
                if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
                and x.targets[0].id in keys}
    def nums(s,start):return list(map(int,s.split()[start:]))
    a=constants("et",{"MATRIX","CUTS","PRICE"})
    e=receipt("et")
    planes=a["CUTS"]
    def axis(i):
        j=i-54934
        if i<=4096 or 0<=j<=32768:return 0
        if 24782<=i<26830 or j>=259995:return 3
        return 2 if 49814<=i<54934 or 137115<=j<=259994 else 1
    need(len(planes)==1260 and all(len(k)==17 and 0<=k[0]<319025 and
         not 26830<=k[0]<49359 and k[1]>0 and abs(k[10])==1 for k in planes)
         and [sum(axis(k[0])==j for k in planes)for j in range(4)]==
         nums(e[5],5)==[606,527,125,2],"036 ET axes and supports")
    need(len(a["MATRIX"])==56 and sum(a["MATRIX"][::8][:7])==10**12 and
         e[0]=="directions 1260 live vertices 6751582 total 21674585"
         and e[2].endswith("trace 1") and e[4]=="score floors 14.6406351833 20.6752997732"
         and e[6:]==["ET visibility < 0.08 after drift","PASS"],"036 ET guards")
    total,base,peak=[int(row.split()[i]) for row,i in [(e[1],3),(e[1],-1),(e[2],2)]]
    V=F(peak,10**18)+F(101*total,10**20)+F(4,10**6)
    cap=F(base,10**12)+8*V
    need(len(a["PRICE"])==8625 and sum(a["PRICE"])==base and
         (total,peak)==(459196924588,24275446001691520) and
         0<F(e[3].split()[-1])-cap<F(2,10**10) and cap<F(".99991")
         and V>F(".023") and .0005*21*22/11<=.0210001 and
         1-.0005*21*23/11.4>.978 and (22+.022*1.01)/.978<25 and
         1.005**2*(2.271*301+14)<726,"036 ET pricing")
    n=1250000
    b=4010000
    need(120*n**4*b<2**127 and 40320*n**7*b<2**191 and
         5040*n**6*(b*10**8+n*1000000002)<2**191 and
         4e6*(1.5e-6/11.2+7*1.5e-6/11.2**2)+.5<112/70,"036 integer envelope")
    x=receipt("px")
    c=constants("px",{"TABLE","IMPULSE","EVENTS"})
    table=c["TABLE"]
    need(len(table)==8625 and sha256(table.encode()).hexdigest()==x[0].split()[1]
         and [table.count(str(i))for i in range(8)]==nums(x[1],1),"036 PX code")
    rows=[nums(line,0) for line in x[3:12]]
    need([sum(col)for col in zip(*rows)]==[10**12]+[0]*8 and
         x[12:15]==["HS2 upper 130","l1 upper 23","eigen tenth 92"] and
         x[21:]==["squared norm upper 1298","X-tail 25 2","P 577 5","X 2010 5","PASS"],
         "036 PX domain")
    cost=12.06+.0100*(11.06+3*9.21)/.98
    need(0<int(x[19].split()[-1])/1e8-cost<1e-8 and cost<12.46<12.5 and
         19.9*.0005+23*1.1e-9<.01 and nums(x[20],-2)==[9624847,-1584528],
         "036 PX margin")
    old=read(PHASES/"phase-035-alphabet"/"checks"/"assignment.py")
    need(c["IMPULSE"] in old and c["EVENTS"] in old,"036 binary inputs")
    f=list(map(float,c["IMPULSE"].split()))
    probe=[1,f[1],f[3],f[4],f[2],*f[5:]]
    for i,expected in ((15,509333139),(17,-121084203)):
        bits=nums(x[i],2)
        achieved=[sum(b*y for b,y in zip(bits,col))/2**20/1e12 for col in zip(*rows)]
        out=nums(x[i+1],-2)
        need(len(bits)==9 and min(bits)>0 and max(bits)<2**20 and
             abs(sum(a*y for a,y in zip(achieved,probe))*1e9-out[0])<.51 and
             out[1]==expected and abs(out[0]-expected)<=1+1e9*2**-21*
             sum(abs(sum(x*y for x,y in zip(row,probe)))/1e12 for row in rows),
             "036 signed control")
    print("Early request: ET price contradiction, PX construction and loss of time response OK")


def marginal_error():
    """Cross-check the 037 decision, finite bins, simplex slopes and absolute TV budgets."""
    import ast
    from fractions import Fraction as F
    from math import exp, pi, sqrt
    p=PHASES/"phase-037-marginal-error"
    def receipt(name):
        return read(p/"experiments"/(name+".txt")).splitlines()
    def literals(path,keys):
        return {x.targets[0].id:ast.literal_eval(x.value)
                for x in ast.parse(read(path)).body
                if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
                and x.targets[0].id in keys}
    def tail(s,n):
        return list(map(int,s.split()[-n:]))
    v=receipt("eight")
    masks=literals(p/"checks/eight.py",{"masks"})["masks"]
    need(len(set(masks))==6 and all(len(m)==16 and set(m)=={"0","1"} for m in masks)
         and len(v)==12 and all(len(t.split())==8 for t in v[1:9]) and
         all(tail(t,8)[0]==tail(t,8)[3]==0 for t in v[1:7])
         and tail(v[7],8)[0]==955475135 and tail(v[8],8)[3]==440880472 and
         v[9:]==["squared trace norm constant < 331",
                 "event rows 8 inverse identities 64 corners 256",
                 "eight reports at 0.08 visibility have worst marginal TV above 0.00439"]
         and 332*(F(".00439")/F(".08")+F("8e-9"))**2<1,"037 eight-message floor")
    out=receipt("error")
    c=literals(p/"checks/error.py",{"TABLE","IMPULSE","EVENTS"})
    tab=c["TABLE"]
    old=read(PHASES/"phase-036-early-request/checks/px.py")
    need(c["IMPULSE"] in old and c["EVENTS"] in old and
         len(tab)==8625 and sha256(tab.encode()).hexdigest()==out[0].split()[1]
         and [tab.count(str(i)) for i in range(8)]==tail(out[1],8),"037 encoding")
    M=[tail(t,9) for t in out[3:12]]
    need([sum(col) for col in zip(*M)]==[10**12]+[0]*8 and
         out[12:15]==["HS2 upper 135","l1 upper 24","dual lower upper diameter x 100 -670 948 1320"]
         and 18*.0005+24*1.1e-9<.00901 and
         3*13.21*.00901/(1-2*.00901)+1e-6<.38,"037 transfer")
    f=list(map(F,c["IMPULSE"].split()))
    probe=[1,f[1],f[3],f[4],f[2],*f[5:]]
    for i,expected in [(15,509333139),(17,-182245903)]:
        bits=tail(out[i],9)
        measured=sum(F(b*e,2**20*1000)*x for row,b in zip(M,bits) for e,x in zip(row,probe))
        obs=tail(out[i+1],2)
        need(min(bits)>0 and max(bits)<2**20 and abs(measured-obs[0])<F(".51")
             and obs[1]==expected and abs(obs[0]-expected)<1000,"037 binary comparison")
    need(out[19:24]==["E 566 5","shared masses floor x 1e6 12855 232729",
             "bins rows checked 1836","minimum inside outside x 1e12 20987 54423173",
             "time subdivisions 54680 13"] and 9*12*17==1836,"037 partition")
    n=tail(out[24],9)
    need(n==[119,162245,797046,496866,125430,1,618122,960592,1]
         and out[25:]==["weighted ceiling x 1e12 424000","output TV below x 1e12 435000","PASS"]
         and 16/(.995*3*pi*768**3)<4e-9 and max(n)*.0005001+424001+10000<435000
         and .0005*(1-.012)+435e-9+205/2**28<.0005
         and 2*exp(-2*250000*.07**2/140)<6e-8,"037 TV budgets")
    digital=receipt("digital")
    need(len(digital)==23 and digital[-1]=="PASS","037 digital receipt")
    for offset,tag,nbin,diam,limit in [(0,"E",16,125817677,234531),(11,"T",205,150649628,281145)]:
        laws=[]
        for j in range(9):
            line=digital[offset+j].split()
            cuts=[0]+list(map(int,line[2:]))+[2**28]
            need(line[:2]==[tag,str(j)] and len(cuts)==nbin+1 and
                 cuts==sorted(cuts),"037 ordered cumulative probabilities")
            laws.append([b-a for a,b in zip(cuts,cuts[1:])])
        need(max(sum(abs(a-b)for a,b in zip(x,y))for x in laws for y in laws)==2*diam
             and digital[offset+9:offset+11]==[f"{tag} diameter units {diam}",
                                              f"{tag} TV upper x 1e9 {limit}"]
             and 0<F(limit,10**9)-(F(nbin,2**29)+F("1e-7")+
                        F(".0005001")*F(diam,2**28))<F("1e-9")
             and limit<500000,"037 frozen digital diameter")
    cuts=literals(PHASES/"phase-036-early-request/checks/et.py",{"CUTS"})["CUTS"]
    ids={t[0] for t in cuts}
    es={i for i in ids if i<=4096 or 54934<=i<=87702}
    lim={i for i in ids if 24782<=i<26830 or i>=314929}
    far={i for i in ids if 49814<=i<54934 or 192049<=i<=314928}
    need(len(ids)==1249 and len(es)==602 and len(far)==125 and lim=={26039,317388}
         and es & {0,4096,54934,87702}=={4096}
         and 26039-24782==1257 and 317388-314929==2459,"037 ET event inventory")
    s=3.141e6
    u=1.01*(3.5e-10+560e-5/s+80000/s**2)
    lin=1.01*(3.5e-5+548/s)
    rel=2*u/.64+((u+lin)/.64)**2
    need(u<1.04e-8 and lin<2.12e-4 and 6*rel/(1-rel)<1e-6
         and 3*1.01*sqrt(3)*1.8e-7/(.99*.999)<1e-6
         and 4e-5*.63**2*(1.5/(3.142e6)**2)**2/19>1.8e-32
         and (.99*.999)**2*3.6e-15*1e-16/19>1.8e-32,"037 direction approximation")
    k=F("8e-6")
    need(F("1e-6")+F("12.5e-38")/F("1.8e-32")<k and
         1-(F(".2415")+47*k)/F("11.4")>F(".978") and
         F(".9999050446")+104*k/11<1,"037 robust lower bound")
    print("Marginal accuracy: eight-report obstruction, 204 bins plus exterior, drift and TV bounds OK")


def common_accuracy():
    """Independent bookkeeping for phase 038. The replay reconstructs the envelopes."""
    import ast
    from fractions import Fraction as F
    from math import exp
    p=PHASES/"phase-038-common-accuracy"
    def constants(path):
        return {x.targets[0].id:ast.literal_eval(x.value)
                for x in ast.parse(read(path)).body
                if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
                and x.targets[0].id in ("TABLE","EVENTS","IMPULSE")}
    o=read(p/"experiments/common.txt").splitlines()
    need(len(o)==38 and o[-1]=="PASS","038 receipt")
    old=PHASES/"phase-037-marginal-error"
    a=constants(p/"checks/common.py")
    b=constants(old/"checks/error.py")
    t=a["TABLE"]
    need(len(t)==8625 and set(t)==set("01234567") and t!=b["TABLE"]
         and o[0]=="Table "+sha256(t.encode()).hexdigest()
         and o[1]=="Counts "+" ".join(str(t.count(str(j))) for j in range(8))
         and a["EVENTS"]==b["EVENTS"] and a["IMPULSE"]==b["IMPULSE"],"038 lookup")
    mask=read(old/"experiments/eight.txt").splitlines()[5].split()
    r=int(o[2].split()[-1])
    need(0<r and F(r+1,10**12)+F("1.1e-9")<F(".149") and
         F(int(mask[6])-1,10**9)>F(".52161") and
         F(".0005")*F(".08")*F(".52161")>F(".000070")*2*F(".149"),
         "038 two replacement channels")
    A=[list(map(int,row.split())) for row in o[4:13]]
    need(all(len(row)==9 for row in A) and list(map(sum,zip(*A)))==[10**12]+[0]*8
         and o[13:16]==["HS2 upper 119","l1 upper 23","dual lower upper diameter x 100 -670 948 1320"],
         "038 response")
    for j,(axis,panels,tail) in enumerate(zip("ETX",(24,247,51),(0,10000,7000000))):
        i=16+3*j
        cuts=list(map(int,o[i].split()[2:]))
        spread=int(o[i+1].split()[-1])
        vals=list(map(int,o[i+2].split()[-2:]))
        need(o[i].startswith(axis+" 20-bit ") and len(cuts)==9 and 0<min(cuts)<=max(cuts)<2**20
             and max(cuts)-min(cuts)==spread and 2e-6+.0005*spread/2**20<.000188
             and abs(vals[0]-vals[1])<1000 and vals[1]==(509333139,-182245903,-121084203)[j],
             "038 thresholds")
        i=25+4*j
        n=list(map(int,o[i+1].split()[3:]))
        w,c=map(int,(o[i+2].split()[3],o[i+2].split()[-1]))
        need(o[i].startswith(axis+" panels leaves depth "+str(panels)+" ") and
             len(n)==9 and min(n)>0 and 0<w<=max(n) and 360000<c<1000000,"038 panels")
        cal=w+1+tail+F(".0005001")*max(n)
        fr=cal+500000000*(1-F(c*10**6,10**12+max(n)+tail))
        need(list(map(int,o[i+3].split()[-2:]))==[int(cal)+1,int(fr)+1]
             and cal<25000000 and fr<336000000,"038 calibrated and frozen bounds")
    need(2*7.66*(250/210)**2<22 and 4*exp(-2*500000*.045**2/140)<.0000022,
         "038 tail and trial")
    print("Common reader: both requests, calibration separation and three controls OK")


def training_cost():
    """Independent checks of the learning bounds and electronic contrast."""
    from fractions import Fraction as F
    from math import cos, exp, log1p, pi, sqrt
    p=PHASES/"phase-039-training-cost"
    atk=read(p/"experiments/attacks.txt").splitlines()
    fit=read(p/"experiments/learn.txt").splitlines()
    old=read(PHASES/"phase-038-common-accuracy/experiments/common.txt").splitlines()
    need(len(atk)==14 and len(fit)==5 and atk[-1]==fit[-1]=="PASS","039 receipts")
    need(int(atk[0].split()[-1])==int(old[2].split()[-1])==148921298946,"039 TX")
    mask=atk[1].split()[-1]
    xs=[.05+(2*i+1)/128 for i in range(128)]
    need(mask=="".join(str(int(cos(2*pi*x+32*sqrt(x))>0)) for x in xs)
         and int(atk[2].split()[-1])==633881948
         and 2*(pi**2/2*1.001+pi*78+78**2+716)<20000,"039 event")
    need(.0005*.6*(.08*.633-2.02*.00005)>2*.9995*.149*.00005
         and (1-sqrt(.19))/.0001>5641 and 3*(3-1)+3==9,"039 probe design")
    t=.000518
    v=t*t*.189
    e=.00005
    slope=.08*.633-2.02*(e+2*v)-2e-7-.053*(.04+e+2*v)
    need([int(atk[i].split()[-1]) for i in [3,6,7]]==[43248952803,2685131,int(1e9*slope)]
         and 2*t*slope>e*(1+v) and sqrt(v)<.0005,"039 weighted direction")
    for i,n,z in [(8,8180000,2*v),(12,2425977,2*.437*.0006258**2)]:
        lo=int(atk[i].split()[-1])/1e12
        need(int(atk[i].split()[2])==n and .19<lo<exp(2*n*log1p(-z))+1e-13
             and exp(2*n*log1p(-z))-lo<2e-10,"039 adaptive test")
    need([int(x) for x in atk[9].split()[-2:]]==[999331887792,256832517]
         and [int(x) for x in atk[10].split()[-2:]]==[307932318,999802749626]
         and .08*.99888*(2*.0006258-(2*.0006258)**3/6)>.0001,"039 Fourier controls")
    m=2700000000
    d=.0000628
    R=.0000252
    eta=.0005*17.02+24*1.1e-9+.00088
    need(int(fit[0].split()[-1])==891 and int(fit[1].split()[1])==9*m
         and int(fit[1].split()[-1])==round(eta*1e10)
         and 38000**2*891e-12>1 and 3*13.21*eta/(1-2*eta)+1e-6<.38,
         "039 transfer")
    ceilings=[int(x)*1e-9 for x in fit[2].split()[-3:]]
    x=4*m*d*d
    terms=[255*(x/9)**4*2.18*exp(-(x-9)/2),4590*exp(-2*m*.00088**2/161),
           38000/.85*exp(-17*m*R*R/2)]
    need(all(0<a-b<1.001e-9 for a,b in zip(ceilings,terms)) and sum(ceilings)<.035083
         and int(fit[3].split()[2])==54000000000 and int(fit[3].split()[-1])==40199220,
         "039 confidence")
    caps=[int(old[i].split()[-2])*1e-12 for i in (28,32,36)]
    need(caps[0]+R+2*d*eta*.624<.000049950 and max(caps[1:])+.624*d<.000049851
         and max(caps)+.624*.0000416<e and 1+2*.000093-.376970<.624,
         "039 learned TV")
    a=[list(map(int,l.split())) for l in old[4:7]]
    _,b,_,_,c,_,_,z,_=[F(sum(x),10**12) for x in zip(*a)]
    g=F("-.000762402883")
    gap=(z-g*(b+c))/(1-g*g)
    need(abs(gap-F(".11012933"))<F("1e-8") and gap-F(".001001")>F(".109")
         and exp(-5000*.054**2)<5e-7 and 9*m/10**7==2430 and m<2**32,
         "039 trial")
    print("Calibration: fixed-menu obstruction, adaptive floors, nine-state learner and contrast OK")


def learning_refinement():
    """Reconstruct adaptive and sufficient budgets independently of the two drivers."""
    from math import erfc, exp, log, sqrt
    p=PHASES/"phase-039-training-cost"/"experiments"
    a=read(p/"price.txt").splitlines()
    b=read(p/"tighter.txt").splitlines()
    need(len(a)==13 and len(b)==11 and a[-1]==b[-1]=="PASS","039 continuation receipts")
    need([int(x) for x in a[0].split()[-6:]]==
         [-10803698,-14488808,7119290,15725592,634279313,13761935],"039 mask moments")
    need(a[3].split()[-1]=="6907003" and "3349" in a[3],"039 quantization")
    params=[
        (1,"raw-EP",.88,.00008,.0002006,18200000,.6337,2.27,162494199),
        (4,"eight-EP",.88,.00009,.0001964,19100000,.6337,2.27,155587195),
        (6,"raw-TX",.01,.00014,.000353,5000000,.999,2,951586683),
        (8,"table-EP",.97,.0001,.0001374,40000000,.63388,2.02,76573834),
        (10,"table-TX",.75,.0001,.0001278,46400000,.999,2,158765819)]
    e=.00005
    for i,tag,f,s,t,n,h,w,j in params:
        row=a[i].split()
        obs=a[i+1].split()
        pair=tag=="raw-TX"
        m=0 if pair else t
        sd=.04 if tag.endswith("TX") else .08*sqrt(((1-f)*.32**2+(1+f)*.011**2)/.995)
        sigma=sqrt((.08*h-w*(e+s))**2/(j*1e-9)-(sd+e+s)**2)
        need(row[0]==tag and int(row[5])==j and abs(int(row[-1])*1e-9-sigma)<4e-9
             and 2*t*sigma>e*(1+s) and int(obs[1])==n and
             int(obs[5])==round((t+m+s)*1e9)<500000,"039 slope or drift "+tag)
        r=t/(sqrt(s)-m)
        d=4*t*t/(1-m*m/s)
        c=.02
        v=c+n*d
        I=d/sqrt(c)+2*(sqrt(v)-sqrt(c))
        J=d/c+log(v/c)
        K=d/c**1.5+2*(1/sqrt(c)-1/sqrt(v))
        value=erfc(sqrt(v/2))-r*(.399*r*I+.0807*J)/(1-r*r)**2.5-.1*d*(I+K)
        floor=int(obs[-1])*1e-12
        need((.1 if pair else .075)<floor<value<floor+.00016,"039 overlap "+tag)
    need(len(b[0].split()[3:])==9 and max(map(int,b[0].split()[3:]))==30296488
         and int(b[1].split()[-1])==10475153<10480000,"039 energy interpolation")
    m=1100000000
    eta=16.86*.0005+24*1.1e-9+.00097
    d=.000105
    need(int(b[2].split()[1])==9*m and int(b[2].split()[-1])==round(1e10*eta)
         and eta/(1-2*eta)<.0096 and 9*m/1e7==990,"039 tighter schedule")
    x=4*m*d*d
    tails=[255*(x/9)**4*2.33*exp(-(x-9)/2),4590*exp(-2*m*.00097**2/161)]
    for i,tag,k,L,r,c in [(3,"E",17,15910,38.2,10480000),(5,"T",13,228,44.3,4330310),
                          (7,"X",13,248,38,10663247)]:
        R=r*1e-6
        need(b[i].split()[0]==tag and int(b[i].split()[-1])*L**2>1e18
             and (81+k*m*R*R)/900<.15 and 30*sqrt(k/m)<.004,"039 Gram test "+tag)
        risk=c*1e-12+R+2*d*eta*.624+1e-11
        need(int(b[i+1].split()[-1])==int(risk*1e12)+1<50000000,"039 risk "+tag)
        tails.append(L*exp(-k*m*R*R/2)/.85)
    need([int(z*1e9)+1 for z in tails]==list(map(int,b[9].split()[-5:]))
         and sum(tails)<.045302774,"039 tighter tails")
    print("Training refinement: grouped scores, finite overlaps, clipping and risk bounds OK")


def simultaneous_training():
    """Cross-check the rejection penalty, seven alternatives and the common learner."""
    from math import comb, erfc, exp, sqrt
    from fractions import Fraction as F
    p=PHASES/"phase-039-training-cost"/"experiments"
    a,b,c=[read(p/(name+".txt")).splitlines() for name in ("share","packing","angles")]
    need([len(a),len(b),len(c)]==[10,14,13] and a[-1]==b[-1]==c[-1]=="PASS",
         "039 common receipts")
    need(int(a[0].split()[-1])==585300797308 and int(a[1].split()[-1])==136000000,
         "039 dedicated rejection")
    rows=[[float(x)*1e-9 for x in row.split()] for row in
          read(PHASES/"phase-037-marginal-error"/"experiments/eight.txt").splitlines()[1:8]]
    rows.append([float(x)*1e-9 for x in a[2].split()[-8:]])
    need(abs(rows[7][0]-(.000307932318-.04051498815))<1e-9
         and abs(rows[7][3]-(.999802749626-.04051498815))<1e-9,"039 X contrasts")
    alpha=[float(x)*1e-6 for x in a[4].split()[-8:]]
    q=[float(x)*1e-12 for x in (p.parent.parent/"phase-038-common-accuracy"/
                               "experiments/common.txt").read_text().splitlines()[12].split()[1:]]
    need(max(abs(sum(u*t*.08 for u,t in zip(alpha,z))-w) for z,w in zip(zip(*rows),q))
         <1.1e-7 and int(a[3].split()[-1])==63431510,"039 common coordinates")
    for row,e in zip(a[5:7],(0,.00005)):
        norm=63.431510
        bound=(sum(map(abs,alpha))+8*norm*2.3e-9)/(1-8*norm*(2.02*e+8e-10))
        need(abs(int(row.split()[5])*1e-6-bound)<6e-6 and
             abs(int(row.split()[-1])*1e-12-.136/bound**2)<5e-10,"039 excess bound")
    need(list(map(int,a[7].split()[-8:]))==[1721,1476,1291,1380,5422,3179,7262,6814]
         and int(a[8].split()[2])==10000000 and int(a[8].split()[-1])==370
         and .00046195-2*.00051*.087>.00037 and exp(-8*1e7*.00025**2)<.00674,
         "039 word variance test")
    for k,row in enumerate(b[:6]):
        f=row.split()
        need(int(f[1])==30*k and 2000<int(f[3])<2150 and int(f[8])>637200000 and
             int(f[-1])<900000,"039 directional guard")
    gap=.08*.6372-.00055*2.36-2e-7-.03*(.08*.12+.00055)
    need(round(gap*1e12)==int(b[6].split()[4]) and int(b[6].split()[-1])==499800
         and 2*.000206*gap>.00005*(1+2*.0000439)*.405,"039 packing")
    for row,cut,s,t,y,k,r0 in zip(b[7:13],[23600000,20000000,20900000,5400000,42900000,49500000],
            [43.9,78,78,90,60,64],[206,200.48,196.15,351.70,137.08,127.60],
            [.753,.28,.28,0,.28,.28],[6,2,2,1,2,2],[.0185,.0085,.008,.0105,.006,.005]):
        s*=1e-6
        t*=1e-6
        r=t/(sqrt(s)-(t if k>1 else 0))
        L=s/(4*t*t*(1+r))-3
        beta=1/3 if k>1 else 0
        A=1+.75/L if beta else 1
        h=4*t*t*A
        v=r0+cut*h
        z=sqrt(v)
        I1=h/sqrt(r0)+2*(z-sqrt(r0))
        I3=h/r0**1.5+2*(1/sqrt(r0)-1/z)
        g=sum(exp(i*y)*erfc((z+i*y/z)/sqrt(2))/2 for i in (-1,1))
        lo=g-(.294*A/(36*(1-beta)*L)+.179*r*r/12)*I3/(1-r*r)**2-.1*h*(I1+I3)
        fl=float(row.split()[-6])*1e-12
        th=float(row.split()[-1])*1e-12
        need(int(row.split()[2])==cut and th<fl<=lo<fl+3e-6 and
             abs(th-.05*(exp(-y)+exp(y)/k))<2e-9,"039 weighted comparison")
    # Integrate J and J' after the change of variable z=1+(b-1)t.
    x=F(-723,1000)
    J=2*((x**22-1)/22-(x**21-1)/21)/(x-1)**2
    dJ=(2*x**20-2*J)/(x-1)
    need([int((J+(t-x)*dJ)*10**12) for t in [-1,1]]==list(map(int,c[0].split()[-2:]))
         and min(map(int,c[0].split()[-2:]))>1500000000,"039 Haar tangent")
    need(int(c[1].split()[1])==5310000000 and int(c[4].split()[-1])==10615316
         and max(map(int,c[2].split()[-9:]))==9861,"039 directional budget")
    for j,R,clip in zip((5,7,9),(37.5,43.8,42),(10.63,4.331,6.12)):
        risk=(F(str(R))+F(str(clip)))/10**6+2*F(".00015")*F(".00967")*F(".624")+F("1e-11")
        need(int(c[j].split()[-1])==int(risk*10**12)+1<50000000
             and int(c[j+1].split()[-1])>0,"039 directional errors")
    probs=list(map(int,c[11].split()[-5:]))
    need(sum(probs)==46196180<50000000 and 5310000000/1e7==531,
         "039 directional confidence")
    path=p/"consistency.txt"
    v=read(path).splitlines()
    need(len(v)==6 and v[0]==a[2] and v[-1]=="PASS","039 consistency receipt")
    masks=["1100001111000011","0000111100001111","0010100100110011",
           "0110010110011001","1001010101001011","0011010110101101"]
    for i,w,row,cap,prob,Y in [(1,10,[1,1,1,0,-2,1],2,1007346,2172974),
                              (3,2,[1,0,1,0,-1,0],1,863475,1027895)]:
        values=[sum(q*int(b) for q,b in zip(row,col)) for col in zip(*masks)]
        need(max(values)==cap and min(values)==-1 and sum(map(abs,row))==3*cap,
             "039 energy constraints")
        parts=v[i].split()
        need(int(parts[3])==w and int(parts[8])==prob and
             int(parts[-3])==Y>(cap+.02)*1e6 and int(parts[-1])==cap,
             "039 incompatible signed scores")
        lower=.85e-6*.0006*(.02/(3*cap))**2/(16.28 if w==10 else 17.16)
        need(int(v[i+1].split()[-1])==int(lower*1e18)>100,"039 strict excess")
    print("Common training: shared variance, probability consistency, packing and directional risk OK")


def joint_cost():
    """Independent endpoint checks for the fixed-alphabet calibration test."""
    from math import sqrt, exp, erfc
    folder=PHASES/"phase-039-training-cost"/"experiments"
    a,b,c=[read(folder/(f+".txt")).splitlines() for f in ("laws","coherent","paired")]
    need([len(a),len(b),len(c)]==[22,9,9] and a[-1]==b[-1]==c[-1]=="PASS","039 receipts")

    def overlap(s,t,n,y,c,k):
        pair=k==1
        r=t/(sqrt(s)-(0 if pair else t))
        d=4*t*t
        L=s/(d*(1+r))-3
        beta=0 if pair else 1/3
        A=1 if pair else 1+.75/L
        h=d*A
        v=c+n*h
        z=sqrt(v)
        g=sum(exp(i*y)*erfc((z+i*y/z)/sqrt(2))/2 for i in (-1,1))
        q=(.294*A/(36*(1-beta)*L)+.179*r*r/12)/(1-r*r)**2
        return (g-q*(h/c**1.5+2*(1/sqrt(c)-1/z))
                -.1*h*(h/sqrt(c)+2*(z-sqrt(c))+h/c**1.5+2*(1/sqrt(c)-1/z)))
    for start,w,signed,guards,expected in (
            (0,88,9537107,7439393,[(4010,141970111,359210481),(982,8091615,49990237),
                 (941,7684657,41421848),(4010,141970111,390159719),(4010,141970111,406154619)]),
            (11,99,70230,765835137,[(3605,117546414,940539050),(365,1303028,79507009),
                 (355,1205784,75830073),(3605,117546414,940539050),(3605,117546414,1010075288)])):
        ls=a[start:start+10]
        L=2+200//(100-w)
        guard=8*2.3e-9*(2*L+(2-w/100)*L**2)+1e-7
        need(int(ls[0].split()[-1])==w and int(ls[1].split()[4])==guards==int(guard*1e12)+1
             and int(ls[1].split()[-1])==signed,"039 perturbation")
        for tag,line,slot in zip(["E","T","X","max","joint"],ls[2:7],expected):
            x=line.split()
            need(x[0]==tag and tuple(int(x[i]) for i in (2,7,12))==slot,"039 integral of cuts")
        z=ls[7].split()
        wins=list(map(int,z[2:9]))
        price=int(z[13])
        need(wins==([3083,0,926,0,1,0,0] if w==88 else [3313,0,224,0,68,0,0]) and
             sum(wins)==expected[-1][0] and expected[-1][-1]//8==price and
             int(z[-1])==(5 if w==88 else 1797) and
             price/signed>(5 if w==88 else 1797),"039 integrated penalty")
        v=list(map(int,ls[8].split()[-8:]))
        bound=int(ls[9].split()[-1])*1e-12
        estimate=sum(v)*1e-9/8+price*1e-12-.04013**2
        need(min(v)>500000 and estimate<=bound+1e-12<estimate+1.01e-9 and
             int(ls[9].split()[-1])==(2990645412 if w==88 else 2316402310),
             "039 noise contribution")
        if w==88:
            t=.00045725
            sep=a[10].split()
            small,cut,n,test=[int(sep[j]) for j in (3,4,6,-1)]
            need(small==2988646050 and abs(small*1e-12-
                 (bound+(expected[-2][2]-expected[-1][2])*1e-12/8))<2e-12
                 and small<cut==int(1e12*(.00005*1.00004/(2*t))**2)<bound*1e12 and
                 n==3100000 and test==101836532519 and
                 .1<test*1e-12<overlap(.00004,t,n,0,.012,1)<test*1e-12+3e-6,
                 "039 pair from positive laws")
    for j,row in enumerate(b[:6]):
        x=row.split()
        need(int(x[1])==30*j and int(x[3])==[2090,2128,2113,2090,2064,2040][j] and
             int(x[-1])>637600000,"039 coherent contrasts")
    s,t,u=.000053,.0001965,.3958
    shift=2*t/u*(.398**2+7e-7+2*2.06*.08*.041)
    gap=.08*.6376-2.06*(.00005*(1+2*s)+1.08*s)-shift-2e-7-.025*(.08*.116+.00055)
    n=int(b[7].split()[1])
    lo,hi=(int(b[7].split()[j])*1e-12 for j in (6,-1))
    need(int(b[6].split()[4])==1+int(1e12*shift) and int(b[6].split()[-1])==int(gap*1e12)
         and 2*t*gap>.00005*(1+2*s)*u and 2*(s+t)<.0005 and n==26000000 and
         abs(hi-.05*(exp(-.753)+exp(.753)/6))<1e-10 and hi<lo<overlap(s,t,n,.753,.0185,6)
         <lo+3e-6,"039 coherent separation")
    blocks=list(map(int,c[1].split()[-3:]))
    m=440000000
    need(blocks==[11*m//10,8*m//10,11*m//10] and
         3*sum(blocks)==int(c[0].split()[1])==3960000000,"039 unequal blocks")
    neg=list(map(int,c[2].split()[-9:]))
    need(max(neg)==26402277 and int(c[3].split()[-1])==10613205,"039 clipping")
    for name,line in zip("ETX",c[4:7]):
        x=line.split()
        a0,a1,a2,r,j,h,k,v,w=map(int,x[-9:])
        radii=[sqrt(r*r+j*j),sqrt(h*h+k*k),sqrt(v*v+w*w)]
        need(x[0]==name and min(a0-radii[0]-radii[1],a1-radii[0]-radii[2],
             a2-radii[1]-radii[2])>3500000 and max(a0,a1,a2)<5000000,
             "039 residual effect")
    risk=list(map(int,c[7].split()[-5:]))
    state=255*32*(1-.72/1.1)**(-3)*exp(-2*m*.72*.00017**2)
    need(int(1e9*state)+1==risk[0] and sum(risk)==48080266 and
         risk[:2]==list(map(int,c[0].split()[-2:])) and
         risk[2:]==[20099801,10062833,11599186] and
         .72*8.1**2*(213.5**-3+245.5**-3)/(.995*6*3.14159)<.43e-6,
         "039 weighted tail and total confidence")
    print("Joint calibration: positive laws, coherent separation and unequal probes OK")


def word_cost():
    """Independent comparisons of the four new calibration receipts."""
    from math import comb, sqrt, exp
    folder=PHASES/"phase-039-training-cost"/"experiments"
    a,b,c,d=(read(folder/(tag+".txt")).splitlines()
             for tag in ("auxiliary","words","loss","envelope"))
    need([len(x) for x in (a,b,c,d)]==[4,15,8,9] and
         all(x[-1]=="PASS" for x in (a,b,c,d)), "039 memory records")
    for row,(dim,n,k) in zip(a,((2,32,25),(3,21,15))):
        p,q=((1+(dim-1)*t)/dim for t in (.25,.75))
        cdf=lambda z:sum(comb(n,j)*z**j*(1-z)**(n-j) for j in range(k))
        v=(dim-1)/(dim+1)
        aff=(v*sqrt(.75*.25)+sqrt((1+v/4)*(1+.75*v)))/(1+v)
        x,y,z=[int(i)/1e9 for i in row.split()[-3:]]
        need(0<=x-(1-cdf(p))<1e-9 and 0<=y-cdf(q)<1e-9 and max(x,y)<.05
             and 0<=aff**(2*n)-z<1e-9 and z>.19,"039 exact two-point decision")
    x,y=[int(i)*1e-9 for i in a[2].split()[-2:]]
    need(x>.11 and exp(-12300000/(2*.223*3000**2))<=y<.047,
         "039 close Hesse alternatives")
    bare=[tuple(map(int,r.split()[-2:])) for r in b if r.startswith("edge")]
    mem=[int(r.split()[-1]) for r in b if r.startswith("memory")]
    raw=[int(r.split()[-1]) for r in b if r.startswith("raw")]
    need(len(raw)==len(bare)==6 and all(530000<l<h<580000 for l,h in bare)
         and min(raw)>990000 and mem==[545457,545556] and
         min(v-bare[k][1] for k,v in zip((2,5),mem))>=66,
         "039 transmitted, uncompressed and assisted information")
    # Reuse only the registered numerical outputs. Bound the weighted Gaussian
    # overlap independently with rational Taylor and square-root enclosures.
    from fractions import Fraction as F
    from math import factorial, isqrt
    def upper_root(q):
        return F(1+isqrt(q.numerator*10**32//q.denominator),10**16)
    def tail(q):
        area=q*sum((-q*q/2)**i/((2*i+1)*factorial(i)) for i in range(17))
        return (1-F(".797886")*area)/2
    y=F(".753")
    left=sum(y**i/factorial(i) for i in range(12))
    right=left+2*y**12/factorial(12)
    g=0
    for lo,hi in bare:
        var=F(".002")+47000000*F(".000393")**2*F(hi,10**6)
        u=upper_root(var)
        need(F("3.88")<var<F("4.21"),"039 edge variance")
        g+=left*tail(u+y/(u-F("1e-16")))+tail(u-y/u)/right
    need(g/6-F(".0007")>F(".042")>F(".05")*(1/left+right/6),"039 fixed encoder overlap")
    avg=sum(int(row.split()[-1]) for row in c[3:6])/3
    bound=.05*(exp(-.753)+exp(.753)/6)
    need(int(c[6].split()[1])==26300000 and 0<=avg-int(c[6].split()[6])<2
         and bound*1e12<int(c[6].split()[-1])<avg and
         all(abs(float(row.split()[4])*1e-9-(r/.3958))<1e-9
             for row,r in zip(c[3:6],(.3936,.3940,.3937))),"039 compression prices")
    m=395000000
    risk=list(map(int,d[-2].split()[-4:]))
    need(9*m==int(d[0].split()[1]) and 2*int(d[4].split()[1])==17**6-15**6
         and int(1e9*255*32*(1-.72/1.1)**(-3)*exp(-2*m*.72*.000185**2))+1==risk[0]
         and risk[:2]==list(map(int,d[0].split()[-2:])) and
         sum(risk)==46713988 and 1-sum(risk)*1e-9>.953286,"039 simultaneous budget")
    print("Training interface: compressed probes, retained reference and Fourier envelope OK")


def finite_calibration():
    """Compare independent guards for finite decisions and training budgets."""
    from fractions import Fraction
    from math import sqrt, exp
    folder=PHASES/"phase-039-training-cost"/"experiments"
    a,b,c,d=(read(folder/(tag+".txt")).splitlines()
             for tag in ("finite","payoffs","angular","signed"))
    need(all(x[-1]=="PASS" for x in (a,b,c,d)), "039 finite records")
    for row,(n,m) in zip(a,((16457600,16455700),(16454300,16452700))):
        u,l=(float(Fraction(z)) for z in row.split()[3::2])
        need((1-u/(1+sqrt(1-.00089**2)))**n>.500001 and
             (1-l/2)**m+exp(-13)<.5 and 25e9*(l-u)>.254,"039 finite loss")
    rows=lambda token:[tuple(map(int,row.split()[-2:])) for row in b if token in row]
    gaps=[y-x for x,y in rows("point")]
    x,y=rows("two calls nodes 898")[0]
    need(len(gaps)==4 and min(gaps)>=95 and min(y-x for x,y in rows("biased"))>800000
         and max(y for x,y in rows("fair"))<491000000
         and [list(map(int,row.split()[-3:-1])) for row in b if "fair" in row]==[[698894964,698894965]]*2
         and x*1e-8+1e-7<.90340201 and y*1e-8-1e-7>.9034025
         and 5000000*.000393**2*.00007*(1-4.26e-8)**19999996>.00002,
         "039 finite feedback and information")
    v=[int(r.split()[-1]) for r in c[4:7]]
    limit=int(c[7].split()[-1])
    need(int(c[9].split()[1])==26700000 and sum(v)/3<limit
         and abs(sum(v)/3+int(c[8].split()[-1])-int(c[9].split()[-1]))<2
         and sum(v)/3+int(c[8].split()[-1])>limit
         and .05*(exp(-.753)+exp(.753)/6)*1e12<limit,"039 common encoder loss")
    terms=[list(map(int,row.split()[-4:])) for row in d if row.startswith("failure")]
    need(len(terms)==2 and sum(terms[0])==79853260 and sum(terms[1])==44670847
         and 1-sum(terms[1])*1e-9>.955329 and 6*396000000+3*288000000==int(d[1].split()[1])
         and int(d[6].split()[1])==17**6-15**6>>1,"039 shifted projection")
    print("Finite decisions, common encoder and shifted calibration OK")


def response_tradeoff():
    """Check physical margins and the three directional arithmetic records."""
    from math import exp
    folder=PHASES/"phase-039-training-cost"/"experiments"
    a,b,c=(read(folder/(tag+".txt")).splitlines()
             for tag in ("frontier","transport","trace"))
    need([len(z) for z in [a,b,c]]==[6,7,11] and all(z[-1]=="PASS" for z in (a,b,c)),
         "039 three certificates")
    free=int(a[0].split()[-1])
    for i,minimal,req,margin in ((1,101700,3768,1465000),(3,156000,115923,87000)):
        v=a[i].split()
        high,con=map(int,v[-2:])
        need(int(v[6])==req<minimal and free<high<free+30000
             and 0<=int(a[i+1].split()[-1])-(free-con)<=2
             and free-con-2*8000>margin,"039 ordered response prices")
    x,y,z=[int(r.split()[-1]) for r in b[1:4]]
    val,limit=[int(b[4].split()[i]) for i in (4,-1)]
    need(abs(x-y+z-val)<3 and x-y+z>limit and .05*(exp(-.753)+exp(.753)/6)*1e12<limit
         and int(b[5].split()[-1])==27270000 and b[0].split()[2]=="513","039 conditional overlap")
    terms=list(map(int,c[-3].split()[-4:]))
    need(len(terms)==4 and sum(terms)==int(c[-2].split()[-1])==47852778
         and terms[:2]==list(map(int,c[1].split()[-2:]))
         and int(c[1].split()[1])==6*365200000+3*265600000 and 1-sum(terms)*1e-9>.952147
         and 2*2.1e-8+1e-9+2**-32<4.4e-8<.075e-6,"039 finite-table budget")
    d=read(folder/"segment.txt").splitlines()
    need(len(d)==7 and d[-1]=="PASS" and
         [int(d[i].split()[1]) for i in (0,3)]==[-1,1], "039 segment")
    for i in (0,3):
        lo=int(d[i].split()[-1])
        for j,gap in ((1,1460000),(2,86000)):
            cap,excess=map(int,d[i+j].split()[-2:])
            need(0<=excess-(lo-cap)<=2 and lo-cap-16000>gap,
                 "039 price through the calibration segment")
    need(.585*.000393**2/(1+(1-(73*.000393)**2)**.5)<4.6e-8
         and 5000000*.000393**2*.000086*.954**20>.000025
         and 146*3.01e-8+73**2*6.1e-10<8e-6,"039 segment transfer")
    print("Response constraints, transported overlap and finite-table budget OK")


def fault_and_budget():
    from fractions import Fraction as F
    folder=PHASES/"phase-039-training-cost"/"experiments"
    a,b,c=[read(folder/(name+".txt")).splitlines() for name in ("split","polynomial","flags")]
    need([len(t) for t in (a,b,c)]==[6,12,12] and all(t[-1]=="PASS" for t in (a,b,c)),
         "039 calibration decision receipts")
    x=int(a[0].split()[-1])
    s,t=map(int,a[1].split()[-2:])
    y=int(a[2].split()[-1])
    val,cap=[int(a[3].split()[i]) for i in (4,-1)]
    need(0<=val-x+s+t-y<=4 and x-s-t+y>cap==41242250105 and int(a[-2].split()[-1])==27320000,
         "039 split schedule")
    v=list(map(int,b[-3].split()[-4:]))
    need(sum(v)==int(b[-2].split()[-1])==48521956 and list(map(int,b[0].split()[-2:]))==v[:2]
         and int(b[0].split()[1])==6*356400000+3*259200000==2916000000,
         "039 polynomial schedule")
    for row,charge in zip((b[6],b[8]),v[2:]):
        need(int(row.split()[5])>0 and 0<=sum(map(int,row.split()[-2:]))-charge<=1,
             "039 polynomial error correction")
    need([int(c[i].split()[-1]) for i in (0,3,4)]==[331,302,22626] and
         all(.08*(1/n**.5-8e-8)>.00439 for n in (331,302)),
         "039 flag rank and replacement")
    need(c[5].endswith("34 norm2 677") and
         all((int(c[i].split()[-1])*1e-9-.00055*27-.000001)*.00032>.0001 for i in [6,7]),
         "039 forced calibration")
    eta=F(".00032")
    h=F(".000000243")*(1-eta)
    ratios=[eta/(eta+2*h),(1+eta/(eta+h))/2,eta/(eta+F(".02"))]
    need([1+int(x*10**9) for x in ratios]==list(map(int,c[8].split()[-3:])),
         "039 fault information ceilings")
    n=7200
    risk=((1-eta)**n+n*(n-1)*h*eta*(1-eta-2*h)**(n-2))/2
    need(c[9].startswith("free first count 7195 common error at 7200 ") and
         int(c[9].split()[-1])==int(risk*10**9)>50000000 and
         c[10].startswith("fixed excludes 329500 ") and int(c[10].split()[-1])>190000000,
         "039 fault testing")
    w=read(folder/"alternative.txt").splitlines()
    need(len(w)==5 and w[-1]=="PASS" and [int(w[i].split()[-1]) for i in (0,2)]==[1,35],
         "039 alternative probe receipts")
    for i in (1,3):
        four,free,priced,unpriced=map(int,w[i].split()[-4:])
        need(int(w[i].split()[1])==i-2 and four-8000>822600000>584054345+8000
             and priced>four and free-priced-16000>1890000 and free+24000<unpriced<free+27000,
             "039 alternative probe and clipping")
    from math import comb
    eps=F(".00000252")
    need((F(".02")+eta-eps)**2<4*F(".01")*(F(".01")+eta)
         and sum(comb(14400,j)*(-eps)**j for j in range(4))>F(".9643")
         and 1-F(".9643")<F(".189")**2 and (1-eta)**7200<F(".1")
         and 3*(1+F("12.25")/10000)**(-10000)<F(".000015"),
         "039 marked fault control")
    need(((1-eta)**n-(1-eta-h/2)**n)/4>F(".0000218") and eta>h
         and (1-eta)*F(".00017")*F(".0043")/3>h, "039 late decision cost")
    q=read(folder/"volume.txt").splitlines()
    need(len(q)==9 and all(x.startswith("cross x 1e9 <= ") and 0<int(x.split()[-1])<1500000
                           for x in q[:6]) and q[6]=="TV verified" and
         q[7]=="failure x 1e9 >= 56135949 required <= 55655301" and
         q[8]=="excludes 29500000 PASS" and 29500000>27320000,
         "039 six transverse contrasts and posterior area")
    # ZE8. The Gram matrix of the regular simplex is 5/4 times a rank-four projection.
    gram=[[F(5*int(i==j)-1,4) for j in range(5)] for i in range(5)]
    need(all(row[i]==1 and sum(row)==0 and
             all(sum(row[k]*gram[k][j] for k in range(5))==F(5,4)*row[j]
                 for j in range(5)) for i,row in enumerate(gram)), "ZE8 tight frame")
    # A Householder reflection maps the common direction to the fifth coordinate.
    # Test all five encodings and all 16 Pauli error and correction pairs in binary64.
    from math import sqrt
    def dot(x,y):
        return sum(a.conjugate()*b for a,b in zip(x,y))
    def act(P,f):
        return [sum(P[row][k]*f[2*k+j] for k in range(2)) for row in range(2) for j in range(2)]
    P=[[[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]
    s=[1/sqrt(5)]*5
    s[-1]-=1
    basis=[act(p,[1/sqrt(2),0,0,1/sqrt(2)]) for p in P]
    states=[]
    for i in range(5):
        v=[sqrt(5/4)*((i==k)-2*s[k]*s[i]/dot(s,s)) for k in range(4)]
        f=[v[0]*basis[0][j]+sum(1j*v[k]*basis[k][j] for k in range(1,4)) for j in range(4)]
        need(all(abs(dot(f[2*j:2*j+2],f[2*k:2*k+2])-.5*(j==k))<1e-12 for j in range(2) for k in range(2)), "ZE8 spin marginal")
        states.append(f)
    need(all(abs(.8*sum(f[j].conjugate()*f[k] for f in states)-(j==k))<1e-12 for j in range(4) for k in range(4)), "ZE8 resolution of identity")
    for f in states:
        for i,err in enumerate(P):
            for j,fix in enumerate(P):
                v=act(fix,act(err,f))
                need(abs(.8*abs(dot(f,v))**2-.8*(i==j))<1e-12, "ZE8 error and recovery overlap")
    page=read(META/"17-SPIN.html")
    need("two=(1+v)/2,five=2*(1+v)/5" in page and "q+(1-q)*five" in page
         and F(1,10)+F(9,10)*F(4,5)==F(82,100)
         and 2*50000*(F(41000,50000)-F(4,5)-F(1,100))**2==10,
         "ZE6, ZE8–10 formulas, tag and error exponent")
    v=read(folder/"region.txt").splitlines()
    need(len(v)==14 and v[-1]=="PASS" and v[1:3]==["chart slack > .0002"]*2
         and v[8:11]==["raw majorant 3 1 below 239/100","raw majorant 3 -1 below 239/100",
                       "raw majorant 4 1 below 104"], "039 chart guards and moments")
    need(v[0].split()[-3:]==["155615917","175410148","199850292"],"039 Fourier contrasts")
    pi,z=([int(x) for x in line.split()[-9:]] for line in v[3:5])
    need(min(pi)>6000 and min(pi[2],pi[5])>175000 and 999991<=sum(pi)<=1000000 and
         max(map(abs,z))<2700000 and -739000<z[2]<-721000 and 711000<z[5]<729000,"039 free groups")
    for i in range(5,8):
        left,right=map(int,v[i].split()[5:7])
        e,old,tx,time=map(int,v[i].split()[-4:])
        need(min(left,right)-200>958041000 and e<8000000 and old>156000000
             and tx<135000000 and time<150000000,"039 endpoint witness")
    for j,(count,leaves) in enumerate(((4529,4246),(4801,4501))):
        words=v[11+j].split()
        need(words[:5]==["endpoint",str(j),"cap","x","1e5"] and int(words[5])==95662
             and int(words[7])==count and int(words[9])==leaves and int(words[11])==7
             and int(words[13])>65000 and sum(map(int,words[-4:]))==leaves
             and int(words[-1])>1700 and 15*count+1==16*leaves,"039 complete input tree")
    b=read(folder/"endpoint.txt").splitlines()
    need(len(b)==3 and b[2]=="PASS" and b[0].startswith("constrained 18298000 ")
         and b[1].startswith("free 18286500 ") and int(b[0].split()[-1])==100008645
         and int(b[1].split()[-1])==99996138 and int(b[0].split()[1])-int(b[1].split()[1])==11500
         and 99996138<100000000<100008645,"039 95 percent binary thresholds")
    r=read(folder/"geometry.txt").splitlines()
    need(len(r)==5 and r[0]=="24 masks above .6381 cross below .0015" and
         r[1]=="48 directions TV cap .307 radius 13/8" and int(r[2].split()[-1])==784820105
         and r[3]=="failure x 1e9 >= 55394481 required <= 54831766"
         and r[4]=="excludes 33500000 PASS" and 33500000>29500000,"039 enlarged disk")
    h=read(folder/"margin.txt").splitlines()
    need(len(h)==3 and h[-1]=="PASS" and h[0].split()[4::6]==["20505762","354812"]
         and int(h[1].split()[-1])==579002,"039 assignment margin")
    w=read(folder/"windows.txt").splitlines()
    need(len(w)==18 and w[-1]=="PASS" and w[:2]==[
         "1 trace norm upper x 1e6 21184112 threshold lower x 1e9 132755624",
         "-1 trace norm upper x 1e6 21184112 threshold lower x 1e9 132742834"]
         and w[2:4]==["chart slack > .0002"]*2
         and w[4]=="free common contrast upper x 1e9 67299920", "039 individual window responses")
    for i,counts in enumerate(((954980,2353,2206,9,31971,0),(958015,8625,8086,10,129439,7623),
                               (954980,2241,2101,9,30865,0),(958048,8241,7726,10,123845,5272),
                               (957546,11825,11086,9,181656,0),(958800,11409,10696,9,175684,0))):
        row=w[i+5].split()
        label=["endpoint",str(i//2)] if i<4 else ["midpoint",str(i-4)]
        need(row[:5]==label+["cap","x","1e6"] and
             tuple(int(row[j]) for j in (5,7,9,11,13,-1))==counts and
             sum(map(int,row[18:22]))==counts[2] and (int(row[21])>0)==bool(i%2 and i<4)
             and max(957546+627,958800-627)+4<958180 and 15*counts[1]+1==16*counts[2],"039 window trees")
    need(958041687-200-958019000>22000 and 958074547-200-958052000>22000 and
         (958019+958052)<2*958036 and
         513*10**6*100**100<124**100, "039 window transfer and signal control")
    need(read(folder/"centers.txt").splitlines()==[
          "grid 577 shared radius x 1e6 367400","integrated penalty x 1e9 <= 261285",
          "failure x 1e9 >= 54892790 required <= 54831766","excludes 35700000 PASS"]
          and 54892790>54831766 and 35700000>33500000, "039 shared two-score radius")
    t=read(folder/"tighten.txt").splitlines()
    need(t==["density recursion, skew, fourth x 1e9 157129802 121799 26813 6173",
             "upper 18284320 all k 999998790","lower 18306500 .95665 1 1000035815",
             "lower 292549600 .958036 4 1000002604","lower 18284400 .95780 1 1000030911"]
         and 999998790<10**9<min(1000035815,1000002604)
         and 18306500-18284320+1==22181 and 292549600-16*18284320+1==481,
         "039 finite testing risk separation")
    # FGV2–4. The largest price is applied to the common shortfall only once.
    for params in ((".001",".1327","21.184112",".000022",".110811",".00000283",".000566"),
                   (".030",".1017","2.06",".001391",".055567",".001335",".01124")):
        price,request,norm,gap,cut,slack,floor=map(F,params)
        slope=2*norm*price/F(".995")
        need(request+F(".000001")-gap*F(".995")/price<=cut
             and gap-F(".00045")*slope>slack and F(".00005")+gap/slope>floor,
             "039 signal support and tolerance sensitivity")
    norm=F(".000001")*int(w[0].split()[6])
    pad=F(".011")+F(".001")*norm
    need(F(int(w[4].split()[-1]),10**9)+F(".000001")+pad<F(".100")
         and F(".1327")-pad>F(".100") and
         10**8*F(".011")**2>24*(norm**2+F(".0234")**2),
         "039 unequal signal weights and validation margins")
    for i, counts in enumerate(((2321,2176,7),(1,1,0),(1297,1216,3),
                                (2049,1921,7),(1,1,0),(1233,1156,3))):
        row=w[11+i].split()
        cap=957493 if i<3 else 958747
        need(row[:8]==["all","scores","chart",str(i%3+1),"cap","x","1e6",str(cap)]
             and tuple(int(row[x]) for x in (9,11,13))==counts
             and sum(map(int,row[20:24]))==counts[1] and 15*counts[0]+1==16*counts[1]
             and cap+(627 if i<3 else -627)+60==958180,"039 global cubic")
    q=read(folder/"quartic.txt").splitlines()
    need(len(q)==5 and q[-1]=="PASS" and q[0]=="transfer x 1e6 upper 234631"
         and 29700000+234631<30000000,"039 raw fourth transfer")
    for i,counts in enumerate(((1601, 1501, 4, 16, 1485), (22673, 21256, 7, 0, 21256), (8977, 8416, 5, 0, 8416))):
        row=q[i+1].split()
        need(row[:6]==["chart",str(i+1),"cap","x","1e6","29700000"] and
             tuple(int(row[x]) for x in (7,9,11,13,15))==counts and
             sum(counts[-2:])==counts[1] and 15*counts[0]+1==16*counts[1],"039 fourth trees")
    f=read(folder/"full.txt").splitlines()
    need(f==["density x 1e6 1907532 721312 539540 484317 454488 433875",
             "cost x 1e9 310 544 2544 4211 epsilon 7608",
             "N 18284380 lower twice fair x 1e10 1000001572","PASS"]
         and 999998790<10**9<1000001572 and 18284380-18284320+1==61,
         "039 full endpoint comparison")
    tri=read(folder/"triplet.txt").splitlines()
    second=tri[15:]
    tri=tri[:15]
    need(len(tri)==15 and tri[0]=="launches 2844000000 frequency failure upper x 1e9 205260 5445988"
         and tri[4]=="checked 6373472 rays" and tri[-1]=="PASS","039 triple training budget")
    loads=[110,112,114,77,78,75,116,111,107]
    three=[205260,5445988,13930228,29316170]
    two=[205260,5445988,15265273,29165660]
    need(sum(loads)*3160000==2844000000 and min(loads)==75
         and [int(t) for t in tri[-4].split()[-4:]]==three
         and int(tri[-3].split()[-1])==sum(three)==48897646
         and [int(t) for t in tri[-2].split()[-4:]]==two
         and sum(three)<50000000<sum(two)==50082181 and
         2916000000-2844000000==72000000,"039 triple versus pair")
    for i,charges in enumerate([three,two]):
        for j in range(2):
            left,right=map(int,tri[6+3*j+i].split()[-2:])
            need(charges[2+j]<=left+right<=charges[2+j]+1,"039 directional costs")
    small=[215758,5574441,14284966,29928134]
    paired=[215758,5574441,15652104,29770360]
    need(len(second)==14 and second[0]=="launches 2836800000 frequency failure upper x 1e9 215758 5574441"
         and second[-2:]==["mixed upper x 1e9 49845525","PASS"]
         and sum(loads)*3152000==2836800000 and 2916000000-2836800000==79200000
         and [int(x) for x in second[-5].split()[-4:]]==small
         and [int(x) for x in second[-3].split()[-4:]]==paired
         and sum(small)==50003299==int(second[-4].split()[-1])
         and sum(paired)==51212663 and sum(map(min,small,paired))==49845525
         and 49845525<50000000<min(sum(small),sum(paired)), "039 mixed directional decision")
    for i,charges in enumerate([small,paired]):
        for j in range(2):
            left,right=map(int,second[4+3*j+i].split()[-2:])
            need(charges[2+j]<=left+right<=charges[2+j]+1,"039 mixed moments")
    # ZE12-14. Real Pauli coordinates for aI+i v.sigma on the unit sphere.
    from math import factorial
    def spin_product(A,B):
        a,x,y,z=A
        b,u,v,w=B
        return (a*b-x*u-y*v-z*w,a*u+b*x-y*w+z*v,
                a*v+b*y-z*u+x*w,a*w+b*z-x*v+y*u)
    rotations=[tuple(F(i==j) for i in range(4)) for j in range(4)]
    rotations.extend([tuple(map(F,(".6",".8","0","0"))),
                      (F(1,2),)*4,(F(0),F(0),F(0),F(-1))])
    def contrasts(A,B):
        U,V=spin_product(A,B),spin_product(B,A)
        a,b,c=A[0],B[0],U[0]
        q=sum((x-y)**2 for x,y in zip(U,V))/4
        need(sum(x*x for x in U)==1 and q==1-a*a-b*b-c*c+2*a*b*c,"ZE12 spin identity")
        return a,b,c,q
    for A in rotations:
        for B in rotations:
            contrasts(A,B)
    null=contrasts(rotations[1],rotations[3])
    alt=[contrasts(A,B) for A in (rotations[3],rotations[-1])
         for B in (rotations[3],rotations[-1])]
    t=F(21,100)
    need(null==(0,0,0,1) and tuple(map(sum,zip(*alt)))==(0,0,0,0)
         and 1-3*t*t-2*t**3==F(849178,10**6)>F(155,1000)
         and 2000*F(1,10)**2/2==10
         and 8/sum(F(10**i,factorial(i)) for i in range(41))<F(364,10**6),
         "ZE13-14 classical order control and finite thresholds")
    # ZE15-20. Expand the free polynomial before testing any particular gates.
    def products(l,r):
        return {x+y:a*b for x,a in l.items() for y,b in r.items()}
    comm={"AB":1,"BA":-1}
    square=products(comm,comm)
    poly=products(square,{"A":1})
    for w,v in products({"A":1},square).items():
        poly[w]=poly.get(w,0)-v
    poly={s:v for s,v in poly.items() if v}
    need(poly=={"BABAA":1,"AABBA":1,"ABAAB":1,"ABBAA":-1,"BAABA":-1,"AABAB":-1},
         "ZE16 word expansion")
    for i in range(3):
        need(all(sum(a for s,a in poly.items() if len(s.split("B")[i])==k)==0 for k in range(4)),
             "ZE16 Vandermonde cancellation")
    for A in rotations:
        for B in rotations:
            total=[0]*4
            for s,a in poly.items():
                state=(1,0,0,0)
                for letter in reversed(s):
                    state=spin_product(A if letter=="A" else B,state)
                total=[x+a*t for x,t in zip(total,state)]
            need(not any(total),"ZE16 closed doublet")
    for base in range(3):
        weights=[0]*3
        for word,a in poly.items():
            v=base
            phase=0
            for op in reversed(word):
                if op=="A":phase+=v
                else:v=(v+1)%3
            need(v==(base+2)%3,"ZE17 common permutation")
            weights[phase%3]+=a
        x,y,z=weights
        need(weights==[0,3,-3] and F(x*x+y*y+z*z-x*y-y*z-z*x,36)==F(3,4),
             "ZE17 sharp port")
    need((5*F(".01")+F(".01"))**2+F(".001")==F(".0046")
         and F("1.0046")**1000<2**30*F("1e-7"),"ZE19 repeated gates")
    for j in range(76):
        t=F(j,100)
        need(0<=4*t/3<=1 and (1-2*t+1)/2==1-t,"ZE20 reference control")
    from math import comb
    def hits(p,counts):
        return sum(comb(200,j)*p**j*(1-p)**(200-j) for j in counts)
    need(hits(F(".51"),range(140,201))<F("3.693e-8")
         and hits(F(".865"),range(140))<F("3.88e-10"),"ZE21 reference test")
    cols=read(folder/"columns.txt").splitlines()
    rad=read(folder/"radial.txt").splitlines()
    cross=read(ROOT/"02-foundations"/"cross.txt").splitlines()
    need(cols==["drift factors .712 and .792, longitudinal above .04993 and transverse below .001194",
                "two-axis squared norm below .1772, weighted drift factors .2995 .2991 and .4708 .2356",
                "24 masks above .6387 with cross below .00044","PASS"],"FGU1 masks and columns")
    need(len(rad)==8 and rad[-1]=="PASS" and rad[5]=="excluded through 79000000"
         and rad[6]=="ten-coordinate relaxed gap at 60000000 below -27857143 units 1e-9",
         "FGU6-7 budget and negative control")
    def endpoints(line):
        lo,hi=map(int,line.split()[-(4 if line.endswith("units 1e-9") else 2):][:2])
        need(lo<hi<=lo+3,"certificate precision")
        return lo,hi
    r=[endpoints(t) for t in rad[:5]]
    need(r==[(n,n+1) for n in (65544447,917932,7972,64618542,63847134)]
         and r[0][0]-r[1][1]-r[2][1]>r[4][1]+600000,"FGU6 posterior charges")
    need(len(cross)==16 and cross[-1]=="PASS","GDT4 output")
    ext=[endpoints(x) for x in cross[:-1]]
    need(ext[0]==(937279245,937279246) and ext[5]==(2728203996,2728203999)
         and ext[10]==(2647352887,2647352888)
         and ext[11:]==[(2557088981,2557088984),(2481308916,2481308917),
                        (75780065,75780068),(7200000,7200001)]
         and ext[11][0]-7200000-5600000>2543000000
         and ext[12][1]+5600000<2487000000,"GDT4-7 early and common record")
    # FHL, GMR and GCP. Tie the three control receipts to the common pulse,
    # and check the additional two source-off groups independently.
    fnd=ROOT/"02-foundations"
    capped=read(folder/"capped.txt").splitlines()
    ell=read(folder/"ellipsoid.txt").splitlines()
    rec=read(fnd/"recovery.txt").splitlines()
    loaded=read(fnd/"pole.txt").splitlines()
    warm=read(fnd/"thermal.txt").splitlines()
    need(list(map(len,(capped,ell,rec,loaded,warm)))==[5,6,9,24,6]
         and all(t[-1]=="PASS" for t in (capped,rec,loaded,warm)),"complete five-mode certificates")
    mult=F(capped[0].split()[-3])
    need(mult==F(3216960860352263125403,7064402500000000000000)
         and mult*(F(".00005")*F(".421")/(F(".00042")*F(".0511")))**10>F(".9065")**10
         and capped[1].endswith(" 1.04")
         and [int(capped[i].split()[-1]) for i in (2,3)]==[-8750944,-17381935],"FHL2 continuous angular control")
    out,cv,ed,ta,fl,al=[int(x) for line in ell[3:5] for x in line.split()[-3:]]
    need(ell[0]=="admissible extent <= 2.6, success radius <= .781"
         and ell[1]=="real matrix caps 519 227 132 units 1e-3, ell below .9972"
         and ell[2]=="center raw information on f exceeds .996 times 4h^2"
         and (out,cv,ed,ta,fl,al)==(9280758,1142449,23683,61357693,60191562,58816720)
         and ta-cv-ed<=fl<=ta-cv-ed+3 and fl-al>1000000
         and abs(20*al-19*out-10**9)<20
         and ell[5]=="excluded through 91000000 PASS","FHL4-6 anisotropic risk and raw control")
    spans=[endpoints(rec[i]) for i in (0,1,2,3,5,6)]
    need(spans==[(a,a+1) for a in (20210005138,18942418360,20228767945,18960004350,40438773083,29120881767)]
         and spans[4][0]-spans[5][1]>11*10**9
         and rec[4]=="signed gaps above .00082 .009 and real-plane separation above .70"
         and rec[7]=="two basis test 4000000 incidents, threshold 7.90, one-sided error below .000068",
         "GMR4 and GMR7 pulse and test")
    for extra in (0,2):
        bias=(16*2*F("1.415")*F(5,4)+extra)*F(".0001")
        u=2*250000*F(".062")**2/(200+extra)
        need(F("7.8")+bias+F(".062")<F("7.90")<16*F(".998")-8-bias-F(".062")
             and sum(u**i/factorial(i) for i in range(50))*F(68+3*extra,10**6)>1,
             "GMR7-8 finite test")
    need(loaded[:14]==cross[:14] and [endpoints(x) for x in loaded[14:20]]==[
          (36711474,36711475),(2518020391,2518020392),(2593800456,2593800459),
          (2587589069,2587589072),(2511960563,2511960564),(2546376047,2546376048)],
         "GCP1-7 common Gram, blank and price")
    need(loaded[20:23]==["sea, total TV upper x 1e12 1008 4116",
          "cut 2.553 launches 20000000 one-sided ceiling x 1e9 70425",
          "cut 2.567 launches 60000000 one-sided ceiling x 1e9 768761"]
         and warm[:2]==["detuning 0 microkelvin example 143","detuning 1 microkelvin example 14300"]
         and [int(s.split()[-1]) for s in warm[2:5]]==[129024,840147,202100],
         "GCP8-10 detuning and thermal tests")
    need(2587589069*1000-56*840147>2587*10**9
         and 2518020392*1000+56*202100<2519*10**9
         and 2546376048*1000+56*202100<2547*10**9,"GCP10 thermal margins")
    for k, micro in enumerate((-3527865,844591,4160137,6895547),1):
        aa,bb=F(4*(k-1)**2,k),F(2*(k+1),k)
        lo,hi=F(0),F(1,2)
        for _ in range(80):
            z=(lo+hi)/2
            if bb*(1-2*z)**2>=aa*z:
                lo=z
            else:
                hi=z
        def shifted_sq(z):
            return 20*(1-z)*(aa+2*bb-3*bb*z)
        need((8+F(micro,10**6))**2<shifted_sq(hi)<=shifted_sq(lo)
             <(8+F(micro+1,10**6))**2,"GMP2 passive score")
    u=2*3600*F(528,1000)**2/202
    need(min(7430000-6895548,7968000-7430000)-5860>528000
         and sum(u**j/factorial(j) for j in range(50))>20000,"GMP4 passive risk")
    # GMS4-5. Bound pi and exp(pi) by short rational series.
    def at(q):
        return sum(F((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(12))
    pi0=16*at(5)-4*at(239)
    eps=F(20,25*5**25)
    def series(x):
        return sum(x**j/factorial(j) for j in range(31))
    low=1/(series(pi0+eps)+2*F(4**31,factorial(31)))
    high=1/series(pi0-eps)
    def edges(v):
        return (F(2*v-1,200000000),F(2*v+1,200000000))
    l,h=edges(69962651)
    need(l<F(1,2)+F(1,5)*(1-high**2)<F(1,2)+F(1,5)*(1-low**2)<h,"GMS4 spatial one")
    l,h=edges(89999930)
    need(((l-F(1,2))*F(5,2))**2<1-high**4<1-low**4<((h-F(1,2))*F(5,2))**2,"GMS4 spatial two")
    l,h=edges(60764462)
    for a,delta in [(F(25315136880245,10**15),F(7089860980626,10**14)),
                    (F(25315136880247,10**15),F(7089860980627,10**14))]:
        need(0<(2*l-1-a)**2<a*a+delta/2<(2*h-1-a)**2,"GMS4 temporal one")
    need(edges(65770570)[0]<F(65770569593299,10**14)<F(65770569593300,10**14)<edges(65770570)[1],"GMS4 temporal two")
    need(min(F(632,1000)-h,edges(65770570)[0]-F(632,1000))>F(24,1000)
         and series(24000*F(21,1000)**2)*26>1000000,"GMS5 tail")
    need(F(71,2000)+F(51**2-57**2,4000000)
         +F(196,1000)**2*(F(11**2+69**2,70800)-1)<0,"GMS6 dual")
    need(series(70000*F(1,80)**2)*18>1000000,"GMS7 timing")
    # GMV. Outward bounds via exact rational intervals, including root tests.
    from math import isqrt
    class Box:
        def __init__(self,x,y=None):
            self.l,self.h=F(x),F(x if y is None else y)
            need(self.l<=self.h,"GMV order")
        def __add__(self,b):
            b=box(b)
            return Box(self.l+b.l,self.h+b.h)
        __radd__=__add__
        def __neg__(self):
            return Box(-self.h,-self.l)
        def __sub__(self,b):
            return self+(-box(b))
        def __rsub__(self,b):
            return -self+b
        def __mul__(self,b):
            b=box(b)
            ends=[x*y for x in (self.l,self.h) for y in (b.l,b.h)]
            return Box(min(ends),max(ends))
        __rmul__=__mul__
        def __truediv__(self,b):
            b=box(b)
            need(b.l>0,"GMV divisor")
            return self*Box(1/b.h,1/b.l)
        def root(self):
            m=10**24
            return Box(F(isqrt(int(self.l*m*m)),m),F(1+isqrt(int(self.h*m*m)),m))
    def box(x):
        return x if isinstance(x,Box) else Box(x)
    def sq(x):
        return x*x
    def ci(n):
        return Box(F(n,10**19),F(n+1,10**19))
    dx,dy,ex,ey=map(ci,[-88561920286258049,-226156709486386364,189995533942142161,-453901992862901215])
    delta=Box(".07089860980626",".07089860980627")
    ax,ay=dx-ex,dy-ey
    ux,uy=-dx-ex,-dy-ey
    c=(-dx+ex-dy-ey)/2
    xx,yy,xy=delta+sq(ax),delta+sq(ay),ax*ay
    pp,qq,pq=(xx+yy+2*xy)/4,(xx+yy-2*xy)/4,(yy-xx)/4
    aa,bb=(ux+uy)/2,(uy-ux)/2
    cc=(qq-pp+sq(aa)-sq(bb))/2
    def center(g):
        d,e=g*aa,g*bb+cc
        det=pp*qq-sq(pq)
        r,s=(qq*d-pq*e)/det,(pp*e-pq*d)/det
        return sq(g)+sq(aa)-pp-r*d-s*e,r,s
    g=Box(".19249351216",".19249351217")
    _,r,s=center(g)
    need(center(Box(g.l))[0].h<0<center(Box(g.h))[0].l and cc.h<0
         and 0<r.l and s.l>0 and (r+s).h<1 and (g-bb).l>0 and (bb-aa).l>0 and aa.l>0,
         "GMV1 early dual and convex weights")
    early=(1+c+g)/2
    need(F(".62021215999")<early.l and early.h<F(".62021216001"),"GMV1 success")
    def upper(v,t):
        w=1-t
        tr=xx/t+yy/w
        lam=(tr+((xx/t-yy/w)*(xx/t-yy/w)+4*sq(xy)/(t*w)).root())/2
        return (v*v*tr+(1-v*v)*lam).root()/2
    def lower(v,b):
        den=xx-2*b*xy+b*b*yy
        return ((v*v*xx+(1-v*v)*sq(xx-b*xy)/den).root()
                +(v*v*yy+(1-v*v)*sq(xy-b*yy)/den).root())/2
    need(upper(F(".16485533"),F(".500890615")).h<g.l and
         lower(F(".16485535"),F(".99990228")).l>g.h,"GMV2 crossing")
    need(F(".64519")<((1+c+lower(F(".8"),F(".994155")))/2).l and
         ((1+c+upper(F(".8"),F(".500865")))/2).h<F(".64520"),"GMV3 visibility")
    need(series(F("1.80268"))+F(2*2**31,factorial(31))<1/F(".16485535")
         and series(F("1.80270"))>1/F(".16485533")
         and series(F(".2231"))+F(2,factorial(31))<F("1.25")
         and series(140000*F(".009")**2)*13>10**6,"GMV3 wait and risk")
    def spatial_cross(z):
        def fn(odd,sign):
            val=sum(sign**(k//2)*z**k/factorial(k) for k in range(odd,21,2))
            err=F(3,factorial(21))
            return Box(val-err,val+err)
        return sq(fn(0,-1)/fn(0,1))+sq(fn(1,-1)/fn(1,1))
    zl,zh=F(".75385932"),F(".75385933")
    need(spatial_cross(zl).l>1>spatial_cross(zh).h and
         F("1.22789194")**2<2*zl<2*zh<F("1.22789196")**2,"GMV6 spatial transition")
    # GMW7. low and high bracket exp(-pi) from GMS4.
    em=Box(low,high)
    overlap=2*em.root()/(1-em)
    plus=(1+overlap).root()
    minus=(1-overlap).root()
    contrast=(1-sq(em)).root()
    k=F(3,4)
    need((minus/plus).l>k*k,"GMW6 constant early branch")
    early=F(1,2)+F(1,5)*contrast*(plus+minus)
    late=F(1,2)+F(2,5)*contrast*((1+k*k+(1-k*k)*plus*minus)/2).root()
    clean=F(1,2)+F(2,5)*contrast
    need(F(".88957458")<early.l<=early.h<F(".88957460")
         and F(".89526014")<late.l<=late.h<F(".89526016")
         and F(".899626335")<clean.l<=clean.h<F(".899626345"),"GMW7 sign probabilities")
    need(min(F(".8924")-early.h,late.l-F(".8924"))>F(".0028")
         and series(2200000*F(".0023")**2)>100000,"GMW7 tails")
    # GMY. Dimensionless A has singular values of the 2 by 2 cross block.
    s0,t0=plus,minus
    det=s0*t0*(1-k*k)/4
    total=(Box(1+k*k)/2+2*det).root()
    diff=(Box(1+k*k)/2-2*det).root()
    big,small=(total+diff)/2,(total-diff)/2
    def score(v):
        return F(1,2)+contrast*v/5
    one=score(s0)
    need(F(".73932056")<one.l<=one.h<F(".73932057") and
         (2*big+small).h<(s0+t0).l,"GMY1 ranks")
    def form(v):
        a,b,e,f=v
        return (s0*a*(e+k*f)+t0*b*(k*e+f))/sum(j*j for j in v)
    z=(681,0,733,0)
    x=(-87,-660,81,-742)
    dot=sum(a*b for a,b in zip(z,x))
    x=tuple(sum(a*a for a in z)*b-dot*c for b,c in zip(x,z))
    lower3=score(2*(form(z)+form(x)))
    need(F(".89358225")<lower3.l<=lower3.h<F(".89358227"),"GMY2 witness")
    cs=(s0+t0)/(2*total)
    # Two blocks of (small I - A)_+ plus the reflected copy.
    for d1,d2,off in [(s0*s0*(1+k*k),s0*s0+k*k*t0*t0,s0),
                      (t0*t0*(1+k*k),t0*t0+k*k*s0*s0,t0)]:
        h1=(d1/4+det)/total+small
        h2=(d2/4+det)/total+small
        h12=off/2+small*cs
        cut=F(".004442")
        need(h1.l>cut and ((h1-cut)*(h2-cut)-sq(h12)).l>0,"GMY2 common line")
    need((2*small*(1-(k*(s0-t0)/(2*total)))).l>cut,"GMY2 opposite signs")
    upper3=score(2*total-cut)
    need(upper3.h<F(".894373") and (2*big+small).h<(2*total-cut).l,
         "GMY2 ceiling")
    need(F(".9878")*(upper3.h-F(1,2))<early.l-F(1,2)
         and F(".9899")*(lower3.l-F(1,2))>early.h-F(1,2),"GMY4 survival")
    need(min(F(".89155")-early.h,lower3.l-F(".89155"))>F(".00195")
         and series(6000000*F(".00145")**2)>250000,"GMY4 test")
    # GMZ. Use both rational endpoints of the bisector constant.
    for c0 in (Box(F(1,2)).root().l,Box(F(1,2)).root().h):
        for weights,row in [([1,1],[641421,782843,841421,900000]),
                            ([4,1],[726274,820000,876569,900000])]:
            w=[F(j,sum(weights)) for j in weights]
            entries=sorted([a*b for a in w for b in (c0,1-c0)],reverse=True)
            for j,rounded in enumerate(row,1):
                prob=F(1,2)+F(2,5)*sum(entries[:j])
                need(abs(prob-rounded*F(1,10**6))<F(1,2*10**6),"GMZ4 table")
            need(sum(entries[:2])==max(c0,w[0]),"GMZ4 crossover")
        need(F(".801")-F(1,2)-F(2,5)*c0>F(".018")
             and F(".82")-F(".801")>F(".018"),"GMZ5 margins")
    for weights in ([8,6,5,2,1],[1]*7,[12,3,3,2],[100,1,1]):
        for c0 in (F(1,2),F(5,7),F(9,10),F(1)):
            entries=sorted([a*b for a in weights for b in (c0,1-c0)],reverse=True)
            for j in range(2*len(weights)+1):
                best=max(sum(weights[:h])+c0*sum(weights[h:j-h]) for h in range(j//2+1))
                need(sum(entries[:j])==best,"GMZ2 allocation")
    need(series(52000*F(".015")**2)*9>10**6,"GMZ5 tail")
    # GNA4. Direct contrasts before using the ellipse simplification.
    threshold=Box(13).root()/5-F(1,2)
    need(F(".22111025")<threshold.l<=threshold.h<F(".22111026"),"GNA4 switch")
    for x,row in [(F(0),[644222,572111,644222,672111,700000]),
                  (F(1,4),[644222,606780,650000,687442,700000])]:
        y=Box(1-x*x/F(13,50)).root()/10
        cs=[]
        ts=[]
        for sign in (1,-1):
            vx=F(1,2)+sign*(x+y)
            vy=F(1,2)+sign*(x-y)
            need(min(vx.l,vy.l)>=F(".15") and max(vx.h,vy.h)<=F(".85"),"GNA4 contrast")
            cs.append((sq(vx)+sq(vy)).root()/4)
            ts.append((vx+vy)/4)
        e=sum(cs)
        need((ts[0].h<e.l if x==0 else e.h<ts[0].l),"GNA4 branch")
        gain=[t-c for t,c in zip(ts,cs)]
        need(x==0 or gain[1].h<gain[0].l,"GNA4 last gain")
        for score0,n0 in zip([e,cs[0],e if x==0 else ts[0],sum(ts)-gain[1],sum(ts)],row):
            prob=F(1,2)+F(2,5)*score0
            need(F(2*n0-1,2000000)<prob.l<=prob.h<F(2*n0+1,2000000),"GNA4 table")
    need(min(F(".647")-F(".644223"),F(".65")-F(".647"))-F(".0005")>F(".00225")
         and series(2400000*F(".00225")**2)*6>1000000,"GNA5 tail")
    # GNB. Compare path-respecting storage with one explicit mixed support.
    from itertools import product as paths_product
    b,c,sn=F(14,25),F(24,25),F(7,25)
    v=Box(c*c+9*sn*sn).root()
    C=3-v
    U=(4-sq(C)).root()
    r=sn/(c+b)
    witness=2*b+(c+b)*(1-r*r)+2*sn*r
    gap=F(11,950)
    E=3+3*b
    need(c*c+sn*sn==1 and 2*sn==b and 0<r<1 and witness==1+3*b+gap
         and witness==4*b+c-b+sn**2/(c+b)
         and c-b+9*sn**2/(c+b)==F(821,950),"GNB2 dual")
    need(1<U.l<U.h<C.l and C.h+gap<2 and v.h<1+b and
         U.h+1+4*b<E and E+gap<3+4*b,"GNB3 stability")
    def separate(n,cap):
        vals=[]
        for j in (1,-1):
            single=[1 if j==1 else v,b,2*b if j==1 else b,U if j==1 else C]
            double=[1+b,b,2*b,2]
            for counts in paths_product(range(3),repeat=n):
                if sum(counts)<=cap:
                    vals.append(sum((0,box(single[i]),box(double[i]))[m]
                                    for i,m in enumerate(counts))+Box(0))
        return Box(max(t.l for t in vals),max(t.h for t in vals))
    for n,cap,target in [(3,3,1+3*b),(4,5,E),(4,6,3+4*b)]:
        val=separate(n,cap)
        need(target-F(1,10**20)<val.l<=target<=val.h<target+F(1,10**20),
             "GNB separate enumeration")
    def success(raw,total):
        return F(1,2)+F(1,5)*raw/total
    need(success(1+3*b,1+2*b)==F(399,530)
         and success(witness,1+2*b)==F(3796,5035)
         and success(E,2+2*b)==F(4,5)
         and success(witness+2,2+2*b)==F(4,5)+F(11,14820),"GNB success")
    need(F(11,29640)-F(".00007")>F(".0003")
         and series(140000000*F(".0003")**2)>250000,"GNB4 electronic comparison")
    # GNC. Family optimum and zero-offset control at the same b and u.
    b,m,u,v,C,U=map(lambda j:F(j,7),(4,3,5,9,8,6))
    c=Box(45).root()/7
    need(v*v==1+2*b*b and C==2*u+1-v and U*U==4*u*u-C*C
         and U==2*u-b and v==3*m and m==1-b,"GNC parameter identities")
    for offset in [0,m]:
        e0=1+offset+3*b+2*u
        w0=1+2*b+offset+u
        for sign in [-1,1]:
            for relative in [-1,1]:
                singles=[(1 if relative==1 else v)+sign*offset,b+(1-sign)*offset,
                         2*b if relative==1 else b,U if relative==1 else C]
                doubles=[1+sign*offset+b,singles[1],2*b,2*u]
                vals=[sum((0,singles[i],doubles[i])[n0] for i,n0 in enumerate(a0))
                      for a0 in paths_product(range(3),repeat=4) if sum(a0)<=5]
                need(max(vals)<=e0 and (relative<0 or max(vals)==e0),"GNC separate threshold")
        excess=(1-c)*(1-b+offset)/(c+b-offset)
        gap=excess/(5*w0)
        if offset==0:
            need(success(e0,w0)==F(".79") and F(".00081749")<gap.l<=gap.h<F(".00081750"),
                 "GNC independent control")
        else:
            need(F(".00197505")<gap.l<=gap.h<F(".00197506"),"GNC mixed gain")
            q0=Box(e0)/(e0+excess)
            need(F(".99295")<q0.l<=q0.h<F(".99296"),"GNC survival")
            robust=F(1,2)+F(".999")*(e0+excess-(c+b-offset)*F(".03")**2)/(5*w0)
            need(robust.l>F(".77989") and min(robust.l-F(".77907"),
                 F(".77907")-success(e0,w0))>F(".0008")
                 and series(30000000*F(".00065")**2)>250000,"GNC test")
    # GND. Original weights. Two signed plane certificates.
    b,c,sn=F(14,25),F(24,25),F(7,25)
    v=Box(1+2*b*b).root()
    z=c-b+sn*sn/(c+b)
    base=3+3*b
    optimum=base+F(11,950)
    need(z+b+F(".72")+3*b+2*F(".24")+2*F(".4")==optimum
         and 3*b+2*F(".16")+2*F(".4")-2*b==3*b,
         "GND trace charges")
    def minor(x,y,h):
        need(box(x).l>0 and box(x*y-h*h).l>0,"GND positive minor")
    minor(z+F(".22")-F(".30")*(1+c)-F(".08"),
          F(".22")-F(".30")*(1-c)-F(".08"),F(".08")-F(".30")*sn)
    yy=(v-b)/2
    top=yy*(1+Box(c)/v)
    bottom=yy*(1-Box(c)/v)
    off=yy*(Box(3*sn)/v)
    minor(top+b-c,bottom+b+c,off-sn)
    minor(top+F(".16")-F(".30")*(1+c)-F(".08"),
          bottom+F(".16")-F(".30")*(1-c)-F(".08"),off-F(".30")*sn-F(".08"))
    lo,hi=F("1.6"),F("1.8")
    need(4-lo*lo==F("1.2")**2 and F(".3")*F("1.2")==F(".36")
         and 1-F(".21")*(4-hi*hi)<F(".92")**2
         and F(".7")*F("1.2")<F(".92")
         and lo*b+lo*(lo-b)/2>1 and F(".2")*lo>F(".28")
         and F(".3")*lo>F(".44"),"GND fourth path")
    for sig,L in [(1,F("1.2")),(-1,hi)]:
        a0,a1=F(".8"),F(".36")
        diff=Box(a0*a0+a1*a1-2*sig*a0*a1*sn).root()
        values=[(a0+a1+diff.h)/2,(a0+a1-diff.l)/2,a1,0,
                a0*(1+L/2),a0*(1-L/2)]
        values+=([2*a1,0] if sig==1 else [a1,a1])
        need(F("1.2")+sum(sorted(values,reverse=True)[:4])<F("4.531")<v.l+3*b+lo,
             "GND rank-four ceiling")
    edge=3-v+F(11,950)
    need(F("1.73596144")<edge.l<=edge.h<F("1.73596146")
         and F(".99753197")<base/optimum<F(".99753198")
         and success(optimum,F(78,25))==F(4,5)+F(11,14820),"GND crossing")
    # GNE. Real symmetric 2x2 matrices as (top, bottom, off).
    def add2(*ms):
        return tuple(map(sum,zip(*ms)))
    def scale2(a,x):
        return tuple(a*u for u in x)
    def diag2(x):
        return (x,x,0)
    def det2(M):
        return M[0]*M[1]-M[2]*M[2]
    def inv2(M):
        minor(*M)
        return scale2(Box(1)/det2(M),(M[1],M[0],-M[2]))
    root=Box(45).root()
    zz=root-1+Box(4)/(root+1)
    for e,t,h,j,d0,d in [(1,1,F("3.9"),F("2.87"),F(".56"),F(".56")),
                         (-1,1,F(10,3),F(10,3),F(2,3),F(23,30)),
                         (1,-1,F(5,2),F(5,2),F(1,2),F("1.6")),
                         (-1,-1,F(5,2),F(5,2),F(1,2),F("1.6"))]:
        y2,y3=3*(1-e),2*(1+t)
        for top,btm,other,amount in [(7-3*e,-7-3*e,0,y2),(4,-4,4*t,y3)]:
            for u1,u2,w1 in [(top,other,amount),(btm,-other,0)]:
                need(w1+4>=max(u1,u1+u2) and
                     w1+d>max(0,u1-h)+max(0,u2-j),"GNE diagonal")
        A4=(5,-5,0)
        B4=scale2(F(t,5),(-7,7,24))
        y4=add2((5-h,0,0),scale2((5-j)/10,add2(diag2(5),B4)),diag2(-d0))
        line=add2(y4,diag2(4),scale2(-1,A4))
        for mat in (y4,line,add2(line,scale2(-1,B4))):
            need(min(mat[:2])>=0 and det2(mat)>=0 and d>=d0,"GNE path four")
        A1=(3*e+root,3*e-root,2)
        B1=(0,0,-4*t)
        if t==-1:
            y1=scale2(F(5+3*e,18),(9+root,9-root,6))
            minor(*add2(y1,diag2(4),scale2(-1,A1)))
        else:
            y1=(zz if e==1 else 0,0,0)
        L=add2(y1,diag2(d))
        residual=add2(L,scale2(-(7+3*e-h)/14,(7+root,7-root,2)),
                      scale2(-(4-j)/2,(1,1,-t)))
        if t==-1:
            minor(*residual)
        else:
            if e==1:
                need(det2(residual).h<0,"GNE split failure")
            N=add2(B1,diag2(-j))
            left=inv2(L)
            right=inv2(add2(L,diag2(h),scale2(-1,A1)))
            def quadratic(x):
                R=add2(scale2(1-x,left),scale2(x,right))
                return 1-R[0]*N[0]-R[1]*N[1]-2*R[2]*N[2]+det2(R)*det2(N)
            a0,mid,end=map(quadratic,[0,F(1,2),1])
            a2=2*(a0+end-2*mid)
            a1=end-a0-a2
            need(a2.l>0 and (4*a2*a0-sq(a1)).l>0,"GNE all plane angles")
        cost=y2+y3+sum(y4[:2])+12+2*d+h+j
        if t==1 and e==1:
            need(cost==26,"GNE tight trace")
        else:
            need(cost+(5+3*e if t==-1 else 0)==F("32.2")<26+zz.l,"GNE other signs")
    rstar=Box(2)/(root+1)
    rad=((zz-6)/(root+1)).root()
    for val,lower,upper in [(rstar-rad,".0878065",".0878066"),(rstar+rad,".4311210",".4311211"),
                            (Box(32)/(26+zz),".99295216",".99295217"),
                            (F(1,2)+(26+zz)/115,".7802359266",".7802359267")]:
        need(F(lower)<val.l<=val.h<F(upper),"GNE alignment and optimum")
    for surv,vl,vh,tl,th in [(F(1),".93554733",".93554734",".06662",".06663"),
                              (F(".999"),".94481146",".94481147",".05676",".05678")]:
        vis=(sq((32/surv-16-zz)/2)-16).root()/3
        need(F(vl)<vis.l<=vis.h<F(vh)
             and (series(F(tl))+F(2,factorial(31)))*vis.h<1<series(F(th))*vis.l,
             "GNE4 survival, visibility and delay")
    # GNF. Calibrated five-slot population-preserving channel.
    raw=26+zz
    surv=F(".999")
    a_success=F(1,2)+surv*raw/115
    b_success=F(1,2)+surv*(32+F(".1")*(raw-32))/115
    critical=Box(32/surv-32)/(raw-32)
    benchmark=F(1,2)+F(32,115)
    need(F(".1410285")<critical.l<=critical.h<F(".1410286")
         and F(".7799556")<a_success.l<=a_success.h<F(".7799557")
         and b_success.h<F(".778180")<benchmark,"GNF4 channel completions")
    def slot_bound(vis,q0):
        return F(1,2)+q0*(16+zz+2*Box(16+9*vis*vis).root())/115
    moved=slot_bound(F(".995"),surv)
    old=slot_bound(F(".1"),F(1))
    need(moved.l>F(".77979") and old.h<F(".76305")<benchmark
         and min(moved.l-F(".779"),F(".779")-benchmark)>F(".00073")
         and series(32000000*F(".00063")**2)>250000
         and 1/series(F(".1"))<F(".94481"),"GNF5 routing and timing")
    # GNG. Compare the explicit rotation to the optimal dedicated pair.
    hx=(7+root-(root+1)*sq(rstar)+4*rstar)/2
    jx=4*rstar
    need(8<(hx+jx).l and (hx+jx).h+F(".04")<F("8.192")
         and (hx-jx).l>F("6.075") and F(40,401)>F(".0997")
         and -F(".32")-F(".192")*F("1.145")/4+F("5.475")*3*F(".0997")/4>F(".03"),
         "GNG uniform improvement")
    for v,q0,b0,w0 in [(".9352","1",".778250462",".778272014"),
                       (".9445",".999",".778251485",".778270333")]:
        v,q0=F(v),F(q0)
        m0=Box(16+9*v*v).root()
        t0=v/20
        co,si=(1-t0*t0)/(1+t0*t0),2*t0/(1+t0*t0)
        g0=(-32+18*v)*si*si+((hx+jx-8*co)*(4*co-m0)+(hx-jx-6*si)*3*v*si)/4
        base=slot_bound(v,q0)
        win=base+q0*(1-v)*g0/m0/115
        for prob,approx in [(base,b0),(win,w0)]:
            need(F(approx)-F("1e-9")<prob.l<=prob.h<F(approx)+F("1e-9"),"GNG rounding")
        need(base.h<benchmark and win.l>benchmark+F(".0000089"),"GNG crossing")
    need(series(2200000000000*F(".0000024")**2)>250000,"GNG resolution")
    # GNH. Sharpen the GNE sign rows, retaining the exact plane angle.
    need((6-2*root/3).l>1,"GNH sixth early eigenvalue")
    for e,t in [(-1,1),(1,-1),(-1,-1)]:
        h=j=F(10,3) if t==1 else F(5,2)
        d=4-h
        y1=(F(".107"),F(".015"),F("-.039")) if t==1 else scale2(F(5+3*e,18),(9+root,9-root,6))
        if t==1:
            minor(*y1)
        A1=(3*e+root,3*e-root,2)
        B1=(0,0,-4*t)
        minor(*add2(y1,diag2(4),scale2(-1,A1)))
        if t==1:
            minor(*add2(y1,diag2(4),scale2(-1,A1),scale2(-1,B1)))
        L=add2(y1,diag2(d))
        N=add2(B1,diag2(-j))
        left=inv2(L)
        right=inv2(add2(L,diag2(h),scale2(-1,A1)))
        a0,mid,end=map(quadratic,[0,F(1,2),1])
        a2=2*(a0+end-2*mid)
        a1=end-a0-a2
        lead,disc=(62,26) if t==1 else ((3,31) if e==1 else (1,8))
        need(a2.l>lead and (4*a2*a0-sq(a1)).l>disc,"GNH full plane")
        for top,btm,other,amount in [(7-3*e,-7-3*e,0,3*(1-e)),(4,-4,4*t,2*(1+t))]:
            for u1,u2,w1 in [(top,other,amount),(btm,-other,0)]:
                need(w1+d>=max(0,u1-h)+max(0,u2-j),"GNH diagonal")
        y4trace=2*(5-h)-2*(F(2,3) if t==1 else F(1,2))
        cost=12+2*d+2*h+3*(1-e)+2*(1+t)+y4trace+(sum(y1[:2]) if t==1 else 5+3*e)
        need(cost==(F("32.122") if t==1 else 32),"GNH trace")
    for q0,lo0,hi0,lo1,hi1 in [(F(1),".8149085",".8149086",".8038585",".8038586"),
                                (F(".999"),".8410117",".8410118",".8553569",".8553570")]:
        va=Box(32/q0-31)/(zz-5)
        vb=(32/q0-F("31.5"))/F(".622")
        need(F(lo0)<va.l<=va.h<F(hi0) and F(lo1)<vb<F(hi1),"GNH thresholds")
    need(series(F(".17315"))*va.l>1 and
         (series(F(".05709"))+F(2,factorial(31)))*F(".9445")<1,"GNH times")
    # GNI. The classical prices and the linked decoder deficit.
    price=6-2*root/3
    cap=27+Box(16)/(price+3)
    first=(F("4.4"),F("2.3"),F("-.83"))
    for mat in (diag2(2),(-3+root,-3-root,2),(0,0,-4),(-3+root,-3-root,-2)):
        minor(*add2(first,scale2(-1,mat)))
    need(price.l>0 and price.h<2 and sum(first[:2])+10+8+F("6.2")==F("30.9")
         and (price*(12-price)).l<=16<=(price*(12-price)).h,"GNI classical prices")
    def linked(v):
        g=(1-v)*price/20
        return cap+(raw-cap)*v*v/(v+g)
    for q0,a0,l0,h0 in [(F(1),".865877",".8753005",".8753006"),
                         (F(".999"),".884792",".8928995",".8928996")]:
        target=32/q0
        free=(target-cap)/(raw-cap)
        need(F(a0)-F(".0000005")<free.l<=free.h<F(a0)+F(".0000005")
             and F("30.9")+F("1.222")*F(h0)<target
             and linked(F(l0)).h<target<linked(F(h0)).l,"GNI linked root")
    need(series(F(".11329"))*F(".8928995")>1,"GNI excluded hold")
    # GNJ. Fractional reply vertex and two rotating rays.
    for slope in (F("2.87"),F(3)):
        p0=price/(price+slope)
        save=slope*p0
        need(save.h<price.l and (4*(1-p0)-save).l>0,"GNJ empty and middle rows")
        for aa,bb,dd in [((3+root,3-root,2),(0,0,-4),(12-price,price,0)),
                         ((3,-3,4),(3,-3,-4),(cap-24,price,0))]:
            test=add2(dd,scale2(-p0,aa),scale2(-1,bb),diag2(-save))
            if slope==3:
                need(det2(test).h<0,"GNJ rejected slope")
            else:
                minor(*test)
    k0=F("2.87")+price
    span=raw-cap
    prod=price*k0
    total=price+k0
    need(0<span.l<span.h<2 and (sq(total)-4*prod*144/140).l>0,"GNJ concavity")
    rho_bound=(total-(sq(total)-4*prod*span*(24-span)/140).root())/(2*span)
    need(F(".1911086")<rho_bound.l<rho_bound.h<F(".1911087"),"GNJ coupling coefficient")
    def joint_rays(v):
        return cap+span*v*v/(v+(1-v)*rho_bound)
    for q0,l0,h0 in [(F(1),".8869652",".8869653"),(F(".999"),".9029634",".9029635")]:
        target=32/q0
        need(F("30.9")+F("1.222")*F(h0)<target
             and joint_rays(F(l0)).h<target<joint_rays(F(h0)).l,"GNJ threshold")
    need(series(F(".10208"))*F(".9029634")>1,"GNJ excluded hold")
    # GNK. All angles, including the two active plane rays of a contraction.
    def positive_quartic(poly):
        from math import comb
        values=[poly(F(i,4)) for i in range(5)]
        # Newton interpolation at 0,1/4,...,1 then power to Bernstein.
        coeff=[0]*5
        basis=[F(1)]
        for i in range(5):
            for j,r0 in enumerate(basis):
                coeff[j]+=values[0]*r0
            values=[y-x for x,y in zip(values,values[1:])]
            basis=[(4*x-i*y)/(i+1) for x,y in zip([F(0)]+basis,basis+[F(0)])]
        bern=[sum(coeff[k]*F(comb(i,k),comb(4,k)) for k in range(i+1)) for i in range(5)]
        def split(v,depth):
            if all(box(x).l>0 for x in v):
                return
            need(depth>0,"GNK Bernstein positivity")
            rows=[v]
            while len(rows[-1])>1:
                row=rows[-1]
                rows.append([(a+b)/2 for a,b in zip(row,row[1:])])
            split([row[0] for row in rows],depth-1)
            split([row[-1] for row in reversed(rows)],depth-1)
        split(bern,20)
    h,j,d=F("3.9"),F("2.87"),F(".56")
    A1,B1,Y1=(3+root,3-root,2),(0,0,-4),(zz,0,0)
    A4,B4=(5,-5,0),(F("-1.4"),F("1.4"),F("4.8"))
    Y4=add2((5-h,0,0),scale2((5-j)/10,add2(diag2(5),B4)),diag2(-d))
    def adj(M):
        return (M[1],M[0],-M[2])
    for weight,cut,tilt in [(F(".04"),0,0),(F(".05"),0,0),
                            (0,F(".0231"),F(".067")),(0,F(".0282"),F(".082")),
                            (0,F(".0308"),F(".09")),(0,F(".037"),F(".11")),
                            (0,F(".0402"),F(".12")),(0,F(".044"),F(".132"))]:
        factor=1+2*weight
        for a,b,y in [(4,0,0),(-10,0,0),(4,4,4),(-4,-4,0)]:
            need(y+d+weight*(10+a+b)-cut>=max(0,factor*a-h)+max(0,factor*b-j),
                 "GNK diagonal price")
        for aa,bb,yy in [(A1,B1,Y1)]+([] if weight else [(A4,B4,Y4)]):
            base4=add2(yy,diag2(d+10*weight-cut),scale2(weight,add2(aa,bb)))
            M=add2(scale2(factor,aa),diag2(-h))
            N=add2(scale2(factor,bb),diag2(-j))
            minor(*base4)
            minor(*add2(base4,scale2(-1,M)))
            need(box(det2(N)).h<0,"GNK indefinite N")
            def plane_poly(x):
                L=add2(base4,diag2(tilt*x))
                R=add2(L,scale2(-1,M))
                S=add2(scale2(x*det2(L),adj(R)),scale2((1-x)*det2(R),adj(L)))
                return (det2(L)*det2(R)-S[0]*N[0]-S[1]*N[1]-2*S[2]*N[2]
                        +det2(add2(L,scale2(x-1,M)))*det2(N))
            if weight==F(".05"):
                need(box(plane_poly(F(".345"))).h<0,"GNK failed pilot")
            else:
                positive_quartic(plane_poly)
    for v,q0,cut,tilt in [(F(".8924572"),F(1),F(".0282"),F(".082")),
                          (F(".9077231"),F(".999"),F(".0231"),F(".067"))]:
        slope=2*tilt*v/(1-v)
        loss=(total-prod/slope)/2
        upper=v*(raw-2*cut)+(1-v)*(cap+slope*sq(loss)/prod)
        need(upper.h<32/q0 and F("30.9")+F("1.222")*v<32/q0,"GNK exclusion")
    need(series(F(".09682"))*F(".9077231")>1,"GNK waiting time")
    v=F(".908")
    def saving(x):
        return (total-(sq(total)-4*prod*x).root())/2
    def allowed_gap(x):
        return raw-(F(32)/F(".999")-(1-v)*(cap-saving(x)))/v
    xl,xh=F(".319"),F(".35")
    gap=allowed_gap(xl)
    need(F("30.9")+F("1.222")*v<F(32)/F(".999") and allowed_gap(xh).h<0
         and gap.h<2*(F(".0282")-F(".082")*xl)
         and ((1-v)*prod/(total-2*saving(xl))).h<2*v*F(".082")
         and 20+25*gap.h<F("20.102")
         and (2*sq(span.root()-gap.root())/(1-Box(1-xh).root())).l>F("15.8")
         and xl*(1-xl)>sq(F(".466")) and xh*(1-xh)<sq(F(".477")),"GNK near crossing")
    b_slot=F("1.9")
    top1=3+root+Box(4)/(b_slot+root-3)
    top4=3+F(16)/(3+b_slot)
    newcap=12+b_slot+top1+top4
    # GNL. Certify the fractional diagonal bound on the entire square.
    from functools import lru_cache
    @lru_cache(None)
    def row_gap(p,r):
        def small(mat):
            a,b,c=mat
            return ((a+b-(sq(a-b)+4*sq(c)).root())/2).l
        first=small((top1-p*(3+root),b_slot-p*(3-root),4*r-2*p))
        fourth=small((Box(top4)-3*(p+r),Box(b_slot)+3*(p+r),4*(r-p)))
        return min(b_slot,4*(1-p),first,fourth)
    @lru_cache(None)
    def ordinary(p):
        return min(row_gap(1-p,F(0)),row_gap(1-p,F(1)))
    need(2*ordinary(F(1,2))>F("1.04"),"GNL all ordinary")
    def region(p0,p1,s0,s1,depth):
        corners=[(p,s,ordinary(p)+row_gap(p,1-s)) for p in (p0,p1) for s in (s0,s1)]
        if min(g for p,s,g in corners)>F("1.04"):
            return 1
        need(depth>0 and s1<=F(1,2),"GNL diagonal coverage")
        pm,sm=(p0+p1)/2,(s0+s1)/2
        lam=Box(sm*(1-pm)/(pm*(1-sm))).root().l
        if all(g+F(".008")>F("2.92")*((1+lam)*p*(1-s)+(1+1/lam)*s*(1-p))
               for p,s,g in corners):
            return 1
        return sum(region(a,b,c,d,depth-1) for a,b in [(p0,pm),(pm,p1)]
                   for c,d in [(s0,sm),(sm,s1)])
    half=F(1,2)
    count=sum(region(F(0),half,s,s+half,16) for s in (F(0),half))
    need(top1.l>b_slot and top4>6 and top1.l*b_slot>16,"GNL row prices")
    for v,q0,cut,tilt in [(F(".9099"),F(1),F(".044"),F(".132")),
                          (F(".92525"),F(".999"),F(".0402"),F(".12"))]:
        target=32/q0
        need(F("30.9")+F("1.222")*v*v/(v+(1-v)*F(2,15))<target,
             "GNL negative first sign")
        for x in [0,cut/tilt,F("1.048")/F("2.92"),1]:
            ceiling=v*(raw-2*max(0,cut-tilt*x))+(1-v)*(newcap-min(F("1.04"),F("2.92")*x-F(".008")))
            need(ceiling.h<target,"GNL all angular segments")
    need(series(F(".07770"))*F(".92525")>1,"GNL hold")
    # GNM. Reserve two input-direction penalties against the same no ray.
    h,j=F("3.71"),F("3.06")
    Y4=add2((5-h,0,0),scale2((5-j)/10,add2(diag2(5),B4)),diag2(-d))
    for mat in [Y4,add2(Y4,diag2(4),scale2(-1,A4)),
                add2(Y4,diag2(4),scale2(-1,A4),scale2(-1,B4))]:
        minor(*mat)
    g1,g4=F(".06"),F(".6")
    cut0,tilt0=F(".03508"),F(".105")
    for a,b,y in [(4,0,0),(-10,0,0),(4,4,4),(-4,-4,0)]:
        need(y+d-cut0>=max(0,a-h)+max(0,b-j),"GNM diagonal")
    for cut,tilt in [(cut0,tilt0),(0,0)]:
        for aa,bb,yy,pen in [(A1,B1,Y1,diag2(g1)),(A4,B4,Y4,(g4,0,0))]:
            if aa is A4 and not cut:
                need(g4<=5-h,"GNM fourth split")
                continue
            base4=add2(yy,diag2(d-cut),scale2(-1,pen))
            M=add2(aa,diag2(-h),scale2(-1,pen))
            N=add2(bb,diag2(-j))
            minor(*base4)
            minor(*add2(base4,scale2(-1,M)))
            need(box(det2(N)).h<0,"GNM indefinite")
            positive_quartic(plane_poly)
    v=F(".9303")
    target=F(32)/F(".999")
    slot=F("2.08")
    off=F("-.30")
    first_top=3+root+Box(4)/(slot+root-3)
    fourth_top=3+sq(4-off)/(slot+3)
    joint4=add2(scale2(v,(F(".8")*(10-h-j)-d,F(".2")*(10-h-j)-d,F(".4")*(j-h))),
                scale2(1-v,(fourth_top-slot,0,off)))
    minor(*joint4)
    slotcap=(12+slot+first_top+fourth_top).h
    need(series(F(".07225"))*v>1,"GNM hold")
    need(slot*first_top.l>16 and (fourth_top-6)*(slot+6)>off*off
         and (fourth_top-3)*(slot+3)>sq(4+off),"GNM majorants")
    need(F("30.9")+F("1.222")*v*v/(v+(1-v)*F(2,15))<target,"GNM alternate")
    @lru_cache(None)
    def direction_gap(p,r,e,f):
        def small(a,b,c):
            return ((a+b-Box(sq(a-b).h+4*sq(c)).root())/2).l
        first=small(first_top-p*(3+root),slot-p*(3-root),4*r-2*p)+e
        fourth=small(Box(fourth_top)-3*(p+r)+4*f/5,Box(slot)+3*(p+r)+f/5,
                     off-4*(p-r)+2*f/5)
        return min(slot,4*(1-p),first,fourth)
    @lru_cache(None)
    def companion(p):
        return min(direction_gap(1-p,F(0),0,0),direction_gap(1-p,F(1),0,0))
    required=(v*raw.h+(1-v)*slotcap-target)/(1-v)
    need(2*companion(half)>required,"GNM no exception")
    def rectangles(p0,p1,s0,s1,depth):
        pm,sm=(p0+p1)/2,(s0+s1)/2
        lam=Box(sm*(1-pm)/(pm*(1-sm))).root().l
        points=[(p,s,companion(p),required+2*v/(1-v)*(tilt0*((1+lam)*p*(1-s)
                    +(1+1/lam)*s*(1-p))-cut0)) for p in (p0,p1) for s in (s0,s1)]
        for num in [0,12,10,14,8,6,4,2,16,11,13,9,7,5,3,1,15,18,20]:
            ell=F(num,4)
            def transfer(g):
                u=g*v/(1-v)
                return u*ell/(u+(1-p0)*ell)
            e,f=transfer(g1),transfer(g4)
            margins=[h0+direction_gap(p,1-s,e,f)-ell*p for p,s,h0,_ in points]
            if min(margins)>required or (s1<=half and all(m>pt[3] for m,pt in zip(margins,points))):
                return 1
        need(depth>0,"GNM coverage "+str((float(pm),float(sm))))
        return sum(rectangles(a,b,c,d,depth-1) for a,b in [(p0,pm),(pm,p1)] for c,d in [(s0,sm),(sm,s1)])
    print("GNM rectangles",sum(rectangles(F(0),half,s,s+half,14) for s in [F(0),half]))
    # GNN. Balanced aligned family, optimized over the full Bloch disk.
    k=1+root
    v=F(".94415987")
    e=(1-v)/4
    mu=F(".36528531")
    ms=[F("4.96254688"),F("4.84504335")]
    quad=(1-e)**2-v*v
    C0=sum(1/(2*m) for m in ms)
    B0=12*quad*(1/(2*ms[0])-1/(2*ms[1]))
    D0=mu-16*quad*C0
    D1=mu-9*quad*C0
    determinant=D0*D1-B0**2
    need(D0>0 and determinant>0,"GNN multiplier")
    def aligned_gap(r):
        base=raw-10-k*sq(r-rstar)+mu
        lz,lx=8*e,0
        for sig,d0,m0 in [(1,(7+root-k*r*r+4*r)/2,ms[0]),(-1,-4*r,ms[1])]:
            base+=(25*v*v+sq(e*d0)+m0*m0)/(2*m0)-sig*e*d0
            lz+=4*sig*e*(1-e)*d0/m0
            lx+=3*e*(1-e)*d0/m0
        return target-base-(D1*sq(lz)+2*B0*lz*lx+D0*sq(lx))/(4*determinant)
    positive_quartic(aligned_gap)
    v=F(".94415988")
    e=(1-v)/4
    r=F(".25855113")
    sn=F(".10526798")
    co=Box(1-sn*sn).root()
    val=raw-10-k*sq(r-rstar)
    for sig,d0 in [(1,(7+root-k*r*r+4*r)/2),(-1,-4*r)]:
        u=4*sig*co+3*sn
        val+=(sq(v)*(25-sq(u))+sq((1-e)*u+e*d0)).root()-sig*e*(d0-u)
    need(val.l>target,"GNN aligned witness")
    # Gram-Schmidt on two three-component rays.
    def dot(a,b):
        return sum(i*j for i,j in zip(a,b))
    def unit(a):
        norm=box(dot(a,a)).root()
        return [box(i)/norm for i in a]
    xx=unit([48731931,13115721,49529554])
    tmp=[72459105,-18008971,-66523342]
    yy=unit([j-dot(xx,tmp)*i for i,j in zip(xx,tmp)])
    ca,sa=unit([70616047,3657033])
    co,sn=sq(ca)-sq(sa),2*ca*sa
    def trial(v0):
        e0=(1-v0)/4
        score=Box(8)
        for sig in [1,-1]:
            def apply(z):
                a,b,c=z
                if sig==1:
                    return [(3+root)*a+2*b,2*a+(3-root)*b,4*c]
                return [-4*b,-4*a,Box(0)]
            d0=dot(xx,apply(xx))
            y0=dot(yy,apply(yy))
            off=v0*dot(xx,apply(yy))
            u=4*sig*co+3*sn
            bias=e0*(d0-u)
            mag=(sq(v0)*(25-sq(u))+sq(u+bias)).root()
            need(mag.l>max(abs(bias.l),abs(bias.h)),"GNN fourth sign")
            score+=bias+mag
            top=d0-2*bias
            if sig==1:
                minor(top,y0,off)
                score+=top+y0
            else:
                need((top*y0-sq(off)).h<0,"GNN classical signs")
                score+=(top+y0+(sq(top-y0)+4*sq(off)).root())/2
        return score
    win=trial(F(".944115"))
    need(F("32.03203500")<win.l<=win.h<F("32.03203502") and win.l>target
         and trial(F(".94")).h<target and
         (series(F(".05750"))+F(2,factorial(31)))*F(".944115")<1,"GNN improved capture")
    # GNO. Three arbitrary outputs plus the full fourth path and one balanced splitter.
    vis=F(".94")
    eta=(1-vis)/2
    delta=1-eta
    vv=vis**2/delta
    tau=F(".09")
    mult=F(".39")
    shift=F("-.017")
    need((vv<=delta**2 and 16*(delta**2-vv)/k.h>F(".06")
          and 16*(1-vv/delta)/k.h>F(".06")),"GNO angular curvature")
    need(vis**2/tau-max(8*(2-eta)**2/(32*tau+mult),
             F("4.5")*(2-eta)**2/(18*tau+mult))>F(".3"),"GNO Hessian")
    scale=4*Box(vv).root()/k
    need((scale*(F(".103")/delta-F(".017"))).h<F(".045")
         and (scale*(F(".137")/delta+F(".017"))).h<F(".079"),"GNO off diagonal")
    def endpoint(a,b,z,kind):
        p=(2-eta)*a-1+eta
        r=(2-eta)*b-1+eta*z
        Q=50*tau+vis**2/tau*(a*(1-a)+b*(1-b))+mult+4*sq(p-r)/(32*tau+mult)+F("2.25")*sq(p+r)/(18*tau+mult)
        if kind==2:
            return Box(Q+22+10*eta*(1-a))
        D=1-eta*(1-a)
        base=Q+4+4*(D+2)+shift**2/5
        if kind==1:
            return base+root-1+Box(sq(4*z-2-shift))/k
        u=4*eta*(z*a-b)-shift
        err=F(".137") if z else F(".103")
        return base+(root-1)*D+Box(4*D+4*(1-2*z)*u+err**2/delta)/k
    for z,kind,aa,bb in [(0,0,"1",".08"),(0,1,".845",".21"),(1,0,".77",".485"),
                         (1,1,".68",".49"),(0,2,".425",".44"),(1,2,".26",".725")]:
        a,b=F(aa),F(bb)
        val=endpoint(a,b,z,kind)
        da=(endpoint(a+1,b,z,kind)-endpoint(a-1,b,z,kind))/2
        db=(endpoint(a,b+1,z,kind)-endpoint(a,b-1,z,kind))/2
        if a==1:
            need(da.l>0,"GNO boundary gradient")
            da=Box(0)
        bound=val+(sq(da)+sq(db))/F("1.2")
        need(bound.h<(32 if kind==2 else F("31.998") if z else F("32.0252")),"GNO endpoints")
    def disk_slack(z):
        gap=target-F("32.0252")*(1-z)-F("31.998")*z+F(".06")*z*(1-z)
        return sq(gap)-sq(F(".045")+F(".034")*z)*z*(1-z)
    positive_quartic(disk_slack)
    # GNP. Control coherence between the triple and the intact qubit.
    for z,kind,bb in [(0,0,".34"),(0,1,".385"),(1,0,".615"),(1,1,".575")]:
        a,b=F(".53"),F(bb)
        val=endpoint(a,b,z,kind)
        da=(endpoint(a+1,b,z,kind)-endpoint(a-1,b,z,kind))/2
        db=(endpoint(a,b+1,z,kind)-endpoint(a,b-1,z,kind))/2
        need(da.l>0 and (val+sq(db)/F("1.2")).h<F("31.988"),"GNP restricted endpoints")
    need(16*(1-vv/delta)/k.h>F(".12"),"GNP second curvature")
    for z,kind,aa,bb,limit in [(0,1,".845",".21","32.0248"),(1,0,".77",".485","31.917")]:
        a,b=F(aa),F(bb)
        da=(endpoint(a+1,b,z,kind)-endpoint(a-1,b,z,kind))/2
        db=(endpoint(a,b+1,z,kind)-endpoint(a,b-1,z,kind))/2
        need((endpoint(a,b,z,kind)+(sq(da)+sq(db))/F("1.2")).h<F(limit),"GNP endpoint")
    def determinant_slack(z):
        g=F("32.0252")*(1-z)+F("31.917")*z-F(".06")*z*(1-z)
        h=F("32.0248")*(1-z)+F("31.998")*z-F(".12")*z*(1-z)
        return (F("32.0284")-g)*(F("32.0284")-h)-sq(F(".045")+F(".034")*z)*z*(1-z)
    positive_quartic(determinant_slack)
    for ceiling,left0,right0 in [("32.008","31.988","31.988")]:
        def corrected_slack(z):
            gap=F(ceiling)-F(left0)*(1-z)-F(right0)*z+F(".06")*z*(1-z)
            return sq(gap)-sq(F(".045")+F(".034")*z)*z*(1-z)
        positive_quartic(corrected_slack)
    gap0=5*vis-eta*15
    gap1=5*vis-eta*10
    cross=sq(eta*10)/4
    need(gap0>0 and F(1,2)+eta*10/4/(5*vis-eta*15/2)<F(".53")
         and F(1,2)/(1-cross/(2*sq(gap1)))<F(".51")
         and cross<sq(gap1),"GNP ray weight and Schur loss")
    dedicated=raw-10+2*Box(16+9*sq(vis)).root()
    for top,loss in [(F("32.0284"),sq(eta)*(51/gap1+81/(5*vis-9*eta))),
                     (F("32.008"),sq(eta)*306/gap0)]:
        need(dedicated.h<target and top<target and
             loss<sq(Box(target-dedicated.h).root()+Box(target-top).root()).l,
             "GNP all splitting ratios")
        upper=dedicated.h+sq(loss+top-dedicated.h)/(4*loss)
        weight=F(".00056")/(1-vis)
        need(upper<F("32.03019") and (1-weight)*upper+weight*raw.h<target,
             "GNP extension by convexity")
    # GNQ. Fourth-input filter, two balanced pairs and all interior fractions.
    err=raw.h-32
    need(err<F(".228") and 1-err>sq(F(".87"))
         and 8*F("1.13")+err<10-err,"GNQ filter removal")
    paired=2*Box(25*vis**2+16*(delta**2-vis**2)).root()+5*eta
    need(paired.h<F("9.744") and 32*vis+F("30.9")*(1-vis)<=F("31.934"),
         "GNQ both mixed qubit and rank fallback")
    schur=(sq(4/delta-2)-4)/k.l
    shift_neg=F(".026")
    need(raw.h-10-4*eta+schur+paired.h<F("31.934")
         and 22+shift_neg+paired.h<F("31.934")
         and (7-root.h+shift_neg)*(4+(3+root.l)*delta)>sq(2+2*eta),
         "GNQ both mixed signed triple prices")
    gH,gJ=5*vis-15*eta,5*vis-9*eta
    peak=2*(10+gH)/(3*delta)
    crosspos=max(F(25),sq(peak)*(1-delta*peak/(10+gH)))
    cost1,cost2=F(".024"),F(".065")
    need(sq(eta)*(crosspos/gH+81/gJ)<cost1 and sq(eta)*(225/gH+81/gJ)<cost2,
         "GNQ two-sided spectral costs")
    z00,z10,z01,z11=map(F,["32.01537","32.0284","32.008","31.934"])
    bound=F("32.02966")
    need(dedicated.h<z00 and sq(z00-z10-z01+z11)>4*cost1*cost2,
         "GNQ no interior maximum")
    for l,r,cost in [(z00,z10,cost1),(z00,z01,cost2),(z01,z11,cost1),(z10,z11,cost2)]:
        frac=max(0,min(1,(r-l+cost)/(2*cost)))
        need((1-frac)*l+frac*r+frac*(1-frac)*cost<bound,"GNQ edge maximum")
    need(bound+F(".00072")/(1-vis)*(raw.h-bound)<target,
         "GNQ all pairs and visibility extension")
    # GNR7-9. Exact frame identities and the separate dimension control.
    need(24/F(".70")**2+2 < 51 and 32*51*F(".00012") < F(".2"),
         "GNR three-frame coefficient")
    for j in range(5):
        for k in range(5):
            # In WW^t the exponents after removing jk equal 2r^2 up to permutation.
            exps = sorted((2*(j*j+k*k)+(j+k)*r+2*r*r-j*k)%5 for r in range(5))
            need(exps == [0,2,2,3,3], "GNR symmetric Fourier factor")
            if j != k:
                need(sorted((j-k)*r%5 for r in range(5)) == list(range(5)),
                     "GNR phase cancellation")
    null=4-F(1,8)
    margin=F(".05")
    bias=8*5*F(".0001")
    need(null+bias+margin <= F("3.93") <= 8*F(".998")-4-bias-margin,
         "GNR incident control margins")
    exponent=2*50000*margin**2/(80*F(5,10)**2)
    term=total=F(1)
    for j in range(1,60):
        term*=exponent/j
        total+=term
    need(1/total < F(".000004"), "GNR confidence")
    # GNT balanced five-port signed control. Scaled centered incidence columns.
    from itertools import combinations
    columns=[[5*int(i in pair)-2 for i in range(5)] for pair in combinations(range(5),2)]
    need(all(sum(u)==0 and sum(x*x for x in u)==30 for u in columns),
         "GNT normalization")
    need(all(sum(u[i]*u[j] for u in columns)==15*(5*int(i==j)-1)
             for i in range(5) for j in range(5)), "GNT tight frame")
    need(max(k*(5-k) for k in range(6))==6 and F(625,6)<F("10.21")**2,
         "GNT range")
    guard=F(".0579")
    bias=F("10.21")*F(".0001")
    need(F("3.874")+bias+guard<F("3.933")<F("3.992")-bias-guard,
         "GNT subset margins")
    term=total=F(1)
    for j in range(1,40):
        term*=2*100000*guard**2/(F("10.21")**2*j)
        total+=term
    need(1/total<F(".0017"), "GNT subset confidence")
    print("GNT balanced subset normalization, range and signal bound OK")
    print("GNR real frames and dimension control OK")
    print("GNQ filter removal and two arbitrary disjoint mixers OK")
    print("GNP arbitrary two-slot mixer excluded at .94")
    print("GNO full six-input contraction and balanced placement excluded at .94")
    print("GNN balanced threshold and asymmetric witness OK")
    print("GNL certified rectangles",count)
    print("GNK width charge and all-angle prices OK")
    print("GNJ fractional vertex, joint rotation, thresholds and hold OK")
    print("GNI classical majorants, coupled thresholds and hold OK")
    print("GNH sign bounds, necessary visibility and delay bracket OK")
    print("GNG tilt, both crossings and resolution OK")
    print("GNF protected pair, same-report channels and conditional timing test OK")
    print("GNE changed source, all signed plane inequalities and alignment OK")
    print("GND exact five-mode bound, fourth path, rank cutoff and survival OK")
    print("GNC matched source, all separate sign choices, loss and bias OK")
    print("GNB mixed support, separate allocations and threshold change OK")
    print("GNA matched marginals, path threshold and controls OK")
    print("GMZ auxiliary spectra, memory thresholds and three-arm test OK")
    print("GMY one to four modes, three-mode witness, ceiling and loss OK")
    print("GMW hidden switch, clean and mixed rewards, timing test OK")
    print("GMV early dual, waiting threshold and Gaussian overlap transition OK")
    print("Anisotropic calibration, two-test recovery, vacuum, drive and temperature limits OK")
    print("Five directions, local displacement supports and repeated spin gates OK")
    print("Ordered spin interventions, ordinary control and mixed training OK")
    print("Triplet training and matched two-index control OK")
    print("Signed moment, fourth moment and both full window decisions OK")
    print("Window covers, restricted scores, shared information and finite risk receipts OK")
    print("Chart cover, endpoint thresholds, posterior disk and assignment control OK")
    print("Adaptive calibration bounds, polynomial certificate and marked faults OK")


def replay():
    from concurrent.futures import ThreadPoolExecutor

    def run_one(script):
        expected_hash, output = REPLAYS[script]
        source = (ROOT/script).read_bytes()
        need(sha256(source).hexdigest() == expected_hash, f"unreviewed code: {script}")
        with TemporaryDirectory() as tmp:
            base = Path(tmp)
            program = base/Path(script).name
            program.write_bytes(source)
            expected_files = {program}
            if script in ("03-research/phase-1827-asymmetric-pooling/checks/traffic.py", "03-research/phase-1827-asymmetric-pooling/checks/graded.py", "03-research/phase-1827-asymmetric-pooling/checks/mixed_edges.py"):
                dep = "03-research/phase-1827-asymmetric-pooling/checks/regular.py"
                data = (ROOT/dep).read_bytes()
                need(sha256(data).hexdigest() == REPLAYS[dep][0], dep)
                (base/"regular.py").write_bytes(data)
                expected_files.add(base/"regular.py")
            if script == "03-research/phase-1827-asymmetric-pooling/checks/routing.py":
                dep = "03-research/phase-1827-asymmetric-pooling/checks/regular.py"
                data = (ROOT/dep).read_bytes()
                need(sha256(data).hexdigest() == REPLAYS[dep][0], dep)
                (base/"regular.py").write_bytes(data)
                expected_files.add(base/"regular.py")
            if script == "03-research/phase-1827-asymmetric-pooling/checks/cross.py":
                dep = "03-research/phase-1827-asymmetric-pooling/checks/recipient.py"
                data = (ROOT/dep).read_bytes()
                need(sha256(data).hexdigest() == REPLAYS[dep][0], dep)
                (base/"recipient.py").write_bytes(data)
                expected_files.add(base/"recipient.py")
            if script in ("02-foundations/third.py", "02-foundations/weak.py", "02-foundations/cycle.py", "02-foundations/late.py", "02-foundations/probe-cost.py", "02-foundations/table-bounds.py"):
                deps = ["02-foundations/recovery.py", "02-foundations/cross.py"]
                if script.endswith("/table-bounds.py"):
                    deps.append("02-foundations/probe-cost.py")
                    witness = ROOT/"02-foundations/table-witness.json"
                    raw = witness.read_bytes()
                    need(sha256(raw).hexdigest()=="29bff0fcadd6f9b32fb337acde17fe8d1e4ed2674dcebdd8f9e94757480f5a07","table certificate changed")
                    (base/witness.name).write_bytes(raw)
                    expected_files.add(base/witness.name)
                if script.endswith(("/probe-cost.py", "/table-bounds.py")):
                    deps.append("02-foundations/late.py")
                if script.endswith(("/cycle.py", "/late.py", "/probe-cost.py", "/table-bounds.py")):
                    deps.append("02-foundations/weak.py")
                if script.endswith(("/weak.py", "/cycle.py", "/late.py", "/probe-cost.py", "/table-bounds.py")):
                    deps.append("02-foundations/third.py")
                for dep in deps:
                    data = (ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest() == REPLAYS[dep][0], "unreviewed analyzer dependency")
                    (base/Path(dep).name).write_bytes(data)
                    expected_files.add(base/Path(dep).name)
            if script=="02-foundations/raw-sign.py":
                data=(ROOT/"02-foundations/raw-sign.json").read_bytes()
                need(sha256(data).hexdigest()=="d1b64bbedbcef23ccfaa54cdc7a0834c6ee0d038536963107034e375ba867725","raw witness changed")
                (base/"raw-sign.json").write_bytes(data)
                expected_files.add(base/"raw-sign.json")
            if script=="02-foundations/spatial-noise.py":
                for dep in ("02-foundations/split.py","02-foundations/onset.py"):
                    data=(ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0],"spatial comparison dependency changed")
                    (base/Path(dep).name).write_bytes(data)
                    expected_files.add(base/Path(dep).name)
            if script in ("02-foundations/spatial-noise.py","02-foundations/split.py"):
                for dep,digest in [("split.json","64047ac3a54c38dfd9197cc83cdc1af709515d8a9cb841aede4dee6a15108c41"),
                                   ("critical.py",REPLAYS["02-foundations/critical.py"][0])]:
                    data=(ROOT/"02-foundations"/dep).read_bytes()
                    need(sha256(data).hexdigest()==digest,"split price or root code changed")
                    (base/dep).write_bytes(data)
                    expected_files.add(base/dep)
            if script=="02-foundations/exact-refinement.py":
                dep="02-foundations/joint-sensing.py"
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0],"sign-support verifier changed")
                (base/"joint-sensing.py").write_bytes(data)
                expected_files.add(base/"joint-sensing.py")
            if script in ("02-foundations/exact-refinement.py","02-foundations/joint-sensing.py"):
                for name,digest in [("joint-sensing.json","506090f7f620af395cc00f6bca042051b08bf5735fb5641a2b32f0a2455cc9a0"),
                                    ("flag-feedback.json","7fb68a6ab0b90de63e3ea047438406375223a4eabf5708817c38a070dcce7e66"),
                                    ("finite-sectors.py",REPLAYS["02-foundations/finite-sectors.py"][0])]:
                    data=(ROOT/"02-foundations"/name).read_bytes()
                    need(sha256(data).hexdigest()==digest,"joint sensing dependency changed")
                    (base/name).write_bytes(data)
                    expected_files.add(base/name)
            if script in ("02-foundations/exact-refinement.py","02-foundations/joint-sensing.py","02-foundations/finite-sectors.py"):
                data=(ROOT/"02-foundations/finite-sectors.json").read_bytes()
                need(sha256(data).hexdigest()=="4a52566edc681c2021407b481f4ddf1d7b4d52c361563f9c925061fe5787fe3b","finite orientation certificate changed")
                (base/"finite-sectors.json").write_bytes(data)
                expected_files.add(base/"finite-sectors.json")
            if script in ("02-foundations/exact-refinement.py","02-foundations/joint-sensing.py","02-foundations/finite-sectors.py","02-foundations/sectors.py"):
                dep="02-foundations/critical.py"
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0],"sector root checker changed")
                (base/"critical.py").write_bytes(data)
                expected_files.add(base/"critical.py")
            if script in ("02-foundations/exact-refinement.py","02-foundations/joint-sensing.py","02-foundations/finite-sectors.py","02-foundations/sectors.py","02-foundations/spatial-noise.py","02-foundations/split.py","02-foundations/critical.py"):
                data=(ROOT/"02-foundations/critical.json").read_bytes()
                need(sha256(data).hexdigest()=="2aedc37536450356824be87ad1f48a252327c6920afe385cea72c6de7c2b6085","critical root changed")
                (base/"critical.json").write_bytes(data)
                expected_files.add(base/"critical.json")
            if script in ("02-foundations/spatial-noise.py","02-foundations/onset.py"):
                data=(ROOT/"02-foundations/onset.json").read_bytes()
                need(sha256(data).hexdigest()=="3d6c9668bf8025f301e41a87cbad5ab8e94a5111fc0527653ba4bd568ac59d2d","onset prices changed")
                (base/"onset.json").write_bytes(data)
                expected_files.add(base/"onset.json")
            if script in ("02-foundations/spatial-noise.py","02-foundations/onset.py","02-foundations/two-outputs.py"):
                dep="02-foundations/shift-games.py"
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0],"translated source changed")
                (base/Path(dep).name).write_bytes(data)
                expected_files.add(base/Path(dep).name)
            if script=="02-foundations/eight-paths.py":
                for dep,digest in [("eight-paths.json","b83887d6b2514dda033e1f1c184469504ade1b8c22bd04863d47afc432b18258"),
                                   ("shift-games.py",REPLAYS["02-foundations/shift-games.py"][0])]:
                    data=(ROOT/"02-foundations"/dep).read_bytes()
                    need(sha256(data).hexdigest()==digest,"eight-mode witness or source changed")
                    (base/dep).write_bytes(data)
                    expected_files.add(base/dep)
            if script=="02-foundations/phase-mask.py":
                for dep,digest in [("phase-mask.json","a179d5888b57dd48262d1d8e7a160ca69f5d6f2a2f74e8ca608250644348003e"),
                                   ("shift-games.py",REPLAYS["02-foundations/shift-games.py"][0])]:
                    data=(ROOT/"02-foundations"/dep).read_bytes()
                    need(sha256(data).hexdigest()==digest,"storage witness or source changed")
                    (base/dep).write_bytes(data)
                    expected_files.add(base/dep)
            if script=="02-foundations/path-noise.py":
                for dep,digest in [("path-noise.json","c3104bbc6f835bb2ba3b6dd7f6eaa7f16fc5a52e759c378f68db214c2e47ca60"),
                                   ("shift-games.py",REPLAYS["02-foundations/shift-games.py"][0])]:
                    data=(ROOT/"02-foundations"/dep).read_bytes()
                    need(sha256(data).hexdigest()==digest,"storage witness or source changed")
                    (base/dep).write_bytes(data)
                    expected_files.add(base/dep)
            if script in ("02-foundations/phase-mask.py","02-foundations/spatial-noise.py","02-foundations/onset.py","02-foundations/two-outputs.py","02-foundations/eight-paths.py","02-foundations/shift-games.py","02-foundations/path-noise.py"):
                data=(ROOT/"02-foundations/shift-games.json").read_bytes()
                need(sha256(data).hexdigest()=="ba649f6f59c18e6b0ea1446ee985ebe79948ba1bdddcfd0d8cf8d9e691375f46","finite displacement data changed")
                (base/"shift-games.json").write_bytes(data)
                expected_files.add(base/"shift-games.json")
            if script in ("02-foundations/exact-refinement.py","02-foundations/joint-sensing.py","02-foundations/finite-sectors.py","02-foundations/sectors.py","02-foundations/phase-mask.py","02-foundations/spatial-noise.py","02-foundations/split.py","02-foundations/critical.py","02-foundations/onset.py","02-foundations/two-outputs.py","02-foundations/eight-paths.py","02-foundations/path-noise.py","02-foundations/shift-games.py","02-foundations/raw-sign.py","02-foundations/sign-law.py","02-foundations/recovery.py","03-research/phase-039-training-cost/checks/ellipsoid.py"):
                dep=("02-foundations/cross.py" if script.startswith("02-") else
                     "03-research/phase-035-alphabet/checks/table.py")
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0],"unreviewed pulse or packet dependency")
                (base/Path(dep).name).write_bytes(data)
                expected_files.add(base/Path(dep).name)
            if script.startswith("03-research/phase-039-training-cost/checks/") and script.endswith(
                    ("/triplet.py", "/polynomial.py", "/trace.py", "/signed.py", "/envelope.py", "/paired.py", "/angles.py", "/learn.py", "/tighter.py", "/price.py")):
                for dep in ("03-research/phase-032-three-packets/checks/marginals.py",
                            "03-research/phase-038-common-accuracy/checks/common.py"):
                    receipt=ROOT/REPLAYS[dep][1]
                    (base/receipt.name).write_bytes(receipt.read_bytes())
                    expected_files.add(base/receipt.name)
            if script in ("03-research/phase-039-training-cost/checks/laws.py",
                          "03-research/phase-039-training-cost/checks/share.py",
                          "03-research/phase-039-training-cost/checks/consistency.py"):
                dep="03-research/phase-037-marginal-error/checks/eight.py"
                receipt=ROOT/REPLAYS[dep][1]
                (base/receipt.name).write_bytes(receipt.read_bytes())
                expected_files.add(base/receipt.name)
            if script in ("03-research/phase-039-training-cost/checks/centers.py", "03-research/phase-039-training-cost/checks/windows.py"):
                is_windows = script.endswith("/windows.py")
                aux, digest = (("windows.c", "69ce7c45e50eb3bfa3e72539fc7d95d2f5ef12391829e4401bcb3ec48314d948") if is_windows
                               else ("centers.txt", "7517a40f1bc7359cfc8bd6a44914ab006837d72863b1c824b9d0d3302aa41272"))
                data = (ROOT/script).with_name(aux).read_bytes()
                need(sha256(data).hexdigest()==digest, "unreviewed calibration input")
                (base/aux).write_bytes(data)
                expected_files.add(base/aux)
                for name in (("region",) if is_windows else ("geometry","volume")):
                    dep="03-research/phase-039-training-cost/checks/"+name+".py"
                    data=(ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed calibration dependency")
                    (base/(name+".py")).write_bytes(data)
                    expected_files.add(base/(name+".py"))
            if script == "03-research/phase-039-training-cost/checks/quartic.py":
                for name, digest in (("region.py",REPLAYS["03-research/phase-039-training-cost/checks/region.py"][0]),
                                     ("quartic.c","f572627e727cdfe2d0650fd4117719a11b4c98b2921ed034097aedf67c438a31")):
                    data=(ROOT/script).with_name(name).read_bytes()
                    need(sha256(data).hexdigest()==digest,"unreviewed quartic dependency")
                    (base/name).write_bytes(data)
                    expected_files.add(base/name)
            if script == "03-research/phase-039-training-cost/checks/region.py":
                kernel=(ROOT/script).with_name("cover.c").read_bytes()
                need(sha256(kernel).hexdigest()=="329429abfec35b9613382ec839b0595d0a9153d151bdbba75f5f339754938a70", "unreviewed chart helper")
                (base/"cover.c").write_bytes(kernel)
                expected_files.add(base/"cover.c")
            if script in ("03-research/phase-039-training-cost/checks/geometry.py",
                          "03-research/phase-039-training-cost/checks/margin.py"):
                dep="03-research/phase-039-training-cost/checks/volume.py"
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed area check")
                (base/"volume.py").write_bytes(data)
                expected_files.add(base/"volume.py")
            if script in ("03-research/phase-039-training-cost/checks/geometry.py",
                          "03-research/phase-039-training-cost/checks/margin.py",
                          "03-research/phase-039-training-cost/checks/quartic.py",
                          "03-research/phase-039-training-cost/checks/windows.py",
                          "03-research/phase-039-training-cost/checks/centers.py",
                          "03-research/phase-039-training-cost/checks/region.py",
                          "03-research/phase-039-training-cost/checks/columns.py",
                          "03-research/phase-039-training-cost/checks/volume.py"):
                for key in ("039-training-cost/checks/coherent.py", "039-training-cost/checks/packing.py",
                            "035-alphabet/checks/table.py", "035-alphabet/checks/spectra.py"):
                    dep = "03-research/phase-"+key
                    data = (ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest() == REPLAYS[dep][0], "unreviewed posterior input")
                    (base/Path(dep).name).write_bytes(data)
                    expected_files.add(base/Path(dep).name)
            if script.endswith(("/checks/coherent.py", "/checks/laws.py")) and "phase-039-" in script:
                dep="03-research/phase-039-training-cost/checks/packing.py"
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed overlap dependency")
                (base/"packing.py").write_bytes(data)
                expected_files.add(base/"packing.py")
            if script in ("03-research/phase-039-training-cost/checks/segment.py",
                          "03-research/phase-039-training-cost/checks/alternative.py"):
                dep="03-research/phase-039-training-cost/checks/frontier.py"
                data=(ROOT/dep).read_bytes()
                need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed segment dependency")
                (base/"frontier.py").write_bytes(data)
                expected_files.add(base/"frontier.py")
            if script in ("03-research/phase-039-training-cost/checks/frontier.py",
                          "03-research/phase-039-training-cost/checks/alternative.py",
                          "03-research/phase-039-training-cost/checks/segment.py"):
                for dep in ('03-research/phase-039-training-cost/checks/words.py', '03-research/phase-039-training-cost/checks/packing.py', '03-research/phase-039-training-cost/checks/coherent.py', '03-research/phase-035-alphabet/checks/table.py'):
                    data=(ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed calibration dependency")
                    (base/Path(dep).name).write_bytes(data)
                    expected_files.add(base/Path(dep).name)
                data=(ROOT/script).with_name("suffix.c").read_bytes()
                need(sha256(data).hexdigest()=="df739863412a3c52fa71c782fee755052a70d8bbbb1e38749399d6862ff97471", "039 suffix.c integrity")
                (base/"suffix.c").write_bytes(data)
                expected_files.add(base/"suffix.c")
            if script == "03-research/phase-039-training-cost/checks/transport.py":
                for dep in ('03-research/phase-039-training-cost/checks/angular.py', '03-research/phase-039-training-cost/checks/loss.py', '03-research/phase-039-training-cost/checks/packing.py', '03-research/phase-039-training-cost/checks/coherent.py', '03-research/phase-035-alphabet/checks/table.py'):
                    data=(ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed calibration dependency")
                    (base/Path(dep).name).write_bytes(data)
                    expected_files.add(base/Path(dep).name)
                data=(ROOT/script).with_name("prices.txt").read_bytes()
                need(sha256(data).hexdigest()=="f5b54971793f9e9eff4d0a7bcd947004dc7ee4c5bf38043a986f33b65fd68101", "039 prices.txt integrity")
                (base/"prices.txt").write_bytes(data)
                expected_files.add(base/"prices.txt")
            if script in ("03-research/phase-039-training-cost/checks/angular.py",
                          "03-research/phase-039-training-cost/checks/payoffs.py",
                          "03-research/phase-039-training-cost/checks/words.py",
                          "03-research/phase-039-training-cost/checks/loss.py"):
                for dep in ("03-research/phase-039-training-cost/checks/loss.py",
                            "03-research/phase-039-training-cost/checks/words.py",
                            "03-research/phase-039-training-cost/checks/packing.py",
                            "03-research/phase-039-training-cost/checks/coherent.py",
                            "03-research/phase-035-alphabet/checks/table.py",
                            "03-research/phase-038-common-accuracy/checks/common.py"):
                    if dep.endswith("loss.py") and not script.endswith("angular.py"):
                        continue
                    if dep.endswith("words.py") and not script.endswith("payoffs.py"):
                        continue
                    if dep.endswith("common.py") and script.endswith(("loss.py","angular.py")):
                        continue
                    data=(ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed probe dependency")
                    path=base/Path(dep).name
                    path.write_bytes(data)
                    expected_files.add(path)
            if script in ("03-research/phase-039-training-cost/checks/trace.py",
                          "03-research/phase-039-training-cost/checks/polynomial.py",
                          "03-research/phase-039-training-cost/checks/triplet.py",
                          "03-research/phase-039-training-cost/checks/signed.py",
                          "03-research/phase-039-training-cost/checks/envelope.py"):
                kernel = (ROOT/script).with_name("gridcheck.c").read_bytes()
                need(sha256(kernel).hexdigest() == "7bbf8a9ea895c4ee84169e10aa35df4302f80538fe0ff6e6530337256d4f394d",
                     "unreviewed integral kernel")
                (base/"gridcheck.c").write_bytes(kernel)
                expected_files.add(base/"gridcheck.c")
            if script.endswith("/phase-039-training-cost/checks/flags.py"):
                for old, tag in [("phase-035-alphabet","table"), ("phase-035-alphabet","spectra"),
                                 ("phase-038-common-accuracy","common"), ("phase-037-marginal-error","eight")]:
                    key=f"03-research/{old}/checks/{tag}.py"
                    if tag!="eight":
                        data=(ROOT/key).read_bytes()
                        need(sha256(data).hexdigest()==REPLAYS[key][0],"unreviewed flag input")
                        (base/(tag+".py")).write_bytes(data)
                        expected_files.add(base/(tag+".py"))
                    if tag in ("common","eight"):
                        dst=base/(tag+".txt")
                        dst.write_bytes((ROOT/REPLAYS[key][1]).read_bytes())
                        expected_files.add(dst)
            if script.endswith("/checks/digital.py"):
                for name in ("table.py","spectra.py","eight.py","error.py"):
                    directory = ("03-research/phase-035-alphabet/checks/" if name in
                                 ("table.py","spectra.py") else "03-research/phase-037-marginal-error/checks/")
                    dep=directory+name
                    data=(ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0],"unreviewed digital dependency")
                    (base/name).write_bytes(data)
                    expected_files.add(base/name)
            if script == "03-research/phase-036-early-request/checks/et.py":
                kernel = (ROOT/script).with_name("poly.c").read_bytes()
                need(sha256(kernel).hexdigest() == "8d1eddae0701795ae971725e389d304068589e4ead4aa199b63b073bc560a635",
                     "unreviewed early-request kernel")
                (base/"poly.c").write_bytes(kernel)
                expected_files.add(base/"poly.c")
            if script in ("03-research/phase-036-early-request/checks/px.py",
                          "03-research/phase-037-marginal-error/checks/error.py",
                          "03-research/phase-037-marginal-error/checks/eight.py",
                          "03-research/phase-038-common-accuracy/checks/common.py",
                          "03-research/phase-039-training-cost/checks/consistency.py",
                          "03-research/phase-039-training-cost/checks/share.py",
                          "03-research/phase-039-training-cost/checks/trace.py",
                          "03-research/phase-039-training-cost/checks/polynomial.py",
                          "03-research/phase-039-training-cost/checks/triplet.py",
                          "03-research/phase-039-training-cost/checks/signed.py",
                          "03-research/phase-039-training-cost/checks/envelope.py",
                          "03-research/phase-039-training-cost/checks/paired.py",
                          "03-research/phase-039-training-cost/checks/laws.py",
                          "03-research/phase-039-training-cost/checks/coherent.py",
                          "03-research/phase-039-training-cost/checks/packing.py",
                          "03-research/phase-039-training-cost/checks/angles.py",
                          "03-research/phase-039-training-cost/checks/price.py",
                          "03-research/phase-039-training-cost/checks/tighter.py",
                          "03-research/phase-039-training-cost/checks/attacks.py"):
                for name in (("spectra.py",) if script.endswith(("/triplet.py", "/polynomial.py", "/trace.py", "/signed.py", "/envelope.py", "/paired.py", "/angles.py", "/eight.py", "/tighter.py")) else ("table.py","spectra.py")):
                    dep = "03-research/phase-035-alphabet/checks/"+name
                    data = (ROOT/dep).read_bytes()
                    need(sha256(data).hexdigest()==REPLAYS[dep][0], "unreviewed report dependency")
                    (base/name).write_bytes(data)
                    expected_files.add(base/name)
            if script == "03-research/phase-029-finite-collection/checks/evolve.py":
                kernel = (ROOT/script).with_name("step.c").read_bytes()
                need(sha256(kernel).hexdigest() == "f25154f433003dc2f19eaac4a3561c698e69b94291bcc1f7f61db896cc134443",
                     "unreviewed finite propagation kernel")
                (base/"step.c").write_bytes(kernel)
                expected_files.add(base/"step.c")
            if script == "03-research/phase-035-alphabet/checks/robust.py":
                kernel = (ROOT/script).with_name("exact.c").read_bytes()
                need(sha256(kernel).hexdigest() == "cf60f65833e8ab82b9dc25b973fcaff71b52c8816b91004defb0075a7cd5d60c",
                     "unreviewed calibrated clipping kernel")
                (base/"exact.c").write_bytes(kernel)
                expected_files.add(base/"exact.c")
            if script == "03-research/phase-035-alphabet/checks/lower.py":
                kernel = (ROOT/script).with_name("bound.c").read_bytes()
                need(sha256(kernel).hexdigest() == "4625a14bcee4290acc63d8b040982ddc503c6b1bf750982aa6c83c579696ab28",
                     "unreviewed polytope clipping kernel")
                (base/"bound.c").write_bytes(kernel)
                expected_files.add(base/"bound.c")
            result = subprocess.run([sys.executable, "-I", "-S", "-B", "-W", "error", program.name],
                                    cwd=base, env={"HOME": tmp, "LC_ALL": "C", "TMPDIR": tmp},
                                    stdin=subprocess.DEVNULL, capture_output=True,
                                    timeout=720 if script.endswith(("/checks/et.py", "/checks/windows.py", "/checks/quartic.py", "/checks/triplet.py")) else 240)
            need(result.returncode == 0 and not result.stderr, result.stderr.decode(errors="replace"))
            need(result.stdout == (ROOT/output).read_bytes(), f"output drift: {output}")
            # Apple cc can create a tool-location cache in TMPDIR. Accept it
            # only if a separate compiler probe reproduces it byte for byte.
            cache = base/"xcrun_db"
            if sys.platform == "darwin" and cache.exists():
                with TemporaryDirectory() as control:
                    subprocess.run(["/usr/bin/cc", "--version"], cwd=control,
                                   env={"HOME": control, "LC_ALL": "C", "TMPDIR": control},
                                   capture_output=True, check=True, timeout=30)
                    need(cache.is_file() and not cache.is_symlink() and
                         cache.read_bytes() == (Path(control)/cache.name).read_bytes(),
                         f"{script}: unrecognized compiler cache")
                expected_files.add(cache)
            need(set(base.iterdir()) == expected_files, f"{script}: unexpected or missing replay files {set(base.iterdir()) ^ expected_files}")
            return program.name

    # Each process has its own working directory, inputs, HOME and scratch files.
    with ThreadPoolExecutor(max_workers=3) as pool:
        for name in pool.map(run_one, REPLAYS):
            print("Clean replay:", name, "stdout identical")


if __name__ == "__main__":
    try:
        inventory = list(owned(ROOT))
        structure(inventory)
        links(inventory)
        routes_and_papers(phase_index())
        paper_one()
        global_modes()
        paper_two()
        source_audit()
        detector()
        finite_reference()
        canonical()
        information()
        orientations()
        aperture()
        joint()
        charged()
        background()
        spatial()
        matched()
        asymmetric()
        receiver_dependence()
        reconstruction()
        marginal_design()
        finite_probes()
        positive_kernels()
        reference_limits()
        delayed_axis()
        coherent_record()
        shared_standard()
        memory_witness()
        orbital_readout()
        finite_collection()
        local_readout()
        code_union()
        three_packets()
        single_shot()
        full_record()
        alphabet()
        early_request()
        marginal_error()
        common_accuracy()
        training_cost()
        learning_refinement()
        simultaneous_training()
        joint_cost()
        word_cost()
        finite_calibration()
        response_tradeoff()
        fault_and_budget()
        integrity(inventory)
        replay()
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"FAILED: {error}")
