import json
from pathlib import Path

from django.core.management.base import BaseCommand

from catalog.models import Lesson
from materials.models import Source
from materials.services import save_material

DEMO_DIR = Path(__file__).resolve().parents[2] / "demo"


class Command(BaseCommand):
    help = "Load the hand-written sample materials shipped with the project."

    def handle(self, *args, **options):
        for path in sorted(DEMO_DIR.glob("*.json")):
            doc = json.loads(path.read_text(encoding="utf-8"))
            for number, data in doc["lessons"].items():
                lesson = Lesson.objects.filter(
                    plan__subject__slug=doc["subject"], plan__grade=doc["grade"],
                    plan__language=doc["language"], plan__variant="", number=int(number),
                ).first()
                if not lesson:
                    self.stderr.write(f"{path.name}: {number}-dars topilmadi")
                    continue
                if hasattr(lesson, "material") and lesson.material.source != Source.DEMO:
                    continue  # never overwrite real content with samples
                save_material(lesson, data, Source.DEMO)
                self.stdout.write(f"{path.name}: {number}. {lesson.title}")
