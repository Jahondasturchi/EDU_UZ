from django import forms
from django.contrib import admin, messages

from catalog.admin import LessonAdmin
from catalog.models import Lesson

from .generation import GeminiProvider, GenerationError, generate_for_lesson
from .models import Material, Question
from .schema import MaterialError, clean_pairs, clean_questions, clean_slides

MAX_PER_ACTION = 5  # the request has to finish before the browser gives up


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material
        fields = "__all__"

    def _clean_part(self, name, cleaner):
        try:
            return cleaner({name: self.cleaned_data.get(name)})
        except MaterialError as exc:
            raise forms.ValidationError(str(exc))

    def clean_slides(self):
        return self._clean_part("slides", clean_slides)

    def clean_handout(self):
        return self._clean_part("handout", lambda d: clean_pairs(d, "handout", "task", "answer"))

    def clean_cards(self):
        return self._clean_part("cards", lambda d: clean_pairs(d, "cards", "q", "a"))


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    form = MaterialForm
    list_display = ("lesson", "source", "model_name", "updated_at")
    list_filter = ("source", "lesson__plan__subject", "lesson__plan__grade")
    raw_id_fields = ("lesson",)
    search_fields = ("lesson__title",)


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = "__all__"

    def clean(self):
        data = super().clean()
        if self.errors:
            return data
        try:
            clean_questions({"questions": [
                {k: data.get(k) for k in ("text", "options", "answer", "explanation")}
            ] * 4})
        except MaterialError as exc:
            raise forms.ValidationError(str(exc).replace("questions[1].", ""))
        return data


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    form = QuestionForm
    list_display = ("text", "lesson", "source")
    list_filter = ("source", "lesson__plan__subject", "lesson__plan__grade")
    raw_id_fields = ("lesson",)
    search_fields = ("text",)


@admin.action(description="AI bilan material yaratish (ko‘pi bilan 5 ta dars)")
def generate_with_ai(modeladmin, request, queryset):
    lessons = list(queryset.filter(is_assessment=False).select_related("plan__subject")[: MAX_PER_ACTION + 1])
    if len(lessons) > MAX_PER_ACTION:
        messages.error(request, f"Bir martada ko‘pi bilan {MAX_PER_ACTION} ta dars tanlang.")
        return
    try:
        provider = GeminiProvider()
    except GenerationError as exc:
        messages.error(request, str(exc))
        return
    for lesson in lessons:
        try:
            generate_for_lesson(lesson, provider)
        except (GenerationError, MaterialError) as exc:
            messages.warning(request, f"{lesson}: {exc}")
        else:
            messages.success(request, f"{lesson}: material tayyor")


admin.site.unregister(Lesson)


@admin.register(Lesson)
class LessonWithMaterialAdmin(LessonAdmin):
    actions = [generate_with_ai]
    list_display = (*LessonAdmin.list_display, "has_material")

    @admin.display(boolean=True, description="Material")
    def has_material(self, obj):
        return hasattr(obj, "material")

    def get_queryset(self, request):
        return super().get_queryset(request).select_related("material")
