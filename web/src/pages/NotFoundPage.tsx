import { Link } from "react-router-dom"

export function NotFoundPage() {
  return (
    <section className="not-found">
      <span className="section-label">Not Found</span>
      <h1>문서를 찾지 못했습니다.</h1>
      <p>요청한 경로에 해당하는 Markdown 문서가 아직 없습니다. 홈으로 돌아가서 현재 등록된 노트를 확인하면 됩니다.</p>
      <Link className="button-link button-link--primary" to="/">
        홈으로 이동
      </Link>
    </section>
  )
}
