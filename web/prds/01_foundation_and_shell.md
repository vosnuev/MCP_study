# PRD 01: Foundation & Application Shell Redesign

## 1. Objective
Establish the core design tokens (typography, colors, spacing) and build the global application shell (Header and Footer) based on the minimal, high-contrast "Enjooy" Dribbble reference.

## 2. Reference Material
- **Target Style:** Modern, minimal, clean tech-blog.
- **Reference Image:** Enjooy Blog Landing Page (https://dribbble.com/shots/25105038-Enjooy-Blog-Landing-page)

## 3. Feasibility & Architecture
- **Feasibility:** High. The project uses standard CSS and React components. We can easily swap out CSS variables, import new fonts, and adjust the JSX markup in `Shell.tsx` without touching business logic.
- **Tech Stack:** React, React Router, Vanilla CSS.

## 4. Implementation Tasks

### Step 1: Base Design Tokens (`web/src/index.css`)
- **Fonts:** 
  - Import Google Fonts: `Outfit` (weights 400, 500, 600, 700, 800) for Headings and Brand.
  - Import Google Font: `Inter` (weights 400, 500, 600) for Body text.
- **Color Palette (CSS Variables):**
  - Backgrounds: White (`#ffffff`) for main, very light slate (`#f8fafc`) for elevated/muted areas.
  - Text: Slate 900 (`#0f172a`) for main headings, Slate 700 (`#334155`) for body, Slate 500 (`#64748b`) for soft text.
  - Borders/Lines: Slate 200 (`#e2e8f0`).
- **Radii & Shadows:**
  - Define varying border radii (`--radius-sm` to `--radius-xl`).
  - Define subtle box-shadows.

### Step 2: Global Shell Layout (`web/src/App.css` & `web/src/components/Shell.tsx`)
- **App Shell (`.app-shell`):** Flex column, minimum height 100vh.
- **Topbar (`.topbar`):** 
  - Sticky positioning.
  - Minimalist design: White background with opacity and `backdrop-filter: blur(12px)`.
  - Brand area: "Outfit" font, bold, dark color.
  - Navigation: Clean links, bold on hover/active.
- **Main Content (`.page`):** Flex-grow, centered with a max-width (e.g., 1200px).
- **Footer (`.footer`):** Simple, centered text at the bottom.

## 5. Acceptance Criteria
- Fonts load correctly and apply to the root element.
- The top navigation bar stays sticky on scroll, blurring the background.
- The overall page structure stretches to fill the viewport height.