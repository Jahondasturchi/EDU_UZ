from django.db import models

from catalog.models import Language, Lesson, Subject, Textbook


class Source(models.TextChoices):
    AI = "ai", "AI yaratgan"
    MANUAL = "manual", "Qo‘lda kiritilgan"
    DEMO = "demo", "Namuna"


class Material(models.Model):
    """Everything a teacher shows or prints for one lesson. Shapes are checked by
    materials.schema.clean_material before saving."""

    lesson = models.OneToOneField(Lesson, on_delete=models.CASCADE, related_name="material")
    slides = models.JSONField("Slaydlar", default=list)
    handout = models.JSONField("Tarqatma topshiriqlar", default=list)
    worksheet = models.JSONField("Tarqatma bloklari", default=list)
    cards = models.JSONField("O‘yin kartochkalari", default=list)
    terms = models.JSONField("Kalit so‘zlar", default=list, blank=True)
    source = models.CharField(max_length=10, choices=Source.choices, default=Source.MANUAL)
    model_name = models.CharField("AI modeli", max_length=80, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Dars materiali"
        verbose_name_plural = "Dars materiallari"

    def __str__(self):
        return str(self.lesson)


class Question(models.Model):
    """One multiple-choice question in the bank of a lesson."""

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField("Savol")
    options = models.JSONField("Variantlar")  # list of 4 strings
    answer = models.PositiveSmallIntegerField("To‘g‘ri javob (0–3)")
    explanation = models.TextField("Izoh", blank=True)
    source = models.CharField(max_length=10, choices=Source.choices, default=Source.MANUAL)

    class Meta:
        ordering = ["lesson", "id"]
        verbose_name = "Test savoli"
        verbose_name_plural = "Test savollari"

    def __str__(self):
        return self.text[:80]


class TextbookText(models.Model):
    """Plain text of a textbook, extracted once so that AI prompts can quote it."""

    textbook = models.OneToOneField(Textbook, on_delete=models.CASCADE, related_name="extracted")
    text = models.TextField(blank=True)
    extracted_at = models.DateTimeField(auto_now=True)

    @classmethod
    def for_lesson(cls, lesson: Lesson) -> str:
        plan = lesson.plan
        rows = cls.objects.filter(
            textbook__subject=plan.subject, textbook__grade=plan.grade,
            textbook__language=plan.language,
        )
        if not rows.exists() and plan.subject.slug in ("algebra", "geometriya"):
            # Upper grades often have one "Matematika" book for both subjects.
            rows = cls.objects.filter(
                textbook__subject__slug="matematika", textbook__grade=plan.grade,
                textbook__language=plan.language,
            )
        # A subject can have several parts; scanned books have no text, so take the fullest.
        row = max(rows, key=lambda r: len(r.text), default=None)
        return row.text if row else ""


__all__ = ["Language", "Material", "Question", "Source", "Subject", "TextbookText"]
