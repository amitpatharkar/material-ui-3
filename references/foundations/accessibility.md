# Accessibility

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview and principles
- Material treats accessibility as a default; requirements appear across component pages. Benefits people with low vision, blindness, hearing, cognitive, motor, and situational impairments; components ship with accessibility built in, which avoids costly redesigns later.
- Principles: honor individuals (defaults rarely fit everyone — offer customization as needs change over time); learn before, not after (research with people of varied abilities before solving; treat unexpected outcomes as learning); requirements as a starting point (WCAG minimums can spark broadly useful features, like dark mode or speech-to-text).

## Assistive technology
- Keyboards, D-pads, trackballs move focus linearly; screen readers (e.g., TalkBack) speak or braille visible text plus hidden labels and headings; switch input scans items one by one until selection (Switch Access on Android); also magnifiers, tracking input, voice input.
- Interactive targets extend beyond visible icon bounds.

## Designing: overview
- Three stages translate a visual UI into a linear, text-based experience mapped to code (structure, flow, elements), plus color and contrast.
- Accessibility markup belongs in design specs (e.g., annotate states like switch on/off with visible focus).
- Prefer native platform controls and semantic HTML; they get assistive-technology support automatically. Custom replacements for standard tasks (e.g., a non-standard dialog) need extra testing.

## Designing: structure
- Hierarchy: use several cues (color, shape, text, motion) to show importance; visual and touch feedback show what is available.
- Navigation: short task flows, easy-to-find, clearly labeled controls; manage keyboard and reading focus for frequent tasks.
- Reduce complexity: visible elements, sufficient contrast and size, clear importance hierarchy, glanceable key info. Put important actions at top or bottom (reachable via shortcuts); place peers together.
- Reading order: screen readers follow source (HTML/DOM) order, not CSS layout — designers and developers agree on order.
- Web landmarks (ARIA, 8 roles): navigation (may repeat — label each), search, main (one), banner (header, one), complementary (stand-alone aside), contentinfo (footer, one), region (labeled important blocks, can nest in main), form. Label repeated landmarks and all regions uniquely; don't repeat the role name in the label.
- Headings: based on content hierarchy, not visual size; don't skip levels; sequential H1–H6; one H1 for page title; headings should be meaningful (fix the UI title or add an assistive label).
- Targets: touch targets ≥ 48×48dp (~9mm physical; 7–10mm recommended), e.g., 24dp icon inside 48dp target; iOS recommends 44×44. Pointer targets ≥ 44×44dp. Separate targets by ≥ 8dp.

## Designing: flow
- Everything achievable by keyboard / assistive tech (Tab, arrows, common keys); order tab stops deliberately and reduce page complexity.
- Use default tab order (DOM order, generally left→right, top→bottom; components often predefine key traversal) unless a custom pattern needs otherwise.
- Steps: group use cases into primary/secondary journeys; define initial focus for each screen (e.g., the main search field) and within complex components; on dialog open, move focus into it (e.g., first field or key button) and return focus to the trigger on close; define atypical traversal.
- Keys: Tab between interactive elements (Shift+Tab reverses); arrows within components (menus, grids); Enter activates or submits. Group complex clusters into one tab stop navigated with arrows.
- Keyboard shortcuts: default to 2+ key combos; document all custom shortcuts (tutorial, list, help page); single-key shortcuts need a way to remap with a non-printable modifier (best), only fire when the relevant component is focused (good), or be switchable off (temporary fallback).

## Designing: elements (labels and roles)
- Need labels: interactive icons/buttons without (enough) visible text, interactive images, visual cues (progress, errors), meaningful icons (status) and images (diagrams, substantive photos, illustrations); generic link/button text ("Learn more", repeated "Save") needs extra context.
- No label needed: plain non-interactive text (read automatically), buttons with sufficient text.
- Labels describe content, purpose and behavior concisely — the task, not the look (e.g., describe searching by voice, not a microphone shape). Never include the role word (button, menu) — the role adds it, otherwise it's read twice.
- Mark decorative images/icons as hidden.
- Assign roles to every interactive element (ARIA roles on web; component types on native) — similar-looking elements may behave differently.

## Designing: color and contrast
- Contrast ratios range 1:1–21:1 (W3C). Small text ≥ 4.5:1; large text (≥ 14pt bold / 18pt regular) and graphics ≥ 3:1. Disabled states exempt.
- Clustered elements (groups of buttons) need ≥ 3:1 between container and background so each is distinguishable; standalone prominent elements (e.g., FAB) don't need it. When clustering, choose components that each reach 3:1.

## Writing: accessibility text
- Screen readers (TalkBack, VoiceOver, JAWS) read visible and alternative text.
- Put key image information in adjacent text and captions (captions help both sighted and screen reader users).
- Text embedded in images can't be read — repeat essential info in alt text.
- Alt text: short (≤ 125 characters), no "image of"; also shown if image fails; keywords help SEO.
- In informative illustrations, essential parts meet 3:1 (large) / 4.5:1 (small); decorative parts exempt.

## Writing: text resizing
- Support at least 200% text increase (OS setting or in-app).
- When scaling: text and line height scale by the multiplier; component padding and internal spacing stay at 1× (e.g., button keeps 8dp vertical and 24dp horizontal padding). Components without text (progress, checkbox, radio) don't resize.
- In-app scaling: offer multipliers (1.5×, 2×); size = default size × scale (14pt at 2× = 28pt).
- Large type helps reading, focus on one task, and avoiding overload.
- Prevent clipping, overlap, unresponsive text, unwanted truncation: grow containers (keep reflowed lines easy to follow); reflow layouts (stack side-by-side buttons); enable scrolling — vertical preferred, never both directions; for space-limited components (top app bar, navigation bar, navigation rail, fixed tabs) keep text at 1× and show enlarged text in a touch-and-hold tooltip.

## Writing: text truncation
- Content, meaning and function must survive bigger text, spacing, translation and zoom (some exceptions for non-Latin scripts).
- Options: wrap text (expanding container) when critical or space allows — if still too long, offer a way to see more; flexible containers that grow in height/width (don't impose text limits narrower than available space); ellipsis only if full text is reachable via tooltip/hover or link (a link inside the truncated text that reveals it, e.g., card opens expanded view) — ellipsis with no way to read the rest is inaccessible; this option can still be harder for some people.

## Building for all
- User needs: work with communities, organizations, experts, researchers to include overlooked perspectives. Consider dimensions (evolving list): age, culture, disability, education/literacy, ethnicity, gender, geography, physical attributes, race, religion, sexual orientation, socioeconomic status, tech proficiency — in research, testing, and marketing.
- Co-design: involve the people who use the product in creating it, continuously and early; validate assumptions with a broad range of people. Questions: who else benefits and what they need; how overlooked communities stay in testing; how feedback shapes priorities, features, messaging; risks of exclusion and how to address; for ML/AI, how to mitigate bias.
