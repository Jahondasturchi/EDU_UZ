"""Parser for yearly calendar-thematic plans (taqvim-mavzu reja / КТП) in .xlsx and .xls.

The files come from different authors, so the layout varies. Instead of relying on a
fixed header row, every row is classified on its own: section heading, lesson, or noise.
"""

from __future__ import annotations

import io
import re
from dataclasses import dataclass, field

LESSON_NO = re.compile(
    r"^\s*(\d{1,3})(?:[.,]0)?\s*(?:[-–—]?\s*(?:dars|sabaq|урок|сабақ)\.?|[.)])?\s*$",
    re.I,
)
LESSON_RANGE = re.compile(r"^\s*(\d{1,3})\s*[-–—,]\s*(\d{1,3})\s*$")
SECTION = re.compile(
    r"(chorak|чорак|четверт|sherek|yarim\s*yil|полугоди|\bterm\b|trimestre|semestre|viertel|halbjahr)",
    re.I,
)
ASSESSMENT = re.compile(
    r"(\bBSB\b|\bCHSB\b|\bСОР\b|\bСОЧ\b|\bBJB\b|\bCHJB\b|nazorat\s+ishi|контрольная\s+работа)",
    re.I,
)
FILE_UZ = re.compile(r"^(\d{1,2})\s*[-_ ]\s*sinf[ _]+(.+?)[ _]+yillik(.*?)BSB", re.I)
FILE_RU = re.compile(r"^(\d{1,2})\s*[-_ ]\s*кл[ _]+(.+?)[ _]+годовой", re.I)


@dataclass
class ParsedLesson:
    number: int
    title: str
    hours: float = 1.0
    is_assessment: bool = False


@dataclass
class ParsedSection:
    title: str
    lessons: list[ParsedLesson] = field(default_factory=list)


@dataclass
class ParsedPlan:
    sections: list[ParsedSection]
    heading: str = ""

    @property
    def lesson_count(self) -> int:
        return sum(len(s.lessons) for s in self.sections)


def _clean(value) -> str:
    if value is None:
        return ""
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    # Keep line breaks: a heading cell often carries a note on its second line.
    lines = [re.sub(r"\s+", " ", ln).strip() for ln in str(value).splitlines()]
    return "\n".join(ln for ln in lines if ln)


def _read_rows(data: bytes, filename: str) -> list[list[str]]:
    """Return the rows of the first sheet that holds lessons."""
    sheets: list[list[list[str]]] = []
    if filename.lower().endswith(".xls"):
        import xlrd

        book = xlrd.open_workbook(file_contents=data)
        for sh in book.sheets():
            sheets.append(
                [
                    [_clean(sh.cell_value(r, c)) for c in range(sh.ncols)]
                    for r in range(sh.nrows)
                ]
            )
    else:
        import openpyxl

        book = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
        for ws in book.worksheets:
            sheets.append(
                [[_clean(c) for c in row] for row in ws.iter_rows(values_only=True)]
            )
        book.close()
    # The plan is on the first sheet; later sheets hold blank templates and a worked
    # example from another subject, so only fall through when a sheet has no lessons.
    for rows in sheets:
        if any(_lesson_from_row([c for c in r if c]) for r in rows):
            return rows
    return []


def _hours(cells: list[str]) -> float:
    for c in cells:
        m = re.match(r"^(\d{1,2})(?:[.,](\d))?$", c)
        if m:
            return float(f"{m.group(1)}.{m.group(2) or 0}")
    return 1.0


def _lesson_from_row(cells: list[str]) -> ParsedLesson | None:
    if len(cells) < 2:
        return None
    m = LESSON_NO.match(cells[0]) or LESSON_RANGE.match(cells[0])
    if not m:
        return None
    title = cells[1].replace("\n", " ")
    if not title or re.fullmatch(r"[\d.,\s]+", title):
        return None
    if title.startswith("[") and title.endswith("]") and "ball" not in title.lower():
        return None  # template placeholder
    return ParsedLesson(
        number=int(m.group(1)),
        title=title[:500],
        hours=_hours(cells[2:]),
        is_assessment=bool(ASSESSMENT.search(title)),
    )


def parse_plan(data: bytes, filename: str) -> ParsedPlan:
    rows = _read_rows(data, filename)
    sections: list[ParsedSection] = []
    heading = ""
    for raw in rows:
        cells = [c for c in raw if c]
        if not cells:
            continue
        lesson = _lesson_from_row(cells)
        if lesson:
            if not sections:
                sections.append(ParsedSection(title=""))
            sections[-1].lessons.append(lesson)
            continue
        first_line = cells[0].split("\n", 1)[0]
        if len(cells) <= 2 and SECTION.search(first_line) and len(first_line) < 80:
            sections.append(ParsedSection(title=first_line))
            continue
        if not heading and not sections:
            heading = cells[0].replace("\n", " ")[:200]
    sections = [s for s in sections if s.lessons]
    # An introductory lesson placed above the first heading belongs to the first section.
    if len(sections) > 1 and not sections[0].title and len(sections[0].lessons) <= 3:
        sections[1].lessons[:0] = sections[0].lessons
        sections.pop(0)
    # Lesson numbers in the source are sometimes restarted or duplicated; renumber in order.
    n = 0
    for s in sections:
        for lesson in s.lessons:
            n += 1
            lesson.number = n
    return ParsedPlan(sections=sections, heading=heading)


def parse_filename(filename: str) -> tuple[int, str, str] | None:
    """Return (grade, subject name, language) guessed from a plan file name."""
    stem = filename.rsplit("/", 1)[-1].rsplit("\\", 1)[-1]
    m = FILE_UZ.match(stem)
    if m:
        name = (m.group(2) + " " + m.group(3)).replace("_", " ")
        return int(m.group(1)), re.sub(r"\s+", " ", name).strip(), "uz"
    m = FILE_RU.match(stem)
    if m:
        return int(m.group(1)), m.group(2).replace("_", " ").strip(), "ru"
    return None
