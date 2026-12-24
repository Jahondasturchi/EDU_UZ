import { createContext, useContext, useEffect, useMemo, useState } from 'react'

const TEXT = {
  uz: {
    tagline: 'O‘qituvchilar uchun yagona platforma',
    classesUz: 'O‘zbek sinflar',
    classesRu: 'Rus sinflar',
    chooseSubject: 'Fanni tanlang',
    chooseSubjectHint: 'Dars uchun kerakli hamma narsa bitta joyda.',
    search: 'Fan qidirish',
    chooseGrade: 'Sinfni tanlang',
    grade: (n) => `${n}-sinf`,
    gradeWord: 'sinf',
    topics: 'Yillik mavzular',
    lessons: (n) => `${n} ta dars`,
    direction: 'Yo‘nalish',
    assessment: 'Nazorat',
    lessonNo: (n) => `${n}-dars`,
    home: 'Fanlar',
    loading: 'Yuklanmoqda…',
    loadError: 'Ma’lumotni yuklab bo‘lmadi. Internetni tekshirib, qayta urinib ko‘ring.',
    notFound: 'Sahifa topilmadi.',
    empty: 'Bu yerda hozircha ma’lumot yo‘q.',
    noSubjects: 'Bu til uchun hali ish rejalar yuklanmagan.',
    previous: 'Oldingi dars',
    next: 'Keyingi dars',
    room: 'Dars xonasi',
    soon: 'Tez orada',
    tools: [
      ['Slayd', 'Mavzu bo‘yicha taqdimot, to‘liq ekranda dars o‘tish uchun.'],
      ['Tarqatma materiallar', 'Chop etishga tayyor topshiriqlar va ko‘rgazmalar.'],
      ['O‘yinlar', 'QR kod orqali onlayn bellashuv yoki chop etiladigan oflayn o‘yinlar.'],
      ['Test', 'Savollar soni va vaqtini o‘zingiz tanlaysiz, onlayn yoki qog‘ozda.'],
      ['Doska', 'Masalani ekranda chizib tushuntirish uchun.'],
    ],
  },
  ru: {
    tagline: 'Единая платформа для учителей',
    classesUz: 'Узбекские классы',
    classesRu: 'Русские классы',
    chooseSubject: 'Выберите предмет',
    chooseSubjectHint: 'Всё, что нужно для урока, в одном месте.',
    search: 'Поиск предмета',
    chooseGrade: 'Выберите класс',
    grade: (n) => `${n} класс`,
    gradeWord: 'класс',
    topics: 'Темы на год',
    lessons: (n) => `уроков: ${n}`,
    direction: 'Направление',
    assessment: 'Контроль',
    lessonNo: (n) => `Урок ${n}`,
    home: 'Предметы',
    loading: 'Загрузка…',
    loadError: 'Не удалось загрузить данные. Проверьте интернет и попробуйте снова.',
    notFound: 'Страница не найдена.',
    empty: 'Здесь пока ничего нет.',
    noSubjects: 'Для этого языка планы ещё не загружены.',
    previous: 'Предыдущий урок',
    next: 'Следующий урок',
    room: 'Кабинет урока',
    soon: 'Скоро',
    tools: [
      ['Слайды', 'Презентация по теме для показа на весь экран.'],
      ['Раздаточные материалы', 'Готовые к печати задания и наглядные пособия.'],
      ['Игры', 'Онлайн-соревнование по QR-коду или офлайн-игры для печати.'],
      ['Тест', 'Вы выбираете число вопросов и время, онлайн или на бумаге.'],
      ['Доска', 'Чтобы объяснить задачу, рисуя на экране.'],
    ],
  },
}

const LangContext = createContext(null)

export function LangProvider({ children }) {
  const [lang, setLang] = useState(() =>
    localStorage.getItem('lang') === 'ru' ? 'ru' : 'uz',
  )
  useEffect(() => {
    localStorage.setItem('lang', lang)
    document.documentElement.lang = lang
  }, [lang])
  const value = useMemo(() => ({ lang, setLang, t: TEXT[lang] }), [lang])
  return <LangContext.Provider value={value}>{children}</LangContext.Provider>
}

export const useLang = () => useContext(LangContext)
