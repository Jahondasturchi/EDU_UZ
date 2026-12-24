import { Link, Route, Routes, useLocation } from 'react-router-dom'
import { useLang } from './i18n.jsx'
import Home from './pages/Home.jsx'
import Subject from './pages/Subject.jsx'
import Plan from './pages/Plan.jsx'
import Lesson from './pages/Lesson.jsx'
import Join from './pages/Join.jsx'
import { Status } from './components.jsx'

function LangSwitch() {
  const { lang, setLang, t } = useLang()
  return (
    <div className="lang-switch" role="group" aria-label="Til / Язык">
      {[
        ['uz', t.classesUz],
        ['ru', t.classesRu],
      ].map(([code, label]) => (
        <button
          key={code}
          type="button"
          className={lang === code ? 'active' : ''}
          aria-pressed={lang === code}
          onClick={() => setLang(code)}
        >
          {label}
        </button>
      ))}
    </div>
  )
}

export default function App() {
  const { t } = useLang()
  // Pupils on the join page get the language of their class, so the switch is hidden there.
  const pupil = useLocation().pathname.startsWith('/j')
  return (
    <>
      <header className="topbar no-print">
        <Link to="/" className="brand">
          <span className="brand-mark">E</span>
          <span>
            <strong>Edupage</strong>
            <small>{t.tagline}</small>
          </span>
        </Link>
        {!pupil && <LangSwitch />}
      </header>
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/fan/:slug" element={<Subject />} />
          <Route path="/fan/:slug/:grade" element={<Plan />} />
          <Route path="/dars/:id" element={<Lesson />} />
          <Route path="/j" element={<Join />} />
          <Route path="/j/:code" element={<Join />} />
          <Route path="*" element={<Status message={t.notFound} />} />
        </Routes>
      </main>
    </>
  )
}
