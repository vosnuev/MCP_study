# PRD 04: Team Introduction Section Redesign

## 1. Objective
Redesign the "Members" section on the Home Page into a modern, card-based team grid. This will replace the generic list view currently used for the `members` collection, giving each study group participant a dedicated, visually appealing profile card.

## 2. Reference Material
- **Target Style:** Clean, grid-based profile cards. Minimalist borders, centered or structured layout, prominent avatars.
- **Reference URL:** [21st.dev Team Component](https://21st.dev/community/components/cnippet_dev/team/default)
- **Theme Constraints:** Must strictly adhere to the current Slate/White color palette and "Outfit" / "Inter" typography established in PRD 01 and PRD 02.

## 3. Feasibility & Architecture
- **Feasibility:** High. We already fetch member documents via `getDocumentsByCollection("members")`. We need to expand the frontmatter schema to support avatars and social links, and then build a new React component (`TeamGrid` or similar) specifically for rendering member data.

## 4. Implementation Tasks

### Step 1: Expand Content Schema (`web/src/types/content.ts`)
- Add the following optional fields to `ContentFrontmatter` to support the new team cards:
  - `avatarUrl?: string` (For the member's profile picture).
  - `github?: string` (For GitHub profile links).
  - `linkedin?: string` (For LinkedIn profile links).
  - `twitter?: string` (For Twitter/X profile links).

### Step 2: Build the `TeamGrid` Component (`web/src/components/TeamGrid.tsx` or within `HomePage.tsx`)
- Create a dedicated component for rendering the members collection instead of using the generic `ContentList`.
- **Layout:** A responsive grid (`grid-template-columns: repeat(auto-fit, minmax(280px, 1fr))`).
- **Member Card Design (`.team-card`):**
  - **Container:** White background (`--bg-elevated`), thin border (`1px solid var(--line)`), rounded corners (`var(--radius-lg)`), and a subtle hover translation/shadow.
  - **Avatar:** A circular image (`border-radius: 50%`) with a consistent size (e.g., 80x80px or 100x100px). If `avatarUrl` is missing, fallback to a styled initial or a default placeholder.
  - **Name:** Large, bold, "Outfit" font (`--text-main`).
  - **Role:** Smaller "Inter" font, italic or medium weight (`--text-soft`), displayed immediately below the name.
  - **Bio/Summary:** A short 2-3 line description (`--text-body`).
  - **Social Links:** A flex row of small icons (GitHub, LinkedIn, Twitter) using SVG or simple text links styled as buttons.

### Step 3: Integrate into Home Page (`web/src/pages/HomePage.tsx` & `web/src/App.css`)
- In `HomePage.tsx`, replace the `<ContentList collection="members" documents={members} />` with the new `TeamGrid` component.
- Ensure the section has a clear, bold section title (e.g., "Meet the Team") styled with "Outfit".
- Add all required CSS classes to `App.css`, utilizing the established CSS variables (e.g., `--radius-md`, `--line`, `--text-main`, `--accent`).

## 5. Acceptance Criteria
- The "Members" section displays as a responsive grid of cards.
- Each card accurately displays the member's name, role, avatar (if provided), and summary.
- The design strictly adheres to the minimal, tech-blog aesthetic (no clashing colors or fonts; use Slate/White palette).
- The frontmatter types are updated to prevent TypeScript errors when new fields are added.