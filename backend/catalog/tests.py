import io

import openpyxl
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase

from .importer import PlanImportError, describe_file, import_plan_file
from .models import Lesson, Plan
from .plan_parser import parse_filename, parse_plan

UZ_NAME = "10-sinf Fizika yillik BSB va CHSBlik@e_baza_ishreja.xlsx"
RU_NAME = "10_кл_Физика_годовой_СОР_и_СОЧ@e_baza_ishreja.xlsx"


def workbook(rows, extra_sheets=()) -> bytes:
    book = openpyxl.Workbook()
    for row in rows:
        book.active.append(row)
    for title, sheet_rows in extra_sheets:
        sheet = book.create_sheet(title)
        for row in sheet_rows:
            sheet.append(row)
    buffer = io.BytesIO()
    book.save(buffer)
    return buffer.getvalue()


UZ_ROWS = [
    ["TAQVIM-MAVZU REJA\nFizika — 10-sinf"],
    ["Dars tartibi", "Dars mavzusi", "Soat", "Taqvimiy muddat"],
    ["I CHORAK (2 soat)\nIzoh: 2-darsda BSB o‘tkaziladi"],
    [1, "Kuchlarni qo‘shish", 1],
    ["2", "1-BSB (30 ball)", 1],
    ["II CHORAK"],
    ["3-dars", "Mexanik tebranishlar", 1],
    ["JAMI:", 3],
]
TEMPLATE_SHEET = ("TMR chorak", [["I CHORAK"], [1, "[Dars mavzusi]", 1], [2, "[Dars mavzusi]", 1]])
# Real files carry a longer worked example from another subject on a later sheet.
EXAMPLE_SHEET = ("Пример КТП", [["I ЧЕТВЕРТЬ"]] + [[n, f"Числа {n}", 1] for n in range(1, 9)])


class ParserTests(TestCase):
    def test_sections_lessons_and_assessments(self):
        plan = parse_plan(workbook(UZ_ROWS, [EXAMPLE_SHEET, TEMPLATE_SHEET]), UZ_NAME)
        self.assertEqual([s.title for s in plan.sections], ["I CHORAK (2 soat)", "II CHORAK"])
        self.assertEqual([len(s.lessons) for s in plan.sections], [2, 1])
        lessons = [x for s in plan.sections for x in s.lessons]
        self.assertEqual([x.number for x in lessons], [1, 2, 3])
        self.assertEqual([x.is_assessment for x in lessons], [False, True, False])

    def test_lesson_above_first_heading_joins_first_section(self):
        rows = [[1, "Kirish", 1], ["I CHORAK"], [2, "Mavzu", 1]]
        plan = parse_plan(workbook(rows), UZ_NAME)
        self.assertEqual([(s.title, len(s.lessons)) for s in plan.sections], [("I CHORAK", 2)])

    def test_empty_first_sheet_falls_through(self):
        data = workbook([["Izoh"]], [("Reja", UZ_ROWS)])
        self.assertEqual(parse_plan(data, UZ_NAME).lesson_count, 3)

    def test_rows_without_titles_are_not_lessons(self):
        plan = parse_plan(workbook([["I CHORAK"], [1, None, 1], [2, None, 1]]), UZ_NAME)
        self.assertEqual(plan.lesson_count, 0)

    def test_filenames(self):
        self.assertEqual(parse_filename(UZ_NAME), (10, "Fizika", "uz"))
        self.assertEqual(parse_filename(RU_NAME), (10, "Физика", "ru"))
        self.assertEqual(
            parse_filename("5_sinf_Texnologiya_yillik_dizayn_BSB_va_CHSBlik@e.xlsx"),
            (5, "Texnologiya dizayn", "uz"),
        )
        self.assertIsNone(parse_filename("notes.xlsx"))


