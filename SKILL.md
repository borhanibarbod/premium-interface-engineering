---
name: premium-interface-engineering
description: Design, build, redesign, refine and audit distinctive production-grade app and website interfaces, including web, desktop, dashboards, landing pages, mobile, portfolio and developer tools. Apply automatically to UI/UX, frontend, visual polish, component selection, interaction design, micro-animations, liquid glass, springs, layout transitions, motion timing, drag and drop, animated statistics and design systems. Lead evidence-driven design decisions, compare all relevant visual and technical options, challenge the selected direction and perform strict independent pre/post-implementation audits. Reject generic AI-template aesthetics; preserve existing architecture and choose original visual and motion patterns using native tools, Motion, NumberFlow, dnd kit, Animate UI, React Bits, Magic UI, Liquid Glass React, Astryx, Hallmark, Hairline, 21st and Unslop where appropriate.
---

# Premium Interface Engineering

Build a recognizable product, not a component-library demo. Treat motion as an extension of state, spatial continuity and material, not decoration. Use this workflow when the skill is invoked; explicit project directions override defaults.

## Mandatory decision discipline

Read [decision-engine.md](references/decision-engine.md) before making a substantial design decision; read [advanced-design-sources.md](references/advanced-design-sources.md) for the five newer sources and their integration boundaries. Treat the complete catalog as an option space, not a preselected design or stack.

1. Identify the actual task, constraints, current screen and baseline evidence. Respect audit-only scope; distinguish polish from redesign. Do not choose by trend or convenience.
2. Consider all relevant design/visual/structural families and implementation mechanisms; generate materially different candidates, including a minimal/native option and a custom direction for substantive work. Compare source previews and actual UI where available. Reject irrelevant candidates explicitly; never install everything.
3. Evaluate hard gates first, then task-weighted comparison with evidence and uncertainty. Try to disprove the winner; compare the strongest counterexample and simpler alternative. If the evidence is insufficient, collect it or mark the choice provisional. Select autonomously when the decision is reversible and the brief authorizes implementation; ask only for consequential ambiguity or when the user explicitly requests approval.
4. Implement, then re-audit the actual output and alternatives when relevant. Do not defend a weak design merely because it is already implemented. Fix and re-test open blockers/major issues; a passing build or high aesthetic score cannot override a failed gate. Use independent review when available and authorized, otherwise a documented separate critical review pass.

## 1. Inspect before designing

- Read project instructions and inspect package manifests/lockfiles, component tree, actual pages, style tokens, existing assets, desktop framework and target devices. Run existing app when feasible; capture baseline screenshots at representative viewport sizes. Never guess the active frontend or silently replace a native UI with React.
- Identify 2–4 core flows and real states: default, hover/focus, press, loading, success, error, empty, disabled, drag, cancellation, keyboard and reduced-motion. Map the state owner and data source first.
- Establish the product personality from existing branding, subject and audience. For substantive unconstrained work compare 3–5 distinct viable directions (scaled to risk and available evidence); choose one coherent direction with the decision protocol rather than mixing multiple. If a screenshot or reference is supplied, capture its principles without copying a proprietary UI indistinguishably.
- Read [visual-system.md](references/visual-system.md) for composition, typography, color, material, desktop and anti-template rules. Read [motion-system.md](references/motion-system.md) for timing and tuning. Use [library-catalog.md](references/library-catalog.md) to select a minimal integration; read [interaction-recipes.md](references/interaction-recipes.md) for implementation. For non-React/native work consult [platform-adapters.md](references/platform-adapters.md). Use [verification.md](references/verification.md) before delivery. Provenance and documentation index: [sources.md](references/sources.md). The newer source capabilities are in [advanced-design-sources.md](references/advanced-design-sources.md).

## 2. Define a concrete visual and interaction contract

Record page role, primary action, hierarchy, density, typography, surface materials, responsive behavior, available states, animation intent, duration/easing, reduced-motion fallback and testing criteria. For each motion ask: what is changing, why must the user see the movement, what can be static, and can it be interrupted? Update app state immediately; never wait for an animation to finish before processing input.

- Prefer polished near-static utility screens with responsive controls; reserve more expressive motion for launch/portfolio/marketing or rare important success.
- Make one main visual anchor per region; use authentic data and appropriate imagery, meaningful labels and coherent iconography. Do not add fake metrics, filler cards, badge clutter, generic slogans, indiscriminate glass, gradients, or permanently floating objects.
- Preserve recognizable control affordances, real semantic elements, keyboard operation and high contrast. Avoid loading fake progress. Use actual operation success and error.
- Implement design tokens once; use the existing color, spacing, elevation, typography and interaction token system. If absent, establish a deliberate system. Adapt `assets/motion-tokens.css` as a starting point; do not import it blindly. `assets/motion-tokens.ts` contains equivalent starting curves and springs for Motion.

