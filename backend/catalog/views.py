from django.db.models import Count
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Language, Lesson, Plan, Subject


def _language(request) -> str:
    value = request.query_params.get("lang", Language.UZ)
    return value if value in Language.values else Language.UZ


def _lesson_json(lesson: Lesson) -> dict:
    return {
        "id": lesson.id,
        "number": lesson.number,
        "title": lesson.title,
        "hours": float(lesson.hours),
        "is_assessment": lesson.is_assessment,
    }


@api_view(["GET"])
def subject_list(request):
    """Subjects that have at least one published plan in the language, with their grades."""
    lang = _language(request)
    grades: dict[int, set[int]] = {}
    for subject_id, grade in Plan.objects.filter(language=lang, is_published=True).values_list(
        "subject_id", "grade"
    ):
        grades.setdefault(subject_id, set()).add(grade)
    return Response(
        [
            {"slug": s.slug, "name": s.name(lang), "grades": sorted(grades[s.id])}
            for s in Subject.objects.filter(id__in=grades)
        ]
    )


@api_view(["GET"])
def plan_list(request, slug: str, grade: int):
    """Plans of one subject and grade. Usually one; several when the subject has variants."""
    lang = _language(request)
    subject = get_object_or_404(Subject, slug=slug)
    plans = (
        Plan.objects.filter(subject=subject, grade=grade, language=lang, is_published=True)
        .annotate(lesson_count=Count("lessons"))
        .order_by("variant")
    )
    return Response(
        {
            "subject": {"slug": subject.slug, "name": subject.name(lang)},
            "grade": grade,
            "plans": [
                {"id": p.id, "variant": p.variant, "lesson_count": p.lesson_count} for p in plans
            ],
        }
    )


@api_view(["GET"])
def plan_detail(request, pk: int):
    plan = get_object_or_404(Plan.objects.select_related("subject"), pk=pk, is_published=True)
    # "material" is the reverse relation added by the materials app.
    ready = set(plan.lessons.filter(material__isnull=False).values_list("id", flat=True))
    by_section: dict[int, list] = {}
    for lesson in plan.lessons.all():
        by_section.setdefault(lesson.section_id, []).append(
            {**_lesson_json(lesson), "has_material": lesson.id in ready}
        )
    return Response(
        {
            "id": plan.id,
            "subject": {"slug": plan.subject.slug, "name": plan.subject.name(plan.language)},
            "grade": plan.grade,
            "language": plan.language,
            "variant": plan.variant,
            "sections": [
                {"id": s.id, "title": s.title, "lessons": by_section.get(s.id, [])}
                for s in plan.sections.all()
            ],
        }
    )


@api_view(["GET"])
def lesson_detail(request, pk: int):
    lesson = get_object_or_404(
        Lesson.objects.select_related("plan__subject", "section"), pk=pk, plan__is_published=True
    )
    plan = lesson.plan
    siblings = plan.lessons.all()
    previous = siblings.filter(number__lt=lesson.number).order_by("-number").first()
    following = siblings.filter(number__gt=lesson.number).order_by("number").first()
    return Response(
        {
            **_lesson_json(lesson),
            "section": lesson.section.title,
            "plan": {
                "id": plan.id,
                "subject": {"slug": plan.subject.slug, "name": plan.subject.name(plan.language)},
                "grade": plan.grade,
                "language": plan.language,
                "variant": plan.variant,
            },
            "previous": previous and {"id": previous.id, "title": previous.title},
            "next": following and {"id": following.id, "title": following.title},
        }
    )
