# Metro Design Bible — Abhay Sharma Portfolio

> **Core Doctrine:** *Authentically Digital · Content, Not Chrome · Typography Is the UI.*  
> Modeled directly on the Windows Phone 7 / 8 (Metro) design language, adapted cleanly for a desktop + mobile engineering and STEM research portfolio.

---

## 1. Anti-Patterns ("Never Do This")

Before adding any new page, card, simulation, or component, verify it breaks **none** of these rules:

- **No bordered card boxes or rounded corners** around list items, experience roles, or writing previews (`--radius: 0px` everywhere except circular Windows Phone App Bar / lane arrow buttons).
- **No monospace typography in UI chrome** (navigation, labels, eyebrows, metadata, buttons). `JetBrains Mono` is reserved strictly for code blocks and inline technical SVG diagrams.
- **No gradients, drop shadows, frosted glass, or pill tags.** Hierarchy comes from scale, weight, whitespace, and a single accent color.
- **No rainbow multi-accent tile mosaics.** Only one `--metro-accent` is active at a time across the whole site.
- **No auto-hiding primary navigation.** The bottom App Bar stays persistently accessible at all viewport sizes and scroll positions.
- **No raw Unicode arrows (`→`, `←`, `↗`)** in chrome links (use `<MetroArrow />`) and **no wrapping ASCII art** in MDX (use theme-aware inline `<svg>` inside `<figure class="metro-diagram">`).
- **No leaked internal planning jargon** (`Strategy P1/P7`, `v0.2–v0.4`, `upcoming sprints`, `career-track benchmarks`) in visitor-facing copy.
- **No `turnstile` DOM attribute/class/keyframe names** (use `feather` / `data-feather` / `data-feather-item` so automated browser sandboxes never mistake Metro animations for anti-bot widgets).

---

## 2. Typography & Windows Phone Type Ramp

Defined in [`src/styles/tokens.css`](src/styles/tokens.css) and loaded in [`src/layouts/BaseLayout.astro`](src/layouts/BaseLayout.astro).

- **UI Font Stack:** `'Segoe UI', 'Segoe WP', 'Selawik', 'Open Sans', system-ui, -apple-system, sans-serif`
- **Code / Diagram Font Stack:** `'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace`

| Token | CSS Value | Usage |
| :--- | :--- | :--- |
| `--wp-huge` | `clamp(5.5rem, 17vw, 11.5rem)` | Lockscreen `hi!` display anchor (`font-weight: 300`, `line-height: 0.85`) |
| Panorama Title | `clamp(4.5rem, 14vw, 10rem)` | Top `abhay sharma` header (`font-weight: 300`, deliberately edge-cropped on narrow screens) |
| `--wp-xxl` | `clamp(2.75rem, 6vw, 4.5rem)` | Major page display headlines |
| Band Spine Label | `clamp(2.1rem, 4.2vw, 3.6rem)` | Vertical rotated section titles (`.metro-band-label`) |
| `--wp-xl` | `clamp(1.9rem, 3.2vw, 2.67rem)` | Role titles, writing titles, lockscreen identity (`font-weight: 300`) |
| `--wp-l` | `clamp(1.5rem, 2.4vw, 2rem)` | Pivot jump links, `who am i?` biopic, degree titles (`font-weight: 300`) |
| `--wp-ml` | `1.4rem` | Project titles below tiles, sub-section headings (`font-weight: 300`) |
| `--wp-m` | `1.2rem` | Lockscreen date, primary email link |
| WP Page Title | `13px`, `uppercase`, `font-weight: 600`, `letter-spacing: 0.04em` | Context line above Panorama header (`ABHAY SHARMA · APPLIED PHYSICS, AI & SYSTEMS`) and breadcrumbs |

**Casing & Weight Rules:**
- Large headers, lockscreen lines, band titles, pivot tabs, and nav links are **always lowercase** in Light (`300`) weight.
- Only small context page titles use **uppercase Semibold (`600`)**.
- Static company/institution names never use `--metro-accent`; accent color signals **interactivity, emphasis, or active state**.

---

## 3. Color System & WCAG AA Contrast

Defined in [`src/styles/tokens.css`](src/styles/tokens.css):