class ImporterTests(TestCase):
    def test_both_languages_share_one_subject(self):
        uz, _ = import_plan_file(workbook(UZ_ROWS), UZ_NAME)
        ru, _ = import_plan_file(workbook(UZ_ROWS), RU_NAME)
        self.assertEqual(uz.subject, ru.subject)
        self.assertEqual((uz.language, ru.language), ("uz", "ru"))

    def test_reimport_replaces_lessons(self):
        import_plan_file(workbook(UZ_ROWS), UZ_NAME)
        plan, count = import_plan_file(workbook(UZ_ROWS[:5]), UZ_NAME)
        self.assertEqual((count, Plan.objects.count(), plan.lessons.count()), (2, 1, 2))

    def test_variant_and_unknown_subject(self):
        info = describe_file("5_sinf_Texnologiya_yillik_dizayn_BSB_va_CHSBlik@e.xlsx")
        self.assertEqual((info["subject"].slug, info["variant"]), ("texnologiya", "Dizayn"))
        info = describe_file("3-sinf Yangi fan yillik BSB.xlsx")
        self.assertEqual((info["subject"].name_uz, info["grade"]), ("Yangi fan", 3))

    def test_empty_file_is_rejected(self):
        with self.assertRaises(PlanImportError):
            import_plan_file(workbook([["I CHORAK"]]), UZ_NAME)


class ApiTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.plan, _ = import_plan_file(workbook(UZ_ROWS), UZ_NAME)

    def test_catalogue_flow(self):
        subjects = self.client.get("/api/subjects/?lang=uz").json()
        self.assertEqual(subjects, [{"slug": "fizika", "name": "Fizika", "grades": [10]}])
        self.assertEqual(self.client.get("/api/subjects/?lang=ru").json(), [])
        plans = self.client.get("/api/subjects/fizika/grades/10/?lang=uz").json()["plans"]
        self.assertEqual(plans, [{"id": self.plan.id, "variant": "", "lesson_count": 3}])
        detail = self.client.get(f"/api/plans/{self.plan.id}/").json()
        self.assertEqual([len(s["lessons"]) for s in detail["sections"]], [2, 1])
        middle = Lesson.objects.get(plan=self.plan, number=2)
        lesson = self.client.get(f"/api/lessons/{middle.id}/").json()
        self.assertEqual(lesson["previous"]["title"], "Kuchlarni qo‘shish")
        self.assertEqual(lesson["next"]["title"], "Mexanik tebranishlar")
        self.assertTrue(lesson["is_assessment"])

    def test_unpublished_plan_is_hidden(self):
        Plan.objects.update(is_published=False)
        self.assertEqual(self.client.get("/api/subjects/?lang=uz").json(), [])
        self.assertEqual(self.client.get(f"/api/plans/{self.plan.id}/").status_code, 404)
        lesson = Lesson.objects.first()
        self.assertEqual(self.client.get(f"/api/lessons/{lesson.id}/").status_code, 404)


class AdminUploadTests(TestCase):
    def setUp(self):
        admin = get_user_model().objects.create_superuser("admin", "a@example.com", "pw")
        self.client.force_login(admin)

    def post(self, name, data, **fields):
        form = {
            "source_file": SimpleUploadedFile(name, data),
            "subject": "", "grade": "", "language": "", "variant": "", "is_published": "on",
            **fields,
        }
        return self.client.post("/admin/catalog/plan/add/", form)

    def test_new_grade_appears_after_upload(self):
        response = self.post("3-sinf Matematika yillik BSB va CHSBlik.xlsx", workbook(UZ_ROWS))
        self.assertEqual(response.status_code, 302)
        subjects = self.client.get("/api/subjects/?lang=uz").json()
        self.assertEqual(subjects, [{"slug": "matematika", "name": "Matematika", "grades": [3]}])
        self.assertEqual(Lesson.objects.count(), 3)

    def test_unrecognised_name_needs_fields(self):
        response = self.post("reja.xlsx", workbook(UZ_ROWS))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "fayl nomidan aniqlanmadi")
        self.assertEqual(Plan.objects.count(), 0)

    def test_broken_file_is_rejected(self):
        response = self.post("3-sinf Matematika yillik BSB.xlsx", b"not a workbook")
        self.assertContains(response, "o‘qib bo‘lmadi")
