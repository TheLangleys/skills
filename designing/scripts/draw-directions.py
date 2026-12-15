#!/usr/bin/env python3
"""Draw design directions for alternatives, so each one starts away from the agent's habits.

Each direction gets one value on every axis. No two directions share a value while the axis has
fresh values; an excluded value returns, and then values repeat, only when it runs out, and the
output names each such axis. The feel removes values that would fight the subject. An axis the
brief already sets is passed with --fixed and is not drawn.

  python3 draw-directions.py --feel food-drink --count 3
  python3 draw-directions.py --feel tech-product --exclude type=neo-grotesk --seed 42
  python3 draw-directions.py --feel food-drink --fixed imagery --fixed colour
  python3 draw-directions.py --list
"""

# ruff: noqa: E501 -- the axis descriptions are prose, kept one per line.

from __future__ import annotations

import argparse
import random
import sys

AXES: dict[str, dict[str, str]] = {
    "structure": {
        "split-panels": "The page alternates image and text halves down its length.",
        "photo-story": "Large photographs carry the page; text sits between them as captions and short chapters.",
        "catalogue": "The page is mostly a grid of things to choose: products, works, dishes, rooms.",
        "bento": "A tight grid of unequal tiles, one large lead and smaller supporting tiles.",
        "feature-stack": "One idea per section, stacked, each with its own proof.",
        "long-document": "A single reading column, like an essay or a field guide.",
        "manifesto": "A few bold statements set large, with the evidence after them.",
        "index-first": "The first screen is a list or table of everything, like a contents page.",
        "numbers-led": "Figures that matter to the visitor lead each section.",
        "diagram-led": "A map, plan or diagram is the spine the sections hang from.",
        "workflow": "The page walks the visitor through steps in the order they happen.",
        "letter": "A personal note from the people behind it, set as correspondence.",
    },
    "hero": {
        "full-bleed-low-left": "An edge-to-edge image, the headline anchored low on the left margin.",
        "full-bleed-quiet": "An edge-to-edge image with a small, quiet headline in its lower third.",
        "hard-split": "The screen split in two: the image on one side, a flat colour panel with the headline on the other.",
        "offset-overlap": "A large headline overlapping the edge of a large image by one column, both on the grid.",
        "image-then-caption": "A wide image band, then the headline and copy beneath it like a caption.",
        "monumental-type": "The name or headline spans the full width as the main shape, crossed by one image.",
        "type-only": "No image: one typeset statement on a plain ground with a lot of space.",
        "catalogue-first": "The first screen is the products themselves, in an even grid under a slim bar.",
        "bento-first": "A grid of unequal tiles from the top, one large and the rest small.",
    },
    "type": {
        "neo-grotesk": "A plain, neutral sans, set tight and confident.",
        "geometric": "A sans built from circles and straight lines.",
        "extended": "A wide sans with horizontal stance.",
        "condensed": "A tall, narrow face set big.",
        "high-contrast-serif": "A serif with hairline thin strokes against heavy ones.",
        "book-serif": "A warm old-style serif made for reading.",
        "slab": "A sturdy slab serif, like workwear and signage.",
        "monospace": "A fixed-width face, technical and exact.",
        "rounded": "A soft sans with rounded ends, friendly.",
        "humanist": "A sans with the rhythm of handwriting, literate and calm.",
        "typewriter": "A typewriter or archive face, documentary.",
        "expressive-variable": "One variable family pushed across weight and width for display.",
        "hand-lettered": "Lettering drawn by hand, for display only.",
        "deco": "A geometric display face with period ornament.",
    },
    "colour": {
        "neutral-plus-spot": "Ink and ground for almost everything, one spot colour on actions and one detail.",
        "brand-bands": "A neutral ground, with one strong brand colour as whole bands and panels.",
        "two-ink-print": "Two printing inks on paper, overprinted.",
        "ground-sequence": "A planned sequence of three grounds that repeats, such as A, B, A, C.",
        "newsprint": "Cool grey-white paper, true black ink and one red.",
        "unusual-dark": "A dark ground that is not navy or slate: oxblood, aubergine, espresso, petrol.",
        "high-key-pastel": "Sunlit pastels at one lightness, with dark ink type.",
        "clash": "Two loud colours that fight, calmed by plenty of black or white.",
        "sampled-material": "Every colour sampled from one named material in the subject's world.",
        "photo-led": "Colour comes from the imagery; the interface is neutral.",
        "single-hue": "One hue in six to nine lightness steps, type included.",
        "signal": "Signal yellow, orange or green with black and concrete grey.",
        "blueprint": "Drafting blue and white, with ruled lines.",
        "heritage-livery": "The colours of an old uniform, label or vehicle livery.",
    },
    "imagery": {
        "photography": "Real or art-directed photographs of the subject, close and specific.",
        "product-render": "Clean renders of the product as an object.",
        "halftone": "Photographs printed as halftone dots in the page's inks.",
        "linework": "Engraved or ruled line illustration.",
        "paper-cutout": "Cut and layered paper shapes.",
        "collage": "Torn and layered photographs and type.",
        "isometric": "Isometric diagrams of how the thing works.",
        "technical-drawing": "Plans, sections and annotated drawings.",
        "type-as-image": "Large type does the work of pictures.",
        "generative": "A drawn or generated pattern from the product's own data or material.",
        "data-as-image": "Charts and figures from real data as the main pictures.",
        "hand-drawn": "Loose hand-drawn marks and sketches.",
        "masked-photo": "Photographs cut into shapes taken from the brand.",
    },
    "density": {
        "sparse": "Few elements, a lot of space, slow to scroll.",
        "balanced": "An even mix of space and content.",
        "dense": "Much information per screen, tightly organised.",
    },
    "motion": {
        "still": "Nothing moves except in response to the visitor.",
        "soft-reveal": "Content eases in as it enters the view.",
        "cinematic": "Slow, long transitions between a few large scenes.",
        "scroll-driven": "Scrolling drives one sequence, such as a pinned chapter.",
    },
}

