# Library selection and integration catalog

Read source/docs for the installed version, not just these snapshot notes. Prefer existing architecture and package manager. All library choices are optional; never fetch paid assets or assume "free" means redistributable. Check package and component asset licenses separately.

## Primary eight (API and tradeoffs)

### 1. Liquid Glass React — rdev/liquid-glass-react
- npm `liquid-glass-react`, default LiquidGlass import; inspected React >=18 peers. Built from edge-localized SVG displacement, separate color channels, refraction maps, optional shader-generated maps; center remains visually calmer. Specular/border effects and mouse elasticity create lens material.
- Props: displacementScale, blurAmount, saturation, aberrationIntensity, elasticity, cornerRadius, padding, overLight, mode (standard/polar/prominent/shader), mouseContainer. Use standard by default; shader mode is experimental/heavy. Chrome-oriented refraction; upstream warns Firefox/Safari only partially support displacement. Make static glass fallback independent of runtime filtering.
- Good: limited floating control, contextual toolbar, small brand surface over visually varied backdrop. Bad: dense file list, waveform canvas, nested glass, long reading text. Start lower displacement/aberration (e.g. 20–40, 0–1), 0.08–0.15 elasticity, adjust visually; upstream defaults not a mandate. Avoid pointer response on coarse touch, motion disabled, low-power path. Real button/link semantics inside proper wrapper; verify hit area and focus.
- Source: https://github.com/rdev/liquid-glass-react ; README, package.json, src/index.tsx. MIT manifest; verify selected release.

### 2. Motion — motiondivision/motion
- npm `motion`; React `motion/react`, JS `motion`, Vue `motion-v`; older projects may use `framer-motion`. Avoid duplicating engines during migration. Use `motion` element, animate, initial, exit, variants, whileHover/whileTap, gesture drag, MotionValue/useMotionValue/useTransform/useSpring, layout/layoutId, LayoutGroup, AnimatePresence, MotionConfig, useReducedMotion. Import from actual installed package.
- Layout projection computes old/new rectangles and applies transforms; use layout on siblings participating in reflow, layout="position" when size distortion is undesirable; use layoutId for spatial correspondence. Match stable IDs and scope shared layout groups. Verify scrolling containers, fixed ancestors and portals; consult layoutScroll/layoutRoot docs for installed version. For presence use persistent AnimatePresence with keyed children, choose sync vs wait vs popLayout; exit animation is visual only.
- MotionValue reduces render churn for pointer/scroll continuous values. Do not set React state every frame. Use CSS for simple press; springs when speed/continuity matter. MotionConfig reducedMotion="user" plus specific JS/CSS preferences. Avoid premium APIs unless explicitly licensed; core MIT. Docs https://motion.dev/docs/react ; source https://github.com/motiondivision/motion.
- JS layout APIs differ by release; verify before selecting. Motion+ is separate from free core. Don't replace existing library solely to use new name.

### 3. NumberFlow — barvian/number-flow
- React `@number-flow/react`, also Vue/Svelte/vanilla variants. Component transitions formatted numbers, individual digit movement and neighboring widths/affixes. React component uses custom element, snapshot-before-update and grouping; inspected package supports React 18/19. Set value, format (Intl.NumberFormatOptions), locales, prefix/suffix, trend, animated, respectMotionPreference, transformTiming/spinTiming/opacityTiming (WAAPI EffectTiming in milliseconds), NumberFlowGroup when related metrics require coordinated layout. Confirm exact export/types in installed version.
- Important: Intl percent formatting expects 0..1 fractions, while suffix="%" on 0..100 displays literal percent; don't apply both. Consistent locale and fraction digits avoid hydration/layout shifts. Keep accessible single real value; no character-oriented announcements for each update. Preserve tabular nums/min width. If hundreds of events/s, sample display rate independently; never change truth of task progress.
- Use for file throughput, timer (when sensible), utilization, totals, gauges. Do not randomize metrics, roll on initial render needlessly, or animate rapidly fluctuating metrics with misleading lag. Use static text if unavailable/reduced motion.
- https://number-flow.barvian.me ; https://github.com/barvian/number-flow ; MIT package manifest.

### 4. dnd kit — clauderic/dnd-kit
- Check architecture carefully. Current repository uses layered framework-agnostic abstract/dom + adapters, `@dnd-kit/react` with DragDropProvider and `@dnd-kit/react/sortable` useSortable({id,index,...}); modern sensors via @dnd-kit/dom. Older installed apps use `@dnd-kit/core` DndContext, `@dnd-kit/sortable` SortableContext/useSortable, `@dnd-kit/utilities` CSS.Transform. Do not mix examples/packages or force a major migration. Consult version docs.
- Stable domain ids, dedicated handles, activation threshold and touch/scroll strategy; default keyboard/pointer support in modern provider, verify keyboard sorting, status announcements, Escape cancel, restore focus. For old API add KeyboardSensor with sortableKeyboardCoordinates when applicable. Choose collision behavior according to list/grid/multiple containers. Use overlay for virtualized/scroll/portal cases when compatible. On drop commit one canonical reorder; on cancellation revert provisional state. Reject invalid targets and do not reorder locked items. Non-drag move up/down actions for accessibility. Persist only after success; undo/retry on server failure.
- Let sortable engine own transform and settling; animate child emphasis on nested wrapper. Test drag while scroll, touch, keyboard, list changes, resize and drag outside. MIT README. https://dndkit.com ; https://github.com/clauderic/dnd-kit.

