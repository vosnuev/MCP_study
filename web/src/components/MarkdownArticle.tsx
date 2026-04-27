import ReactMarkdown from "react-markdown"
import remarkGfm from "remark-gfm"
import { resolveMarkdownAsset } from "../lib/content"
import type { ContentDocument } from "../types/content"

type MarkdownArticleProps = {
  document: ContentDocument
}

export function MarkdownArticle({ document }: MarkdownArticleProps) {
  return (
    <div className="markdown-body">
      <ReactMarkdown
        remarkPlugins={[remarkGfm]}
        components={{
          img: ({ src, alt }) => (
            <img alt={alt ?? ""} loading="lazy" src={resolveMarkdownAsset(document, src)} />
          ),
          a: ({ href, children }) => {
            const isExternal = Boolean(href?.startsWith("http"))

            return (
              <a href={href} rel={isExternal ? "noreferrer" : undefined} target={isExternal ? "_blank" : undefined}>
                {children}
              </a>
            )
          },
        }}
      >
        {document.body}
      </ReactMarkdown>
    </div>
  )
}
