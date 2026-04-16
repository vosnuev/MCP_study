# AI Agent Study Portal

Welcome to the AI Agent Study Portal web interface! This site is a Markdown-powered static site built to host our study notes, member profiles, and collaborative content.

## How It Works
We believe in a frictionless contribution process. There's no database or complex CMS. **The entire site is powered by Markdown files.** 
When you add or update a Markdown file in the `src/content/` directory, the website automatically parses the frontmatter and content, rendering it as a full webpage using our custom minimal tech-blog aesthetic.

## How to Contribute

To add your study notes or update your member profile:

1. **Clone the Repository:** Pull the latest changes from the main branch.
2. **Navigate to the Content Directory:** Go to `web/src/content/`.
3. **Choose the Right Collection:**
   - `/notes/`: For weekly study notes, research, and deep dives.
   - `/members/`: For team member profiles.
   - `/templates/`: For standardized blueprints.
4. **Create a Markdown File:** Create a new `.md` file. You can organize files into folders if you need to include local images (e.g., `/notes/my-new-topic/index.md` and `/notes/my-new-topic/diagram.png`).
5. **Add Frontmatter:** Every file *must* begin with YAML frontmatter (see the specification below).
6. **Write Your Content:** Use standard GitHub-flavored Markdown.
7. **Submit a Pull Request:** Commit your changes and open a PR. Once merged, your content is live!

### Frontmatter Specification

Every Markdown file must start with a YAML block enclosed by `---`.

#### Study Notes (`/notes/`)
```yaml
---
title: "The Architecture of Agentic RAG"
summary: "A deep dive into how agents use retrieval augmented generation to reason."
author: "Your Name"
week: 4
tags: ["RAG", "Agents", "Architecture"]
updatedAt: "2026-04-16"
---
```

#### Member Profiles (`/members/`)
```yaml
---
title: "Iwon Bin"
summary: "AI Engineer & Researcher"
role: "Study Organizer"
tags: ["Python", "React", "LLMs"]
---
```

**Available Fields:**
- `title` (String): The main headline of the page.
- `summary` (String): A short excerpt shown on list cards and underneath the title.
- `author` (String): The name of the writer.
- `week` (Number): The study week number this note corresponds to.
- `tags` (Array of Strings): Categorization tags.
- `role` (String): Used primarily for member profiles.
- `updatedAt` (String): Last modification date.
- `order` (Number): Optional sorting order.

## Local Development

If you want to preview your changes locally before submitting a PR:

```bash
cd web
npm install # or bun install / pnpm install
npm run dev
```
This will start a local development server (usually at `http://localhost:5173`).

## Design System

Our UI uses a modern, minimal, high-contrast aesthetic:
- **Typography:** `Outfit` for bold, geometric headings. `Inter` for clean, highly readable body text.
- **Colors:** A sleek Slate and White palette with dark Slate 900 (`#0f172a`) text for maximum legibility.
- **Images:** Standard Markdown images `![alt](./image.png)` are automatically styled with rounded corners and subtle shadows.

*Happy writing and studying!*