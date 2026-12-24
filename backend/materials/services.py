from django.db import transaction

from catalog.models import Lesson

from .models import Material, Question, Source
from .schema import clean_material


@transaction.atomic
def save_material(lesson: Lesson, data: dict, source: str, model_name: str = "") -> Material:
    """Validate and store a material document, replacing what the lesson had from the same
    kind of source. Questions typed in by hand are never removed."""
    cleaned = clean_material(data)
    material, _ = Material.objects.update_or_create(
        lesson=lesson,
        defaults={
            "slides": cleaned["slides"], "handout": cleaned["handout"],
            "worksheet": cleaned["worksheet"],
            "terms": cleaned["terms"],
            "cards": cleaned["cards"], "source": source, "model_name": model_name,
        },
    )
    lesson.questions.exclude(source=Source.MANUAL).delete()
    Question.objects.bulk_create(
        Question(lesson=lesson, source=source, **q) for q in cleaned["questions"]
    )
    return material
