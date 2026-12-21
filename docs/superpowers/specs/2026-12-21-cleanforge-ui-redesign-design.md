# CleanForge UI Redesign — Design

## Intent
Replace the inconsistent, emoji-driven, dark-only UI with a cleaner, cohesive, high-craft desktop experience that keeps CleanForge's violet/blue identity. The redesign is dark-first with a real light theme and preserves all existing page functionality.

## Goals
- A single token-based visual system shared by dark and light themes.
- Clean app shell: grouped sidebar navigation, vector line icons, a unified top bar with live system chips, and a refined command palette.
- Consistent, reusable widgets (buttons, cards, inputs, toggles, progress, tables, empty states, badges).
- Redesigned versions of all 15 pages with no duplicated page headings.
- Functional Appearance settings (theme switching, persisted in config).
- No emoji glyphs in UI chrome; icons are painted with QPainter for consistent rendering on Linux, macOS, and Windows.

## Non-goals
- Changing scanner, cleaner, duplicate-finder, or disk-analysis algorithms.
- Adding external Python dependencies.
- Performing destructive cleanup actions from the redesigned UI.

## Visual Direction
- **Dark**: deep ink canvas `#080B14`, elevated surfaces `#101524` / `#151B2D`, hairline borders `#1E2740`, primary text `#F1F4FF`, muted text `#98A2B8`, violet accent `#7C5CFF`, blue accent `#3B82F6`.
- **Light**: soft cool canvas `#F5F7FB`, white surfaces, slate text `#0F172A`, muted `#64748B`, violet accent `#6D4AFF`, blue accent `#2563EB`.
- **Gradient**: restrained violet → blue used only for primary actions, progress, and brand mark.
- **Geometry**: 16px cards, 12px inner tiles, 10px controls, pill badges.
- **Spacing**: 4pt grid; 32px page gutters, 20–24px section gaps.
- **Typography**: system UI stack preferring Inter, SF Pro, Segoe UI, Adwaita Sans, Lato, DejaVu Sans; clear scale (26/20/16/14/13/12/11).
- **Motion**: subtle hover/focus transitions and progress animation; background particle animation removed for a calmer canvas.

## Architecture
- `app/themes/tokens.py`: theme tokens for dark/light and a `ThemeBus` singleton for runtime color lookup.
- `app/themes/styles.py`: generated global Qt stylesheet from tokens.
- `app/themes/theme_engine.py`: applies stylesheet + palette, updates `ThemeBus`; existing `dark_theme.py` / `light_theme.py` re-export generated sheets.
- `app/widgets/icons.py`: QPainter line-icon renderer, `Icon` widget, `LogoMark`, cached `render_icon()`.
- `app/widgets/`: rebuilt `buttons`, `cards`, `inputs`, `progress`, `sidebar`, plus new `common` helpers (`Badge`, `EmptyState`, `TableWidget`, `SearchField`, `ToggleSwitch`, `AmbientBackground`).
- `app/ui/main_window.py`: app shell with grouped sidebar, page metadata in top bar, telemetry chips, command palette trigger, navigation API.
- `app/pages/base_page.py`: shared page layout (optional scroll, transparent canvas, helper section headers).
- All pages rebuilt on the shared widgets; functionality wired where it already exists (theme switch, dashboard navigation, timeline history, cleaner selection count, command palette, downloads/scans).

## Page Notes
- **Dashboard**: metric row, health hero card with ring + recoverable estimate, quick action cards linking to real pages, recommendation grid, storage rows.
- **Scanner**: summary metrics, scan action, empty state, results table.
- **Smart Cleaner**: toggle list of categories with selection count and footer action bar.
- **Monitor**: metric cards with usage bars + process table.
- **Disk Analyzer, Duplicates, Large Files, App Analyzer, Downloads, Search**: toolbar/filter cards, styled tables, empty/status states.
- **Reports, Timeline, AI Assistant, Security**: richer cards/grids, status pills, timeline populated from history when available.
- **Settings**: grouped settings cards with toggles, selects, sliders; theme selector applies instantly and persists.

## Verification
- Pytest + offscreen Qt tests for theme engine, widgets, shell navigation, and every page.
- Automated screenshot capture for dark/light and key pages, visually inspected for spacing, contrast, clipping, and alignment.
- Full pytest run and `compileall` pass.
