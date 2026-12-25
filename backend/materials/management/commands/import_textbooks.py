import re
from pathlib import Path

from django.core.management.base import BaseCommand

from catalog.models import Subject, Textbook
from catalog.subjects import SUBJECTS
from materials.models import TextbookText

# Words in file names that point at a subject, most specific first.
HINTS = [
    ("dunyo dinlari", ""), ("manaviyat", ""), ("vatan tuygusi", ""), ("milliy istiqlol", ""),
    ("ozbekiston tarixi", "ozbekiston-tarixi"), ("o zbekiston tarixi", "ozbekiston-tarixi"),
    ("jahon tarixi", "jahon-tarixi"), ("qadimgi dunyo", "tarix"), ("tarixdan hikoyalar", "tarix"),
    ("jismoniy tarbiya", "jismoniy-tarbiya"), ("tasviriy san", "tasviriy-sanat"),
    ("iqtisodiy geografiya", "geografiya"), ("iqtisodiy bilim", "iqtisod"),
    ("ona tili", "ona-tili"), ("rus tili", "rus-tili"), ("nemis tili", "nemis-tili"),
    ("fransuz tili", "fransuz-tili"), ("ingliz tili", "ingliz-tili"), ("fly high", "ingliz-tili"),
    ("grade", "ingliz-tili"), ("guess what", "ingliz-tili"), ("chqbt", "chqbt"),
    ("huquq", "davlat-va-huquq"), ("konstitutsiya", "davlat-va-huquq"),
    ("zoologiya", "biologiya"), ("botanika", "biologiya"), ("odam va uning", "biologiya"),
    ("biologiya", "biologiya"), ("astronomiya", "astronomiya"), ("algebra", "algebra"),
    ("geometriya", "geometriya"), ("matematika", "matematika"), ("fizika", "fizika"),
    ("kimyo", "kimyo"), ("geografiya", "geografiya"), ("informatika", "informatika"),
    ("adabiyot", "adabiyot"), ("chizmachilik", "chizmachilik"), ("texnologiya", "texnologiya"),
    ("musiqa", "musiqa"), ("tarbiya", "tarbiya"),
]


def _key(name: str) -> str:
    name = name.lower().replace("‘", "").replace("’", "").replace("ʻ", "").replace("'", "")
    return re.sub(r"[^a-zа-яё0-9]+", " ", name).strip()


def guess_subject(filename: str) -> str | None:
    key = _key(filename)
    for words, slug in HINTS:
        if words in key:
            return slug or None
    for slug, uz, ru, aliases in SUBJECTS:
        if any(_key(n) and _key(n) in key for n in (uz, ru, *aliases)):
            return slug
    return None


def read_pdf(path) -> str:
    """Text of every readable page. A page that is too heavy to unpack is left out, not the whole book."""
    import pypdf.filters as filters
    from pypdf import PdfReader

    # The books are the owner's own local files, so the unpacking limits can be wider than for uploads.
    for name in ("ZLIB_MAX_OUTPUT_LENGTH", "LZW_MAX_OUTPUT_LENGTH", "MAX_DECLARED_STREAM_LENGTH"):
        if hasattr(filters, name):
            setattr(filters, name, max(getattr(filters, name), 600_000_000))
    parts = []
    for page in PdfReader(str(path)).pages:
        try:
            parts.append(page.extract_text() or "")
        except Exception:
            parts.append("")
    return "\n".join(parts)


class Command(BaseCommand):
    help = (
        "Read textbook PDFs from a folder with one sub-folder per grade (5-sinf, 6-sinf, ...) "
        "and store their text for AI prompts. The PDFs themselves are not copied."
    )

    def add_arguments(self, parser):
        parser.add_argument("folder")
        parser.add_argument("--lang", default="uz", choices=["uz", "ru"])
        parser.add_argument("--force", action="store_true", help="Read again books already stored")

    def handle(self, *args, folder, lang, force, **options):
        done = empty = skipped = 0
        for path in sorted(Path(folder).rglob("*")):
            if not path.is_file():
                continue
            grade = re.search(r"(\d{1,2})\s*-?\s*sinf", path.parent.name, re.I)
            slug = guess_subject(path.stem)
            if path.suffix.lower() != ".pdf" or not grade or not slug:
                self.stderr.write(f"O‘TKAZIB YUBORILDI: {path.parent.name}/{path.name}")
                skipped += 1
                continue
            subject = Subject.objects.filter(slug=slug).first()
            if subject is None:
                self.stderr.write(f"FAN YO‘Q ({slug}): {path.name}")
                skipped += 1
                continue
            book, _ = Textbook.objects.get_or_create(
                subject=subject, grade=int(grade.group(1)), language=lang, title=path.stem[:200]
            )
            if hasattr(book, "extracted") and not force:
                continue
            try:
                text = read_pdf(path)
            except Exception as exc:  # damaged or encrypted file
                self.stderr.write(self.style.ERROR(f"XATO {path.name}: {exc!r}"))
                skipped += 1
                continue
            TextbookText.objects.update_or_create(textbook=book, defaults={"text": text})
            scanned = len(text) < 5000
            empty += scanned
            done += not scanned
            note = "  (matn yo‘q: skanerlangan PDF)" if scanned else ""
            self.stdout.write(f"{book.grade}-sinf {subject.name_uz}: {len(text)} belgi{note}")
        self.stdout.write(
            self.style.SUCCESS(f"Matnli: {done}, skanerlangan: {empty}, o‘tkazib yuborildi: {skipped}")
        )
