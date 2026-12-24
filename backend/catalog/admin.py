from django import forms
from django.contrib import admin, messages

from .importer import describe_file, replace_lessons
from .models import Lesson, Plan, Subject, Textbook
from .plan_parser import parse_plan

MAX_PLAN_BYTES = 5 * 1024 * 1024


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("name_uz", "name_ru", "slug", "order")
    list_editable = ("order",)
    search_fields = ("name_uz", "name_ru")
    prepopulated_fields = {"slug": ("name_uz",)}


class PlanForm(forms.ModelForm):
    """Subject, grade and language may be left empty when a file with a standard name
    ("6-sinf Fizika yillik ...", "6_кл_Физика_годовой ...") is uploaded."""

    class Meta:
        model = Plan
        fields = ["source_file", "subject", "grade", "language", "variant", "is_published"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        hint = "Bo‘sh qoldirilsa, fayl nomidan aniqlanadi."
        for name in ("subject", "grade", "language"):
            self.fields[name].required = False
            self.fields[name].help_text = hint
        self.parsed = None

    def clean(self):
        data = super().clean()
        upload = data.get("source_file")
        is_new_upload = upload and "source_file" in self.changed_data
        if is_new_upload:
            if not upload.name.lower().endswith((".xlsx", ".xls")):
                raise forms.ValidationError("Faqat .xlsx yoki .xls fayl yuklang.")
            if upload.size > MAX_PLAN_BYTES:
                raise forms.ValidationError("Fayl juda katta (5 MB dan oshmasin).")
            guessed = describe_file(upload.name)
            for name in ("subject", "grade", "language"):
                if not data.get(name) and guessed.get(name):
                    data[name] = guessed[name]
            if not data.get("variant") and guessed.get("variant") and not self.instance.pk:
                data["variant"] = guessed["variant"]
            try:
                self.parsed = parse_plan(upload.read(), upload.name)
            except Exception:
                raise forms.ValidationError("Faylni o‘qib bo‘lmadi. Excel fayl ekanini tekshiring.")
            finally:
                upload.seek(0)
            if not self.parsed.lesson_count:
                raise forms.ValidationError("Faylda dars mavzulari topilmadi.")
        missing = [
            str(self.fields[n].label) for n in ("subject", "grade", "language") if not data.get(n)
        ]
        if missing:
            raise forms.ValidationError(
                "Quyidagilarni tanlang (fayl nomidan aniqlanmadi): " + ", ".join(missing)
            )
        return data


@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    form = PlanForm
    list_display = ("subject", "grade", "language", "variant", "lesson_count", "is_published")
    list_filter = ("language", "grade", "subject", "is_published")
    list_editable = ("is_published",)

    @admin.display(description="Darslar soni")
    def lesson_count(self, obj):
        return obj.lessons.count()

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if form.parsed is not None:
            count = replace_lessons(obj, form.parsed)
            messages.success(request, f"Fayldan {count} ta dars mavzusi yuklandi.")


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("number", "title", "plan", "hours", "is_assessment")
    list_filter = ("plan__language", "plan__grade", "plan__subject", "is_assessment")
    search_fields = ("title",)
    list_select_related = ("plan", "plan__subject")
    raw_id_fields = ("plan", "section")


@admin.register(Textbook)
class TextbookAdmin(admin.ModelAdmin):
    list_display = ("__str__", "subject", "grade", "language", "uploaded_at")
    list_filter = ("language", "grade", "subject")


admin.site.site_header = "Edupage boshqaruvi"
admin.site.site_title = "Edupage"
