# PRD 02: Home Page Redesign

## 1. Objective
Redesign the `HomePage.tsx` to reflect the "Enjooy" modern blog landing page aesthetic, utilizing large bold typography, high contrast, and clean card grids.

## 2. Reference Material
- **Target Style:** Tech-blog landing page. Focus on whitespace, clean lines, and legible content presentation.
- **Reference Image:** Enjooy Blog Landing Page.

## 3. Feasibility & Architecture
- **Feasibility:** High. We will update the HTML structure within `HomePage.tsx` and the corresponding CSS classes in `App.css`. The existing content-fetching logic (`getDocumentsByCollection`) remains unchanged.

## 4. Implementation Tasks

### Step 1: Hero Section (`web/src/pages/HomePage.tsx` & `web/src/App.css`)
- **Layout:** Grid, 2 columns (Content left, Info Cards right). On mobile, stack them vertically.
- **Content Side (`.hero-content`):**
  - **Label:** Small, bold, uppercase tracking (`.section-label`).
  - **Heading (h1):** Large clamp size, "Outfit" font, tight line-height, bold.
  - **Subtext (p):** Medium size (1.125rem), "Inter" font, Slate 700 color.
  - **Actions:** 
    - Primary Button (`.button-link--primary`): Dark background (Slate 900), white text, rounded corners.
    - Secondary Button (`.button-link--secondary`): Transparent background, dark outline, dark text.
    - Hover states: Subtle translation and shadow on primary; background tint on secondary.

### Step 2: Aside Info Cards (`.hero-aside`)
- **Structure:** Stacked vertically.
- **Styling (`.info-card`):** Light background (`--bg-muted`), thin border, rounded corners, subtle hover effect (e.g., translation).
- **Labels (`.template-chip`):** Small, bold, uppercase text.

### Step 3: Content Grids (`.section-grid`)
- **Layout:** 3 columns on desktop, 1 on mobile.
- **List Cards (`.list-card`):** 
  - Bold heading.
  - **List Items (`.list-item`):** Flex column, bottom border separator instead of full box border.
  - **Hover State:** Bold title changes to softer color to indicate interactability.
  - **Meta (`.list-item__meta`):** Small, slate 500 text for author/date.
  - **Summary (`.list-item__summary`):** Line-clamped to 2 lines, "Inter" font.

## 5. Acceptance Criteria
- Hero section uses the new typography and button styles.
- Content lists display with clean dividers rather than full borders.
- Hover states provide clear, subtle feedback.
- The layout stacks gracefully on screens < 1024px.