### 5. Animate UI — imskyleen/animate-ui
- Animated primitives layered on Motion and Radix/Base UI/React Aria; current manifest @animate-ui/react expects React 19 and specific modern peer versions. Older registry-based versions have separate patterns. Verify package exports and peer versions rather than copy current API into older projects. Prefer selective import swaps and preserving local shadcn wrappers. Never run blanket "animate all" on an established app without explicit migration scope + preview.
- Switch: thumb moves in layout with a spring, icon opacity or scale and pressed feedback; use native/Radix switch semantics + label; inspected v1 docs disallow asChild on animated switch because motion owns underlying button. Menu/dialog/popover: preserve aria, focus restoration, outside-click and Escape. Pending buttons: width stable, visually centered spinner/label, async lifecycle; ensure state reflects true promise fulfillment.
- License: MIT plus Commons Clause; use in products permitted under terms, standalone component redistribution/sale restricted. Do not vendor code into this skill or publish a component collection derived from it. Preserve notices if used. https://animate-ui.com/docs ; https://github.com/imskyleen/animate-ui.

### 6. React Bits — DavidHDev/react-bits
- Source/registry catalog of text/effects/backgrounds/components. Choose JS/TS and CSS/Tailwind variant to match project. Verified registry example `@react-bits/SplitText-TS-TW`, official registry URL https://reactbits.dev/r/{name}.json . Preview actual files and dependencies before copying. SplitText source uses GSAP + SplitText + ScrollTrigger + useGSAP, waits for fonts and includes reduced-motion behavior. It is not a zero-dependency text component. Use simple CSS or Motion for one short heading if sufficient.
- Text candidates: SplitText, BlurText, DecryptedText (only rare decorative noncritical text), variable/morph text; background candidates: Aurora, LightRays, particles/mesh shader effects if actual catalog supports them. Verify current names. Do not obscure labels or build on letter splitting for Persian/Arabic or screen-reader text. Use whole word/line or static text; stable original semantic heading. Keep above-the-fold LCP stable and don't make content invisible without JS.
- Inspect canvas/shader libraries: cap DPR, lower density/scale on mobile, stop frame loop offscreen and when hidden, static fallback when motion disabled/WebGL fails. One effect, not multiple expensive backgrounds. Photo movement can often be lightweight CSS transform.
- MIT + Commons Clause, current terms restrict standalone component/tool/export redistribution; Pro is paid. Also inspect dependency licenses (GSAP etc). Do not bundle their source in this skill. https://reactbits.dev ; https://github.com/DavidHDev/react-bits.

### 7. Magic UI — magicuidesign/magicui
- Open core UI registry; React/Next + Tailwind/shadcn. Customize source in product rather than blindly accepting styles. Registry URL https://magicui.design/r/{name}.json ; use repo's CLI if installed, select one component, preview view / add --dry-run when supported, inspect diffs, deps, CSS vars and aliases. No mass import or unnecessary reinitialization of shadcn.
- Categories: animated-circular-progress-bar, blur-fade, text-animate, word-rotate, marquee, shimmer-button, magic-card, animated-grid-pattern, particles, light-rays, globe, bento-grid. Check actual registry for names/versions. Copy feedback is often simpler as native Clipboard API + state, no need for external dependency. For progress: inspected current circular bar uses SVG dash math and rounded percentage conversion; wrap or adapt to validate max>min, clamp, accessible progressbar labeling, reduced motion, visible percent sign and real value. Avoid duplicating its built-in number when NumberFlow added.
- Marquee and ambient loops must have pause capability and static fallbacks; no continuously moving long paragraphs. Strong focus/contrast in all states. MIT README; separate premium templates/asset licensing. https://magicui.design/docs ; https://github.com/magicuidesign/magicui ; upstream skill and llms.txt available for live catalog.

### 8. Bézier Easing — gre/bezier-easing
- npm `bezier-easing`, default import subject to installed module format. JS function returns eased progress from normalized time; x control values restricted to [0,1]; y can overshoot. Source version observed uses analytic inversion (README still mentions older iterative heuristics; prioritize actual source for implementation details). For CSS/Motion simply use native cubic-bezier or tuple, no dependency. Good for canvas timing, custom sampling, synchronizing manual animation; clamp input, don't manually recreate engine for standard interactions.
- MIT README/source. https://github.com/gre/bezier-easing ; see motion-system.md for curves.

## Complementary selection matrix

