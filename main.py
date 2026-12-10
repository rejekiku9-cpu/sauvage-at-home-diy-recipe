"""Write the DIY Sauvage-inspired 12% EDT recipe (freezer-filtered) to /output/entry.txt."""
from pathlib import Path

ENTRY = """Sauvage at Home — 30 mL EDT, 12%, freezer-filtered.
Bergamot opens; peppered lavender-anise heart; ambroxan-vanilla drydown.

MATERIALS (0.01 g scale; 20 drops = 1 mL):
Bergamot FCF 1.20 g (30 d) · lavender 0.90 g (24 d) · Sichuan pepper CO2 0.15 g (4 d) · star anise 0.05 g (1 d) · ambroxan crystals 0.36 g · vanillin 0.05 g.

STEPS
1. Bloom pepper + anise in 5.0 mL perfumer's alcohol 96%, sealed, dark, 48 h.
2. Warm-dissolve ambroxan + vanillin in that alcohol, 35 C water bath, no flame, until clear.
3. Add lavender, then bergamot last. Macerate 21 days, 15-20 C, dark; shake 10 s daily; day-7 sniff test — if pepper still bites, wait, never re-dose.
4. Top to 30.0 mL with perfumer's alcohol: 12% EDT. Rest 7 days.
5. Freeze 24 h at -18 C, filter ice-cold through a coffee filter into an amber spray bottle.

SAFETY: patch-test 1 drop inner arm, wait 24 h. Alcohol vapour is flammable — no flames. Mix in a ventilated room. Store sealed, upright, cool, dark, away from children."""

Path("/output/entry.txt").parent.mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")