## 3. Select one owner for movement

| Interaction | Default | Upgrade only when justified |
|---|---|---|
| Hover, press, focus, simple opacity | CSS transitions | Motion if gesture/interruptible choreography |
| Expand panel, reflow, shared selection indicator | Motion layout | AutoAnimate for simple immediate-child reflow; native View Transitions for supported navigation |
| Metric digits and formatted amounts | NumberFlow | Torph for mixed text/numeric morph; static text for rapidly sampled values |
| Sortable or cross-list cards | dnd kit | Framework-native equivalent for non-web |
| Switch, menu, dialog, accordion | Existing Radix/Base UI/React Aria + CSS or Motion | Animate UI when version and license fit |
| Title reveal and ambient visual | CSS/Motion and real image | React Bits selectively; Magic UI for isolated accents |
| Toasts, copy, progress and feedback | Existing primitives + CSS | Sonner, Magic UI component after inspection |
| Lens/refraction | Static translucent fallback | Liquid Glass React for small special surfaces; no distortion of foreground labels |
| Custom easing | CSS cubic-bezier or Motion tuple | bezier-easing only for JS numeric evaluation |
| Complex sequence/3D/vector | CSS/one Motion engine | Anime.js, GSAP, Rive, Lottie or R3F only for an actual requirement |

Never install the full catalog. Existing libraries/native tools are the low-complexity baseline; select another candidate only if it measurably improves the task or experience enough to justify its cost. Astryx is a system candidate, Hairline an illustration candidate, 21st a reference and component discovery source, Hallmark and Unslop critique methodologies—not universal dependencies. Do not put two layout/drag engines on the same element's transform. Keep animation isolated from application data and input handlers. Prefer progressive enhancement and scoped client components rather than making entire server pages client-only.

## 4. Implement

1. Identify exact source locations and dependencies; check installed versions, peer dependencies, license and current official API. Read package manifest, registry files, docs and source when needed. Do not run unreviewed registry/remote scripts or blindly apply global migration commands. Prefer existing package manager/CLI version; pin new dependency versions using project conventions. Preview registry changes before writing and review diffs.
2. Build static layout first and verify responsive composition; establish component states and interaction semantics.
3. Add motion tokens and implement the smallest necessary interaction. Use stable keys, layout IDs scoped to instances and appropriate portals. Motion layout + presence for related elements; CSS for basic effects. Prefer transform and opacity, bound paint-heavy effects.
4. Refine timings on real interaction rather than random easing: compare at speed, slow replay, repeated clicks, drag cancellation, throttled CPU, keyboard and reduced motion. Keep controls actionable throughout transitions. Tune one parameter at a time.
5. Review actual screenshots and runtime behavior, not just source. Perform the adversarial audit in verification.md with direct evidence, including functional preservation and comparison against baseline. Fix and re-test all blocking and major issues; retain functional behavior and minimize patch surface. Run build, typecheck, lint, existing tests and targeted interaction tests. Be explicit about tests that could not run.

## 5. Delivery gates

- Functional: real data, every visible action works, no blocked/duplicated state updates, no regressions.
- Visual: one coherent art direction, readable hierarchy, consistent spacing and surfaces, accurate alignment, no clipping, no generic template repetition.
- Interaction: quick feedback, natural reflow, stable focus, no jumps on reversal, correct async and drag states, no unnecessary motion.
- Accessibility: native semantics, keyboard and pointer parity, reduced motion, contrast, text resizing and accessible feedback.
- Performance: measure on representative actual hardware or browser profile; no continuous idle animation in utilitarian screens, no avoidable long tasks or layout churn, clean listeners/observers/timers.
- Maintainability: dependencies justified; lockfile updated properly; license notices retained; no duplicated libraries; condition-specific fallbacks and original implementation documented.

Do not call a UI production-ready if required tests or screenshots are missing, or if any nonwaivable gate is unknown or failed. Do not confuse a subjective score, self-confidence or a static scanner with proof. If a gate cannot be verified, give a specific limitation and conditional status. Report actual fixes, chosen components with reasoning, timing tokens, fallback and measured test results, not unsupported quality claims. If only a design brief is requested, provide an actionable specification; if an implementation is requested, edit the project and verify it directly. No repository publishing or deployment unless requested.
