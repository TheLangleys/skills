# Prototype to decide

How an interface should look or behave is a [prototype](charting.md) question. Render the variants and look at them at the sizes they will ship at, side by side. Show the operator what the decision is between. A prototype is thrown away: it is linked from the decision, and never merged.

## Alternatives to choose from

When the look and the words are both open, as for a new site, a new visual language or a redesign, build alternatives and let the judge choose between them rendered.

- **Each alternative is whole, and different.** A complete page or flow that differs from the others in layout, palette, type, visual style and copy, not one design in several colours. Each meets the brief: its audience, its call to action, its constraints. Write the copy afresh for each, from the concept and the persona.
- **When nothing sets a direction for a Persuade or Show web surface, draw them.** On a landing, product or showcase site with no `DESIGN.md` look, no style from the operator and no references that settle it, alternatives drift back to the same habits. A Work or Read surface follows its conventions instead, as [Interface](interface.md#the-person-and-the-scene) says. Before designing, draw a direction for each with the [draw script](../scripts/draw-directions.py):

  ```sh
  python3 "$skill_dir/scripts/draw-directions.py" --feel <feel> --count 3
  ```

  Each direction differs from the others in page structure, hero composition, type, colour strategy, imagery, density and motion, filtered by what the subject must feel like; `--list` shows every value and feel. An axis with too few values left repeats one, and the output names it. Build each alternative to its draw, inside the [composition rules](../../standards/references/marketing-ux.md#composition). The brief and the standards win over any drawn value. When two drawn values claim the same screen, such as a structure that opens on an index and a hero that opens on a full-bleed image, the structure wins and the other is kept as far as it fits, such as the image as the index's ground. Change a drawn value only for one of these conflicts, and say which and why when you show the alternatives. For a later round, pass each value already shown or already in the project with `--exclude axis=value`, so the new draws move away from them. Each alternative carries its draw, the seed and its own [layout plan](marketing-ux.md#feel-and-layout-plan-before-code); the chosen one's plan goes into `DESIGN.md` with its visual language.
- **Each has its own address,** and every one carries a switcher: a small control, plainly not part of any design, that takes the judge to any other alternative. A repository template provides the routes and the switcher where it has them, as [astro-template](https://github.com/wyrd-company/astro-template) does.
- **Check them before you show them:** each loads without errors at a phone width and a desktop width, and the switcher reaches every one.
- **Recommend,** for the design and for the copy apart. The strongest copy may sit on a weaker design, and the judge may combine them.
- **Iterate.** The judge may ask for new alternatives, for variations of one, or for one's copy on another's design. Keep the numbers stable, so "3 with the copy of 1" means the same thing a round later.
- **The judge chooses:** the one named in the task's `hitl`, or the operator. The winner's visual language goes into `DESIGN.md`, and its structure and copy become the interface. The alternatives are deleted before the work merges.
