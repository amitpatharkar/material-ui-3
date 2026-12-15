#!/usr/bin/env python3
"""Scan a project (and/or a task description) and list which Material Design 3
reference files apply. Only matched topics are returned, so unrelated guidance
(for example watch or XR rules in a phone app, or date-picker rules in an app
with no dates) is never loaded.

Usage:
  python3 detect_features.py <project_dir> [--text "what we are building"] [--json]
  python3 detect_features.py --text "a Compose expense tracker with a date picker"
"""
import json, os, re, sys

SKIP_DIRS = {".git", "node_modules", "build", "dist", ".next", ".nuxt", "out", "vendor",
             "venv", ".venv", "__pycache__", ".gradle", ".idea", ".dart_tool", "Pods",
             "DerivedData", "coverage", ".turbo", ".cache", "target"}
TEXT_EXT = {".kt", ".kts", ".java", ".xml", ".gradle", ".dart", ".yaml", ".yml", ".js", ".jsx",
            ".ts", ".tsx", ".vue", ".svelte", ".html", ".css", ".scss", ".sass", ".less", ".json",
            ".md", ".txt", ".py", ".swift", ".toml", ".properties", ".astro", ".mdx"}
MAX_FILE = 2_000_000
MAX_FILES = 20000

# Always load: the system every Material 3 screen relies on.
CORE = [
  "styles/color.md", "styles/typography.md", "styles/shape.md", "styles/elevation.md",
  "foundations/interaction-states.md", "foundations/accessibility.md",
  "foundations/layout.md", "platforms/develop.md",
]

