# Progress Indicators

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Progress indicators: overview and specs
- Variants: linear and circular. Use the same configuration for every instance of a given process (for example, all loading). They draw attention through motion. An optional wave on the active track adds expressiveness.
- History:
  - Aug 2024 (Expressive): configurable track thickness and a wavy shape.
  - Dec 2023 (non-text contrast update): end stop indicator, higher track/indicator contrast, new motion, rounded corners.
  - Added to M3 in July 2022 with dynamic color (M2 was boxier and neutral).
- Configurations: determinate (default) or indeterminate; track thickness fixed 4dp or configurable (Expressive); shape flat (default) or wavy (Expressive).
- Parts: active indicator, track, stop indicator. Colors: primary active indicator and stop; secondary container track.
- The wave shape is defined by amplitude (center of rest to center of peak) and wavelength (peak to peak); height is the overall container height. Thicker sample sizes are offered as starting points. A linear indicator is inset 4dp from the screen edge.
- The separate circular and linear baseline token sets are deprecated.

## Progress indicators: guidelines
- Use them for the status of ongoing processes (app load, form submit, saving). For a group of items, use one indicator for the group, not one per item.
- Choose by expected wait:
  - Under 200ms: no indicator.
  - 200ms–5s: loading indicator.
  - Over 5s: progress indicator.
  - For very long waits, let people leave the page while it finishes.
- Variants:
  - Linear: best along a container edge.
  - Circular: best centered in an element.
  - A given process uses the same variant everywhere in the product.
- Determinate (known progress, which must be accurate) vs indeterminate (unknown wait). Switch from indeterminate to determinate once progress becomes known.
- Active indicator:
  - Linear fills from leading to trailing; circular runs clockwise from the top. Indeterminate ones grow and shrink along the track.
  - At low percentages it appears as a dot to show progress has begun.
  - Shape is flat or wavy. Wavy suits expressive products and makes long waits feel less static; it adds container height and is hard to see at tiny sizes.
- Stop indicator: a 4dp dot at the end of linear determinate indicators only. Required when the track has under 3:1 contrast with its container or the surface behind it.
- Placement:
  - Linear: along the loading container's edge (the animating edge if the container changes shape), or mid-container. Top of the page = whole page loading; attached to a card = that card loading.
  - Circular: centered on the loading element or page. For "load more", place it in the empty space where new items will appear, not over existing content (or use a loading indicator for short waits).
  - In buttons: a circular indicator for short indeterminate actions (under 5s). Use the flat shape in small buttons; color it like the button's label or icon, with no track, for 3:1. Don't put indicators on every button in a list.
- Responsive:
  - RTL: mirror linear indicators; circular ones stay as they are.
  - Circular size 24–240dp (very large only on large and extra-large windows), with the wave scaling proportionally.
  - Linear spans its element's width (not in elements narrower than 40dp), with at least 4dp padding at each end (adjustable).

## Progress indicators: accessibility
- People must be able to reach the indicator and understand what's progressing.
- The active indicator and stop indicator need ≥ 3:1 against backgrounds; inside components (buttons), match the label or icon color and drop the track.
- Remove a linear indicator's end stop only when everything around it has ≥ 3:1 (the end of the track must be identifiable).
- Role: progress bar. Labels name the process and the affected content (for example, "loading news article", "refreshing page", or episodes loading).