FEELS: dict[str, tuple[str, dict[str, set[str]]]] = {
    "food-drink": (
        "Appetite and warmth: the food or drink itself, big and close.",
        {
            "structure": {"numbers-led", "diagram-led", "manifesto"},
            "type": {"monospace"},
            "colour": {"blueprint", "signal"},
            "imagery": {"isometric", "technical-drawing", "data-as-image"},
        },
    ),
    "wellness-calm": (
        "Calm and space: bodies at ease, soft light, room to breathe.",
        {
            "structure": {"numbers-led", "catalogue", "index-first"},
            "type": {"condensed", "slab", "monospace"},
            "colour": {"clash", "signal", "newsprint"},
            "imagery": {"collage", "technical-drawing", "data-as-image"},
            "density": {"dense"},
        },
    ),
    "active-mechanical": (
        "Energy and build: the machine, the sport or the work in motion.",
        {
            "structure": {"letter"},
            "type": {"hand-lettered", "deco"},
            "colour": {"high-key-pastel"},
            "imagery": {"paper-cutout"},
        },
    ),
    "retail-culture": (
        "Things worth owning: the objects, books, records or prints themselves.",
        {
            "structure": {"numbers-led"},
            "imagery": {"data-as-image"},
        },
    ),
    "fashion-luxury": (
        "Desire and restraint: the garment, the material, the person wearing it.",
        {
            "structure": {"numbers-led", "diagram-led", "workflow", "bento"},
            "type": {"rounded", "monospace", "slab"},
            "colour": {"signal", "blueprint", "clash"},
            "imagery": {"isometric", "data-as-image", "hand-drawn"},
            "density": {"dense"},
        },
    ),
    "home-garden": (
        "Comfort and making: rooms, plants and materials in daylight.",
        {
            "structure": {"numbers-led", "manifesto"},
            "type": {"monospace"},
            "colour": {"signal", "clash"},
            "imagery": {"data-as-image"},
        },
    ),
    "kids-family": (
        "Warmth and safety, with play: real families, bright and clear.",
        {
            "structure": {"long-document", "manifesto", "numbers-led"},
            "type": {"high-contrast-serif", "condensed", "typewriter"},
            "colour": {"unusual-dark", "newsprint", "single-hue"},
            "imagery": {"technical-drawing", "data-as-image"},
            "density": {"dense"},
        },
    ),
    "trust-services": (
        "Competence and care: the people who do the work, and plain proof.",
        {
            "type": {"hand-lettered", "deco", "expressive-variable"},
            "colour": {"clash", "high-key-pastel"},
            "imagery": {"collage", "hand-drawn", "paper-cutout"},
        },
    ),
    "tech-product": (
        "Capability shown: the product's own interface and what it produces.",
        {
            "type": {"hand-lettered", "deco"},
            "imagery": {"paper-cutout", "collage"},
        },
    ),
    "music-nightlife": (
        "Night, sound and crowd: the artists, the room, the poster.",
        {
            "structure": {"numbers-led", "workflow"},
            "colour": {"high-key-pastel"},
            "imagery": {"isometric", "data-as-image"},
        },
    ),
    "hospitality-travel": (
        "Being there: the place, its light and its rooms, seen from inside.",
        {
            "structure": {"numbers-led", "index-first"},
            "type": {"monospace"},
            "colour": {"signal", "blueprint"},
            "imagery": {"data-as-image", "isometric"},
        },
    ),
    "general": ("No category filter: every value can be drawn.", {}),
}


