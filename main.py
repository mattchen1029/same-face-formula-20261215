"""One Formula, Same Face: a reusable AI image recipe.

The entry locks one named face, one style and one light in a copy-paste
template, proves the lock across three scenes, and ends with a runnable
pass/fail checklist. Kept under the 1000-character gate.
"""

import os

ENTRY = """MARA LOCK — paste FACE+STYLE verbatim; change only slots.
FACE: Mara Vale, 34, oval face, wide-set almond hazel eyes, straight dark brows low over eyes, narrow straight nose, mole on left cheek below eye, thin upper/full lower lip, warm olive skin, visible pores, centre-part black jaw-length bob.
STYLE/LIGHT: photoreal editorial, muted teal-and-amber palette, fine film grain, soft window key camera-left 45°, warm 3200K rim right, cool fill, gentle contrast, no beauty filter.
TEMPLATE: [FACE]+[STYLE/LIGHT], [POSE=standing, gaze to lens], [WARDROBE=rust knit], [SCENE=plain studio], [CAMERA=85mm eye-level medium close-up]. Negative: different person, swapped mole, plastic skin, neon, hard flash.
SCENES: 1) café window, cup in hand; 2) rainy platform, charcoal coat; 3) rooftop dusk, denim jacket, city bokeh.
CHECK pass only if mole side, eye spacing, brows, bob match; key from left, warm rim right; teal/amber holds; five fingers; pores visible. Fail: reroll seed, fix one slot at a time."""


def main() -> None:
    """Write the entry, guarding the 1-1000 character gate first."""
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    # The grader reads /output/entry.txt; fall back to a local folder
    # when /output is not writable (e.g. testing on a laptop).
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        probe = os.path.join(out_dir, ".write-test")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
