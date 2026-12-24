from datetime import timedelta

from django.core.cache import cache
from django.test import TestCase
from django.utils import timezone

from catalog.models import Lesson, Plan, Section, Subject
from materials.models import Question

from .models import Session


class LiveTests(TestCase):
    def setUp(self):
        cache.clear()
        subject = Subject.objects.create(slug="fizika", name_uz="Fizika", name_ru="Физика")
        plan = Plan.objects.create(subject=subject, grade=10, language="uz")
        section = Section.objects.create(plan=plan, title="I chorak", order=1)
        self.lesson = Lesson.objects.create(plan=plan, section=section, number=1, title="Kuchlar")
        for i in range(6):
            Question.objects.create(
                lesson=self.lesson, text=f"Savol {i}", options=["a", "b", "c", "d"], answer=1
            )

    def create(self, **extra):
        body = {"lesson": self.lesson.id, "mode": "test", "count": 4, "minutes": 5, **extra}
        response = self.client.post("/api/live/", body, content_type="application/json")
        self.assertEqual(response.status_code, 201)
        return response.json()

    def post(self, path, body):
        return self.client.post(path, body, content_type="application/json")

    def join(self, code, name):
        return self.post(f"/api/live/{code}/join/", {"name": name})

    def right(self, code, index):
        return Session.objects.get(code=code).questions[index]["answer"]

    def test_full_test_flow(self):
        made = self.create()
        code, host = made["code"], made["token"]
        ali = self.join(code, "  Ali   Valiyev ").json()
        self.assertEqual(ali["name"], "Ali Valiyev")
        self.assertEqual(self.join(code, "ali valiyev").json()["error"], "name_taken")
        self.assertEqual(self.join(code, "A").json()["error"], "bad_name")
        vali = self.join(code, "Vali").json()

        state = self.client.get(f"/api/live/{code}/play/?token={ali['token']}").json()
        self.assertEqual(state["status"], "lobby")
        self.assertNotIn("questions", state)
        # Answers are refused before the teacher starts.
        self.assertEqual(
            self.post(f"/api/live/{code}/answer/", {"token": ali["token"], "index": 0, "choice": 0}).status_code,
            409,
        )
        self.assertEqual(self.post(f"/api/live/{code}/host/start/", {"token": "wrong"}).status_code, 403)
        self.post(f"/api/live/{code}/host/start/", {"token": host})

        state = self.client.get(f"/api/live/{code}/play/?token={ali['token']}").json()
        self.assertEqual(len(state["questions"]), 4)
        self.assertNotIn("answer", state["questions"][0])
        self.assertNotIn("review", state)

        for i in range(4):
            self.post(f"/api/live/{code}/answer/", {"token": ali["token"], "index": i, "choice": self.right(code, i)})
        wrong = (self.right(code, 0) + 1) % 4
        self.post(f"/api/live/{code}/answer/", {"token": vali["token"], "index": 0, "choice": wrong})
        # In a test an answer may be changed until the pupil hands in.
        self.post(f"/api/live/{code}/answer/", {"token": ali["token"], "index": 3, "choice": (self.right(code, 3) + 1) % 4})
        self.post(f"/api/live/{code}/done/", {"token": ali["token"]})

        mine = self.client.get(f"/api/live/{code}/play/?token={ali['token']}").json()
        self.assertTrue(mine["done"])
        self.assertEqual(mine["correct"], 3)
        self.assertEqual(mine["rank"], 1)
        self.assertEqual(len(mine["review"]), 4)
        self.assertNotIn("top", mine)  # the leaderboard appears once the session is over

        self.post(f"/api/live/{code}/done/", {"token": vali["token"]})
        board = self.client.get(f"/api/live/{code}/host/?token={host}").json()
        self.assertEqual(board["status"], "finished")  # everyone handed in
        self.assertEqual([p["name"] for p in board["players"]], ["Ali Valiyev", "Vali"])
        self.assertEqual(board["questions"][0]["right"], 1)
        self.assertEqual(board["questions"][0]["answered"], 2)
        self.assertEqual(self.join(code, "Kech qolgan").json()["error"], "finished")
        self.assertEqual(self.client.get(f"/api/live/{code}/host/?token=x").status_code, 403)

    def test_race_scores_speed_and_locks_answers(self):
        made = self.create(mode="race", count=2, seconds=20)
        code = made["code"]
        fast, slow = self.join(code, "Tez").json(), self.join(code, "Sekin").json()
        self.post(f"/api/live/{code}/host/start/", {"token": made["token"]})
        first = self.post(
            f"/api/live/{code}/answer/", {"token": fast["token"], "index": 0, "choice": self.right(code, 0)}
        ).json()
        self.assertTrue(first["right"])
        self.assertGreater(first["score"], 900)
        again = self.post(f"/api/live/{code}/answer/", {"token": fast["token"], "index": 0, "choice": 0})
        self.assertEqual(again.status_code, 409)
        # A slow pupil: pretend the session started 15 seconds ago.
        Session.objects.filter(code=code).update(started_at=timezone.now() - timedelta(seconds=15))
        late = self.post(
            f"/api/live/{code}/answer/", {"token": slow["token"], "index": 0, "choice": self.right(code, 0)}
        ).json()
        self.assertLess(late["score"], first["score"])
        self.assertGreaterEqual(late["score"], 600)
        miss = self.post(f"/api/live/{code}/answer/", {"token": slow["token"], "index": 1, "choice": None}).json()
        self.assertFalse(miss["right"])
        state = self.client.get(f"/api/live/{code}/play/?token={slow['token']}").json()
        self.assertTrue(state["done"])  # answered every question

    def test_time_limit_closes_session(self):
        made = self.create(minutes=1)
        code = made["code"]
        ali = self.join(code, "Ali").json()
        self.post(f"/api/live/{code}/host/start/", {"token": made["token"]})
        Session.objects.filter(code=code).update(started_at=timezone.now() - timedelta(seconds=61))
        response = self.post(f"/api/live/{code}/answer/", {"token": ali["token"], "index": 0, "choice": 1})
        self.assertEqual(response.status_code, 409)
        self.assertEqual(self.client.get(f"/api/live/{code}/").json()["status"], "finished")

    def test_create_rejects_bad_input(self):
        self.assertEqual(self.post("/api/live/", {"lesson": self.lesson.id, "mode": "x"}).status_code, 400)
        self.assertEqual(self.post("/api/live/", {"lesson": 999999, "mode": "test"}).status_code, 404)
        Question.objects.all().delete()
        response = self.post("/api/live/", {"lesson": self.lesson.id, "mode": "test"})
        self.assertEqual(response.json()["error"], "no_questions")
        self.assertEqual(self.client.get("/api/live/NOPE22/").status_code, 404)

    def test_host_can_remove_player_in_lobby(self):
        made = self.create()
        code = made["code"]
        self.join(code, "Hazilkash")
        board = self.client.get(f"/api/live/{code}/host/?token={made['token']}").json()
        self.post(f"/api/live/{code}/host/kick/", {"token": made["token"], "player": board["players"][0]["id"]})
        board = self.client.get(f"/api/live/{code}/host/?token={made['token']}").json()
        self.assertEqual(board["players"], [])
