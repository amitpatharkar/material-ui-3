# Typography

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview
- 30 type styles: 15 baseline plus 15 emphasized. Variable fonts allow richer editorial expression. Tokens define font, line height, size, tracking and weight.
- Availability: Design Kit, Google Fonts; Flutter, Compose (including Expressive), MDC-Android (including Expressive), Web (Expressive not yet available).
- Updates:
  - Aug 2026: line height can adapt automatically to language script-height category (small, medium, large, extra large), and components can size accordingly (for example, display large).
  - May 2025: emphasized styles for highlighted moments. Roboto Flex can express a range of moods on its own but isn't yet part of the type scale.
  - Tokens make styles configurable and adaptable to device and settings (including bold text). Type roles describe sizes (small, medium, large).
  - Google Sans Flex has six variable axes (see the Google Design article on making it).
  - Earlier: guidance for the Roboto Flex, Roboto Serif and Roboto Mono axes (grade, width, weight, slant, optical size); five roles: display, headline, title, body, label.

## Fonts
- Components use static Roboto by default (Android's default; more than 3,300 glyphs covering hundreds of languages).
- Roboto Flex: variable, with extended weights and widths and size-specific designs; more than 900 glyphs (Latin, Greek, Cyrillic); standalone (not in the type scale).
- Roboto Serif: variable, comfortable reading, usable in interfaces.
- Roboto Mono: monospaced, for code and aligned numbers (easy to scan vertically).
- Noto Sans: global collection for more than 150 scripts, compatible with Roboto, used as a fallback.
- Axes:
  - Roboto Flex: slant, width, weight, grade, optical size, plus advanced axes XOPQ (thick stroke), YOPQ (thin stroke), XTRA (counter width), YTUC (uppercase height), YTLC (lowercase height), YTAS (ascender), YTDE (descender), YTFI (figure height).
  - Roboto Mono: weight, italic. Noto Sans: width, weight, italic.
- Fallback order for Roboto Flex products: Roboto Flex → Roboto → Noto Sans (keeps the style consistent; confirm support with engineering).

## Type scale and tokens
- One scale with two sets, baseline and emphasized, each running from display large to label small (15 styles each). No product needs every style; pick the ones that fit. (The per-style size, line-height and tracking values are in an embedded token module that couldn't be read as text, so get exact values from the Design Kit, Theme Builder or the platform token libraries.)
- Each style has a composite token; each property (font, line height, size, tracking, weight) also has its own token.
- Emphasized styles have higher weight plus small tweaks. Use them for selection, actions, headlines and editorial moments, alongside baseline. Good fits: badges, buttons for primary actions, extended FAB, selected list items, selected menu items, unread messages. Components don't use them by default; swap md.sys.typescale.display-large for md.sys.typescale.emphasized.display-large (and so on).
  - Use them by weight (text already medium or bold) and/or by context (selected states, unread items, key interactions).
- Typefaces: a "brand" typeface for large styles (display, headline; expressive) and a "plain" typeface for small ones (body, label; readable). Both default to Roboto; replace them for brand expression (for example, Roboto Flex), especially on emphasized styles.
- Language script height (line heights adapt automatically): default to medium (most languages) and switch on detected language. Components with vertical padding adapt; fixed-height components are built for small and may not. Ignoring this causes overlap and broken UI.
  - Small (base): Cyrillic, Greek, Hebrew, Latin (except Vietnamese).
  - Medium (about 7% taller): Amharic, Arabic, Armenian, Bangla, Chinese, Gujarati, Hindi, Japanese, Kannada, Khmer, Korean, Lao, Malayalam, Odia, Punjabi, Sinhala, Tamil, Thai, Vietnamese and most others.
  - Large (about 30% taller): Burmese, Telugu.
  - Extra large (about 100% taller): Nastaliq.
  - Tokens are in the line-height folder; switch the context to view them.
- Customizing styles:
  - Change the brand and plain typeface tokens.
  - Tune line height and letter spacing, not size (size changes affect component rendering and reflow).
  - Do both sets, keeping emphasized consistently distinct.
  - Heavier fonts need more tracking; long ascenders and descenders need taller line heights; adjust variable axes as needed.
  - Customizing may stop you receiving Material token updates. Baseline and emphasized can use different typefaces.
- Customizing the scale: add, remove or resize styles (for example, a five-style reduced set). The default is a Major Second scale (ratio 1.125) anchored at 14 for body text; keep size steps clearly distinct.
- Units:
  - Font size: Android sp, web rem; rem = sp ÷ 16 (default root 16px). For example 10sp = 0.625rem, 12sp = 0.75rem, 24sp = 1.5rem, 60sp = 3.75rem.
  - Letter spacing: tracking in px ÷ font size gives em (Android) or rem (web). For example 0.2 ÷ 16 = 0.0125.

## Applying type
- Five roles (display, headline, title, body, label), each in large, medium and small, giving clear hierarchy across devices.
  - Display: the largest text, for short important text or numerals; best on large screens; expressive fonts (even handwritten or script) can work; set optical size if available.
  - Headline: short, high-emphasis text, especially on small screens (primary passages, dialogs); expressive fonts are fine with appropriate line height and tracking.
  - Title: medium emphasis, relatively short (secondary sections, app bars, category headers); be careful with expressive fonts.
  - Body: long passages; use readable text faces; no decorative fonts.
  - Label: small utilitarian text inside components and captions (buttons use label large; navigation labels, timecodes).
- Vertical typesetting:
  - Web and iOS: padding and bounding boxes. Box height = line height, with text centered by half-leading. Specify distances from fixed reference points such as container edges (automate with Sass or CSS). Measure box height, center with equal top/bottom padding, and space using box height plus padding.
  - Android (or platform-agnostic specs): baselines. Line height = baseline-to-baseline; spacing measured from a reference point to the baseline; centering specified as a reference rather than measured.
  - Design tools vary and must be reconciled with engineering.
- Readability: line height about 1.2× size for large styles (title, headline, display) and about 1.5× for body and label (too tight hurts flow; too loose breaks cohesion). Use tabular (monospaced) figures in tables and changing values such as clocks to avoid layout shift. Align symbols with text (see icons).
- Accessibility: text contrast 3:1 for large and 4.5:1 for small. The default text color is on surface (on surface variant is a good alternative). Links on surface use primary (tertiary for lower prominence) and must be underlined.

## Editorial treatments
- Showcase moments driven by type: custom, attention-grabbing sizes (very large display, blocky looks) that step outside functional layouts; in the expressive system they can combine with motion, shape and color for hero moments.
- Three uses:
  - Celebrating content: take over the screen for an action, memory or preference, and match the tone (narrow and thin feels calm; bold italic feels lively).
  - Voice of the user: let people personalize type or adapt text to their input, selectively.
  - Bespoke functionality: for example, type width and weight responding as light brightness rises.
- Guardrails: keep similar moments consistent (tokenize them); match emotional tone to the task; don't mix clashing treatments in one layout; don't imitate personalization theming; never use them for labels or purely informational text.
- Variable axes:
  - Weight: continuous range in variable fonts. Avoid very light weights for small body text (poor rendering on low-resolution screens); keep light weights for large display. Avoid heavy weights at small sizes.
  - Grade: fine thickness changes without altering width or line breaks (Roboto Flex offers −200 to +150). Use negative grade to counter text looking heavier in dark mode, and grade to change emphasis without reflow.
  - Width: Roboto Flex 25–150. Narrow fits more characters (good in labels); wide adds personality but avoid it in tight spaces such as top app bars.
  - Optical size: designs tuned per size (for example, Literata 7–72pt). Match optical size to actual size; don't use large optical sizes for small text.