# topic file -> regexes (case-insensitive). Toolkit names first, then UI vocabulary.
SIGNALS = {
  # ---------- implementation stack (sets which Expressive features exist) ----------
  "stack/compose": [r"androidx\.compose\.material3", r"\bmaterial3\b", r"@Composable", r"jetpack compose"],
  "stack/mdc-android": [r"com\.google\.android\.material", r"Theme\.Material3", r"\bMDC-Android\b", r"<com\.google\.android\.material\."],
  "stack/flutter": [r"useMaterial3", r"package:flutter/material\.dart", r"\bflutter\b"],
  "stack/web": [r"@material/web", r"\bmd-(filled|outlined|text|elevated|filled-tonal)-button\b", r"\bmd-[a-z-]+\b", r"@angular/material", r"@mui/material", r"material web"],
  # ---------- form factors ----------
  "platforms/watches-wear-os.md": [r"androidx\.wear", r"wear\.compose", r"\bWear ?OS\b", r"\bsmartwatch\b", r"\bwatch face\b", r"\btile(s)? service\b"],
  "platforms/xr.md": [r"androidx\.xr", r"\bAndroid XR\b", r"\bSpatial(Panel|Dialog)\b", r"\bOrbiter\b", r"\bXR\b", r"\bheadset\b", r"\bspatial\b"],
  "foundations/desktop.md": [r"\bdesktop\b", r"\bChromeOS\b", r"\bcompose desktop\b", r"\belectron\b", r"\btauri\b", r"\blarge screen", r"\bmouse\b", r"\bkeyboard shortcut", r"\bhover\b"],
  # ---------- foundations / styles beyond core ----------
  "styles/motion.md": [r"\bMotionScheme\b", r"\bspring\(", r"\banimat(e|ion)", r"\btransition", r"\bAnimatedVisibility\b", r"\bframer-motion\b", r"\bmotion\b", r"\bpredictive back\b", r"shared element"],
  "styles/icons.md": [r"Material ?Symbols", r"material-icons", r"Icons\.(Filled|Outlined|Rounded|Sharp|Default)", r"material-symbols", r"\bicon set\b", r"\bicons?\b"],
  "styles/spacing.md": [r"\bspacing\b", r"\bpadding\b", r"\bmargin\b", r"\bgutter"],
  "foundations/design-tokens.md": [r"\bmd\.sys\.", r"--md-sys-", r"\bdesign tokens?\b", r"\bMaterialTheme\(", r"\bColorScheme\b", r"\btheme\b", r"\bbrand\b", r"custom(ize|ise) (the )?(theme|material)"],
  "foundations/content-design.md": [r"\bstrings\.xml\b", r"\bi18n\b", r"\bl10n\b", r"\blocali[sz]", r"\bcopy\b", r"\bUX writing\b", r"\bmicrocopy\b", r"\balt text\b", r"\bnotification", r"\berror message"],
  "foundations/usability-expressive.md": [r"\bExpressive\b", r"MaterialExpressiveTheme", r"ExperimentalMaterial3ExpressiveApi", r"\bplayful\b", r"\bbold\b", r"\bemotional\b"],
  "foundations/glossary.md": [r"\bglossary\b", r"\bwhat (is|does) .* mean\b"],
  # ---------- components ----------
  "components/app-bars.md": [r"TopAppBar", r"CenterAlignedTopAppBar", r"(Medium|Large)(Flexible)?TopAppBar", r"\bAppBar\(", r"\bapp ?bar\b", r"MaterialToolbar", r"\bheader bar\b"],
  "components/badges.md": [r"\bBadge(dBox)?\b", r"\bbadge", r"unread count", r"notification dot"],
  "components/bottom-sheets.md": [r"ModalBottomSheet", r"BottomSheetScaffold", r"showModalBottomSheet", r"BottomSheetDialog", r"\bbottom sheet"],
  "components/side-sheets.md": [r"SideSheet", r"\bside sheet", r"\bside panel\b", r"\bdetails panel\b"],
  "components/buttons.md": [r"\b(Filled|Outlined|Text|Elevated|FilledTonal)Button\b", r"md-(filled|outlined|text|elevated|filled-tonal)-button", r"MaterialButton", r"<button\b", r"\bButton\(", r"\bbuttons?\b", r"\bCTA\b"],
  "components/button-groups.md": [r"ButtonGroup", r"SegmentedButton", r"MaterialButtonToggleGroup", r"\bsegmented\b", r"\btoggle group\b", r"\bbutton group"],
  "components/icon-buttons.md": [r"\bIconButton\b", r"IconToggleButton", r"md-icon-button", r"\bicon button"],
  "components/split-button.md": [r"SplitButton", r"\bsplit button"],
  "components/fab.md": [r"FloatingActionButton", r"\bFAB\b", r"md-fab", r"floating action"],
  "components/extended-fab.md": [r"ExtendedFloatingActionButton", r"\bextended FAB\b"],
  "components/fab-menu.md": [r"FloatingActionButtonMenu", r"\bFAB ?menu\b", r"speed ?dial"],
  "components/cards.md": [r"\b(Elevated|Outlined)?Card\(", r"MaterialCardView", r"\bCard\b", r"\bcards?\b"],
  "components/carousel.md": [r"Carousel", r"\bcarousel", r"\bslider of images\b", r"\bimage gallery\b"],
  "components/divider.md": [r"HorizontalDivider", r"VerticalDivider", r"\bDivider\b", r"md-divider", r"<hr\b"],
  "components/lists.md": [r"ListItem", r"LazyColumn", r"RecyclerView", r"ListView", r"md-list", r"\blists?\b", r"\binbox\b", r"\bcontacts\b"],
  "components/checkbox.md": [r"\bCheckbox\b", r"TriStateCheckbox", r"type=[\"']checkbox", r"md-checkbox", r"\bcheck ?box"],
  "components/radio-button.md": [r"RadioButton", r"type=[\"']radio", r"md-radio", r"\bradio\b"],
  "components/switch.md": [r"\bSwitch\(", r"MaterialSwitch", r"md-switch", r"\btoggle\b", r"\bswitch\b", r"\bsettings\b"],
  "components/chips.md": [r"(Assist|Filter|Input|Suggestion)Chip", r"\bChip\b", r"md-chip", r"\bchips?\b", r"\btags?\b", r"\bfilters?\b"],
  "components/sliders.md": [r"\bSlider\b", r"RangeSlider", r"type=[\"']range", r"md-slider", r"\bslider", r"\bvolume\b", r"\bbrightness\b"],
  "components/date-pickers.md": [r"DatePicker", r"DateRangePicker", r"MaterialDatePicker", r"showDatePicker", r"type=[\"']date", r"\bdate picker", r"\bcalendar\b", r"\bbooking\b", r"\bdate of birth\b", r"\bdate range\b"],
  "components/time-pickers.md": [r"TimePicker", r"TimeInput", r"MaterialTimePicker", r"showTimePicker", r"type=[\"']time", r"\btime picker", r"\balarm\b", r"\breminder\b", r"\bschedul"],
  "components/scroll-fields.md": [r"ScrollField", r"\bscroll field", r"\bnumber wheel\b", r"\bwheel picker\b"],
  "components/dialogs.md": [r"AlertDialog", r"\bDialog\(", r"MaterialAlertDialogBuilder", r"showDialog", r"md-dialog", r"<dialog\b", r"\bdialogs?\b", r"\bmodal\b", r"\bconfirm(ation)?\b"],
  "components/snackbar.md": [r"Snackbar", r"SnackbarHost", r"ScaffoldMessenger", r"\bsnack ?bar", r"\btoast\b", r"\bundo\b"],
  "components/tooltips.md": [r"Tooltip", r"\btool ?tip", r"\bhint popup\b"],
  "components/progress-indicators.md": [r"(Linear|Circular)ProgressIndicator", r"md-(linear|circular)-progress", r"<progress\b", r"\bprogress\b", r"\bupload", r"\bdownload"],
  "components/loading-indicator.md": [r"LoadingIndicator", r"\bloading\b", r"\bspinner\b", r"\bpull to refresh\b", r"PullToRefresh"],
  "components/menus.md": [r"DropdownMenu", r"ExposedDropdownMenuBox", r"PopupMenu", r"md-menu", r"\bmenus?\b", r"\bdropdown", r"\boverflow\b", r"\bcontext menu\b", r"<select\b"],
  "components/navigation-bar.md": [r"NavigationBar\b", r"BottomNavigationView", r"\bNavigationBarItem\b", r"\bbottom nav", r"\btab bar\b", r"\bnavigation bar\b"],
  "components/navigation-rail.md": [r"NavigationRail", r"NavigationSuiteScaffold", r"\bnav(igation)? rail\b", r"\bsidebar\b", r"\btablet\b", r"\bfoldable\b"],
  "components/navigation-drawer.md": [r"NavigationDrawer", r"ModalNavigationDrawer", r"DrawerLayout", r"\bdrawer\b", r"\bhamburger\b"],
  "components/tabs.md": [r"\b(Primary|Secondary)?TabRow\b", r"\bTabLayout\b", r"TabBar\(", r"md-tabs", r"\btabs?\b"],
  "components/toolbars.md": [r"(Docked|Floating|HorizontalFloating|VerticalFloating)Toolbar", r"FlexibleBottomAppBar", r"BottomAppBar", r"\btoolbar", r"\bbottom app bar\b", r"\beditor\b"],
  "components/search.md": [r"\bSearchBar\b", r"DockedSearchBar", r"SearchView", r"SearchAnchor", r"type=[\"']search", r"\bsearch\b"],
  "components/text-fields.md": [r"(Outlined)?TextField\b", r"TextInputLayout", r"TextFormField", r"md-(filled|outlined)-text-field", r"<input\b", r"<textarea\b", r"\bforms?\b", r"\blog ?in\b", r"\bsign ?up\b", r"\bcheckout\b", r"\btext field"],
}

