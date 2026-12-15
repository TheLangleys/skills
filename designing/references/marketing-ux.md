# Marketing UX

Read this when designing a `Persuade` or `Show` web surface: a homepage, product page, landing page, pricing page, portfolio or interactive showcase. Read [Interface](interface.md) first for the person, scene, visual language and references; the implementation and review rules the built site is held to are in the [marketing UX standard](../../standards/references/marketing-ux.md).

## Surface divergence from the product

A marketing site sells in ninety seconds; a product is used for hours. Designing both to one density produces either an exhausting tool or a flat brochure. Apply the layer rule to decide what stays locked to the product and what diverges:

| Shared in `DESIGN.md` (who the brand is) | Chosen per surface (what this screen does) |
|---|---|
| Brand accent, status hues and neutral family | Which colour dominates the canvas and bands |
| Font families | Display scale, fluid hero sizing and line rhythm |
| Allowed radius scale | Which step the surface reaches for |
| Icon set | Icon size, framing and visual weight |
| Contrast floors (4.5:1 body, 3:1 large) | Density, section cadence and whitespace |
| Component contracts | Motion ambition and layout structure |

A marketing page adopting a larger display register, wider section spacing and expressive entrances is design; changing the brand hue or status colours is drift. Record deliberate divergences in `DESIGN.md`.

## Opening, narrative and proof

- **Open according to the surface's job.** On a **Persuade** surface, make the offer, who it is for, the primary action and product proof clear in the first viewport, exposing the primary action in its working form when the category expects it (a live search, estimator, interactive try-it or direct start) rather than only a generic link pointing elsewhere. With a [named reveal](../../standards/references/marketing-ux.md#a-named-reveal), the first viewport makes the offer, who it is for and the action clear, and the product proof and its working form arrive at the reveal. On a **Show** surface, let the work itself lead from the first viewport so the interface recedes behind it.
- **Give each section one job.** Frame one idea per screen and place calm sections between expressive beats so focal moments land instead of competing.
- **Show real work or an authored product shot.** Lead with the real work, real photographs, real data or — for products with an interface — a simplified authored product UI built to tell one clear story, rather than abstract shapes or equal grids of icon cards standing in for the subject. With a [named reveal](../../standards/references/marketing-ux.md#a-named-reveal), this leads from the reveal on, after an authored opening that may be illustrated. For an authored product shot or animated walkthrough (hero demos, feature cards, bento tiles): keep real chrome and real words on the focal action, quiet placeholder detail at the edges, an intentional crop that puts the eye on the result rather than a whole window shrunk inside a padded box, and a distinct compact composition for narrow screens.
- **Use interactive proof where manipulation beats prose.** When a mechanism is clearer tried than described, design an interactive explainer (stepped simulation, parameter sliders, side-by-side comparison) or an adjacent free tool (calculator, grader, playground) that solves a real piece of the visitor's problem.
- **Write plain, specific copy before choosing visuals.** Draft in the visitor's terms with concrete facts and verb-object button labels. Cut template phrasing, inflated claims and AI writing tells before laying out the page so the visual design serves real words.

## Feel and layout plan before code

Before any CSS, settle what the page must feel like and where everything goes, and write both into `DESIGN.md`. When rendered [alternatives](prototypes.md#alternatives-to-choose-from) are still being judged, each carries its own plan, and only the chosen one's goes into `DESIGN.md`.

1. **The feel.** What a visitor must sense in the first second, the subject that shows it (the food, the room, the product's own interface), big on the first screen, or, with a [named reveal](../../standards/references/marketing-ux.md#a-named-reveal), on the screen where the reveal lands, and the cues from the subject's world: its light, materials and colours. The screen the glance test in the [marketing UX standard](../../standards/references/marketing-ux.md#proving-expressive-work) looks at passes it only when the subject carries the feel.
2. **The layout plan:**
   - the frame: outer margin, maximum width, columns and gutter, the spacing between sections, and the radius scale;
   - the type: display and body faces, and every size;
   - the grounds: which one carries the page, and where brand bands fall;
   - the sections in order: with a named reveal, first the authored scenes up to the screen where it lands, each with what it shows and how it moves; then every section from the reveal on, each a module from the page's set, with its column spans and ground;
   - how each section stacks on a phone;
   - three things the page will not do, from the placement the standard rules out.

Check the plan against the [composition rules](../../standards/references/marketing-ux.md#composition) before building. Changing a plan is cheap; moving built sections onto a grid is not.

## Match ambition to the subject

What earns attention depends on what is being sold:

- **Technical and digital subjects** (software, developer tools, AI, hardware, games): lead with product UI, interactive demos, diagrams and scroll-driven product reveals. Use at most one focal visual effect (a shader ground, a 3D scene or a generative canvas) where it expresses how the product works, never in place of the product itself. With a [named reveal](../../standards/references/marketing-ux.md#a-named-reveal), that one effect may carry the authored opening instead, and the product and how it works lead from the reveal.
- **Physical places, ordinary products and services** (venues, hospitality, consumer goods, agencies, clinics): let photography, typography and flat colour carry the page. Reserve motion for quiet entrances, photo- or type-led scroll chapters and tactile hover feedback; leave out shaders, WebGL, glassmorphism and ambient loops unless the brief explicitly asks for a 3D product render.

Pick **one dominant focal move** for the page — plus at most one or two quiet section moments on a long page — separated by calm sections. Layering competing effects turns impact into noise.

For any memorable flourish, state **one delight thesis** in a single sentence: what the visitor should feel and why it belongs to this product. If a neighbouring product could drop the same effect onto its page unchanged, cut it or derive it from this product's own material.

## Interaction thesis before code

Ambitious motion and creative effects have the highest risk of misfiring and cannot be approved from prose alone. When the page includes showcase motion, scroll storytelling, an authored product demo or a creative effect, produce an interaction thesis before production code is written:

1. **What moves and why:** the lead element, supporting elements and static elements, and what each transition communicates (spatial continuity, cause and effect, or how the product works).
2. **The mechanism:** the smallest tool on the default ladder in the [marketing UX standard](../../standards/references/marketing-ux.md#mechanism-defaults) that expresses the move.
3. **The fallback:** what a narrow touch screen, a reduced-motion visitor and a no-script browser render instead.

**Show it live to decide.** When a motion or interaction choice is open, present two or three genuinely divergent directions (varying whichever of layout, pacing and interaction model the brief leaves open, never tint swaps of one layout) as rendered [alternatives](prototypes.md#alternatives-to-choose-from) or an isolated throwaway preview with real easing curves, real durations and a replay control. State your recommendation alongside each direction's trade-offs (performance cost, browser support, complexity) and get the judge's pick before implementing.

## Where it lands

| Decision | Document |
|---|---|
| Surface divergence from the product, display type scale and motion tokens, the feel and the layout plan | `DESIGN.md` |
| Conversion flow, narrative beats, interactive proof and authored demo story | `feature` |
| Rendering/animation mechanism, hydration boundaries, GPU budgets and fallbacks | `technical-design` |
| A real trade-off, such as adding a WebGL dependency for a hero showcase | `decision-record` |
