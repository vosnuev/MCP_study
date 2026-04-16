# PRD 06: Recruiter-First Editorial Landing Page

## 1. Objective
Transform the portal from a generic study site into a high-end "Learning Portfolio" that impresses recruiters. The design must look like a premium tech magazine, highlighting the depth of study and the caliber of the students (new grads).

## 2. Reference Material
- **Core Aesthetic:** Enjooy Editorial Image (High-end magazine layout).
- **Typography:** Massive headings, clean metadata, lots of negative space.
- **Goal:** "Show-off" learnings, not just list files.

## 3. Feasibility & Architecture
- **Feasibility:** High. We will use the existing content logic but dramatically change the visual presentation in `HomePage.tsx`.
- **Content Strategy:** 
  - Treat "Study Notes" as "Case Studies".
  - Treat "Members" as "Available Talent".
  - Treat "Templates" as "Engineering Blueprints".

## 4. Implementation Tasks

### Step 1: Copywriting Overhaul
- **Hero Title:** "Mastering the AI Stack: A Student Collective" or "Building the Future of Agents: Our 8-Week Deep Dive".
- **Hero Subtext:** "We are the SKN 28 cohort. Documenting our transition from foundations to advanced agentic RAG with engineering rigor."
- **Section Headers:** "Weekly Research", "Available Talent", "System Blueprints".

### Step 2: High-End Hero Section (`HomePage.tsx`)
- **Layout:** 2-column split (60/40).
- **Left Column:** 
  - Massive, dominant H1 (`font-size: 5rem`, `font-weight: 800`).
  - Professional subtext with high line-height.
  - Premium action buttons (larger, cleaner).
- **Right Column:** 
  - A "Featured Result" card. This card represents the latest or most significant study note. It should have a large preview area, bold category label, and a "Read the Case Study" feel.

### Step 3: "Bento" Grid for Research (`HomePage.tsx`)
- Use a non-uniform grid to make the notes look like significant projects.
- The first note should take up more space (featured).
- Others follow in a clean, high-contrast list or grid.

### Step 4: Visual Polish (`App.css`)
- **Typography:** Increase `H1` to `clamp(3.5rem, 8vw, 6rem)`. Use `letter-spacing: -0.05em`.
- **Negative Space:** Increase section gaps to `160px` on desktop.
- **Card Treatment:** Remove all borders except for very subtle dividers or soft shadows (`--shadow-lg`). Focus on "Content as UI".
- **Color Pop:** Add a sophisticated accent color (e.g., a specific Indigo or Slate 950) if needed to break the monotony.

## 5. Acceptance Criteria
- The landing page looks like a high-end editorial site (e.g., Linear, Stripe, or a design magazine).
- The copy explicitly addresses "Learning", "Research", and "New Grad Talent".
- The "Latest Note" is prominently featured as a hero element.
- The site feels "expensive" and "polished" enough to show to a hiring manager.