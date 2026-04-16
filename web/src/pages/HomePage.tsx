import { Link } from "react-router-dom"
import { getDocumentsByCollection } from "../lib/content"
import type { ContentDocument } from "../types/content"
import { useLanguage } from "../contexts/LanguageContext"
import Team from "../components/ui/team"
import { ArrowRight, BookOpen, Layout, Search } from "lucide-react"
import { useState, useMemo } from "react"

const translations = {
  ko: {
    hero: {
      label: "AI 에이전트 시스템 기록",
      title: "더 나은 이해를 위한 실전 기록",
      desc: "우리는 AI 에이전트 시스템의 동작 원리를 더 깊이 이해하기 위해 학습 과정을 기록하고 있습니다. 기초부터 최신 기술까지 지속적인 여정을 담습니다.",
      ctaPrimary: "학습 기록 읽기",
      ctaSecondary: "팀원 소개",
    },
    sections: {
      research: "주간 학습 기록",
      blueprints: "엔지니어링 청사진",
    },
    search: {
      placeholder: "주제, 키워드 또는 주차별 기록 검색...",
      noResults: "검색 결과가 없습니다.",
    },
    readMore: "자세히 보기",
  },
  en: {
    hero: {
      label: "Recording AI Agent Systems",
      title: "Documenting for Deeper Understanding",
      desc: "We are recording our learning process to gain a deeper understanding of AI agent systems. An ongoing journey from foundations to advanced techniques.",
      ctaPrimary: "Read Study Notes",
      ctaSecondary: "Meet the Team",
    },
    sections: {
      research: "Weekly Study Notes",
      blueprints: "Engineering Blueprints",
    },
    search: {
      placeholder: "Search topics, keywords, or weeks...",
      noResults: "No notes found matching your search.",
    },
    readMore: "Read More",
  },
}

function NoteCard({ note, language }: { note: ContentDocument; language: "ko" | "en" }) {
  const t = translations[language]
  return (
    <Link to={note.route} className="group block p-8 bg-elevated border border-line rounded-2xl transition-all duration-300 hover:shadow-xl hover:-translate-y-1 hover:border-accent/30">
      <div className="flex items-center gap-3 mb-6 text-sm font-bold text-text-soft uppercase tracking-widest">
        <span className="bg-accent-soft text-accent px-3 py-1 rounded-full">Week {note.frontmatter.week}</span>
        <span>•</span>
        <span>{note.frontmatter.author}</span>
      </div>
      <h3 className="text-2xl font-bold text-text-main mb-4 group-hover:text-accent transition-colors font-heading leading-tight">{note.title}</h3>
      <p className="text-text-body line-clamp-2 text-lg mb-8 leading-relaxed">{note.summary}</p>
      <div className="flex items-center text-accent font-bold text-sm">
        {t.readMore} <ArrowRight size={16} className="ml-2 group-hover:translate-x-1 transition-transform" />
      </div>
    </Link>
  )
}

export function HomePage() {
  const { language } = useLanguage()
  const notes = getDocumentsByCollection("notes", language)
  const members = getDocumentsByCollection("members", language)
  const templates = getDocumentsByCollection("templates", language)
  
  const [searchQuery, setSearchQuery] = useState("")
  const t = translations[language]

  const filteredNotes = useMemo(() => {
    if (!searchQuery.trim()) return notes
    const q = searchQuery.toLowerCase()
    return notes.filter(n => 
      n.title.toLowerCase().includes(q) || 
      n.summary.toLowerCase().includes(q) || 
      (typeof n.frontmatter.tags === 'string' && n.frontmatter.tags.toLowerCase().includes(q)) ||
      (Array.isArray(n.frontmatter.tags) && n.frontmatter.tags.some(tag => tag.toLowerCase().includes(q))) ||
      `week ${n.frontmatter.week}`.includes(q)
    )
  }, [notes, searchQuery])

  return (
    <div className="space-y-32">
      {/* Hero Section */}
      <section className="relative py-20 overflow-hidden">
        <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full -z-10 opacity-30 pointer-events-none">
          <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] bg-accent-soft rounded-full blur-[120px]" />
          <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] bg-blue-500/10 rounded-full blur-[120px]" />
        </div>

        <div className="max-w-4xl mx-auto text-center space-y-10 px-6">
          <span className="section-label bg-accent/5 text-accent px-4 py-1.5 rounded-full inline-block">{t.hero.label}</span>
          <h1 className="text-6xl md:text-8xl font-black text-text-main font-heading leading-[0.9] tracking-tighter">
            {t.hero.title}
          </h1>
          <p className="text-xl md:text-2xl text-text-body max-w-2xl mx-auto font-medium leading-relaxed">
            {t.hero.desc}
          </p>
          <div className="flex flex-wrap justify-center gap-6 pt-4">
            <a href="#notes" className="button-link button-link--primary shadow-2xl shadow-accent/20">
              {t.hero.ctaPrimary}
            </a>
            <a href="#team" className="button-link button-link--secondary">
              {t.hero.ctaSecondary}
            </a>
          </div>
        </div>
      </section>

      {/* Search & Notes Section */}
      <section id="notes" className="scroll-mt-32">
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-8 mb-16 px-6">
          <div className="space-y-4">
            <div className="flex items-center gap-3 text-accent">
              <BookOpen size={24} />
              <span className="text-sm font-black uppercase tracking-[0.2em]">{t.sections.research}</span>
            </div>
            <h2 className="text-5xl md:text-6xl font-black text-text-main font-heading tracking-tight">{t.sections.research}</h2>
          </div>
          
          <div className="relative w-full md:w-96">
            <Search className="absolute left-5 top-1/2 -translate-y-1/2 text-text-soft" size={20} />
            <input 
              type="text" 
              placeholder={t.search.placeholder}
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="w-full pl-14 pr-6 py-4 bg-muted border border-line rounded-2xl focus:outline-none focus:ring-2 focus:ring-accent/20 text-lg transition-all"
            />
          </div>
        </div>

        {filteredNotes.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-8 px-6">
            {filteredNotes.map(note => (
              <NoteCard key={note.slug} note={note} language={language} />
            ))}
          </div>
        ) : (
          <div className="text-center py-32 bg-muted/30 rounded-3xl border border-dashed border-line mx-6">
            <p className="text-xl text-text-soft font-medium">{t.search.noResults}</p>
          </div>
        )}
      </section>

      {/* Team Section */}
      <div id="team" className="scroll-mt-32">
        <Team members={members} language={language} />
      </div>

      {/* Blueprints Section */}
      <section id="blueprints" className="px-6 pb-20">
        <div className="space-y-4 mb-16">
          <div className="flex items-center gap-3 text-accent">
            <Layout size={24} />
            <span className="text-sm font-black uppercase tracking-[0.2em]">{t.sections.blueprints}</span>
          </div>
          <h2 className="text-5xl md:text-6xl font-black text-text-main font-heading tracking-tight">{t.sections.blueprints}</h2>
        </div>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {templates.map((template) => (
            <Link key={template.slug} to={template.route} className="flex items-center justify-between p-8 bg-elevated border border-line rounded-2xl hover:border-accent/30 transition-all group">
              <span className="text-xl font-bold text-text-main font-heading">{template.title}</span>
              <ArrowRight size={20} className="text-text-soft group-hover:text-accent group-hover:translate-x-1 transition-all" />
            </Link>
          ))}
        </div>
      </section>
    </div>
  )
}
