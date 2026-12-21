# CleanForge UI Redesign Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Rebuild CleanForge's UI into a clean, cohesive, dark-first violet/blue desktop experience with a real light theme across all 15 pages.

**Architecture:** Token-driven theming (`tokens.py` + `styles.py` + `ThemeEngine` + `ThemeBus`), QPainter-based vector icons, rebuilt shared widgets, a new app shell with grouped sidebar/top-bar telemetry, and rebuilt pages built on a shared `BasePage`.

**Tech Stack:** Python 3.14, PySide6 6.11, psutil, pytest 9, offscreen Qt rendering.

**Spec:** `docs/superpowers/specs/2026-12-21-cleanforge-ui-redesign-design.md`

## Global Constraints
- Keep violet/blue identity.
- No new runtime dependencies.
- No emoji glyphs in UI chrome.
- Preserve existing page behaviors and constructor compatibility.
- Theme switch must work at runtime and persist via `Config`.
- Every new production module gets failing-first tests.

## Review Focus
- Light theme must be readable on every surface, not just recolor a few bars.
- Sidebar buttons must not inherit global QPushButton chrome.
- Icon painting must work at multiple sizes and recolor on theme change.
- Pages must not duplicate their top-bar title.
- Rebuilding/destroying pages must not leave timers or threads crashing.

---
### Task 1: Theme tokens, stylesheet builder, theme engine
**Files:** Create `app/themes/tokens.py`, `app/themes/styles.py`; modify `app/themes/theme_engine.py`, `dark_theme.py`, `light_theme.py`; test `app/tests/test_theme.py`.

- [ ] Write failing tests for token completeness, stylesheet generation, dark→light switching and ThemeBus signal/colors.
- [ ] Implement tokens, ThemeBus, stylesheet builder, engine apply_theme.
- [ ] Re-export styles in dark/light theme modules.
- [ ] Run pytest app/tests/test_theme.py.

### Task 2: Icons and shared widgets
**Files:** Create `app/widgets/icons.py`, `app/widgets/common.py`, `app/widgets/inputs.py`; rebuild `buttons.py`, `cards.py`, `progress.py`; test `app/tests/test_widgets.py`.

- [ ] Write failing tests for icon rendering, Icon color role update, AppButton variants, ToggleSwitch click/keyboard, MetricCard values, CircularProgress property, Badge, SearchField.
- [ ] Implement icon painter with all navigation/metric/action glyphs.
- [ ] Implement AppButton/secondary/icon buttons, ToggleSwitch, AppComboBox, SearchField, Badge, EmptyState, StyledTree.
- [ ] Rebuild Card, MetricCard, ActionCard, CircularProgress, AnimatedProgress, Sparkline.
- [ ] Run pytest app/tests/test_widgets.py.

### Task 3: App shell
**Files:** modify `app/ui/main_window.py`, `app/widgets/sidebar.py`, `app/dialogs/command_palette.py`, `app/widgets/animated_background.py`; create `app/pages/base_page.py`; test `app/tests/test_shell.py`.

- [ ] Write failing tests for grouped sidebar nav, clean top bar with one title, telemetry chips, navigation updating title/page, Ctrl+K palette construction.
- [ ] Implement BasePage, new SidebarNav with groups/LogoMark, top bar telemetry, status bar, navigation API.
- [ ] Rebuild command palette with themed panel, icons, footer hints.
- [ ] Replace particle background with calm ambient gradient.
- [ ] Run pytest app/tests/test_shell.py.

### Task 4: Dashboard and Monitor
**Files:** rebuild `app/pages/dashboard.py`, `app/pages/monitor_page.py`; test `app/tests/test_dashboard_monitor.py`.

- [ ] Write failing tests for dashboard page creation, quick-action navigation wiring, monitor metric updates not crashing.
- [ ] Implement redesigned Dashboard (metrics, health hero, quick actions, recommendations grid, storage overview).
- [ ] Implement redesigned Monitor (metric cards with bars + processes table).
- [ ] Run pytest app/tests/test_dashboard_monitor.py.

### Task 5: Remaining pages
**Files:** rebuild all remaining `app/pages/*.py` except base/dashboard/monitor; test `app/tests/test_pages.py`.

- [ ] Write failing smoke/behavior tests for every page (construct under MainWindow, no top-level duplicate title, cleaner toggle count, settings theme apply, timeline history).
- [ ] Rebuild Scanner, Cleaner, Disk Analyzer, Duplicates, Large Files, App Analyzer, Downloads, Search, Reports, Timeline, AI Assistant, Security, Settings.
- [ ] Run pytest app/tests/test_pages.py.

### Task 6: App entry, screenshots, final verification
**Files:** modify `main.py`; run full suite; capture dark/light screenshots.

- [ ] Load config & apply saved theme; choose best available font family.
- [ ] Run full pytest suite, compileall.
- [ ] Render offscreen screenshots (dashboard, monitor, cleaner, settings, light) and inspect/fix layout issues.
- [ ] Commit on branch `ui-redesign`.
