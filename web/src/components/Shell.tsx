import { Link, NavLink, Outlet, useNavigate } from "react-router-dom"
import { useLanguage } from "../contexts/LanguageContext"
import { useTheme } from "../contexts/ThemeContext"
import { Search, Moon, Sun, Users } from "lucide-react"
import { useState } from "react"

export function Shell() {
  const { language, toggleLanguage } = useLanguage()
  const { theme, toggleTheme } = useTheme()
  const [isSearchOpen, setIsSearchOpen] = useState(false)
  const navigate = useNavigate()

  const t = {
    ko: {
      home: "홈",
      notes: "주간 학습 기록",
      owners: "만든 이들",
      searchPlaceholder: "기록 검색...",
      footer: "© 2026 AI 에이전트 스터디 그룹 • 실전적인 이해를 위한 기록",
    },
    en: {
      home: "Home",
      notes: "Weekly Notes",
      owners: "Owners",
      searchPlaceholder: "Search notes...",
      footer: "© 2026 AI Agent Study Group • Recording for deeper understanding",
    },
  }[language]

  return (
    <div className="app-shell min-h-screen flex flex-col">
      <header className="topbar">
        <div className="topbar__inner">
          <Link className="brand group" to="/">
            <span className="brand__eyebrow group-hover:text-accent-strong transition-colors">SKN 28 Study</span>
            <span className="brand__title">Portal</span>
          </Link>

          <nav className="nav" aria-label="Main">
            <div className="hidden md:flex items-center gap-8">
              <NavLink to="/" className={({ isActive }) => isActive ? "active" : ""}>{t.home}</NavLink>
              <NavLink to="/notes/agent-study-kickoff" className={({ isActive }) => isActive ? "active" : ""}>{t.notes}</NavLink>
              <a href="#team" onClick={(e) => {
                e.preventDefault();
                const el = document.getElementById('team');
                if (el) el.scrollIntoView({ behavior: 'smooth' });
                else navigate('/#team');
              }}>{t.owners}</a>
            </div>
            
            <div className="nav-controls border-l pl-6 border-line ml-4">
              <div className="relative flex items-center">
                <input 
                  type="text" 
                  placeholder={t.searchPlaceholder}
                  className="bg-muted border border-line rounded-full py-1.5 px-4 pl-10 text-sm focus:outline-none focus:ring-2 focus:ring-accent/20 w-32 md:w-48 transition-all focus:w-64"
                />
                <Search size={14} className="absolute left-4 text-text-soft" />
              </div>

              <button className="control-btn" onClick={toggleLanguage} title="Switch Language">
                {language === "ko" ? "EN" : "KO"}
              </button>
              
              <button className="control-btn" onClick={toggleTheme} aria-label="Toggle theme">
                {theme === "light" ? <Moon size={18} /> : <Sun size={18} />}
              </button>
            </div>
          </nav>
        </div>
      </header>

      <main className="page flex-1">
        <Outlet />
      </main>

      <footer className="footer py-12 border-t border-line bg-muted/30">
        <div className="footer__inner flex flex-col items-center gap-4">
          <div className="flex items-center gap-2 font-heading font-bold text-xl">
            <Users size={20} className="text-accent" />
            <span>AI Agent Study</span>
          </div>
          <p className="text-text-soft font-medium">{t.footer}</p>
        </div>
      </footer>
    </div>
  )
}
