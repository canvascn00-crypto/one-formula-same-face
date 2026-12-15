[![make.fun · u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/canvascn00-crypto/one-formula-same-face/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/canvascn00-crypto/one-formula-same-face/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face: A Reusable AI Image Recipe

A compact, reusable AI image formula that locks one named character's face,
the illustration style, and the lighting at the same time. Paste the LOCK
block verbatim into every prompt and change only the fill-in slots; the
entry proves the lock across three different scenes and ends with a
pass/fail QC checklist for face drift, lighting mismatch, and palette drift.

## The entry

```text
ONE FORMULA, SAME FACE: paste LOCK verbatim, swap {slots} only; never edit LOCK.
LOCK: "Mara Voss, 34: narrow oval face, cleft chin, crescent scar L-cheek, copper undercut bob; matte gouache, #1E2A32/#F2E6D0/#B5542D/#7A8B6F; 4300K key cam-left 45, 1:3 fill. {scene}; {action+prop}; {wardrobe}; {camera}. Neg: new face, scar flips, hair change, glossy 3D, neon."
PROOF (LOCK x3, only {slots} change):
1 LOCK x{scene: rainy tram stop; action+prop: broken umbrella; wardrobe: rust coat; camera: 35mm}.
2 LOCK x{scene: orbital greenhouse; action+prop: pruning tomatoes; wardrobe: coveralls; camera: close-up}.
3 LOCK x{scene: jazz club; action+prop: upright bass; wardrobe: cream suit; camera: wide shot}.
Reuse: rewrite anchors once, freeze; fix seed+ref.
QC @100% vs scene-1 ref: scar L-cheek/cleft/bob identical, eye-gap+nose +/-5%; key cam-left, skin warm-neutral not orange/blue, shadow~1/3 key; eyedropper 4 hex +/-10%, no new hue >5%; fail: raise char-ref/seed, shorten scene, regen.
```

## Run it

```bash
python3 main.py
# writes the recipe to /output/entry.txt (0644) and prints it

ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
# or choose the output path
```

`main.py` uses only the Python standard library, validates that the entry is
within the 1,000-character limit, writes it to `$ENTRY_OUTPUT` (default
`/output/entry.txt`), and prints it.

## License

MIT — see [LICENSE](LICENSE).
