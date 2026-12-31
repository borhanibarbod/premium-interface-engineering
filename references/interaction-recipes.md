# Interaction recipes (original starter patterns)

These snippets demonstrate intent, not a ready-made dependency bundle. Adapt types/imports to installed stack, compile and test. Prefer native semantic elements, existing primitives, stable state and tokens.

## Layout continuity and panel resize (Motion React)
Use CSS grid/flex for final geometry; projection on related elements for motion. In a server-rendered app, isolate the interactive component as client. Use `layout="position"` where contents shouldn't stretch; layout on container when size matters. Example:
```tsx
import { LayoutGroup, MotionConfig, motion } from "motion/react";
import { useState, useId } from "react";
export function Workspace({ list, details }: {list: React.ReactNode; details: React.ReactNode}) {
  const [wide, setWide] = useState(false);
  const id = useId();
  const layout = {type:"spring", stiffness:350, damping:36, mass:1} as const;
  return <MotionConfig reducedMotion="user">
    <LayoutGroup id={id}>
      <button type="button" aria-controls={id} aria-pressed={wide}
        onClick={() => setWide(x => !x)}>Toggle inspector width</button>
      <div className="workspace-grid" data-wide={wide}>
        <motion.main layout="position" transition={{layout}}>{list}</motion.main>
        <motion.aside id={id} layout transition={{layout}}>{details}</motion.aside>
      </div>
    </LayoutGroup>
  </MotionConfig>;
}
```
Define .workspace-grid in CSS as display:grid; grid-template-columns:minmax(0,1fr) 16rem; its [data-wide="true"] variant uses minmax(0,1fr) minmax(16rem,36%). At the project content breakpoint (e.g. max-width:720px), set both variants to one minmax(0,1fr) column and adapt the width-only toggle or replace it with a real expand/collapse control. Use aria-expanded only when content actually expands/collapses; aria-pressed expresses this width toggle. Inspect clipping and text stretching; apply layout to child inner wrapper if distortion. Use native CSS resize for continuous drag if needed, then let layout animation act on final collapse/expand, not every mouse move.

## Selection indicators and presence
Keep real tab/segment semantics from existing primitive. Wrap selected background position with shared layoutId scoped by useId/LayoutGroup, pointer-events none, content above. For a menu/dialog maintain accessibility primitive's focus and mount lifecycle; don't replace with generic div.
```tsx
<AnimatePresence initial={false} mode="sync">
  {shown && <motion.div key="notice"
    initial={{opacity:0, y:6}} animate={{opacity:1, y:0}}
    exit={{opacity:0, y:4}}
    transition={{duration:0.16, ease:[0.16,1,0.3,1]}}>
    {message}
  </motion.div>}
</AnimatePresence>
```
Set reduced-motion y=0 or wrap MotionConfig. Keep persistent parent outside conditional. If mode="wait", one child at a time; don't use wait to block input.

## NumberFlow + actual progress ring
Use one value from backend; clamp display; reserve stable center, format fraction once.
```tsx
import NumberFlow from "@number-flow/react";
export function JobProgress({done,total}: {done:number;total:number}) {
  const known = Number.isFinite(total) && total > 0 && Number.isFinite(done);
  const percent = known ? Math.max(0,Math.min(100,100*done/total)) : 0;
  return <div role="progressbar" aria-label="Transcription progress"
    aria-valuemin={0} aria-valuemax={100} aria-valuenow={known ? percent : undefined}
    className="progress-dial">
    <svg viewBox="0 0 100 100" aria-hidden="true">
      <circle cx="50" cy="50" r="43" fill="none" stroke="var(--track)" strokeWidth="5"/>
      {known && <circle cx="50" cy="50" r="43" pathLength="100"
        fill="none" stroke="var(--accent)" strokeWidth="5" strokeLinecap="round"
        transform="rotate(-90 50 50)" strokeDasharray={100}
        strokeDashoffset={100-percent} className="progress-dial-fill"/>}
    </svg>
    <span className="progress-dial-number" aria-hidden="true">
      {known ? <NumberFlow value={Math.floor(percent)} suffix="%"
        format={{maximumFractionDigits:0}} spinTiming={{duration:240,easing:"cubic-bezier(.16,1,.3,1)"}} /> : "Working"}
    </span>
  </div>;
}
```
CSS: circular container position relative; svg block width 100%; center absolute inset:0 display:grid place-items:center font-variant-numeric:tabular-nums; fill transition stroke-dashoffset var(--motion-layout) var(--ease-enter); reduced-motion static. Avoid rounding to 100 before completion. If exact percentages needed format conservatively; test 0/9/10/99/100 and unknown totals, failed/canceled job. Keep accessible status and progressbar distinct; throttle frequent server messages and don't announce every tick.

