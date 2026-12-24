from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Language(models.TextChoices):
    UZ = "uz", "O‘zbek"
    RU = "ru", "Русский"


class Subject(models.Model):
    slug = models.SlugField(unique=True, max_length=60)
    name_uz = models.CharField("Nomi (o‘zbekcha)", max_length=120)
    name_ru = models.CharField("Nomi (ruscha)", max_length=120)
    order = models.PositiveIntegerField("Tartib", default=100)

    class Meta:
        ordering = ["order", "name_uz"]
        verbose_name = "Fan"
        verbose_name_plural = "Fanlar"

    def __str__(self):
        return self.name_uz

    def name(self, language: str) -> str:
        return self.name_ru if language == Language.RU else self.name_uz


GRADE_VALIDATORS = [MinValueValidator(1), MaxValueValidator(11)]


class Plan(models.Model):
    """A yearly plan: the ordered list of lesson topics for one subject, grade and language."""

    subject = models.ForeignKey(
        Subject, on_delete=models.PROTECT, related_name="plans", verbose_name="Fan"
    )
    grade = models.PositiveSmallIntegerField("Sinf", validators=GRADE_VALIDATORS)
    language = models.CharField("Ta’lim tili", max_length=2, choices=Language.choices)
    variant = models.CharField(
        "Yo‘nalish", max_length=80, blank=True,
        help_text="Masalan: Dizayn, Servis. Odatda bo‘sh.",
    )
    source_file = models.FileField(
        "Ish reja fayli (.xlsx, .xls)", upload_to="plans/", blank=True,
        help_text="Fayl yuklansa, mavzular ro‘yxati undan qayta tuziladi.",
    )
    is_published = models.BooleanField("Saytda ko‘rinadi", default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["subject__order", "grade", "language", "variant"]
        constraints = [
            models.UniqueConstraint(
                fields=["subject", "grade", "language", "variant"], name="unique_plan"
            )
        ]
        verbose_name = "Yillik ish reja"
        verbose_name_plural = "Yillik ish rejalar"

    def __str__(self):
        tail = f" ({self.variant})" if self.variant else ""
        return f"{self.subject} — {self.grade}-sinf — {self.language}{tail}"


class Section(models.Model):
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name="sections")
    order = models.PositiveSmallIntegerField()
    title = models.CharField(max_length=120, blank=True)

    class Meta:
        ordering = ["plan", "order"]
        verbose_name = "Bo‘lim (chorak)"
        verbose_name_plural = "Bo‘limlar"

    def __str__(self):
        return self.title or f"#{self.order}"


class Lesson(models.Model):
    plan = models.ForeignKey(Plan, on_delete=models.CASCADE, related_name="lessons")
    section = models.ForeignKey(Section, on_delete=models.CASCADE, related_name="lessons")
    number = models.PositiveSmallIntegerField("Dars tartibi")
    title = models.CharField("Mavzu", max_length=500)
    hours = models.DecimalField("Soat", max_digits=4, decimal_places=1, default=1)
    is_assessment = models.BooleanField("Nazorat (BSB/CHSB)", default=False)

    class Meta:
        ordering = ["plan", "number"]
        constraints = [
            models.UniqueConstraint(fields=["plan", "number"], name="unique_lesson_number")
        ]
        verbose_name = "Dars mavzusi"
        verbose_name_plural = "Dars mavzulari"

    def __str__(self):
        return f"{self.number}. {self.title}"


class Textbook(models.Model):
    subject = models.ForeignKey(
        Subject, on_delete=models.PROTECT, related_name="textbooks", verbose_name="Fan"
    )
    grade = models.PositiveSmallIntegerField("Sinf", validators=GRADE_VALIDATORS)
    language = models.CharField("Til", max_length=2, choices=Language.choices)
    title = models.CharField("Nomi", max_length=200, blank=True)
    file = models.FileField("Fayl (PDF)", upload_to="textbooks/")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["subject__order", "grade", "language"]
        verbose_name = "Darslik"
        verbose_name_plural = "Darsliklar"

    def __str__(self):
        return self.title or f"{self.subject} — {self.grade}-sinf ({self.language})"