STACK_NOTES = {
  "stack/compose": "Jetpack Compose: all M3 Expressive components and motion physics are available.",
  "stack/mdc-android": "MDC-Android (Views): maintenance mode (1.14 is the final stable). Many Expressive components exist (e.g. loading indicator, split button, docked/floating toolbars), but FAB menu and scroll fields are Compose-only; check each component file's availability notes.",
  "stack/flutter": "Flutter: original M3 only (useMaterial3). No M3 Expressive: no button groups, split button, FAB menu, loading indicator, toolbars, scroll fields or motion springs; use the baseline equivalents.",
  "stack/web": "Web (Material Web / Angular Material / other): Material Web is in maintenance mode, and M3 Expressive is not implemented on web. Use baseline components; build Expressive-style shapes/motion by hand only if asked.",
}

# Loading these form factors also brings their companions.
PLATFORM_EXTRAS = {
  "platforms/watches-wear-os.md": ["styles/motion.md"],
  "platforms/xr.md": ["components/app-bars.md", "components/navigation-bar.md", "components/navigation-rail.md", "components/toolbars.md", "components/dialogs.md"],
  "foundations/desktop.md": ["components/navigation-rail.md", "components/menus.md", "components/tooltips.md"],
}

def iter_files(root):
    n = 0
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for f in files:
            if os.path.splitext(f)[1].lower() in TEXT_EXT or f in ("pubspec.yaml", "package.json", "build.gradle", "build.gradle.kts"):
                p = os.path.join(d, f)
                try:
                    if os.path.getsize(p) <= MAX_FILE:
                        n += 1
                        if n > MAX_FILES:
                            return
                        yield p
                except OSError:
                    pass

