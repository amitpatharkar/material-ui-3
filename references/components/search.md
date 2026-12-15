# Search

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Search: overview
- Lets people move through a product by query. The search bar has a leading search icon, hint text and optional trailing icons. Suggestions (keywords or phrases) appear while typing; suggestions and results show in a list below. A search app bar can be an emphasized, global entry point.
- Expressive update (February 2025):
  - "Search bar" and "search view" are now jointly called search.
  - Styles: contained (recommended) or divided. Gaps can group results.
  - The bar widens on focus (Compose).
- From M2: new color mappings and dynamic color; lower elevation with no shadow; formerly "open search bar". M2 bars were square and elevated; M3 bars are rounded on a tonal surface.

## Search: specs
- Styles:
  - Contained (expressive): a persistent filled container separates the bar from suggestions; expressive motion; rounded shape.
  - Divided (baseline): a divider separates the bar from results; not recommended in Expressive.
- Layouts: full-screen or docked, in both styles.
- Token sets: "search bar" covers the unfocused bar; "search view" covers everything else.
- Anatomy: bar container, leading icon, supporting (hint) text, optional trailing icons or avatar, input text, results container (empty by default; fill it with the list component). Examples: avatar; one or two trailing icon buttons; icon plus avatar.
- Colors:
  - Full-screen: surface container low view; on surface variant icons and hint; surface container high bar; on surface input text.
  - Docked: surface container high for both the view and the bar; the rest is the same.
- States: enabled, hovered, focused, pressed (ripple), for the bar and for result items.
- Unfocused bar measurements:
  - Width 360–720dp, height 56dp, label start-aligned.
  - Side margins 24dp unfocused, 12dp focused (the bar expands on focus in Expressive).
  - 4dp between icon tap targets and the label; avatar 30dp.
- Focused, contained style:
  - Full-screen fills the window. Docked is 360–720dp wide and 240dp to two-thirds of the screen tall.
  - Bar is 56dp tall with 16dp leading and trailing padding and 4dp icon-to-label gaps.

## Search: guidelines
- For products with many items (files, messages). The entry point must be easy to find:
  - Search bar: searches one view (for example, "Search your messages"), placed under a title.
  - Search app bar: persistent and global, when search is the primary function.
  - Search icon button: when search is secondary.
- Focused search opens from the entry point:
  - It may show suggestions before typing, results while typing, or results only after a query.
  - Elements keep their own states.
  - When search is primary it can be a standalone destination reached from the navigation bar.
- Suggestions and results use the list component. Add context with leading icons, category labels (Recent, Contacts), avatars and filter chips; use gaps to group them.
- Placement: usually at the top of the content.
- Focused layouts: docked (a list under the bar with a scrim over content) or full-screen.
- Container:
  - Contained style keeps the same shape focused and unfocused; margins are 24dp unfocused and 12dp focused. Corners stay rounded.
  - Divided style uses a divider.
  - Color is surface container high. Don't place it on a surface container background (it blends in); keep container roles more than one step apart.
- Leading slot: a navigation icon button (menu or back) or a non-functional search icon.
- Trailing slot: one or two icons at most (voice search, location or profile, overflow, decorative search icon). An avatar can pair with at most one other icon. Focused search may show a clear button.
- Hint text: a short description of what can be searched ("Search replies"). Input text replaces it.
- Adaptive:
  - The bar stays in its pane near the searchable content and scales in width; inner elements anchor to the edges.
  - Focused layout is full-screen on compact (the default) and docked on medium and expanded, switching automatically.
- Behavior:
  - The back icon releases focus, dismisses suggestions and restores the bar.
  - On scroll the bar either scrolls away and returns on scroll up, or stays fixed.
  - Run a search with Enter or by choosing a suggestion. Results scroll under the bar. Show a clear status that results are shown (search icon, or a "Results"/"Quick results" label). After the query, input text stays visible but unfocused.
  - Android predictive back: the surface detaches from the edge and shrinks toward the gesture, previewing the previous screen.

## Search: accessibility
- Assistive tech must be able to reach and focus the bar, hear the hint or label, type and submit, use suggestions and results, and clear input.
- Screen readers must announce when suggestions or results appear.
- Initial focus goes to the first interactive element (leading icon button), or the text field if there's no leading icon.
- Keys: Tab / Shift+Tab move between elements; Space/Enter activates the field; arrows move through results.
- Labels:
  - The accessibility label matches the hint text. The role is Text field on Android and Search field on iOS.
  - Icon buttons follow icon-button labeling.
  - Results are lists, so follow list accessibility.
