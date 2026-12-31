# Motion system

## Timing defaults (starting hypotheses, not universal law)
| Intent | Typical duration | Easing |
|---|---:|---|
| Press/hover/focus color/opacity | 80–150 ms | responsive out (0.2,0.8,0.2,1) |
| Switch thumb, selection indicator | 160–240 ms visual | near-critically-damped spring |
| Tooltip/popover reveal | 120–200 ms | enter out (0.16,1,0.3,1) |
| Exit/dismiss | 100–180 ms | accelerating (0.4,0,1,1), minimal travel |
| Layout reflow/card reorder | 220–340 ms visual | settle spring or balanced (0.4,0,0.2,1) |
| Modal/drawer enter | 220–320 ms | decelerating, backdrop separate |
| Numeric digit change | 200–400 ms | out; align suffix and layout timing |
| Occasional hero reveal | 300–650 ms | out; stagger 20–45 ms, cap total sequence ~700 ms |
| Ambient movement | 8–30 s | linear or smooth symmetric; only where justified, pause offscreen |

Use direct state updates; transition should not increase time to task completion. Frequent interactions should be faster or unanimated; rare onboarding may be expressive. Use concise exit travel (often 4–12px), avoid overshoot for critical values. Prefer natural response to velocity for gestures, deterministic tween for fixed timing and linear for continuous constant rate. Do not delay keyboard actions or focus until decorative entrance completes.

## Curve mechanics
Cubic Bézier endpoints are (0,0) and (1,1). Control points (x1,y1),(x2,y2) govern temporal vs progress curve. x1,x2 in [0,1]; y may extend outside for deliberate overshoot, unsafe for opacity/progress. Evaluate time by solving x(u)=time then reading y(u), not y(time) directly. CSS syntax cubic-bezier(x1,y1,x2,y2); Motion ease array; bezier-easing for JS computation only. A steep early slope yields rapid visual response; flatten at end to settle. For in-out reflow use a moderate initial slope, because users track start and end. Exit can accelerate but avoid making disappearing content linger. Tune duration separately from curve; compare at full speed and slow motion. A curve that feels elegant at 500 ms may feel sluggish for a switch.
- Avoid ease-in for entering UI; it looks unresponsive. Avoid a single universal ease for all states.
- Avoid overshooting a progress percentage, moving focus ring or financial value. Avoid hard bouncy easing for modal.
- Continuous progress uses real value; interpolate visible changes briefly but never imply completion early. Spinner conveys indeterminate state, not numerical progress.

## Springs
Model m*x''+c*x'+k(x-target)=0. Critical damping c=2*sqrt(k*m). With fixed mass=1, useful initial settings: compact control k=500 c=40; layout k=350 c=36; deliberate reveal k=240 c=30. Ratios near 0.9–1.1 avoid distracting overshoot. Increase stiffness to shorten response; increase damping to reduce oscillation; increase mass to add weight. For gesture continuity, use velocity-based spring and retarget from current value, not from fixed initial values. Use physics parameters OR duration/bounce/visualDuration per Motion API, do not combine without verifying behavior. For a heavier drawer reduce bounce and adjust travel. Tune against actual dimensions, refresh rate and input pattern. Don't spring every opacity.
- Integrate one owner per property. For Motion set individual transitions for layout vs opacity. CSS transform vs Motion transform vs drag transform can overwrite each other; use nested wrappers if both necessary.
- Avoid animating container width on every frame: change real layout once, then project differences with FLIP/transform; measure if actual resize is necessary. For continuous resize, pointer-driven layout may require actual width; throttle measurement and use requestAnimationFrame.
- Use stable keys and shared layout identifiers namespaced per group. Never use array indices for sortable identity. For exiting elements preserve semantic focus and remove after exit only if safe; never tie business state to exit completion.

## Choreography
Start direct control feedback immediately. Animate connected elements together if they represent one event. Sequence related details slightly after spatial move (~30–60 ms) only if it improves readability. Keep text readable throughout. Backdrop can fade separately from panel transform. Shared selection indicator should travel along the direction of selection, no full-content fade unless content changed. Enter/exit should preserve spatial origin (popover from anchor, drawer from edge, toast from position).
- One dominant motion per viewport; no blanket scroll reveal or staggering every list item. Decorative animations stop when document hidden or out of viewport.
- Keep static initial/server content visible. When hydration or fonts are delayed, don't leave heading invisible. Use font-aware text splitting and whole-word/whole-line for complex scripts.
- Reduced motion: remove parallax, shakes, spins, tilt, long transforms, auto scroll and lens elasticity; retain instantaneous state and short opacity where appropriate. MotionConfig reducedMotion="user" does not stop every CSS/JS effect; handle each separately. Don't replace required loading state with no feedback.

## Tune with evidence
For each important interaction capture: initial/final state, input-to-first-visible-change, animation duration, overshoot or settling, interruptions, keyboard/reduced-motion, and performance profile. At 60Hz frame interval is 16.7ms; at 120Hz 8.3ms, shared with other tasks. Treat as budget not a guarantee. Use browser performance trace, paint flashing, GPU/memory, FPS during idle and interactions. Compare baseline with change under same viewport, input and CPU/graphics conditions. Prefer a slightly less elaborate effect that behaves reliably.

For deterministic curve comparison, execute the optional original helper from the skill directory: `python3 scripts/curve_probe.py .16 1 .3 1 --duration 260 --steps 10`. It samples time-to-progress through correct x inversion. Compare several curves at identical duration and evaluate visible results on real UI; numeric samples alone do not determine taste. Does not implement physical springs or measure rendering speed.
