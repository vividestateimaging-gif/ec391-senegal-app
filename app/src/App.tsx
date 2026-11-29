import { Route, Routes } from 'react-router'
import { Layout } from './components/Layout'
import { ALL_CHARTS_PATH, ANSWERS_PATH, METHODS_PATH, PROMPT_LOG_PATH, SECTION_PAGES } from './lib/pages'
import { SiteDataProvider } from './lib/siteData'
import { AllChartsPage } from './pages/AllChartsPage'
import { AnswersPage } from './pages/AnswersPage'
import { HomePage } from './pages/HomePage'
import { MethodsPage } from './pages/MethodsPage'
import { NotFoundPage } from './pages/NotFoundPage'
import { PromptLogPage } from './pages/PromptLogPage'
import { SectionPage } from './pages/SectionPage'

export default function App() {
  return (
    <SiteDataProvider>
      <Layout>
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path={ANSWERS_PATH} element={<AnswersPage />} />
          {SECTION_PAGES.map((p) => (
            <Route key={p.key} path={p.path} element={<SectionPage key={p.key} page={p} />} />
          ))}
          <Route path={METHODS_PATH} element={<MethodsPage />} />
          <Route path={PROMPT_LOG_PATH} element={<PromptLogPage />} />
          <Route path={ALL_CHARTS_PATH} element={<AllChartsPage />} />
          <Route path="*" element={<NotFoundPage />} />
        </Routes>
      </Layout>
    </SiteDataProvider>
  )
}
