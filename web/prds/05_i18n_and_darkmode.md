# PRD 05: i18n, Dark Mode, and Layout Expansion

## 1. Objective
Enhance the user experience by adding multi-language support (English/Korean), a theme-aware Dark Mode, and increasing the overall content width for a more expansive, modern feel.

## 2. Reference Material
- **Dark Mode:** Follow the "Enjooy" aesthetic—deep slates/blacks for backgrounds, high-contrast white text, and subtle borders.
- **Language Selector:** Standard toggle UI in the topbar.
- **Layout:** High-end editorial sites often use wider containers for immersive content.

## 3. Feasibility & Architecture
- **i18n:** We will add a `lang` field to the Markdown frontmatter. The app will use a `LanguageContext` to track the user's preference and filter content accordingly.
- **Dark Mode:** We will use CSS variables in `:root` and `[data-theme='dark']`. A `ThemeContext` will handle the toggle state and persist it to `localStorage`.
- **Layout:** Simple CSS adjustment to the max-width variables.

## 4. Implementation Tasks

### Step 1: Language & Theme Contexts (`web/src/contexts/`)
- Create `LanguageContext.tsx`:
  - Support `ko` and `en`.
  - Provide a `toggleLanguage` function.
  - Persist to `localStorage`.
- Create `ThemeContext.tsx`:
  - Support `light` and `dark`.
  - Provide a `toggleTheme` function.
  - Apply `data-theme` attribute to `document.documentElement`.
  - Persist to `localStorage`.

### Step 2: Content Logic Updates (`web/src/lib/content.ts` & `web/src/types/content.ts`)
- Update `ContentFrontmatter` type to include `lang?: 'ko' | 'en'`.
- Update `coerceFrontmatter` to handle the `lang` field.
- Update `getDocumentsByCollection` and `getDocument` to accept an optional `lang` parameter for filtering.

### Step 3: UI Implementation (`web/src/components/Shell.tsx` & `web/src/App.css`)
- **Topbar:**
  - Add a **Language Toggle** (e.g., "KO / EN").
  - Add a **Theme Toggle** (Sun/Moon icon or text).
- **Layout Expansion:**
  - Increase `.topbar__inner`, `.page`, and `.footer` max-width from `1200px` to `1400px`.
  - Increase `.content-container` (article view) max-width from `800px` to `900px` for better readability at scale.

### Step 4: Dark Mode CSS (`web/src/index.css`)
- Define the dark theme colors under `[data-theme='dark']`:
  - `--bg`: `#020617` (Deep Slate)
  - `--bg-elevated`: `#0f172a`
  - `--bg-muted`: `#1e293b`
  - `--line`: `#334155`
  - `--text-main`: `#f8fafc`
  - `--text-body`: `#cbd5e1`
  - `--text-soft`: `#94a3b8`
  - `--accent`: `#f8fafc`
  - `--accent-soft`: `#1e293b`

## 5. Acceptance Criteria
- User can toggle between Korean and English.
- Content lists only show documents matching the selected language (or fall back gracefully).
- Dark mode correctly applies across all pages, with smooth transitions.
- The website feels wider and more expansive on large displays.
- Language and theme preferences are remembered after a page refresh.