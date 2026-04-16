import { Link } from "react-router-dom"
import { getDocumentsByCollection } from "../lib/content"
import type { ContentDocument } from "../types/content"
import { useLanguage } from "../contexts/LanguageContext"

const translations = {
  ko: {
    hero: {
      label: "SKN 28 AI 에이전트 스터디",
      title: "AI 에이전트의 핵심을 파고들다",
      desc: "우리는 차세대 AI 엔지니어를 꿈꾸는 대학생들입니다. 기초 아키텍처부터 실전 Agentic RAG까지, 8주간의 치열한 학습 기록을 포트폴리오로 담았습니다.",
      ctaPrimary: "학습 결과물 보기",
      ctaSecondary: "인재 풀 탐색",
    },
    sections: {
      research: "주간 연구 기록",
      team: "준비된 인재들",
      blueprints: "엔지니어링 청사진",
    },
    featuredLabel: "최신 주요 연구",
    readMore: "학습 내용 자세히 보기",
  },
  en: {
    hero: {
      label: "SKN 28 AI Agent Study",
      title: "Deep Dive into the AI Agent Stack",
      desc: "We are a collective of aspiring AI engineers. From core architecture to production-grade Agentic RAG, this portal documents our 8-week journey of technical growth.",
      ctaPrimary: "Explore Learnings",
      ctaSecondary: "Meet the Talent",
    },
    sections: {
      research: "Weekly Research",
      team: "Available Talent",
      blueprints: "Engineering Blueprints",
    },
    featuredLabel: "Featured Research",
    readMore: "Read Case Study",
  },
}

function FeaturedCard({ note, language }: { note: ContentDocument; language: "ko" | "en" }) {
  const t = translations[language]
  return (
    <Link to={note.route} className="featured-card">
      <span className="featured-card__meta">{t.featuredLabel} • Week {note.frontmatter.week}</span>
      <h3>{note.title}</h3>
      <p>{note.summary}</p>
      <div style={{ marginTop: 'auto', paddingTop: '32px' }}>
        <span className="section-label" style={{ marginBottom: 0, color: 'var(--accent)' }}>{t.readMore} →</span>
      </div>
    </Link>
  )
}

function ResearchGrid({ notes }: { notes: ContentDocument[] }) {
  return (
    <div className="research-grid">
      {notes.map((note) => (
        <Link key={note.slug} to={note.route} className="research-item">
          <div className="research-item__meta">Week {note.frontmatter.week} • by {note.frontmatter.author}</div>
          <h3 className="research-item__title">{note.title}</h3>
          <p className="research-item__summary">{note.summary}</p>
        </Link>
      ))}
    </div>
  )
}

function TeamGrid({ members, language }: { members: ContentDocument[]; language: "ko" | "en" }) {
  return (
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
          <h3 className="team-card__name">{member.title}</h3>
          <span className="team-card__role">{member.frontmatter.role || (language === "ko" ? "신입 엔지니어" : "Aspiring Engineer")}</span>
          <p className="team-card__summary">{member.summary}</p>
        </Link>
      ))}
    </div>
  )
}

function BlueprintsList({ templates }: { templates: ContentDocument[] }) {
  return (
    <div className="blueprints-list">
      {templates.map((template) => (
        <Link key={template.slug} to={template.route} className="blueprint-item">
          <span className="blueprint-title">{template.title}</span>
          <span className="section-label" style={{ marginBottom: 0 }}>View Blueprint →</span>
        </Link>
      ))}
    </div>
  )
}

export function HomePage() {
  const { language } = useLanguage()
  const notes = getDocumentsByCollection("notes", language)
  const members = getDocumentsByCollection("members", language)
  const templates = getDocumentsByCollection("templates", language)
  
  const t = translations[language]
  const featuredNote = notes[0]
  const remainingNotes = notes.slice(1)

  return (
    <>
      <section className="hero-panel">
        <div className="hero-content">
          <span className="section-label">{t.hero.label}</span>
          <h1>{t.hero.title}</h1>
          <p>{t.hero.desc}</p>
          <div className="hero-actions">
            <Link className="button-link button-link--primary" to={featuredNote?.route ?? "/"}>
              {t.hero.ctaPrimary}
            </Link>
            <Link className="button-link button-link--secondary" to="/members/iwonbin">
              {t.hero.ctaSecondary}
            </Link>
          </div>
        </div>

        <div className="hero-visual">
          {featuredNote && <FeaturedCard note={featuredNote} language={language} />}
        </div>
      </section>

      <div className="homepage-sections">
        <section id="research">
          <h2 className="section-title-large">{t.sections.research}</h2>
          <ResearchGrid notes={remainingNotes} />
        </section>
        
        <section id="team">
          <h2 className="section-title-large">{t.sections.team}</h2>
          <TeamGrid members={members} language={language} />
        </section>

        <section id="blueprints">
          <h2 className="section-title-large">{t.sections.blueprints}</h2>
          <BlueprintsList templates={templates} />
        </section>
      </div>
    </>
  )
}
