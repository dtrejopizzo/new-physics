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
    folders = sorted(p for p in PHASES.iterdir() if p.name not in {"README.md", ".DS_Store"})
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
        row = re.search(r"^\*\*Latest phase\*\* \[(\d{3})\]\((.*?)\) (OPEN|CLOSED)$", body, re.M)
        need(row and row[1] == latest and row[3] == states[latest] and
             (path.parent/row[2]).resolve() == folders[-1]/"README.md", f"latest phase in {path}")
        line = re.search(r"^\*\*Active phase\*\* (.*)$", body, re.M)
        need(line and (set(re.findall(r"\b\d{3}\b", line[1])) == active if active else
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
        route = re.fullmatch(r"(\d{3})-([1-9]\d*) — .+", head)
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
        ids = re.findall(r"\[(\d{3})\]", row[3])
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
