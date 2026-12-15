# Material UI 3

An agent skill for designing and building interfaces that follow Google's Material Design 3 and M3 Expressive, for Jetpack Compose, MDC-Android, Flutter and the web.

**Up to date as of December 2026**, based on the latest Material Design 3 and M3 Expressive guidance at that time.

A detector script scans your project first, so only the guidance that applies gets loaded.

## Before and after

![The same app screen before and after applying the skill's rules](docs/before-after-screen.png)

<details>
<summary>More: an app bar and menu, buttons, a form, a dialog, chips, switches and a navigation bar</summary>

![Components before and after applying the skill's rules](docs/before-after-components.png)

</details>

These are illustrative mockups drawn from the rules in this skill, not recorded agent output.

## What's inside

- `SKILL.md`: the workflow (detect, design, review)
- `references/`: summaries covering foundations, styles, components and platforms, including Wear OS and XR
- `scripts/detect_features.py`: finds which references a project needs

The token value tables on the Material site are not included, so some exact values are missing. `SKILL.md` lists the gaps.

## Install

```bash
npx skills add amitpatharkar/material-ui-3
```

Or copy this folder into the skills directory of any AI coding agent that supports `SKILL.md` files. The reference files also work as plain documentation.

To run the detector yourself:

```bash
python3 scripts/detect_features.py path/to/project --text "what you want to build"
```

## Contributing

Issues and pull requests are welcome. Write guidance in your own words; don't paste text or images from the Material site. Contributions are released under the same CC0 dedication.

## License

[CC0 1.0](LICENSE): public domain dedication. Use it for anything, no credit needed.

This covers the work in this repository only. The underlying guidelines belong to Google. Material Design and related names are trademarks of Google LLC. This is an unofficial project, not affiliated with or endorsed by Google, and not related to the MUI (Material UI) React library.
