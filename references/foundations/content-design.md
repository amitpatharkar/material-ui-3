# Content design and UX writing

_Source: m3.material.io, summarized in own words. Token tables on the site live in embedded modules and were not captured; values below are only those stated in page text._

## Overview
- UI text should be understandable by anyone; follow AP (Associated Press) style unless Material says otherwise. Recent update covers first-person pronouns.

## Alt text
- Off-screen text read by screen readers; also shown when an image fails. Never leave auto-generated file names as alt text.
- Decorative test: if removing the image loses no information, it's decorative → empty alt (alt="" in HTML) to hide it.
- Describe meaning and context, not every detail (in shopping, the product, not the background). SEO is secondary to usability.
- Keep it short: recommended ≤ 140 characters (some readers cut long text). Don't start with "image of" (readers already announce image).
- Use adjacent text (body, captions, headlines) for context and consistent wording; don't repeat the caption; the same image gets different alt text in different contexts; alt text should agree with and reinforce the caption.
- Captions should help both sighted and screen-reader users; supplement rather than duplicate the image.
- Name the image type only when useful: chart, infographic, map, graph, screenshot, headshot, diagram.
- Charts: state purpose and key takeaway rather than listing values; formula: summary of the data type + why the chart is shown; link to source data when available. Editorial charts → main takeaway with supporting metrics (reuse body text). Analysis charts → describe structure and point to deeper exploration; don't impose one summary. Prefer interactive charts (tooltips per data point) for complex visualizations.
- Motion/GIF: informative motion needs alt text summarizing the action like a title; long-form video uses audio description instead of alt text.

## Global writing (overview)
- Write inclusively for many cultures and for localization — easier to read, understand and translate; useful even without translation.

## Global writing: word choice
- Prefer universal examples over local ones (holidays, places, companies); when a local reference is needed, explain it in the translator message description — especially locations, personal names, currencies, temperatures, date formats, service providers.
- Short, simple sentences; bullets and headings. Translations run on average ~1.5× English length (German longer).
- Avoid abbreviations (common time abbreviations are fine); define any used in message descriptions.
- Clarify pronouns ("it") — strings are translated in isolation and nouns carry gender; repeat the noun.
- Don't open a sentence with "this"/"that" unless the noun follows immediately.
- Avoid idioms, colloquialisms and politeness formulas ("please", "sorry", "thank you"), especially in errors; "please" is acceptable when asking for something inconvenient. Plain everyday language can still be playful paired with imagery.
- Reduce jargon; be literal when needed.
- Disambiguate words with multiple meanings (traffic, filter, change, home); don't use both senses in one string; add context in descriptions.

## Notifications (content)
- About the person, not the product; precise, timely, actionable, contextual, relevant; easy opt-out; never unsolicited ads.
- Front-load key info (people skim in an F-pattern); no app names or pleasantries.
- Clear, concise, specific calls to action, with motivation if known.
- Target relevant segments/behavior; avoid generic broadcasts.
- Avoid dynamic text (breaks limits, especially translated titles; truncated titles don't expand); if needed, keep it in the body, or in the title with at most one extra word, and prepare a fallback version that fits.
- Character guidance: title < 29; collapsed body < 40; expanded body < 80 (extend the collapsed text); 1–2 buttons of 1–2 words.
- SMS only for important/urgent messages: Latin scripts < 160 characters, non-Latin < 134 (to avoid splitting); tell translators the limit; no full emails or long links.
- Emoji sparingly, to enhance not replace words; face/hand emoji work better than generic; never emoji with bad news (negative faces tested poorly); meanings vary across cultures and generations.
- Useful over cute — no jokes.
- Name weekdays instead of today/tomorrow/tonight (~20% read notifications a day later), unless the notification auto-dismisses at a set time.
- Don't send onboarding-related notifications during onboarding itself.
- Don't repeat the product name (OS shows it).
- Offer in-context opt-in/out and explain what's gained or lost.

## Style guide: UX writing best practices
- Explain consequences neutrally and directly (what will happen and how to undo); avoid alarming, intimidating or condescending warnings; don't misrepresent outcomes or steer decisions.
- Scannable: specific titles/headings, grouped with subheads to prevent mistakes when people hurry.
- Sentence case everywhere (titles, headings, labels, menu items, navigation, app bars, buttons); proper names and brand terms may be capitalized; no title case.
- Few abbreviations; no Latin forms (e.g., etc.) — write "for example", "and more"; spell correctly when used.

## Style guide: word choice (pronouns)
- Address the person as "you/your", from their point of view.
- Don't mix first person ("me/my") with second person in the same context — use "you" or drop the pronoun.
- Avoid "I"/"we" speaking for a company (feels robotic or jarring). Exception: first person shows ownership in legal acknowledgments (e.g., agreeing to terms) and impactful decisions.

## Style guide: grammar and punctuation (English UX text; generally AP style)
- No periods on single sentences in labels, tooltips, bullet lists, dialog body text, link text; use periods for multiple sentences or long/complex ones.
- Use contractions (more natural); "do not" acceptable for stronger caution.
- Serial (Oxford) comma in lists of 3+, except before "&"; commas go inside quotation marks.
- Thousands separators for 1,000 up to 1 million; none in addresses, radio frequencies, years; above a million depends on context — "M" with rounding when conveying scale.
- No colons in headings over lists; colons fine for lists inside body text.
- Exclamation points rarely — greetings or real celebrations, not empty states or routine tasks.
- Ellipses only for in-progress actions or incomplete text (no leading space); never on buttons/menu items that open dialogs or start processes; automatic truncation handled by engineering.
- Parentheses to define acronyms/jargon or cite a source, not for asides.
- "&" acceptable in headlines, column/table headers, navigation labels, buttons when space is tight; spell "and" in sentences, before last list item, and in email subject lines.
- Dashes: avoid em dashes in UX text (use comma, period or new sentence); en dash with no spaces for ranges (e.g., times); hyphens never spaced, used for compound modifiers (case by case; common phrases like cell phone number need none), some noun phrases (verb + adverb nouns like sign-off; adjective-as-noun like most-read; fixed long phrases), negative numbers; never for verb phrases ("check in" as verb vs "check-in" as noun). Consult AP when unsure.
- Bold for emphasis, italics only for a single word/phrase (names, titles), never whole sentences.
- No all-caps blocks (inaccessible); sentence case for product text.