| Project | Practical value | Selection gate |
|---|---|---|
| formkit/auto-animate | Minimal list insertion/removal/reorder; framework adapters | Prefer simple direct-child changes; avoid on drag-managed node or virtualized list; disable when needed |
| pmndrs/react-spring | Physics-first declarative or imperative animation | If already used or spring-driven custom values dominate; not a second Motion engine |
| juliangarnier/anime | Timelines, fine sequencing, DOM/SVG/canvas | Only when complex multi-target timeline is justified; verify current major and scope cleanup |
| greensock/GSAP | Advanced controlled timeline, SplitText, ScrollTrigger | Already used or demanding choreography; license is distinct, verify distribution rights and plugin/version |
| ibelick/motion-primitives | Tailwind + Motion reusable interactive patterns | Inspect actual component; upstream beta means API changes possible |
| lochie/torph | Mixed text and numeric morphing | Prefer for genuinely evolving string; NumberFlow for pure numbers |
| emilkowalski/sonner | Toast stacks, promise states, swipe feedback | Reuse existing notifier; not for persistent errors/forms |
| shadcn-ui/ui | Source-owned primitives and registry integration | Existing design system first; adapt rather than import default aesthetic |
| radix-ui/primitives | Accessible headless controls and focus management | Use existing low-level foundation, don't hand-roll dialogs |
| mui/base-ui | Headless accessible component alternative | Verify React peer and current package @base-ui/react |
| adobe/react-spectrum | React Aria accessible components/hooks, internationalization | Strong for keyboard, selection, complex accessible widgets |
| tailwindlabs/headlessui | Unstyled React/Vue accessible controls | Use if project has it; don't mix modal primitive families |
| floating-ui/floating-ui | Anchored menu/tooltip collision/positioning and interaction | Use with existing semantic primitive; avoid two positioning engines |
| davidjerleke/embla-carousel | Fluid swiping and snap behavior | Only if carousel improves content; keyboard controls, pause, stable heights |
| emilkowalski/vaul | Drawer interaction reference | Upstream README states unmaintained; prefer maintained primitive rather than new dependency |
| lucide-icons/lucide | Consistent icons | Reuse existing equivalent library; labels and contrast remain essential |
| darkroomengineering/lenis | Smooth scroll and scroll-driven scenes | Rare marketing use only; respect reduced motion, nested scroll, anchors, keyboard |
| tsparticles/tsparticles | Particle background scenes | Exception only, density/DPR cap, pause offscreen, static fallback |
| pmndrs/react-three-fiber | React declarative Three renderer | Product-driven 3D only; matching React major, GPU budget, accessible alternative |
| airbnb/lottie-web | Render authorized vector animation JSON | Asset rights separate; no controls faked by timeline; destroy on unmount |
| rive-app/rive-react | Interactive authored state-machine animation | User-authored/licensed asset, runtime/editor terms, memory cleanup |
| software-mansion/react-native-reanimated | Native UI-thread animation for RN | Native app only, match installed RN and Expo versions |
| qt/qtdeclarative | QML state/transitions native desktop | Preserve native architecture, check license of Qt modules |
| n3r4zzurr0/svg-spinners | Compact spinner visual references | Prefer CSS simple spinner; label indeterminate operation, pause motion as appropriate |
| microsoft/playwright | Cross-browser UI and keyboard testing, screenshots | Test actual flows and reduced motion; not an animation dependency |
| dequelabs/axe-core | Automated accessibility checks | Supplement manual focus, contrast, reduced motion and screen reader testing |
| saadeghi/daisyui | Tailwind semantic component baseline | Existing styled project only; restyle to avoid generic presets |
| animate-css/animate.css | Preset keyframe reference | Existing usage only; check distinct license and remove unnecessary effects |
| emilkowalski/skills | Public design-engineering knowledge and audits | Study public principles; don't blindly import all nested skills |
| motiondivision/ai-kit | Official Motion docs/agent guidance | Fetch current free docs as needed; Motion+ is not required |

Do not assume maintenance, license, availability or compatibility from a popular README. Validate each selected version and lockfile. More docs in sources.md.


## Design systems, reference and critique
| Project | Role | Selection gate |
|---|---|---|
| meta/astryx | Cohesive React 19+ beta design system, composable components and token/theming workflow | Consider for compatible broad product UI; avoid major migration or extra system for one element |
| Nutlope/hallmark | Visual direction, anti-template gates, visual review and preservation | Methodology/reference, not a mandatory theme or CLI |
| lucasmarkes/hairline | Bounded interactive isometric line figures | Meaningful visual explanation; rest/hover/RTL/mobile/reduced motion/performance verified |
| serafimcloud/21st | Search and compare UI references, themes and components; taste and critique | Inspect actual references and asset terms; no paid unlock or upload without authorization |
| heydamir/unslop | Evidence-based redline critique and scoped redesign | Preserve strong existing design; fix actual defects; credit Damir Sokolovsky (CC BY 4.0) |

Read advanced-design-sources.md and decision-engine.md for specific source details, alternatives and hard gates.
