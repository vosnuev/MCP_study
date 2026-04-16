import { render, screen } from "@testing-library/react"
import { MarkdownArticle } from "../components/MarkdownArticle"
import { documents, getDocument, getDocumentsByCollection, resolveMarkdownAsset } from "./content"

describe("content index", () => {
  it("loads templates, notes, and member documents", () => {
    expect(documents.length).toBeGreaterThanOrEqual(4)
    expect(getDocumentsByCollection("templates")).toHaveLength(2)
    expect(getDocumentsByCollection("notes")).toHaveLength(1)
    expect(getDocumentsByCollection("members")).toHaveLength(1)
  })

  it("resolves local images relative to the markdown document", () => {
    const note = getDocument("notes", "agent-study-kickoff")

    expect(note).toBeDefined()
    expect(resolveMarkdownAsset(note!, "./agent-loop.svg")).toMatch(/^(data:image\/svg\+xml|.*agent-loop\.svg)/)
  })

  it("renders markdown content with headings and images", () => {
    const note = getDocument("notes", "agent-study-kickoff")

    if (!note) {
      throw new Error("Expected sample note to exist")
    }

    render(<MarkdownArticle document={note} />)

    expect(screen.getByRole("heading", { name: "왜 이 구조로 시작하는가" })).toBeInTheDocument()
    expect(screen.getByRole("img", { name: "AI agent study portal flow" }).getAttribute("src")).toMatch(
      /^(data:image\/svg\+xml|.*agent-loop\.svg)/,
    )
  })
})