# Every feel but general shows its subject big on the first screen, so it draws no image-free hero.
SUBJECT_LED: dict[str, set[str]] = {
    "hero": {"type-only"},
    "imagery": {"type-as-image"},
    "structure": {"letter"},
}


def denied_for(feel: str) -> dict[str, set[str]]:
    denied = {axis: set(values) for axis, values in FEELS[feel][1].items()}
    if feel != "general":
        for axis, values in SUBJECT_LED.items():
            denied.setdefault(axis, set()).update(values)
    return denied


def draw(
    feel: str,
    count: int,
    excluded: dict[str, set[str]],
    rng: random.Random,
    fixed: frozenset[str] = frozenset(),
) -> tuple[list[dict[str, str]], list[str]]:
    """Return the directions and a note for each axis that ran out of fresh values.

    A fixed axis is set by the brief: it is left out of every direction.
    """
    denied = denied_for(feel)
    directions: list[dict[str, str]] = [{} for _ in range(count)]
    notes: list[str] = []
    for axis, values in AXES.items():
        if axis in fixed:
            continue
        allowed = [v for v in values if v not in denied.get(axis, set())]
        fresh = [v for v in allowed if v not in excluded.get(axis, set())]
        reused = [v for v in allowed if v in excluded.get(axis, set())]
        rng.shuffle(fresh)
        rng.shuffle(reused)
        # Fresh values first, then excluded ones, then repeats: an exclusion steers, never blocks.
        order = fresh + reused
        for i, direction in enumerate(directions):
            direction[axis] = order[i % len(order)]
        if count > len(fresh):
            if reused:
                notes.append(f"{axis}: only {len(fresh)} fresh value(s); reused an excluded value")
            if count > len(order):
                notes.append(
                    f"{axis}: only {len(order)} value(s) for this feel; directions share one"
                )
    return directions, notes


def parse_exclusions(items: list[str]) -> dict[str, set[str]]:
    excluded: dict[str, set[str]] = {}
    for item in items:
        axis, sep, value = item.partition("=")
        if not sep or axis not in AXES or value not in AXES[axis]:
            sys.exit(f"draw-directions: '{item}' is not axis=value; run --list for the names")
        excluded.setdefault(axis, set()).add(value)
    return excluded


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--feel", choices=sorted(FEELS), help="what the subject must feel like")
    parser.add_argument("--count", type=int, default=3, help="number of directions (default 3)")
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="AXIS=VALUE",
        help="a value already used or shown; repeat",
    )
    parser.add_argument(
        "--fixed",
        action="append",
        default=[],
        choices=list(AXES),
        metavar="AXIS",
        help="an axis the brief already sets, left undrawn; repeat",
    )
    parser.add_argument(
        "--seed", type=int, help="repeat an earlier draw, with the same other options"
    )
    parser.add_argument(
        "--list", action="store_true", help="print every axis, value and feel, then exit"
    )
    args = parser.parse_args()

    if args.list:
        for axis, values in AXES.items():
            print(f"## {axis}\n")
            for value, text in values.items():
                print(f"- `{value}`: {text}")
            print()
        print("## feels\n")
        for feel, (text, _) in FEELS.items():
            print(f"- `{feel}`: {text}")
        return
    if not args.feel:
        parser.error("--feel is required unless --list is given")
    if args.count < 1:
        parser.error("--count must be at least 1")
    fixed = frozenset(args.fixed)
    if fixed == set(AXES):
        parser.error("every axis is --fixed; there is nothing left to draw")
    excluded = parse_exclusions(args.exclude)
    # An exclusion on a fixed axis has nothing to steer: drop it rather than fail.
    excluded = {axis: values for axis, values in excluded.items() if axis not in fixed}

    seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1_000_000)
    directions, notes = draw(args.feel, args.count, excluded, random.Random(seed), fixed)

    print(f"Feel: {args.feel}: {FEELS[args.feel][0]}")
    print(f"Seed: {seed}")
    if fixed:
        print(f"Set by the brief, not drawn: {', '.join(a for a in AXES if a in fixed)}")
    print()
    if notes:
        print("Not distinct on every axis:\n")
        for note in notes:
            print(f"- {note}")
        print()
    for number, direction in enumerate(directions, start=1):
        print(f"## Direction {number}\n")
        for axis, value in direction.items():
            print(f"- **{axis}:** `{value}`: {AXES[axis][value]}")
        print()


if __name__ == "__main__":
    main()
