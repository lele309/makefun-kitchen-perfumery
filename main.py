from pathlib import Path

LINE = """Midnight Coffee-Vanilla, a 10 g kitchen perfume inspired by Black Opium's mood (original formula, not the proprietary recipe):
Top: pink pepper oil 0.2 g, pear accord 0.4 g. Heart: jasmine absolute 0.8 g, orange blossom absolute 0.6 g. Base: coffee absolute 1.4 g, vanilla absolute 1.9 g, patchouli oil 0.5 g, cedarwood oil 0.6 g. Perfumer's alcohol 3.6 g.
Blend base in dark glass, rest 10 minutes; add heart, then top; top up with alcohol, swirl, seal. Macerate 14 days in the dark, shaking daily; chill overnight, coffee-filter into a spray bottle. Wear: one spray on pulse points, coffee first, vanilla like warm skin after.
Safety: patch-test inner elbow 24 hours; avoid broken skin, eyes and flames; stop if it itches or reddens; keep from children."""

out_dir = Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(LINE.strip(), encoding="utf-8")
