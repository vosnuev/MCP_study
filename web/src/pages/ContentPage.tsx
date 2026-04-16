import { Navigate, useParams, Link } from "react-router-dom"
import { MarkdownArticle } from "../components/MarkdownArticle"
import { getDocument, isContentCollection } from "../lib/content"
import { useLanguage } from "../contexts/LanguageContext"

export function ContentPage() {
  const { collection, slug } = useParams()
  const { language } = useLanguage()

  if (!isContentCollection(collection) || !slug) {
    return <Navigate replace to="/" />
  }

  const document = getDocument(collection, slug)

  if (!document) {
    return <Navigate replace to="/not-found" />
  }

  // If the document language doesn't match and we want strict filtering:
  // if (document.frontmatter.lang !== language) {
  //   return <Navigate replace to="/" />
  // }

  const tags = Array.isArray(document.frontmatter.tags)
    ? document.frontmatter.tags
    : typeof document.frontmatter.tags === "string"
      ? document.frontmatter.tags.split(",").map((tag) => tag.trim())
      : []

  const t = {
    ko: {
      home: "홈",
      readTime: "5분 내외",
      anonymous: "익명",
      recent: "최근 포스트",
    },
    en: {
      home: "Home",
      readTime: "5 min read",
      anonymous: "Anonymous",
      recent: "Recent Post",
    },
  }[language]

  return (
    <div className="content-container">
      <nav className="breadcrumbs" aria-label="Breadcrumb">
        <Link to="/">{t.home}</Link>
        <span className="separator">/</span>
        <span className="current">{document.collection}</span>
      </nav>

      <article className="content-article">
        <header className="article-header">
          <div className="article-meta-top">
            <span className="category-badge">{document.collection}</span>
            {document.frontmatter.week && <span className="week-badge">Week {document.frontmatter.week}</span>}
          </div>
          
          <h1 className="article-title">{document.title}</h1>
          
          <p className="article-excerpt">{document.summary}</p>

          <div className="article-author-card">
            <div className="author-avatar">
              {document.frontmatter.author ? document.frontmatter.author[0] : "A"}
            </div>
            <div className="author-info">
              <span className="author-name">{document.frontmatter.author || t.anonymous}</span>
              <div className="article-meta-bottom">
                <span>{document.frontmatter.updatedAt || t.recent}</span>
                <span className="dot"></span>
                <span>{t.readTime}</span>
              </div>
            </div>
          </div>
        </header>

        <div className="article-content">
          <MarkdownArticle document={document} />
        </div>

        <footer className="article-footer">
          <div className="article-tags">
            {tags.map((tag) => (
              <span key={tag} className="tag">#{tag}</span>
            ))}
          </div>
        </footer>
      </article>
    </div>
  )
}
