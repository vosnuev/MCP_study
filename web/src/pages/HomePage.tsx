import { Link } from "react-router-dom"
import { getDocumentsByCollection } from "../lib/content"
import type { ContentCollection, ContentDocument } from "../types/content"

const collectionCopy: Record<
  ContentCollection,
  {
    label: string
    description: string
  }
> = {
  notes: {
    label: "Study Notes",
    description: "Deep dives into AI agents and system architecture.",
  },
  members: {
    label: "Members",
    description: "Meet the experts exploring the future of agents.",
  },
  templates: {
    label: "Templates",
    description: "Standardized blueprints for knowledge sharing.",
  },
}

function ContentList({ collection, documents }: { collection: ContentCollection; documents: ContentDocument[] }) {
  const copy = collectionCopy[collection]

  return (
    <section className="list-card">
      <span className="section-label">{copy.label}</span>
      <h2>{copy.description}</h2>
      <div className="list">
        {documents.map((document) => (
          <Link className="list-item" key={document.route} to={document.route}>
            <div className="list-item__meta">
              {document.frontmatter.week ? <span>Week {document.frontmatter.week}</span> : null}
              {document.frontmatter.author ? <span>by {document.frontmatter.author}</span> : null}
            </div>
            <span className="list-item__title">{document.title}</span>
            <p className="list-item__summary">{document.summary}</p>
          </Link>
        ))}
      </div>
    </section>
  )
}

function TeamGrid({ members }: { members: ContentDocument[] }) {
  return (
    <section className="team-section">
      <span className="section-label">Our Team</span>
      <h2 className="team-section-title">Meet the Experts</h2>
      <div className="team-grid">
        {members.map((member) => (
          <Link key={member.slug} to={member.route} className="team-card">
            <div className="team-card__avatar">
              {member.frontmatter.avatarUrl ? (
                <img src={member.frontmatter.avatarUrl} alt={member.title} />
              ) : (
                <span>{member.title[0]}</span>
              )}
            </div>
            <div className="team-card__content">
              <h3 className="team-card__name">{member.title}</h3>
              <span className="team-card__role">{member.frontmatter.role || "Member"}</span>
              <p className="team-card__summary">{member.summary}</p>
              <div className="team-card__social">
                {member.frontmatter.github && (
                  <span className="social-icon">GH</span>
                )}
                {member.frontmatter.linkedin && (
                  <span className="social-icon">LI</span>
                )}
                {member.frontmatter.twitter && (
                  <span className="social-icon">TW</span>
                )}
              </div>
            </div>
          </Link>
        ))}
      </div>
    </section>
  )
}

export function HomePage() {
  const notes = getDocumentsByCollection("notes")
  const members = getDocumentsByCollection("members")
  const templates = getDocumentsByCollection("templates")

  return (
    <>
      <section className="hero-panel">
        <div className="hero-content">
          <span className="section-label">AI Agent Study Portal</span>
          <h1>Architecting the Future of AI Agents</h1>
          <p>
            Welcome to our collaborative study space. We document our journey from core foundations to advanced agentic RAG and beyond, all powered by a simple Markdown-first workflow.
          </p>
          <div className="hero-actions">
            <Link className="button-link button-link--primary" to={notes[0]?.route ?? "/"}>
              Explore Study Notes
            </Link>
            <Link className="button-link button-link--secondary" to="/members/iwonbin">
              Meet the Team
            </Link>
          </div>
        </div>

        <aside className="hero-aside">
          <div className="info-card">
            <span className="template-chip">Markdown-First</span>
            <p>
              Every page is a simple Markdown file. No database, no complex CMS. Just Git and content.
            </p>
          </div>
          <div className="info-card">
            <span className="template-chip">Agentic Insights</span>
            <p>
              Focused on structural engineering for AI systems, MCP, and advanced context strategies.
            </p>
          </div>
          <div className="info-card">
            <span className="template-chip">Open Collaboration</span>
            <p>
              Contribution is as easy as a Pull Request. Built for engineers, by engineers.
            </p>
          </div>
        </aside>
      </section>

      <div className="homepage-sections">
        <section className="main-content-grid">
          <ContentList collection="notes" documents={notes} />
          <ContentList collection="templates" documents={templates} />
        </section>
        
        <TeamGrid members={members} />
      </div>
    </>
  )
}
