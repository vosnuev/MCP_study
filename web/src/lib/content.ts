import type { ContentCollection, ContentDocument, ContentFrontmatter } from "../types/content"

type MarkdownModules = Record<string, string>
type AssetModules = Record<string, string>

const markdownModules = import.meta.glob("../content/**/*.md", {
  eager: true,
  query: "?raw",
  import: "default",
}) as MarkdownModules

const assetModules = import.meta.glob("../content/**/*.{png,jpg,jpeg,gif,webp,avif,svg}", {
  eager: true,
  import: "default",
}) as AssetModules

const collections: ContentCollection[] = ["notes", "members", "templates"]

function isCollection(value: string): value is ContentCollection {
  return collections.includes(value as ContentCollection)
}

function normalizeSegments(input: string): string[] {
  return input.split("/").filter(Boolean)
}

function collapsePath(path: string): string {
  const segments = normalizeSegments(path)
  const collapsed: string[] = []

  for (const segment of segments) {
    if (segment === ".") {
      continue
    }

    if (segment === "..") {
      collapsed.pop()
      continue
    }

    collapsed.push(segment)
  }

  return collapsed.join("/")
}

function parseSourcePath(sourcePath: string) {
  const relativePath = sourcePath.replace(/^\.\.\/content\//, "")
  const segments = normalizeSegments(relativePath)
  const [collection, ...rest] = segments

  if (!collection || !isCollection(collection)) {
    throw new Error(`Unsupported content path: ${sourcePath}`)
  }

  const filename = rest.at(-1)

  if (!filename) {
    throw new Error(`Missing filename in content path: ${sourcePath}`)
  }

  const filenameWithoutExt = filename.replace(/\.md$/, "")
  const slug = filenameWithoutExt === "index" ? rest.at(-2) : filenameWithoutExt

  if (!slug) {
    throw new Error(`Could not infer slug from content path: ${sourcePath}`)
  }

  const assetDir = sourcePath.slice(0, sourcePath.lastIndexOf("/") + 1)

  return {
    collection,
    slug,
    assetDir,
  }
}

function coerceFrontmatter(data: Record<string, unknown>): ContentFrontmatter {
  const lang = data.lang === "ko" || data.lang === "en" ? data.lang : undefined
  return {
    title: typeof data.title === "string" ? data.title : undefined,
    summary: typeof data.summary === "string" ? data.summary : undefined,
    order: typeof data.order === "number" ? data.order : undefined,
    author: typeof data.author === "string" ? data.author : undefined,
    week: typeof data.week === "number" ? data.week : undefined,
    tags:
      Array.isArray(data.tags) || typeof data.tags === "string"
        ? (data.tags as ContentFrontmatter["tags"])
        : undefined,
    role: typeof data.role === "string" ? data.role : undefined,
    updatedAt: typeof data.updatedAt === "string" ? data.updatedAt : undefined,
    avatarUrl: typeof data.avatarUrl === "string" ? data.avatarUrl : undefined,
    github: typeof data.github === "string" ? data.github : undefined,
    linkedin: typeof data.linkedin === "string" ? data.linkedin : undefined,
    twitter: typeof data.twitter === "string" ? data.twitter : undefined,
    lang,
  }
}

function parseScalar(value: string): string | number {
  if (/^-?\d+$/.test(value)) {
    return Number(value)
  }

  return value
}

function parseFrontmatter(raw: string) {
  if (!raw.startsWith("---\n")) {
    return {
      data: {} as Record<string, unknown>,
      content: raw,
    }
  }

  const closingIndex = raw.indexOf("\n---\n", 4)

  if (closingIndex === -1) {
    return {
      data: {} as Record<string, unknown>,
      content: raw,
    }
  }

  const frontmatterBlock = raw.slice(4, closingIndex)
  const content = raw.slice(closingIndex + 5)
  const data: Record<string, unknown> = {}
  const lines = frontmatterBlock.split("\n")

  for (let index = 0; index < lines.length; index += 1) {
    const line = lines[index]

    if (!line.trim()) {
      continue
    }

    const keyMatch = line.match(/^([^:]+):\s*(.*)$/)

    if (!keyMatch) {
      continue
    }

    const [, rawKey, rawValue] = keyMatch
    const key = rawKey.trim()
    const value = rawValue.trim()

    if (value) {
      data[key] = parseScalar(value)
      continue
    }

    const items: Array<string | number> = []

    while (index + 1 < lines.length) {
      const nextLine = lines[index + 1]
      const itemMatch = nextLine.match(/^\s*-\s+(.*)$/)

      if (!itemMatch) {
        break
      }

      items.push(parseScalar(itemMatch[1].trim()))
      index += 1
    }

    data[key] = items
  }

  return { data, content }
}

function inferSummary(body: string): string {
  const paragraph = body
    .split("\n\n")
    .map((chunk) => chunk.replace(/\n/g, " ").trim())
    .find(Boolean)

  if (!paragraph) {
    return "설명이 아직 비어 있습니다."
  }

  return paragraph.replace(/[#>*_`-]/g, "").slice(0, 160).trim()
}

export function buildContentIndex(
  markdownEntries: MarkdownModules,
  assetEntries: AssetModules,
): ContentDocument[] {
  const assetKeys = new Set(Object.keys(assetEntries))

  return Object.entries(markdownEntries)
    .map(([sourcePath, raw]) => {
      const { collection, slug, assetDir } = parseSourcePath(sourcePath)
      const parsed = parseFrontmatter(raw)
      const frontmatter = coerceFrontmatter(parsed.data)

      // Infer lang from path if missing (e.g. src/content/notes/en/file.md)
      if (!frontmatter.lang) {
        const pathSegments = normalizeSegments(sourcePath)
        if (pathSegments.includes("ko")) {
          frontmatter.lang = "ko"
        } else if (pathSegments.includes("en")) {
          frontmatter.lang = "en"
        } else {
          frontmatter.lang = "ko" // Default to ko
        }
      }

      const document: ContentDocument = {
        collection,
        slug,
        title: frontmatter.title ?? slug,
        summary: frontmatter.summary ?? inferSummary(parsed.content),
        body: parsed.content.trim(),
        route: `/${collection}/${slug}`,
        sourcePath,
        assetDir,
        frontmatter,
      }

      return {
        document,
        hasKnownAssets: Array.from(assetKeys).some((key) => key.startsWith(assetDir)),
      }
    })
    .sort((left, right) => {
      const orderA = left.document.frontmatter.order ?? Number.MAX_SAFE_INTEGER
      const orderB = right.document.frontmatter.order ?? Number.MAX_SAFE_INTEGER

      if (orderA !== orderB) {
        return orderA - orderB
      }

      return left.document.title.localeCompare(right.document.title, "ko")
    })
    .map(({ document }) => document)
}

export const documents = buildContentIndex(markdownModules, assetModules)

export function getDocumentsByCollection(collection: ContentCollection, lang?: "ko" | "en") {
  return documents.filter((document) => {
    if (document.collection !== collection) {
      return false
    }

    if (lang && document.frontmatter.lang !== lang) {
      return false
    }

    return true
  })
}

export function getDocument(collection: ContentCollection, slug: string) {
  return documents.find((document) => document.collection === collection && document.slug === slug)
}


export function isContentCollection(value?: string): value is ContentCollection {
  return Boolean(value && isCollection(value))
}

function withBasePath(path: string): string {
  if (/^(https?:)?\/\//.test(path) || path.startsWith("data:") || path.startsWith("#")) {
    return path
  }

  const cleanPath = path.replace(/^\/+/, "")
  return `${import.meta.env.BASE_URL}${cleanPath}`
}

export function resolveMarkdownAsset(document: ContentDocument, source?: string) {
  if (!source) {
    return ""
  }

  if (
    /^(https?:)?\/\//.test(source) ||
    source.startsWith("data:") ||
    source.startsWith("mailto:") ||
    source.startsWith("#")
  ) {
    return source
  }

  if (source.startsWith("/")) {
    return withBasePath(source)
  }

  const assetPath = collapsePath(`${document.assetDir}${source}`)
  const matchedAsset = assetModules[`../${assetPath}`]

  if (matchedAsset) {
    return matchedAsset
  }

  return withBasePath(source)
}
