"""Turn a plan file into Plan / Section / Lesson rows."""
from django.db import transaction
from django.utils.text import slugify

from .models import Language, Lesson, Plan, Section, Subject
from .plan_parser import ParsedPlan, parse_filename, parse_plan
from .subjects import SUBJECTS, find_slug, split_variant

# "O‘zbek tili" is the state-language course taught in Russian-medium classes.
FORCED_LANGUAGE = {"ozbek-tili": Language.RU}


class PlanImportError(ValueError):
    pass


def get_subject(name: str) -> Subject:
    slug = find_slug(name)
    if slug:
        for order, (s, uz, ru, _aliases) in enumerate(SUBJECTS, start=1):
            if s == slug:
                subject, _ = Subject.objects.get_or_create(
                    slug=slug, defaults={"name_uz": uz, "name_ru": ru, "order": order}
                )
                return subject
    slug = slugify(name, allow_unicode=True)[:60] or "fan"
    subject, _ = Subject.objects.get_or_create(
        slug=slug, defaults={"name_uz": name, "name_ru": name, "order": 500}
    )
    return subject


def describe_file(filename: str) -> dict:
    """Guess subject, grade, language and variant from a file name."""
    meta = parse_filename(filename)
    if not meta:
        return {}
    grade, raw_name, language = meta
    name, variant = split_variant(raw_name)
    subject = get_subject(name)
    language = FORCED_LANGUAGE.get(subject.slug, language)
    return {"subject": subject, "grade": grade, "language": language, "variant": variant}


@transaction.atomic
def replace_lessons(plan: Plan, parsed: ParsedPlan) -> int:
    plan.sections.all().delete()  # cascades to lessons
    lessons = []
    for order, parsed_section in enumerate(parsed.sections, start=1):
        section = Section.objects.create(plan=plan, order=order, title=parsed_section.title[:120])
        lessons += [
            Lesson(
                plan=plan, section=section, number=item.number, title=item.title,
                hours=item.hours, is_assessment=item.is_assessment,
            )
            for item in parsed_section.lessons
        ]
    Lesson.objects.bulk_create(lessons)
    return len(lessons)


def import_plan_file(data: bytes, filename: str) -> tuple[Plan, int]:
    """Create or refresh the plan described by a file. Used by the bulk import command."""
    info = describe_file(filename)
    if not info:
        raise PlanImportError("Fayl nomidan sinf va fan aniqlanmadi")
    parsed = parse_plan(data, filename)
    if not parsed.lesson_count:
        raise PlanImportError("Faylda dars mavzulari topilmadi")
    plan, _ = Plan.objects.get_or_create(**info)
    return plan, replace_lessons(plan, parsed)
