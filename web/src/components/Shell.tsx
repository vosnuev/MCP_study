import { Link, NavLink, Outlet } from "react-router-dom"
import { getDocumentsByCollection } from "../lib/content"

const notes = getDocumentsByCollection("notes")

export function Shell() {
  return (
    <div className="app-shell">
      <header className="topbar">
        <div className="topbar__inner">
          <Link className="brand" to="/">
            <span className="brand__eyebrow">SKN 28 AI Agent Study</span>
            <span className="brand__title">Study Portal</span>
          </Link>

          <nav className="nav" aria-label="Main">
            <NavLink to="/">Home</NavLink>
            <NavLink to={notes[0]?.route ?? "/"}>Latest Note</NavLink>
            <NavLink to="/members/iwonbin">Team</NavLink>
          </nav>
        </div>
      </header>

      <main className="page">
        <Outlet />
      </main>

      <footer className="footer">
        <div className="footer__inner">
          <p>© 2026 AI Agent Study Group • Powered by Markdown & React</p>
        </div>
      </footer>
    </div>
  )
}
