# Universal Theme, Style & 100% Responsive Architecture Governor (v2.0.0) — Technical Reference

## 1. Master Folder Options (`styles` vs `themes`) & 7-Subfolder Architecture

The user chooses strictly between **`/styles/`** or **`/themes/`** as the master visual directory:

| Subfolder | Purpose | Key Files |
| :--- | :--- | :--- |
| **`tokens/`** | Atomic design tokens (typography, spacing, `xs`–`2xl` breakpoints, `44px` touch target, radii, motion) | `typography.json`, `spacing-layout.json`, `borders-radius.json`, `motion-elevation.json` |
| **`themes/`** | Strictly `light.json` and `dark.json` semantic color dictionaries | `light.json`, `dark.json` |
| **`base/`** | Compiled CSS Custom Properties (with OS `@media` auto-detection), reset, and fluid typography | `variables.css` *(auto-generated)*, `reset.css`, `typography.css` |
| **`layouts/`** | Fluid grids, app shells, and the **100% Responsive Shield** | `grid-system.css`, `app-shell.css`, `responsive.css` |
| **`components/`** | Modular UI component styles consuming semantic variables | `buttons.css`, `surfaces-cards.css`, `forms-inputs.css`, `overlays-modals.css` |
| **`utilities/`** | Keyframe animations, reduced-motion guards, and helper classes | `animations.css`, `helpers.css` |
| **`adapters/`** | OS theme auto-detector, Zero-FOUC head script, Tailwind bridge (with `xs`–`2xl` screens), and desktop JSON | `fouc-guard.js`, `theme-switcher.ts`, `tailwind.theme.js`, `desktop-palette.json` |

---

## 2. How Automatic OS/Browser Theme Detection Works (`system` Default)

1. **CSS Zero-FOUC Native Media Query (`base/variables.css`):**
   - `:root` loads the `light` baseline tokens with `color-scheme: light dark;`.
   - `@media (prefers-color-scheme: dark)` automatically overrides `:root:not([data-theme="light"])` with `dark` tokens.
   - Opening the app/web on Windows/macOS in **Light Mode** renders **`light`** immediately; opening it in **Dark Mode** renders **`dark`** immediately.
2. **Real-Time OS Listener & Manual Override (`adapters/theme-switcher.ts`):**
   - `initThemeGovernor()` tracks `window.matchMedia('(prefers-color-scheme: dark)')` while in `'system'` mode.
   - Calling `setTheme('light' | 'dark')` or `toggleTheme()` sets `data-theme="light|dark"` and saves `'theme_preference'` in `localStorage`.
   - Calling `resetToSystemTheme()` clears `localStorage` and restores automatic OS tracking.

---

## 3. Deterministic 100% Responsive Scanner Rules (`--scan-responsive`)

| Violation Code | What It Detects | Required Fix |
| :--- | :--- | :--- |
| `missing_viewport_meta` | `<head>` without `<meta name="viewport">` | Add `<meta name="viewport" content="width=device-width, initial-scale=1.0" />` |
| `accessibility_zoom_locked` | `user-scalable=no` or `maximum-scale=1` | Remove zoom locks so mobile users can pinch-to-zoom |
| `fixed_pixel_width_trap` | `width: 600px` or `min-width: 500px` (`> 320px`) | Use `width: min(100%, 600px)` or `max-width: 600px; width: 100%` |
| `rigid_multi_column_grid` | `grid-template-columns: 300px 500px` | Use `.grid-auto` (`repeat(auto-fit, minmax(min(100%, 18rem), 1fr))`) |
| `non_mobile_first_tailwind_grid` | `grid-cols-3` without mobile `grid-cols-1` | Use `grid-cols-1 md:grid-cols-3` |
| `legacy_100vh_mobile_clip` | `height: 100vh` / `min-h-screen` | Use `100dvh` / `100svh` / `.full-viewport-stage` |
| `horizontal_overflow_100vw` | `width: 100vw` / `w-screen` | Use `width: 100%` with `overflow-x: clip` on `html, body` |
| `unwrapped_table_overflow` | `<table>` without scrollable container | Wrap inside `<div class="table-responsive">` |
| `fixed_pixel_heading_fontsize` | `font-size: 32px` (`>= 20px`) | Use fluid `var(--font-size-xl)` / `var(--font-size-hero)` or `clamp()` |
