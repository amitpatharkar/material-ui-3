# Spacing

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview
- Spacing tokens apply to margins, padding and gaps of components, elements and layouts, and adapt by context (mobile vs desktop, density). Built on an 8dp base: space100 = 8dp. Available in Jetpack Compose (not yet MDC-Android or web).
- Spacing is expressed along the flow (horizontal, vertical) or relative to an element (leading, trailing, top, bottom, gap). Leading and trailing swap in RTL.
- Material defines only the most recommended steps; extend as needed.
- In components: vertical padding, vertical gap, horizontal padding, horizontal gap. In page layouts: margins, top padding, horizontal padding, spacers between panes, vertical gaps (panes, spacers and margins structure the page; padding and gaps organize content inside panes).
- Three kinds:
  - Padding: inside an element, between its edge and content.
  - Gap: between elements in a grid or container. Simple components use one horizontal and one vertical gap; complex ones name gaps by neighbors, such as an icon-to-label gap.
  - Margin: outside an element. Rarely used in components; prefer padding and gaps on the parent container over margins on children (non-uniform, more tokens).
- Example: search bar with 8dp vertical padding, 8dp horizontal gaps, 24dp horizontal margins that shrink to 12dp when focused.

## Applying spacing
- A simple linear scale; spacing logic lives in each component (unlike color, which switches globally). Component padding tokens → system tokens → values. Some components are pre-mapped (work in progress); use system tokens in custom components instead of hardcoded values, adding tokens if needed.
- Keep spacing unchanged when text scales to 200%.
- Customization approaches:
  - Remap a component's spacing globally (for example, button top padding from space125 to space200 for taller buttons).
  - Add system units following the multiplier pattern (space225 = 18dp), or tokenize recurring product patterns (for example, a shared "surface content horizontal padding" for cards and sheets).
  - Adaptive layout: map to different system tokens per device type. Density: different vertical padding per density setting.

## Spacing tokens (Jetpack Compose only)
- System spacing tokens form a linear recommended range; base md.sys.measurement.space100 = 8dp, main units are multiples of 8. Nested (non-multiple) units such as 2, 4, 6 and 10dp are defined only where common layouts or components use them. (The token value table wasn't captured as text.)
- Component spacing attributes map to system tokens; adaptive or density logic is applied at the component attribute.
- New attribute naming uses padding, margin and gap plus position words (horizontal, vertical, leading, trailing, top, bottom), for example "Medium button: leading padding". The older naming used "space" for everything (leading-space, between-space).