def scan(texts):
    compiled = {k: [re.compile(r, re.I) for r in v] for k, v in SIGNALS.items()}
    hits = {}
    for label, txt in texts:
        for topic, regs in compiled.items():
            for r in regs:
                m = r.search(txt)
                if m:
                    h = hits.setdefault(topic, [])
                    if len(h) < 3:
                        h.append(f"{label}: '{m.group(0)}'")
                    break
    return hits

def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    text = None
    if "--text" in argv:
        i = argv.index("--text"); text = argv[i + 1]; del argv[i:i + 2]
    texts = []
    if argv:
        root = argv[0]
        for p in iter_files(root):
            try:
                with open(p, encoding="utf-8", errors="ignore") as fh:
                    texts.append((os.path.relpath(p, root), fh.read()))
            except OSError:
                pass
    if text:
        texts.append(("task description", text))
    if not texts:
        print(__doc__); return 1
    hits = scan(texts)
    stacks = sorted(k for k in hits if k.startswith("stack/"))
    form = sorted(k for k in hits if k.startswith("platforms/") or k == "foundations/desktop.md")
    extras = sorted({e for f in form for e in PLATFORM_EXTRAS.get(f, [])} - set(CORE))
    detected = {k: v for k, v in sorted(hits.items()) if not k.startswith("stack/") and k not in form and k not in CORE}
    result = {
        "stacks": {s: STACK_NOTES[s] for s in stacks} or {"UNKNOWN": "No toolkit detected: ask, or assume Jetpack Compose for Android and baseline (non-Expressive) M3 for web."},
        "core": CORE,
        "form_factors": form or ["phone/default (compact first, then adapt with foundations/layout.md)"],
        "form_factor_extras": extras,
        "detected": detected,
    }
    if as_json:
        print(json.dumps(result, indent=2)); return 0
    print("STACK (decides which Expressive features exist):")
    for k, v in result["stacks"].items(): print(f"  {k}: {v}")
    print("CORE (always):"); [print("  references/" + c) for c in CORE]
    print("FORM FACTORS:"); [print("  references/" + f if f.endswith(".md") else "  " + f) for f in result["form_factors"]]
    print("FORM-FACTOR EXTRAS:"); [print("  references/" + c) for c in extras]
    print("DETECTED FEATURES (load only these; evidence shown):")
    for k, v in detected.items():
        print(f"  references/{k}   <- {'; '.join(v)}")
    print("NOT DETECTED: every other reference file -> do not load or apply.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
