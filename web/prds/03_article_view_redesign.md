# PRD 03: Editorial Article View Redesign

## 1. Objective
Refine the article reading experience (`ContentPage.tsx` and `MarkdownArticle.tsx`) to match a high-end, editorial layout. Focus on a centered, narrow reading column, sophisticated typography, and a prominent author/meta section.

## 2. Reference Material
- **Target Style:** Editorial layout. High readability, generous whitespace, large readable font sizes (1.1rem+ for body text).
- **Reference Image:** Enjooy Blog Landing Page (especially the article detail view implied by such designs).

## 3. Feasibility & Architecture
- **Feasibility:** High. The markdown is already parsed via `react-markdown`. We only need to adjust the container HTML structure and apply specific CSS to `.markdown-body` child elements.

## 4. Implementation Tasks

### Step 1: Article Header Structure (`web/src/pages/ContentPage.tsx`)
- **Container (`.content-container`):** Max-width 800px, centered.
- **Breadcrumbs (`.breadcrumbs`):** Clean navigation back to "Home / [Category]".
- **Article Header (`.article-header`):**
  - **Title (h1):** Massive size (e.g., 3rem), bold "Outfit", very tight tracking.
  - **Excerpt/Summary (`.article-excerpt`):** Slightly larger text (1.25rem), Slate 500.
  - **Author Card (`.article-author-card`):**
    - Flex row.
    - Avatar circle (fallback to initial).
    - Author Name (bold).
    - Date & Read Time (small, Slate 500 text separated by a dot).

### Step 2: Markdown Typography (`web/src/components/MarkdownArticle.tsx` & `web/src/App.css`)
- **Body Text (`.markdown-body`):**
  - Font: "Inter".
  - Font Size: `1.1rem` (or `18px`).
  - Line Height: `1.8` (for excellent readability).
  - Color: Slate 700 (`#334155`).
- **Headings (h2, h3):**
  - Font: "Outfit".
  - Color: Slate 900 (`#0f172a`).
  - Margins: Large top margin (`48px`), standard bottom margin (`20px`) to enforce hierarchy.
- **Blockquotes (`blockquote`):**
  - Left border (accent color).
  - Italicized text or slightly muted background.
- **Images (`img`):**
  - Full width.
  - Rounded corners (`--radius-lg`).
  - Subtle shadow to lift them off the page.

### Step 3: Article Footer (`.article-footer`)
- **Tags (`.article-tags`):** Display document tags as pill-shaped elements with subtle borders or light backgrounds.

## 5. Acceptance Criteria
- Article content is centered with a max-width of ~800px.
- Typography scale clearly differentiates H1, H2, H3, and Body text using the specified fonts.
- Author and meta-information are styled as a distinct "card" below the title.
- Markdown elements (lists, quotes, images) render cleanly within the new design system.