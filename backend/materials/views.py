import random

from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from rest_framework.response import Response

from catalog.models import Lesson

from .models import Material, Question

MAX_TEST_QUESTIONS = 50


def _lesson(pk: int) -> Lesson:
    return get_object_or_404(Lesson.objects.select_related("plan"), pk=pk, plan__is_published=True)


def _pool(lesson: Lesson, scope: str):
    """Questions of this lesson, or of every lesson of the plan taught so far."""
    if scope == "upto":
        return Question.objects.filter(lesson__plan=lesson.plan, lesson__number__lte=lesson.number)
    return Question.objects.filter(lesson=lesson)


@api_view(["GET"])
def material_detail(request, pk: int):
    lesson = _lesson(pk)
    material = Material.objects.filter(lesson=lesson).first()
    return Response(
        {
            "ready": material is not None,
            "source": material.source if material else None,
            "slides": material.slides if material else [],
            # Materials saved before worksheets existed have only the flat task list.
            "worksheet": (
                material.worksheet
                or [{"kind": "calc", "title": "", "intro": "", "items": material.handout}]
            )
            if material
            else [],
            "cards": material.cards if material else [],
            "terms": material.terms if material else [],
            "question_count": {s: _pool(lesson, s).count() for s in ("lesson", "upto")},
        }
    )


@api_view(["GET"])
def test_detail(request, pk: int):
    """A randomly drawn test. Options are shuffled, so every draw gives a new variant."""
    lesson = _lesson(pk)
    scope = "upto" if request.query_params.get("scope") == "upto" else "lesson"
    try:
        count = int(request.query_params.get("count", 10))
    except ValueError:
        count = 10
    count = max(1, min(count, MAX_TEST_QUESTIONS))
    pool = list(_pool(lesson, scope).select_related("lesson"))
    chosen = random.sample(pool, min(count, len(pool)))
    questions = []
    for q in chosen:
        order = random.sample(range(4), 4)
        questions.append(
            {
                "id": q.id,
                "text": q.text,
                "options": [q.options[i] for i in order],
                "answer": order.index(q.answer),
                "explanation": q.explanation,
                "lesson_number": q.lesson.number,
            }
        )
    return Response({"scope": scope, "available": len(pool), "questions": questions})
