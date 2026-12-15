# Loading Indicator

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Loading indicator (new May 2025; Compose and MDC-Android Expressive)
- Overview: replaces most indeterminate circular progress indicators. It always represents a real process (never decoration), is used for pull-to-refresh, and is never converted into a determinate indicator. Attention comes from motion. Can be contained or uncontained and can scale.
- Specs:
  - Parts: active indicator and optional container.
  - Colors: the default uses primary; the contained version uses an on primary container indicator on a primary container circle.
  - Default size 48dp, with the shape area 38dp to leave margin.
- Guidelines:
  - For short, indeterminate waits (200ms–5s) or when duration doesn't matter. Use the same wait-time table as progress indicators: nothing under 200ms, loading indicator for 200ms–5s, progress indicator over 5s.
  - If a process can become determinate, use indeterminate → determinate progress indicators instead; never switch a loading indicator into a progress indicator.
  - The active indicator loops a morph through seven Material shapes.
  - Show the circular container (switching the indicator to on primary container) when placed over content, and always for pull-to-refresh; not needed directly on a surface.
  - Placement: centered in the loading page or container; in empty space where more content will appear (not over existing content); inside buttons for actions lasting a few seconds (validating, checking updates).
  - Size: default 48dp, flexible 24–240dp, keeping the container-to-indicator ratio. Scale up in larger panes and windows to stay proportional, with very large sizes only on large and extra-large windows.
  - Pull-to-refresh (Compose only): an Android pattern at the top of lists, grids and card collections with frequently updating content. The indicator appears over or beside content.
    - The gesture must pass a threshold to refresh; reversing past the threshold cancels.
    - The indicator stays visible until new content shows or the person leaves; never scroll it off screen (that hides status and wrongly ties it to one item).
- Accessibility:
  - Reachable and understandable. The indicator (not the container) needs ≥ 3:1 against the background, including inside buttons.
  - Pull-to-refresh needs a single-pointer alternative, such as a refresh button in a menu, the app bar, or beside the content.
  - Role: progress bar. Label the purpose (for example, "loading news article", "refreshing page").
