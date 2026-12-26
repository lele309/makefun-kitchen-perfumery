import os

TEXT = """Black Opium-inspired coffee-vanilla perfume, 10 g batch (original kitchen formula, not the proprietary recipe):
Coffee absolute 1.2 g, vanilla absolute 1.8 g, patchouli oil 0.5 g, cedarwood oil 0.7 g, jasmine absolute 0.8 g, orange blossom absolute 0.6 g, pink pepper oil 0.2 g, pear accord 0.4 g, perfumer's alcohol 3.8 g.
Mix base first (patchouli, cedar, vanilla, coffee), rest 10 minutes, add jasmine and orange blossom, then pear and pink pepper, top with alcohol and swirl gently. Seal in dark glass, macerate 14 days shaking daily, chill overnight, filter through a coffee filter into a spray bottle.
Safety: patch-test a drop on the inner elbow and wait 24 hours; do not use on broken skin, keep away from eyes and flames, and stop if it itches or reddens."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT.strip())