## Drag and drop architecture
Modern dnd kit: DragDropProvider + useSortable({id,index}) from corresponding package; sensors handleRef, item ref; onDragEnd derive new list from operation and use library helper if documented. Legacy integration: DndContext + SortableContext items by stable id + useSortable; CSS.Transform.toString(transform); transition from hook; dedicated drag handle with attributes/listeners; KeyboardSensor sortableKeyboardCoordinates. Never paste code from different versions. Tests: move A before C, drag outside, Escape, drag while list scrolls, keyboard move, list empty, disabled item, server reorder failure. Use explicit move up/down actions. During drag use current index but stable ID, no data mutations on every pixel. Do not animate outer draggable transform via Motion; nested child press scale only.

## Async button, copy and status
State machine: idle → pending → success OR error → idle/retry. Use real result; no simulated timers to declare success. Use visual hold 800–1400ms just for confirmation (not business timing); cleanup on unmount and reset on new action. Prevent duplicate requests via ref/inflight guard or data mutation state. For disabled native button during pending consider focus behavior; keep aria-busy/disabled and visible label. Align spinner/check/clipboard icons in same fixed-size slot; avoid changing button width. Clipboard: use navigator.clipboard.writeText in secure context; reject on error; announce copied only after Promise resolves, provide selectable text fallback. Use aria-live polite for confirmation, persistent error text if operation fails. If a cancellation exists, render real cancel control.
```tsx
const [phase,setPhase] = useState<"idle"|"pending"|"success"|"error">("idle");
const inFlight = useRef(false);
async function run() {
  if (inFlight.current) return;
  inFlight.current = true; setPhase("pending");
  try { await action(); setPhase("success"); }
  catch { setPhase("error"); }
  finally { inFlight.current = false; }
}
```
Mount/unmount/abort handling depends on app; use actual cancellation or ignore stale response with request identity. Use Sonner only if toast suits transient global feedback, keep persistent failure in context.

## Switch
Use accessible existing switch (controlled checked/onCheckedChange) or native checkbox; label semantic. Visually translate thumb in one direction, 160–220ms spring/CSS, press feedback 90ms; icon crossfade but not shifting labels. RTL invert using logical geometry. Don't use role on arbitrary div without keyboard and labeling. Pending remote switch: optimistic only if rollback well-defined; otherwise show pending and lock repeated changes until response.

## Lens effect with progressive fallback
Use static original shell as default, `@supports(backdrop-filter: blur(1px))` to enable blur enhancement. Opt into LiquidGlass only for selected compatible surfaces, test real browser; `mode="standard"`, restrained displacement, no pointer-driven motion under reduced-motion/coarse pointer. Real content is foreground not filtered. If context looks noisy, replace refraction with static tint/shadow. Detect capability through observed behavior; CSS.supports alone cannot prove displacement quality. Avoid body-wide shader or overlay that steals clicks.

## Typography reveal and atmosphere
Static semantic heading first. For Latin short title with decorative reveal, preserve full accessible heading text, visually split decorative spans aria-hidden, use 16–30ms stagger across max ~20 units + 240–450ms enter. For Arabic/Persian, use whole words/lines without breaking shaping and test bidi; simple mask line reveal preferred. Do not hide heading before hydration. For ambient image, use original/licensed image, fixed scene crop, gentle 1.02–1.05 scale/translate with long animation only if needed; ensure performance, pause when hidden, no animation with reduced motion. For above-fold imagery don't lazy-load LCP. One distinct anchor, not a montage of effects.

## Toast, popover, drawer, route
- Toast: opacity + 6–12px from position, quick 160–220ms; stack offset consistent; pause timer on interaction if supported; persistent important error belongs inline. Do not steal focus.
- Popover: anchor-relative transform origin, small scale 0.97→1 and opacity; avoid moving far from anchor. Use real dialog/menu semantically.
- Drawer: meaningful travel from edge, fast initial response, no large bounce; preserve scroll and restore focus; backdrop unblocks as soon as dismissal state dictates. During drag track finger and settle with velocity. Use maintained accessible primitive.
- Route: if supported use native View Transition for shared visual continuity, ensure navigation proceeds if unsupported and no shared duplicate name. Do not animate navigation every click if it slows access; no fake page loaders.
