import os

TEXT = """Kitchen Santal (inspired by Santal 33) - 10.00g concentrate
Top (1.40g): cardamom EO 0.55g; bergamot FCF 0.45g; violet-leaf abs. 10% in DPG 0.40g.
Heart (3.05g): isomethyl ionone (iris) 1.10g; Hedione 1.00g; Atlas cedarwood 0.80g; cypriol EO (papyrus) 0.15g.
Base (5.55g): Australian sandalwood EO 2.30g; Iso E Super 1.25g; ethylene brassylate 0.60g; labdanum abs. 0.45g; Virginia cedarwood 0.40g; ambroxan 0.20g; vanillin 0.15g; rectified birch tar 10% in DPG 0.10g; isobutyl quinoline 1% in DPG 0.10g.
Method: weigh (0.01g scale) into amber glass. Warm solids in Hedione/Iso E Super (35°C) till clear; add rest, cap; macerate 7 days dark, shake daily.
Dilution 18%: 1.80g concentrate + 8.20g perfumer's alcohol; rest 3-4 weeks cool/dark, shake weekly, filter if hazy.
Patch test: 1 spray, inner elbow, wait 24-48h; stop if red/itchy. Avoid eyes/broken skin; flammable, keep from children. Check IFRA limits first.
Creamy sandalwood/iris, dry cedar-papyrus, soft leather."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
