export type ContentCollection = "notes" | "members" | "templates"

export type ContentFrontmatter = {
  title?: string
  summary?: string
  order?: number
  author?: string
  week?: number
  tags?: string[] | string
  role?: string
  updatedAt?: string
  avatarUrl?: string
  github?: string
  linkedin?: string
  twitter?: string
  lang?: "ko" | "en"
}

export type ContentDocument = {
  collection: ContentCollection
  slug: string
  title: string
  summary: string
  body: string
  route: string
  sourcePath: string
  assetDir: string
  frontmatter: ContentFrontmatter
}
