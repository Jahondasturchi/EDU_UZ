import copy
import json
from pathlib import Path

from django.core.management import call_command
from django.test import TestCase

from catalog.importer import import_plan_file
from catalog.models import Lesson
from catalog.tests import UZ_NAME, UZ_ROWS, workbook

from .generation import (
    GenerationError, build_prompt, extract_text, find_excerpt, generate_for_lesson,
    parse_json_text,
)
from .models import Material, Question, Source
from .schema import MaterialError, clean_material
from .services import save_material

DEMO = json.loads(
    (Path(__file__).parent / "demo" / "fizika-10-uz.json").read_text(encoding="utf-8")
)
DOC = DEMO["lessons"]["1"]


class FakeProvider:
    model = "fake-model"

    def __init__(self, data):
        self.data, self.prompts = data, []

    def generate(self, prompt):
        self.prompts.append(prompt)
        return copy.deepcopy(self.data)


class SchemaTests(TestCase):
    def test_demo_files_are_valid(self):
        for number, doc in DEMO["lessons"].items():
            with self.subTest(lesson=number):
                clean_material(doc)

    def broken(self, change):
        doc = copy.deepcopy(DOC)
        change(doc)
        with self.assertRaises(MaterialError):
            clean_material(doc)

    def test_old_flat_handout_becomes_one_block(self):
        doc = copy.deepcopy(DOC)
        doc.pop("worksheet")
        blocks = clean_material(doc)["worksheet"]
        self.assertEqual(len(blocks), 1)
        self.assertEqual(blocks[0]["items"], clean_material(doc)["handout"])

    def test_visuals_are_checked_and_bad_ones_dropped(self):
        doc = copy.deepcopy(DOC)
        doc["slides"][0]["visual"] = {"type": "plot", "curves": [{"fn": "2*SIN(x)+x^2"}], "x": [-2, 2]}
        doc["slides"][1]["visual"] = {"type": "plot", "curves": [{"fn": "alert(1);x"}]}
        doc["slides"][2]["visual"] = {"type": "scene", "name": "no-such-scene"}
        slides = clean_material(doc)["slides"]
        self.assertEqual(slides[0]["visual"]["curves"][0]["fn"], "2*sin(x)+x^2")
        self.assertEqual(slides[0]["visual"]["xlabel"], "x")
        self.assertIsNone(slides[1]["visual"])  # ";" is outside the formula alphabet
        self.assertIsNone(slides[2]["visual"])
        kinds = {s["visual"]["type"] for s in clean_material(DOC)["slides"] if s["visual"]}
        self.assertEqual(kinds, {"scene", "numberline", "plot", "surface", "chart"})

    def test_rejects_bad_documents(self):
        self.broken(lambda d: d["questions"][0].update(answer=4))
        self.broken(lambda d: d["questions"][0].update(answer=True))
        self.broken(lambda d: d["questions"][0].update(options=["a", "b", "c"]))
        self.broken(lambda d: d["questions"][0].update(options=["a", "a", "b", "c"]))
        self.broken(lambda d: d.update(slides=d["slides"][:1]))
        self.broken(lambda d: d["slides"][0].update(title=""))
        self.broken(lambda d: d["cards"][0].update(a=5))
        self.broken(lambda d: (d.pop("handout"), d.pop("worksheet")))
        self.broken(lambda d: d["worksheet"][0].update(items=[]))
        self.broken(lambda d: d["worksheet"][2]["items"][0].pop("truth"))
        with self.assertRaises(MaterialError):
            clean_material([])

    def test_unknown_slide_kind_becomes_content(self):
        doc = copy.deepcopy(DOC)
        doc["slides"][1]["kind"] = "weird"
        self.assertEqual(clean_material(doc)["slides"][1]["kind"], "content")


