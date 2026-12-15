#!/usr/bin/env python3
"""One Formula, Same Face — make.fun entry.

Writes the reusable AI image recipe to $ENTRY_OUTPUT or /output/entry.txt.
"""
import os

ENTRY = """ONE FORMULA, SAME FACE: paste LOCK verbatim, swap {slots} only; never edit LOCK.
LOCK: "Mara Voss, 34: narrow oval face, cleft chin, crescent scar L-cheek, copper undercut bob; matte gouache, #1E2A32/#F2E6D0/#B5542D/#7A8B6F; 4300K key cam-left 45, 1:3 fill. {scene}; {action+prop}; {wardrobe}; {camera}. Neg: new face, scar flips, hair change, glossy 3D, neon."
PROOF (LOCK x3, only {slots} change):
1 LOCK x{scene: rainy tram stop; action+prop: broken umbrella; wardrobe: rust coat; camera: 35mm}.
2 LOCK x{scene: orbital greenhouse; action+prop: pruning tomatoes; wardrobe: coveralls; camera: close-up}.
3 LOCK x{scene: jazz club; action+prop: upright bass; wardrobe: cream suit; camera: wide shot}.
Reuse: rewrite anchors once, freeze; fix seed+ref.
QC @100% vs scene-1 ref: scar L-cheek/cleft/bob identical, eye-gap+nose +/-5%; key cam-left, skin warm-neutral not orange/blue, shadow~1/3 key; eyedropper 4 hex +/-10%, no new hue >5%; fail: raise ref weight, lock seed, cut scene, regen."""


def main() -> None:
    assert len(ENTRY.encode("utf-8")) <= 1000, "entry over 1000 bytes"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
