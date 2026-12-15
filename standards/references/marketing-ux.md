# Marketing UX

Read this alongside [Interface](interface.md) when building or reviewing a `Persuade` or `Show` web surface: a marketing site, landing page, product launch page or interactive showcase. [Interface](interface.md) remains the floor for accessibility, semantics, contrast, keyboard use and Web Vitals; this standard sets the additional rules for composition, expressive motion, choreography, scroll storytelling, creative rendering and proof. How these choices are decided before building is in [designing](../../designing/references/marketing-ux.md).

## Composition

A page reads as designed when one system decides where everything goes. A page whose every element was placed on its own, at whatever spot looked interesting, reads as generated even when each piece is good.

- **One grid places everything.** A page has one column grid and one outer margin, shared by every section. Every block starts and ends on a column line, and on any screen text starts on two to four vertical lines. Text is placed by the grid; absolute positioning is only for an overlay inside an image or a module.
- **A page is built from a few modules, repeated.** After the hero, its sections come from a small set of module types, three to five on a full page and fewer on a short one, such as an image-and-text split, a row of products, a full-bleed image band, a statement or a quote, and, on a page long enough to repeat a section, at least one type used twice: mirrored, or with different content or ground. Every section except the footer comes from the page's modules.
- **One of each:** one spacing token between sections, one style for every section heading, one image ratio per module type, one radius scale, and five or six type sizes on the page.
- **Grounds follow a plan.** One ground carries most of the page. Brand colour comes as whole bands or panels in a planned sequence, such as paper, paper, band, paper, ink.
- **The first screen holds only its job.** On a Persuade page that is the navigation, a headline of two to four lines, at most 25 words of support, one action and the subject. With a [named reveal](#a-named-reveal), the subject waits for the reveal and the first screen shows the world instead, but the headline still says what the product is and the action leads into the sequence. A Show page may open on the work itself, with the navigation and at most a short title. Badges, stat strips, annotations and second actions wait for later sections.
- **On a phone the same system stacks:** image before its text, the same margin on every section, the section rhythm shortened, never a desktop composition scaled down.

### A named reveal

A Persuade page's brief may explicitly call for a delayed reveal: a world the visitor scrolls through before the product appears, such as a hillside walked through a door to the product inside. Its authored opening is the scenes before the screen where the product appears, and inside them the grid, the modules and the grounds may bend to the scene. The first screen still holds its headline and its action, as above, and every rule holds from the reveal on. Any rule, here or in the design guidance, that asks the page to show the product, prove it or explain how it works is met from the reveal on, not in the authored opening. Without a brief that names the reveal, an opening scene keeps every rule. Show pages already open on the work, so this is for Persuade pages only.

## Expressive motion and choreography

- **Separate showcase motion from interactive controls.** First-impression entrances and explanatory sequences on a marketing page may run longer than routine UI motion — typically 500 to 600ms entrances with 100 to 150ms start-to-start stagger steps so they read as a wave — because a visitor sees them once and the motion carries the narrative. Interactive controls on the same page (buttons, menus, tabs, disclosures, form feedback) keep the [routine motion limit](interface.md#motion) of 300ms or less, and high-frequency actions stay instant.
- **Cast every moving part before setting timings.** Assign each element one role: **Lead** (moves first, travels furthest), **Support** (follows with shorter, smaller motion), **Decoration** (fades in place or stays still) and **Static** (never animates, including containers whose children animate). Keep one entrance per container: never animate a panel in and then stagger its children after it lands.
- **Move related parts together by default; sequence only for meaning.** Animate related changes in parallel — for example, take an exiting element out of layout flow immediately (via `position: absolute` or `AnimatePresence mode="popLayout"`) so siblings close the gap while it fades. Sequence only when order expresses cause and effect or overlap would collide, and start the second beat just before the first ends so it reads as one gesture rather than a queue.
- **Taper staggers instead of using uniform delays.** Equal gaps across a list read as mechanical. Vary delay and travel by importance, cap the total stagger so late items never wait noticeably, and keep links and buttons clickable the moment they are visible.
- **Use custom easing tokens and interruptible springs.** Built-in CSS easing keywords feel flat on expressive surfaces; define named tokens (strong ease-out for entrances and responses, strong ease-in-out for on-screen moves, never ease-in on entrances). Use spring physics (no bounce by default; subtle bounce of 0.1 to 0.3 only where the product's language calls for playfulness) for gesture releases, values that follow the pointer without being held, and anything the visitor can redirect mid-flight, because springs preserve velocity on interruption. An element held under a finger or pointer tracks it 1:1, with no spring, until it is let go.
- **Sync secondary motion to the cause.** Tie accents, rolling counters and state marks to the exact beat that causes them (press, impact or settle), not an arbitrary delay, and skip build-up on repeat actions.

## Scroll storytelling and page transitions

- **Preserve native scroll physics.** Scroll-driven reveals, pinned chapter sequences and scrubbed progress must read the browser's native scroll position without hijacking wheel or touch physics or trapping scroll inside nested panes.
- **Use View Transitions for spatial continuity.** Enable cross-document `@view-transition { navigation: auto; }` for multi-page navigation. For interactive React island state swaps, use `<ViewTransition>` with `addTransitionType` when the installed React and renderer runtime exports them (React 19.3 or later, or a framework bundle that includes them); on earlier runtimes, keep the ordinary state change working and use CSS or `motion` transitions instead. Reserve directional slides for hierarchical depth (list to detail) or ordered sequences (previous and next); use plain crossfades for lateral tab swaps.
- **Keep initial content visible without script.** Never gate above-the-fold or body content at `opacity: 0` without a script-early class and a timed safety fallback so a slow, blocked or failed script never leaves a blank screen.

## Mechanism defaults

Choose the simplest mechanism that delivers the approved interaction thesis; move down the ladder only when the row above cannot express it:

| Need | Default | Move down when |
|---|---|---|
| Hovers, fades, reveals, discrete enter/exit, scroll progress | Native CSS (`transition`, `@keyframes`, `@starting-style`, `@property`, `animation-timeline`, `sibling-index()`) | Needs runtime interruption, spring physics or imperative sequencing |
| Springs, layout morphs, gestures, interactive React island states | `motion` (using `useMotionValue` and `useTransform` so pointer tracking never triggers React re-renders) | Needs pinned/scrubbed scroll timelines, SVG morphing or complex text splitting |
| Pinned/scrubbed scroll chapters, multi-step timelines, SVG draw/morph, split text | `gsap` (`ScrollTrigger`, `Flip`, `SplitText`, `MorphSVG`, `DrawSVG` — all plugins ship free in the public `gsap` package) | Needs pixel-level procedural graphics or 3D |
| 2D particles, flow fields, procedural diagrams, interactive Canvas explainers | Canvas 2D (DPR-scaled, `ResizeObserver`-driven, clamped `dt`) or `OffscreenCanvas` in a Worker | Needs a 3D camera, lighting or GPU fragment shaders |
| Shaders, 3D product showcases, post-processing | Three.js / React Three Fiber (`dpr={[1, 2]}`, `<Suspense>`, `frameloop="demand"` for static scenes; WebGL2 default, or `WebGPURenderer` with WebGL2 fallback) | — |

When you build the mechanism you chose, read [web-craft](../../web-craft/SKILL.md) for how to execute it.

- **Hydrate Astro islands lazily.** On static Astro sites ([Stack](stack.md#websites)), render static chrome and copy as `.astro` components. Use `client:visible` for below-the-fold demos and animated islands, `client:idle` for non-critical enhancements, and reserve `client:load` strictly for above-the-fold controls that must respond immediately.
- **Use dedicated craft primitives instead of hand-rolling fragile behaviour.** Reach for proven primitives where hand-rolled animation breaks down (such as digit-rolling transitions for changing numbers, accessible unstyled primitives for custom popovers and dialogs, and `ResizeObserver`-measured targets rather than hard-coded coordinates in authored product demos).

## Budgets, fallbacks and restraint

- **Degrade gracefully when a browser capability is absent.** Wrap CSS scroll-driven rules in `@supports (animation-timeline: scroll())` with legible static defaults. Gate WebGPU behind WebGL2 and CSS or static image fallbacks. Every authored product demo sets a meaningful static `poster` frame (showing the resolved state, never mid-transition) for reduced motion, thumbnails and slow loads.
- **Cap GPU and main-thread cost.** Keep at most one focal live effect and at most four live WebGL contexts on a page. Lazy-initialise heavy canvases only near the viewport, pause animations, canvases and infinite loops when scrolled off-screen or when `document.visibilityState === "hidden"`, clamp DPR to `2`, and simplify any effect that drops below 50fps on mid-range hardware.
- **Let visitors pause autoplay motion.** For any nonessential moving, scrolling or looping content (such as an animated product demo or marquee) that starts automatically, runs longer than five seconds and appears alongside other content, stop it within five seconds or provide a keyboard-reachable control to pause, stop or hide it (WCAG 2.2 Pause, Stop, Hide).
- **Ship explicit phone and reduced-motion variants.** Under `prefers-reduced-motion: reduce`, replace spatial travel, scroll scrubbing and continuous motion with instant state changes or quiet crossfades while keeping every piece of content reachable. On narrow touch viewports (640px wide or less, or coarse pointers), ship a redesigned static or light variant — never a scaled-down desktop stage — and gate hover-only effects behind `@media (hover: hover) and (pointer: fine)`.
- **Avoid placement that reads as generated:** words, badges, stamps or hand-drawn annotations floating at arbitrary positions; tilted cards; one italic accent word in a headline as a default device; a narrow text column stranded beside empty space; a new background colour or heading size in each section; every section inventing a new layout instead of repeating a module.
- **Avoid hollow showcase clichés.** Skip full-screen preloaders, replaced system cursors, magnetic buttons, unprompted autoplay audio, timed carousels and decorative effects (rainbow gradients, glowing orbs, glass cards over flat grounds) that do not come from the product's own visual world.

## Proving expressive work

In addition to the rendered proof in [Interface](interface.md#proving-it):

- **Glance-test the first screen.** Someone who has not seen the brief, a person or a fresh subagent, sees only the first screen blurred until no text reads, at desktop and at 390px wide, and names what the page is about: the kind of business on a Persuade page, the kind of work on a Show page. A wrong answer means the subject is not big or literal enough: make it so, and test again. With a [named reveal](#a-named-reveal), test the screen where the reveal lands instead, and the viewer names the kind of business there.
- **Check the composition on the whole page.** View the full page scaled to about 420px wide: you can draw its alignment lines, a module repeats when the page is long enough to repeat one, the rhythm between sections is even, and nothing sits where it is only because it looked interesting. With a [named reveal](#a-named-reveal), check this from the reveal on; the authored opening is judged on film, as below.
- **Film motion and inspect key frames, not only stills.** Capture a recording or contact sheet across every beat, scroll trigger, hover, press and loop seam at both desktop and phone widths (390px) to catch pops, clipping, dead holds or layout jumps.
- **Test interruption, slow motion, pause controls, reduced motion and no-script.** Trigger transitions repeatedly mid-flight, watch them slowed down, verify any autoplay pause or stop control by keyboard with the moving content in view, and confirm both `prefers-reduced-motion: reduce` and JavaScript-disabled views render cleanly with no hidden content.
- **Verify Core Web Vitals on the production build.** Measure LCP, CLS, INP and frame stability on the built site (not only the dev server), mark each figure as measured or judged, and list what was not checked.
