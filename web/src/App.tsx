import { BrowserRouter, Route, Routes } from "react-router-dom"
import "./App.css"
import { Shell } from "./components/Shell"
import { ContentPage } from "./pages/ContentPage"
import { HomePage } from "./pages/HomePage"
import { NotFoundPage } from "./pages/NotFoundPage"

const routerBasename = import.meta.env.BASE_URL === "/" ? "/" : import.meta.env.BASE_URL

export default function App() {
  return (
    <BrowserRouter basename={routerBasename}>
      <Routes>
        <Route element={<Shell />}>
          <Route path="/" element={<HomePage />} />
          <Route path="/:collection/:slug" element={<ContentPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  )
}
