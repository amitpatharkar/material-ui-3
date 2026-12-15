# Color

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Color system: overview
- Includes: accessible color relationships, 26+ color roles mapped to components, built-in dark theme, a static baseline scheme, and dynamic color (user-generated and content-based). Semantic colors can be excluded from dynamic changes.
- Dynamic color gives a personalized UI, accessible contrast, user-controlled contrast and an automatic dark theme.
- Changelog:
  - May 2025: three tokenized contrast levels (standard, medium, high).
  - Aug 2024: the light theme's on-primary-container, on-secondary-container, on-tertiary-container and on-error-container became more colorful (affects badges, buttons, FABs, icon buttons, segmented buttons, chips, lists, menus, navigation, switches, toolbars).
  - Oct 2023: guidance reorganized.
  - Feb 2023: tone-based surface roles replaced elevation-based surfaces (+1…+5); light surface moved from tone 99 to 98; neutral chroma rose from 4 to 6; dark surfaces became slightly darker; fixed accent colors (identical in light and dark) were added for primary, secondary and tertiary.

## How the system works
- Paint-by-number analogy: each UI element gets a role (a number), and each role gets a color. Static schemes hand-pick a color per role; dynamic color derives all of them from one source (the wallpaper or in-app imagery) and updates when the source changes. Customize by setting the source, adding static or harmonized colors, or reassigning roles.
- Terms: color role (semantic names such as primary, on primary, primary container, with matching tokens); dynamic color; static color (doesn't change with the source; hand-picked or from Theme Builder); baseline static color (the default Material scheme).
- Pipeline:
  1. Source color, from one of three places: wallpaper via quantization (user-generated), in-app content such as album art, logos or video previews (content-based), or hand-picked (the baseline uses a hand-picked source).
  2. Algorithm (Material Color Utilities, MCU): the user-generated algorithm maps tones according to system and user preferences; the content-based algorithm adjusts tones to resemble the image while keeping contrast; custom colors stay close to inputs such as brand or semantic colors.
  3. Five key colors from hue/chroma changes: primary, secondary, tertiary, neutral, neutral variant.
  4. Tonal palettes: tones 0–100 in steps of 10, plus 95, 98 and 99 (some palettes have more); lower numbers are darker.
  5. Tones assigned to the 26 roles for both light and dark (for example, primary = primary40 and on primary = primary100 in light; primary roles come from the primary palette, surfaces from neutral).
  6. Roles are already mapped to UI elements, so the UI recolors automatically.
- Contrast levels: standard (default; mixed contrast reduces cognitive load), medium (at least 3:1, for people who need more contrast but get discomfort such as halation at higher levels), high (7:1 on essential elements, for example card content but not the card container). They apply to both light and dark themes. Custom components support them by using proper role pairs (for example, primary container with on primary container) through tokens.
- Accessible pairing: tones run from 0 (black) to 100 (white); the algorithm pairs distant tones (for example, tone 50 container with tone 98 label ≈ 3:1; tone 30 with 98 ≈ 7:1). Physical and rendering limits mean some hue/tone combinations can't reach high chroma (no truly bright light blues or reds), so chroma varies across a palette.
- HCT: hue 0–360 (circular); chroma from 0 (gray) upward, topping out around 120 depending on hue and tone; tone 0–100, which determines contrast. HCT allows changing hue and chroma without changing tone. Don't treat HSL lightness as equivalent to HCT tone (equal perceived brightness gives equal tone, not equal HSL lightness).

## Color roles
- Roles connect UI elements to colors; they map to components and are used with both the baseline and dynamic schemes. Custom components must be mapped to them too. Role pairs guarantee at least 3:1 contrast. Roles are tokenized.
- Vocabulary:
  - Surface: backgrounds and large, low-emphasis areas.
  - Primary, secondary, tertiary: accents for emphasis.
  - Container: fills for foreground elements such as buttons; never for text or icons.
  - On-X: text and icons placed on X.
  - Variant: a lower-emphasis alternative (for example, outline variant).
- Only use intended pairings and layering, otherwise contrast breaks when contrast levels change (for example, primary with on primary, and secondary container with on secondary container, stay legible; primary on primary container, or on surface on secondary container, do not).
- Accents by importance:
  - Primary: most important elements (FAB, high-emphasis buttons, active states). Roles: primary (fills, text, icons on surface), on primary, primary container (standout fill such as a FAB), on primary container.
  - Secondary: less prominent, no urgency (filter chips, selected navigation icon, dismissive or tonal buttons). Roles: secondary, on secondary, secondary container (recessive fills such as tonal buttons), on secondary container.
  - Tertiary: contrasting accents for small elements needing special attention (badges, input fields), at the designer's discretion. Roles: tertiary, on tertiary, tertiary container, on tertiary container.
- Error: error, on error, error container, on error container. Static by default even in dynamic schemes, but still adapts to light and dark.
- Surface roles:
  - Surface (default background), on surface (text and icons on any surface or container), on surface variant (lower-emphasis text and icons).
  - Five containers by emphasis: surface container lowest, low, (default), high, highest — useful for hierarchy and nesting on large screens.
  - Common pairing: surface for the body and surface container for the navigation area, kept the same across breakpoints; other container levels may be added consistently on larger screens.
  - Neutral components (navigation bars, menus, dialogs) default to specific container levels; makers can remap them.
- Inverse roles create contrast against the surrounding UI: inverse surface, inverse on surface, inverse primary (for example, a snackbar's background, text and action button).
- Outline: outline for important boundaries (text field borders); outline variant for decorative lines (dividers) and multi-element components (cards). Don't use outline for dividers or cards. Don't use outline variant to define a target's boundary or hierarchy (use outline or another color with 3:1 against surface), unless the target contains elements that already provide 4.5:1 contrast (chips and buttons with text and icons).
- Add-on roles (most products don't need them; if unsure, skip):
  - Fixed accents: primary fixed, secondary fixed, tertiary fixed keep the same tone in light and dark (unlike containers); "fixed dim" versions are stronger. Examples: FAB container in primary fixed, icon button container in primary fixed dim. They risk contrast problems, so avoid them where contrast is required. On-fixed colors are for text and icons on fixed fills, and on-fixed variant for lower emphasis.
  - Surface bright and surface dim keep their relative brightness in both themes (bright stays brightest, dim stays dimmest), whereas the default surface inverts. Examples: a navigation rail on surface dim, a chat window on surface bright.

## Choosing a scheme
- A scheme covers all colors, roles and relationships for light and dark. There are two kinds: static and dynamic.
- Static: colors never change with the user or content. The baseline is the default static scheme.
  - You get accessible colors, a ready scheme, colors that won't break an M2 app, and an easy later switch to dynamic.
  - You don't get personalization or user-controlled contrast.
  - Choose static if you're not ready for dynamic, are migrating from M2, build enterprise products that gain nothing from personalization or contrast settings, or build for iOS.
- Dynamic: an accessible scheme is generated automatically from a source. Design first with the baseline to get role mapping right, then preview many sources in Material Theme Builder. Role mappings stay constant while the colors change.
  - You get personalization (wallpaper or content), advanced options such as chroma fidelity, and user-controlled contrast.
  - You lose identical colors across devices.
  - Choose dynamic for showcasing personalization, wallpaper/content-driven color, or contrast settings. Static colors can be mixed in later.

## Static: baseline
- The default static scheme, with accessible pairings and light and dark variants. Get the values from Material Theme Builder or the baseline tokens. (The site's token value table didn't render as text, so no hex values were captured.)
- New Figma file: enable the M3 Design Kit; build from its components; for custom elements, choose a color style, search "M3" and pick the matching baseline role.
- Existing file: run Material Theme Builder, enable "Generate State Layers" in settings, choose the Baseline theme, select frames and press Swap; then replace any non-M3 colors (hex values or other styles) with the nearest baseline role.

## Static: custom brand scheme
- The team hand-picks colors to match the brand, which takes more effort to create and maintain. Users get an accessible static UI that looks like the brand.
- In Theme Builder:
  1. Enable "New theme color diagram" and "Generate State Layers".
  2. Add a new theme (its short name becomes the Figma style prefix).
  3. Choose Custom, then Primary, and enter the brand hex value; this generates a full scheme.
  4. Optionally set custom sources for secondary, tertiary, error, neutral and neutral variant.
- Use in Figma: paste the color diagram to get local styles; assign brand roles to custom elements; Swap Design Kit components to the theme; replace leftover non-theme colors with the nearest role.
- Export to Jetpack Compose, Android Views, Flutter, Web or JSON.

## Dynamic: choosing a source
- User-generated (wallpaper): well-tested personalization showcasing the newest Material features.
- Content-based (album or book art and similar): for content-centric products, especially media players, when the team can do some advanced customization. Apply it to contained elements next to the source image (the image isn't always visible).
- Multiple sources: when several of these criteria apply (for example, a photo-based scheme for one area and wallpaper for the rest); needs advanced customization.

## Dynamic: user-generated source
- An Android wallpaper is analyzed, one source color chosen, and tones assigned to roles; apps and system UI match the wallpaper.
- Design with roles, not hex values. Create a Theme Builder theme (as above) and Swap components. To preview, choose Dynamic in Theme Builder, add an image or shuffle a random source, Swap, and repeat with many colors.

## Dynamic: content-based source
- The source is in-app content (thumbnails, logos, video previews), quantized to a single color. The product, and possibly system UI, takes on colors from on-screen imagery, which feels "smart".
- Use it where it strengthens identity and personalization (album art in music apps; per-publication color in news to tell brands apart), limited to set areas or screens. Use Theme Builder's roles and confirm the intended scheme variant when generating from images. Android: MDC content-based dynamic color.

## Advanced customization: overview
- Apply: combine schemes in one app; map or remap roles on components or custom components.
- Define: static colors added to a dynamic scheme (formerly "custom colors", good for semantic colors); custom color roles beyond the 26+.
- Adjust: your own baseline, your own dynamic algorithm rules, color fidelity (scheme follows inputs more closely).

## Apply colors
- Combining schemes, for example a smart-home screen with a teal album-art scheme on media controls and the red wallpaper scheme elsewhere:
  - Start from a baseline or user-generated foundation, then map content-based roles onto contained areas.
  - Use it to add hierarchy, to associate repeated items (each card colored from its own image), or for full-screen immersive moments (media controls, purchase flows).
  - Keep the source content visible wherever its color is used.
  - At most two schemes from different source types per screen.
  - Never replace semantic colors (red errors, green positive actions) with content color.
- Remapping roles on components (for function such as contrast, or for style): in Figma, swap each color for the closest role (for example, background → surface, text → on surface).
  - Only on-X pairs are guaranteed to meet contrast (4.5:1 small text, 3:1 large); other pairs may fail.
  - Test across light/dark and varied hues (red, yellow, green, blue).
  - Always use roles, never static or tonal-palette values, which break theming, contrast control and dark mode; if roles fall short, define or adjust colors instead.

## Define new colors
- Static colors (formerly "custom colors") stay fixed while the rest of the scheme changes; good for brand or semantic meaning (for example, a green "success").
  - Material returns four roles from one reference color (main, on-main, container, on-container) that follow the accent conventions and work with dynamic color and contrast control.
  - Toggle color fidelity if results look off.
  - Error red already exists, so there's no need to define your own.
  - In dynamic schemes, optionally harmonize static colors toward primary (slight warm/cool shift that keeps the hue family). Don't harmonize colors tied to literal sources such as brand colors or real-world signage.
- Custom color roles: only when standard and static colors can't do the job.
  - Define per role: a source palette (primary, secondary, tertiary, neutral, neutral variant, error) and reference tones for light and dark (for example, primary70/80/90).
  - Define the pairings (foreground/background, tone deltas) and verify contrast minimums.
  - Implement through a custom dynamic color object using Material Color Utilities (MCU), so the role responds to theme and contrast level. Example: a "primary graphic" role at tone 50 giving 3:1 against primary container.

## Adjust existing colors
- Custom baseline: input primary, secondary, tertiary, neutral and neutral variant (for example, from a logo) in Theme Builder to get the full role set.
  - Convention: primary and tertiary are the most prominent (tertiary shifts hue to complement primary); secondary, neutral variant and neutral share primary's hue with progressively lower chroma. Put inputs in the matching category.
  - Toggle fidelity as needed.
- Custom dynamic scheme: supply your own hue and chroma rules per group (for example, more vibrant than default while still following the wallpaper), define a scheme variant, and generate it with MCU. Only when other options fail.
- Color fidelity: adjusts role tones to match the input color more closely (for example, keeping a light color vibrant, or a dark purple faithful) without breaking contrast. In Theme Builder it's the "match color" toggle, on by default for custom baselines and static colors; in code it's a per-role boolean. Still use correct on-X pairings.
- Harmonization: shifts static colors' hues toward primary for visual harmony (for example, static blue and orange nudged toward a green primary), capped so semantic meaning survives (red can get warmer or cooler but never looks purple or orange). Toggle per static color in Theme Builder; in code use MCU's blend function. Results vary with primary, so test many schemes; never harmonize brand colors.

## Resources
- Material Theme Builder (Figma plugin): emulates dynamic extraction, builds tonal schemes, checks contrast, exports tokens. Codelabs: visualizing dynamic color, designing with accessible colors, customizing Material color, building an M3 scheme.
