import { Link } from "react-router-dom"
import { getDocumentsByCollection } from "../lib/content"
import type { ContentCollection, ContentDocument } from "../types/content"
import { useLanguage } from "../contexts/LanguageContext"

const translations = {
  ko: {
    hero: {
      label: "AI 에이전트 스터디 포털",
      title: "AI 에이전트의 미래를 설계하다",
      desc: "협력적인 스터디 공간에 오신 것을 환영합니다. 핵심 기초부터 고급 에이전트 RAG까지, 모든 과정을 Markdown 기반 워크플로우로 기록합니다.",
      ctaPrimary: "스터디 노트 탐색",
      ctaSecondary: "팀원 소개",
    },
    aside: [
      { chip: "Markdown 우선", desc: "모든 페이지는 단순한 Markdown 파일입니다. 데이터베이스 없이 Git과 콘텐츠만으로 운영됩니다." },
      { chip: "에이전트 통찰", desc: "AI 시스템의 구조적 엔지니어링, MCP, 고급 컨텍스트 전략에 집중합니다." },
      { chip: "열린 협업", desc: "Pull Request만으로 누구나 기여할 수 있습니다. 엔지니어를 위해 엔지니어가 만들었습니다." },
    ],
    collections: {
      notes: { label: "스터디 노트", desc: "AI 에이전트 및 시스템 아키텍처 심층 분석" },
      members: { label: "멤버", desc: "에이전트의 미래를 탐구하는 전문가들" },
      templates: { label: "템플릿", desc: "지식 공유를 위한 표준화된 청사진" },
    },
    teamTitle: "전문가 그룹",
  },
  en: {
    hero: {
      label: "AI Agent Study Portal",
      title: "Architecting the Future of AI Agents",
      desc: "Welcome to our collaborative study space. We document our journey from core foundations to advanced agentic RAG and beyond, all powered by a simple Markdown-first workflow.",
      ctaPrimary: "Explore Study Notes",
      ctaSecondary: "Meet the Team",
    },
    aside: [
      { chip: "Markdown-First", desc: "Every page is a simple Markdown file. No database, no complex CMS. Just Git and content." },
      { chip: "Agentic Insights", desc: "Focused on structural engineering for AI systems, MCP, and advanced context strategies." },
      { chip: "Open Collaboration", desc: "Contribution is as easy as a Pull Request. Built for engineers, by engineers." },
    ],
    collections: {
      notes: { label: "Study Notes", desc: "Deep dives into AI agents and system architecture." },
      members: { label: "Members", desc: "Meet the experts exploring the future of agents." },
      templates: { label: "Templates", desc: "Standardized blueprints for knowledge sharing." },
    },
    teamTitle: "Meet the Experts",
  },
}

function ContentList({ collection, documents, language }: { collection: ContentCollection; documents: ContentDocument[]; language: "ko" | "en" }) {
  const copy = translations[language].collections[collection]

  return (
    <section className="list-card">
      <span className="section-label">{copy.label}</span>
      <h2>{copy.desc}</h2>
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

function TeamGrid({ members, language }: { members: ContentDocument[]; language: "ko" | "en" }) {
  return (
    <section className="team-section">
      <span className="section-label">{language === "ko" ? "팀" : "Our Team"}</span>
      <h2 className="team-section-title">{translations[language].teamTitle}</h2>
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
              <span className="team-card__role">{member.frontmatter.role || (language === "ko" ? "멤버" : "Member")}</span>
              <p className="team-card__summary">{member.summary}</p>
              <div className="team-card__social">
                {member.frontmatter.github && <span className="social-icon">GH</span>}
                {member.frontmatter.linkedin && <span className="social-icon">LI</span>}
                {member.frontmatter.twitter && <span className="social-icon">TW</span>}
              </div>
            </div>
          </Link>
        ))}
      </div>
    </section>
  )
}

export function HomePage() {
  const { language } = useLanguage()
  const notes = getDocumentsByCollection("notes", language)
  const members = getDocumentsByCollection("members", language)
  const templates = getDocumentsByCollection("templates", language)
  
  const t = translations[language]

  return (
    <>
      <section className="hero-panel">
        <div className="hero-content">
          <span className="section-label">{t.hero.label}</span>
          <h1>{t.hero.title}</h1>
          <p>{t.hero.desc}</p>
          <div className="hero-actions">
            <Link className="button-link button-link--primary" to={notes[0]?.route ?? "/"}>
              {t.hero.ctaPrimary}
            </Link>
            <Link className="button-link button-link--secondary" to="/members/iwonbin">
              {t.hero.ctaSecondary}
            </Link>
          </div>
        </div>

        <aside className="hero-aside">
          {t.aside.map((item, i) => (
            <div key={i} className="info-card">
              <span className="template-chip">{item.chip}</span>
              <p>{item.desc}</p>
            </div>
          ))}
        </aside>
      </section>

      <div className="homepage-sections">
        <section className="main-content-grid">
          <ContentList collection="notes" documents={notes} language={language} />
          <ContentList collection="templates" documents={templates} language={language} />
        </section>
        
        <TeamGrid members={members} language={language} />
      </div>
    </>
  )
}
