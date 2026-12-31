# Visual system and art direction

## Product-specific art direction
Start with user task, environment, content density, existing brand and visual assets. Select a material vocabulary, not a trendy aesthetic at random.
- Developer/audio/AI desktop workbench: instrument-like precision, stable command bar, contextual side inspector, focal work area, status feedback with real values, restrained neutral surfaces, one deliberate accent. Use a waveform or meaningful file visualization when data exists; no generic dashboard skeleton. FastTranscriber-like tools benefit from progress, duration and throughput counters tied to real jobs, pause/cancel, stable file list, keyboard controls and low idle GPU consumption.
- Voice/assistant app: clear listening/processing/review/confirmation states, a calm focal control, visible permissions, real cancel and recovery; never equate visual animation to microphone activity unless measured. Use state-colored halo sparingly, or waveform when audio is present.
- Research/analytics: emphasize comparable values, tables and charts, consistent scales, provenance and clear empty states. Metric digits can animate on meaningful changes, not every frame.
- Portfolio/launch: purposeful imagery/product screenshots, editorial type, asymmetrical crops, generous negative space, one cinematic visual anchor and clear CTA. Use subtle entrance once only; navigation and reading remain instantaneous.
- Commerce/forms: predictable navigation, product photos, explicit validation, stable checkout layout. Animate confirmation, not keystrokes.
- Enterprise/mobile: density and ergonomics above spectacle, adapted hierarchy rather than shrinking desktop.

## Composition
- Plan the screen as zones: navigation, work/context, primary content, contextual controls, status. Not every zone needs a box. Use whitespace, alignment, type contrast and subtle lines to make structure obvious.
- Make main action clear without badges or narration. In a dense screen, reserve stronger accent and large type for true priorities. Use meaningful section headings only. Avoid hero-style layouts inside utilities.
- Favor an intentional grid, e.g. 4/8px spacing increments, but use optical corrections. Align numeric baselines, visual centers and icon strokes. Avoid uniform cards with icon/title/pill in every cell unless the content genuinely demands a grid.
- Prefer stable dimensions for controls and changing text. Use min-width for variable labels, tabular numerals, truncation only with access to full value. RTL: use logical properties, respect text direction, don't split Persian/Arabic shaping into individual isolated characters.
- Mobile: use content-driven breakpoints, safe area padding, minimum useful target size (prefer 44px for touch), responsive tables/card alternatives, horizontal scrolling only when intentional; test 320–390px and actual target devices.

## Typography, color and imagery
- Choose one legible UI typeface with appropriate script coverage and optional complementary editorial/mono face only if it supports the product. Use meaningful weights, optical tracking, comfortable line length and line height. Use mono for code/IDs, not body prose.
- Define semantic background, surface, raised, text, muted, border, accent, on-accent, danger, success and focus tokens for the actual theme. Check contrast against real backgrounds incl. translucent surfaces. Avoid fading text below readable contrast. Use color plus text/icon for state, not color alone.
- Make light and dark surfaces distinct by luminance and edge detail, not by adding huge glows. For dark mode use controlled near-black neutrals rather than black-on-black everywhere; for light mode avoid washed-out gray labels.
- Use a real product screenshot, image generation or properly licensed photography where it adds meaning. Don't fetch a proprietary application's art to recreate it. Don't insert stock images just to fill space. Optimize sizing, responsive source, alt and loading.
- Use consistent existing icon family or Lucide. Label icon-only controls accessibly; choose icon size/stroke based on adjacent text and align optical center. Do not mix emoji and thin vector icon styles in utility UI without a reason.

## Materials, glass and depth
- Build hierarchy with subtle elevation, restrained rim highlight, translucent tint and local shadow. Use solid fallback and maintain text contrast when background changes.
- Liquid glass is a lens effect, not simple glassmorphism: edge-localized distortion of content behind it, restrained spectral separation, subtle specular light, readable clear foreground, velocity-linked elasticity only when useful. Small floating toolbar or selected navigation is a better candidate than an entire dashboard.
- Avoid blur over moving charts/waveforms; it can multiply repaint/composite costs. A single accent material can make a screen distinctive, not a dozen glass panels.
- CSS fallback: tinted solid/alpha fill + border + shadow; optional backdrop-filter only within feature support and performance budget. Forced colors should preserve boundaries and labels.
- Avoid literal copies of Apple/Linear/Raycast interfaces; derive material principles and use original composition and branding.

## Anti-template review
Remove unnecessary eyebrow text, fake version pills, decorative ordinal numbers, oversized gradient headlines, repeated glass cards, neon outline on all buttons, random gradient blobs, centered symmetrical SaaS hero with no product story, purple/blue by default, tiny unreadable secondary text, purposeless bento grids, stock illustrations disconnected from task, unclickable widget controls, and animations that replay every visit. Do not ban these as visual primitives; require a content/brand reason. A design can be minimal without being raw: use precision in alignment, type rhythm, borders, interaction, selection states and blank space.

Evaluate original composition at full screen and thumbnail; verify hierarchy survives without animations. Inspect light/dark, responsive, RTL if applicable, long labels, empty and populated data. Do not claim originality based only on a different palette.