class WithPlan(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.plan, _ = import_plan_file(workbook(UZ_ROWS), UZ_NAME)
        cls.first, cls.exam, cls.third = cls.plan.lessons.order_by("number")


class ServiceTests(WithPlan):
    def test_regeneration_keeps_manual_questions(self):
        save_material(self.first, DOC, Source.AI)
        manual = Question.objects.create(
            lesson=self.first, text="Qo‘lda", options=["a", "b", "c", "d"], answer=0
        )
        save_material(self.first, DOC, Source.AI)
        self.assertEqual(Material.objects.count(), 1)
        self.assertEqual(self.first.questions.count(), len(DOC["questions"]) + 1)
        self.assertTrue(Question.objects.filter(pk=manual.pk).exists())

    def test_invalid_document_changes_nothing(self):
        save_material(self.first, DOC, Source.AI)
        with self.assertRaises(MaterialError):
            save_material(self.first, {"slides": []}, Source.AI)
        self.assertEqual(self.first.questions.count(), len(DOC["questions"]))

    def test_demo_loader_does_not_overwrite_real_content(self):
        save_material(self.first, DOC, Source.AI)
        call_command("load_demo_materials", verbosity=0)
        self.assertEqual(Material.objects.get(lesson=self.first).source, Source.AI)


class GenerationTests(WithPlan):
    def test_generate_stores_material(self):
        provider = FakeProvider(DOC)
        generate_for_lesson(self.third, provider)
        material = Material.objects.get(lesson=self.third)
        self.assertEqual((material.source, material.model_name), (Source.AI, "fake-model"))
        self.assertIn("Mexanik tebranishlar", provider.prompts[0])
        self.assertIn("Kuchlarni qo‘shish", provider.prompts[0])  # previous lesson as context
        self.assertNotIn("BSB", provider.prompts[0])

    def test_prompt_language_and_excerpt(self):
        self.assertIn("o‘zbek tilida", build_prompt(self.first))
        self.assertIn("<textbook>\nMATN", build_prompt(self.first, "MATN"))
        self.plan.language = "ru"
        self.assertIn("русском", build_prompt(self.first))

    def test_find_excerpt_uses_body_not_table_of_contents(self):
        book = "Mundarija: Kuchlarni qo'shish ... 5\n" + "x" * 500 + "\nKUCHLARNI  QO‘SHISH\nMatn boshi"
        excerpt = find_excerpt(book, "Kuchlarni qo‘shish")
        self.assertIn("Matn boshi", excerpt)
        self.assertEqual(find_excerpt(book, "Yo‘q mavzu"), "")
        self.assertEqual(find_excerpt("", "Kuchlarni qo‘shish"), "")

    def test_response_parsing(self):
        self.assertEqual(extract_text({"output_text": "{}"}), "{}")
        nested = {"outputs": [{"type": "thought"}, {"content": [{"text": '{"slides": 1}'}]}]}
        self.assertEqual(extract_text(nested), '{"slides": 1}')
        self.assertEqual(parse_json_text('```json\n{"a": 1}\n```'), {"a": 1})
        for bad in ("oops", "[1]"):
            with self.assertRaises(GenerationError):
                parse_json_text(bad)
        with self.assertRaises(GenerationError):
            extract_text({"status": "failed"})


class ApiTests(WithPlan):
    def test_material_endpoint(self):
        empty = self.client.get(f"/api/lessons/{self.third.id}/material/").json()
        self.assertEqual((empty["ready"], empty["slides"]), (False, []))
        save_material(self.first, DOC, Source.DEMO)
        data = self.client.get(f"/api/lessons/{self.first.id}/material/").json()
        self.assertTrue(data["ready"])
        self.assertEqual(len(data["slides"]), len(DOC["slides"]))
        n = len(DOC["questions"])
        self.assertEqual(data["question_count"], {"lesson": n, "upto": n})

    def test_test_endpoint_scopes_and_shuffling(self):
        save_material(self.first, DOC, Source.DEMO)
        save_material(self.third, DEMO["lessons"]["2"], Source.DEMO)
        url = f"/api/lessons/{self.third.id}/test/"
        n1, n2 = len(DOC["questions"]), len(DEMO["lessons"]["2"]["questions"])
        own = self.client.get(url, {"count": 50}).json()
        self.assertEqual((own["available"], len(own["questions"])), (n2, n2))
        upto = self.client.get(url, {"count": 12, "scope": "upto"}).json()
        self.assertEqual((upto["available"], len(upto["questions"])), (n1 + n2, 12))
        self.assertEqual(len({q["id"] for q in upto["questions"]}), 12)
        for q in own["questions"]:
            original = Question.objects.get(pk=q["id"])
            self.assertEqual(q["options"][q["answer"]], original.options[original.answer])
        first_only = self.client.get(f"/api/lessons/{self.first.id}/test/", {"scope": "upto"}).json()
        self.assertEqual(first_only["available"], n1)
        self.assertEqual(len(self.client.get(url, {"count": "abc"}).json()["questions"]), 10)

    def test_unpublished_plan_is_hidden(self):
        self.plan.is_published = False
        self.plan.save()
        self.assertEqual(self.client.get(f"/api/lessons/{self.first.id}/material/").status_code, 404)
        self.assertEqual(self.client.get(f"/api/lessons/{self.first.id}/test/").status_code, 404)
