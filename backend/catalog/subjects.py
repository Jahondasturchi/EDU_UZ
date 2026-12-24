"""Known school subjects and the names they appear under in plan files.

Each entry: slug, Uzbek name, Russian name, aliases seen in file names. A name that is
not listed here still imports: a new subject is created and can be renamed in the admin.
"""
import re

SUBJECTS = [
    ("matematika", "Matematika", "Математика", []),
    ("algebra", "Algebra", "Алгебра", []),
    ("geometriya", "Geometriya", "Геометрия", []),
    ("fizika", "Fizika", "Физика", []),
    ("astronomiya", "Astronomiya", "Астрономия", []),
    ("kimyo", "Kimyo", "Химия", []),
    ("biologiya", "Biologiya", "Биология", []),
    ("tabiiy-fanlar", "Tabiiy fanlar", "Естественные науки", ["Tabiiy fan", "Естеств науки"]),
    ("geografiya", "Geografiya", "География", []),
    ("informatika", "Informatika", "Информатика", []),
    ("ona-tili", "Ona tili", "Родной язык", []),
    ("adabiyot", "Adabiyot", "Литература", []),
    ("ozbek-tili", "O‘zbek tili", "Узбекский язык", ["O zbek tili", "O'zbek tili"]),
    ("rus-tili", "Rus tili", "Русский язык", []),
    ("qoraqalpoq-tili", "Qoraqalpoq tili", "Каракалпакский язык", []),
    ("ingliz-tili", "Ingliz tili", "Английский язык", []),
    ("nemis-tili", "Nemis tili", "Немецкий язык", []),
    ("fransuz-tili", "Fransuz tili", "Французский язык", []),
    ("tarix", "Tarix", "История", []),
    ("ozbekiston-tarixi", "O‘zbekiston tarixi", "История Узбекистана",
     ["O zbekiston tarixi", "O'zbekiston tarixi"]),
    ("jahon-tarixi", "Jahon tarixi", "Всемирная история", []),
    ("davlat-va-huquq", "Davlat va huquq asoslari", "Основы государства и права", ["Гос права"]),
    ("iqtisod", "Iqtisodiy bilim asoslari", "Основы экономических знаний", ["Экономика"]),
    ("tadbirkorlik", "Tadbirkorlik asoslari", "Основы предпринимательства",
     ["Предпринимательство"]),
    ("tarbiya", "Tarbiya", "Воспитание", []),
    ("texnologiya", "Texnologiya", "Технология", []),
    ("chizmachilik", "Chizmachilik", "Черчение", []),
    ("tasviriy-sanat", "Tasviriy san’at", "Изобразительное искусство",
     ["Tasviriy san at", "Tasviriy san'at", "ИЗО"]),
    ("musiqa", "Musiqa", "Музыка", []),
    ("jismoniy-tarbiya", "Jismoniy tarbiya", "Физическая культура", []),
    ("chqbt", "Chaqiriqqacha boshlang‘ich tayyorgarlik", "Начальная допризывная подготовка",
     ["CHQBT", "НДП"]),
]

# Variants of one subject taught from different plans (currently only Texnologiya).
VARIANTS = {
    "bo linmaydigan": "Bo‘linmaydigan sinflar",
    "dizayn": "Dizayn",
    "servis": "Servis",
    "дизайн": "Дизайн",
    "сервис": "Сервис",
}


def _key(name: str) -> str:
    return re.sub(r"[^a-zа-яё0-9]+", " ", name.lower().replace("ʻ", "'").replace("‘", "'")
                  .replace("’", "'").replace("`", "'")).strip()


_LOOKUP = {}
for _slug, _uz, _ru, _aliases in SUBJECTS:
    for _n in (_uz, _ru, *_aliases):
        _LOOKUP[_key(_n)] = _slug


def split_variant(name: str) -> tuple[str, str]:
    """'Texnologiya dizayn' -> ('Texnologiya', 'Dizayn')."""
    low = name.lower()
    for marker, label in VARIANTS.items():
        if low.endswith(" " + marker):
            return name[: -len(marker)].strip(), label
    return name, ""


def find_slug(name: str) -> str | None:
    return _LOOKUP.get(_key(name))