- **Obsidian Dark (Default):** `--bg-canvas: #000000`, `--bg-surface: #0e0e0e`, `--bg-tile-muted: #1a1a1a`, `--text-primary: #ffffff`, `--text-secondary: rgba(255,255,255,0.80)`, `--text-muted: rgba(255,255,255,0.64)`.
- **Stark Light (`[data-theme='light']`):** `--bg-canvas: #ffffff`, `--bg-surface: #f4f4f4`, `--bg-tile-muted: #e9e9e9`, `--text-primary: #0a0a0a`, `--text-secondary: rgba(10,10,10,0.78)`, `--text-muted: rgba(10,10,10,0.62)`.
- **Single Active Accent (`[data-accent]`):**
  - `cyan` (default): `#0e7cb8` (verified >= 4.55:1 on `#000000`, `#ffffff`, and white tile text)
  - `cobalt`: `#0050ef`
  - `teal`: `#008f8d`
  - `emerald`: `#008200`
  - `amber`: `#b85d00`
- **Inactive Interactive Controls:** Inactive Pivot tabs and jump links must never drop below `opacity-55` (hover `opacity-90` / `opacity-100`).

---

## 4. Spatial Architecture & Page Flows

### Homepage (`/`, `fullBleed={true}`)
1. **Left Spine Alignment:** `pl-6` (`24px` mobile), `md:pl-12` (`48px` tablet), `lg:pl-16` (`64px` desktop) shared across the Lockscreen, Panorama header, all 5 vertical bands, and the bottom App Bar.
2. **WP8 Lockscreen (`[data-lockscreen]`):**
   - Top-right minimal clock (`HH:MM`) + battery SVG; bottom-left lowercase stack (`hi!`, `i'm abhay sharma`, live date, accent status intro); centered bobbing `swipe up` hint.
   - Dragging follows pointer vertically; releasing past `18%` viewport height or upward velocity `> 0.6px/ms` unlocks (`sessionStorage` key `metro-wp8-unlocked`); partial drags spring back.
   - Pre-paint `<head>` script skips the lockscreen cleanly on return visits within the session; the bottom App Bar provides a 1-click padlock replay button (`[data-lockscreen-replay]`).
3. **Panorama Header + 5 Vertical Spine-Labeled Bands:**
   - Order: `who am i?` → `experience` → `projects` → `writing` → `about`.
   - Grid: `grid-cols-[2.75rem_minmax(0,1fr)] md:grid-cols-[4.5rem_minmax(0,1fr)]`.
   - Left cell: sticky `.metro-band-label` (`writing-mode: vertical-rl; transform: rotate(180deg)`).
   - Right cell (`min-w-0`): either right-padded editorial text (`pr-6 md:pr-12 lg:pr-16`) or an edge-bleeding `.metro-lane` ending with a trailing spacer `<div class="w-6 md:w-12 lg:w-16" aria-hidden="true">`.
   - Lanes never cause page-level horizontal overflow (`document.documentElement.scrollWidth <= window.innerWidth`).

### Subpages (`fullBleed={false}`, `max-w-[1080px]`)
- **`/projects` & `/writing`:** `<MetroHeader>` breadcrumb + `<PivotTabs>` (wraps on mobile, horizontal Pivot row on `sm+`) + borderless typographic list (`max-w-[46rem]`).
- **Detail Pages (`ArticleLayout.astro`):** `70ch` `.metro-prose`, KaTeX equations (`remark-math` + `rehype-katex`), and `.metro-diagram` inline SVGs using CSS variables so diagrams adapt to Dark/Light/Accent automatically.
- **`/about`:** Full CV/experience timeline, education, technical stack, active/exploring themes, and one-click `copy email`.
- **`/404`:** Passes `activeNav="none"` so `start` is never highlighted as active on 404.

---

## 5. Components & Icons

- **Live Tiles (`.wp-tile`):** Reserved for project tiles (the only filled accent rectangles). Uses a `200%`-tall `.wp-tile-track` with two fixed `50%` `.wp-tile-face` layers (`height: 150px` tile = `150px` per face) so peeking animations never clip mid-line, and pauses on `:hover` / `:focus-within`.
- **Lane & App Bar Controls:** Circular `h-9 w-9 rounded-full border-2` buttons for desktop horizontal lane scrolling (`[data-lane-prev]` / `[data-lane-next]`); persistent bottom `MetroAppBar` with navigation links, 1-click lockscreen replay (`/`), 1-click theme toggle, and `•••` drawer (theme, 5 accents, email + `copy`, optional GitHub/LinkedIn/Resume).
- **Inline SVGs:** Use `<MetroArrow dir="right | left | up-right" />` and inline SVG icons for padlock, contrast, and battery.

