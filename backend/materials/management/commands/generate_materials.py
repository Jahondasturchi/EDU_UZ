import time

from django.core.management.base import BaseCommand, CommandError

from catalog.models import Lesson
from materials.generation import GeminiProvider, GenerationError, generate_for_lesson
from materials.schema import MaterialError


class Command(BaseCommand):
    help = "Generate lesson materials with AI for one plan (subject, grade, language)."

    def add_arguments(self, parser):
        parser.add_argument("--subject", required=True, help="Subject slug, e.g. fizika")
        parser.add_argument("--grade", required=True, type=int)
        parser.add_argument("--lang", default="uz", choices=["uz", "ru"])
        parser.add_argument("--variant", default="")
        parser.add_argument("--first", type=int, default=1, help="First lesson number")
        parser.add_argument("--last", type=int, default=10_000, help="Last lesson number")
        parser.add_argument("--force", action="store_true", help="Regenerate existing ones")
        parser.add_argument(
            "--pause", type=float, default=8, help="Seconds between requests (free-tier limits)"
        )

    def handle(self, *args, **o):
        lessons = Lesson.objects.filter(
            plan__subject__slug=o["subject"], plan__grade=o["grade"], plan__language=o["lang"],
            plan__variant=o["variant"], number__gte=o["first"], number__lte=o["last"],
            is_assessment=False,
        ).select_related("plan__subject")
        if not o["force"]:
            lessons = lessons.filter(material__isnull=True)
        if not lessons:
            raise CommandError("Mos dars topilmadi (yoki hammasida material bor).")
        try:
            provider = GeminiProvider()
        except GenerationError as exc:
            raise CommandError(str(exc))
        done = 0
        for index, lesson in enumerate(lessons):
            if index:
                time.sleep(o["pause"])
            try:
                generate_for_lesson(lesson, provider)
            except (GenerationError, MaterialError) as exc:
                self.stderr.write(self.style.WARNING(f"{lesson.number}. {lesson.title}: {exc}"))
                continue
            done += 1
            self.stdout.write(f"{lesson.number}. {lesson.title}: tayyor")
        self.stdout.write(self.style.SUCCESS(f"{done}/{len(lessons)} dars uchun material yaratildi"))
