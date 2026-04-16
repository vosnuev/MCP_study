import { Link, NavLink, Outlet } from "react-router-dom"
import { getDocumentsByCollection } from "../lib/content"
import { useLanguage } from "../contexts/LanguageContext"
import { useTheme } from "../contexts/ThemeContext"

export function Shell() {
  const { language, toggleLanguage } = useLanguage()
  const { theme, toggleTheme } = useTheme()
  const notes = getDocumentsByCollection("notes", language)

  const t = {
    ko: {
      home: "홈",
      latest: "최신 노트",
      team: "팀",
      footer: "© 2026 AI 에이전트 스터디 그룹 • Markdown & React 기반",
    },
    en: {
      home: "Home",
      latest: "Latest Note",
      team: "Team",
      footer: "© 2026 AI Agent Study Group • Powered by Markdown & React",
    },
  }[language]

  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="topbar__inner">
          <Link className="brand" to="/">
            <span className="brand__eyebrow">SKN 28 AI Agent Study</span>
            <span className="brand__title">Study Portal</span>
          </Link>

          <nav className="nav" aria-label="Main">
            <NavLink to="/">{t.home}</NavLink>
            <NavLink to={notes[0]?.route ?? "/"}>{t.latest}</NavLink>
            <NavLink to="/members/iwonbin">{t.team}</NavLink>
            
            <div className="nav-controls">
              <button className="control-btn" onClick={toggleLanguage}>
                {language === "ko" ? "EN" : "KO"}
              </button>
              <button className="control-btn" onClick={toggleTheme} aria-label="Toggle theme">
                {theme === "light" ? "🌙" : "☀️"}
              </button>
            </div>
          </nav>
        </div>
      </header>

      <main className="page">
        <Outlet />
      </main>

      <footer className="footer">
        <div className="footer__inner">
          <p>{t.footer}</p>
        </div>
      </footer>
    </div>
  )
}