---

## 6. Motion Language

- **Curve:** `--ease-metro: cubic-bezier(0.1, 0.9, 0.2, 1)`.
- **Lockscreen Unlock & Scroll Hold:** `920ms` upward lift plus a `500ms` stay (`1420ms` total scroll guard) before releasing `html.is-locked`, preventing accidental scroll-past while unlocking.
- **2× Slower Direct Scroll Speed:** Vertical wheel input scales directly by `0.5×` (`window.scrollBy({ top: deltaY * 0.5, behavior: 'instant' })`) without interpolation or smooth-scroll lag.
- **Feather Entrance (`[data-feather]` / `[data-feather-item]`):** Items hinge around their left edge (`transform-origin: 0 50%`) over `1040ms` with `110ms` stagger (`--i`) triggered via `IntersectionObserver` (and immediately applied for items already in view). Never put `[data-tilt]` on the same element as `[data-feather-item]` (CSS animations override inline `transform`); apply `[data-tilt]` to the inner `<a>`.
- **Tactile Press Tilt (`[data-tilt]`):** Subtle `8deg` 3D tilt + `0.98` scale on `pointerdown`, resetting on release/leave.
- **Reduced Motion:** `html.metro-motion` is omitted when `(prefers-reduced-motion: reduce)` matches, and `@media (prefers-reduced-motion: reduce)` disables all animations/transitions and scroll dampening.

---

## 7. Content & Credibility Standards

- **Status Taxonomy:** `Completed` · `Sanitized Overview` · `Concept / Research Design` · `In Development` (`StatusBadge.astro`).
- **Scope Honesty:** Proprietary company projects carry a confidentiality note and omit internal weights/metrics; research concepts carry a scope notice; `full profile & cv` is only labeled `cv` when `profile.resumeUrl` is non-empty.
- **Timeline Consistency:** Keep role dates identical between homepage `experience`, `/about`, and the resume (`AI Engineer (Freelance) at Kwasar Lab: Aug 2026 – Nov 2026`, `AI Engineer at Medoc Health: Apr 2025 – Aug 2026`, `AI & Hardware Intern at Medoc Health: Mar 2024 – Apr 2025`).

---

## 8. File Map & Pre-Ship Checklist

| Concern | Source of Truth |
| :--- | :--- |
| Theme, Accent & WP Type Tokens | [`src/styles/tokens.css`](src/styles/tokens.css) |
| Lockscreen, Spine, Lanes, Feather & Tile Motion | [`src/styles/global.css`](src/styles/global.css) |
| Long-Form Prose & `.metro-diagram` | [`src/styles/prose.css`](src/styles/prose.css) |
| Head Pre-Paint Guards, Global Chrome & Tilt | [`src/layouts/BaseLayout.astro`](src/layouts/BaseLayout.astro) |
| Bottom Navigation, Theme/Accent Drawer & Lock Replay | [`src/components/MetroAppBar.astro`](src/components/MetroAppBar.astro) |
| Homepage Lockscreen & 5 Spine-Labeled Bands | [`src/pages/index.astro`](src/pages/index.astro) |
| Profile, Experience, Skills & Exploring Data | [`src/data/profile.ts`](src/data/profile.ts) |
| Projects & Writing MDX Collections | [`src/content/projects/`](src/content/projects/), [`src/content/writing/`](src/content/writing/) |

**Before shipping any change:**
1. Run `ASTRO_TELEMETRY_DISABLED=1 XDG_CONFIG_HOME=/tmp npm run check` → `0 errors, 0 warnings, 0 hints`.
2. Run `ASTRO_TELEMETRY_DISABLED=1 XDG_CONFIG_HOME=/tmp npm run build` → clean static build in `dist/`.
3. Verify live across Desktop (`1366×768`) and Mobile (`390×844`) in both Dark and Light modes: lockscreen drag/unlock, zero horizontal page overflow, zero clipped live-tile text, crisp inline SVGs, and zero JS console errors.
