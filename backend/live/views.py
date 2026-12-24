import random

from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework.decorators import api_view, throttle_classes
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle

from materials.views import _lesson, _pool

from .models import Player, Session

MAX_PLAYERS = 60
MAX_QUESTIONS = 40
RACE_BASE = 600  # points for a correct answer in a race
RACE_BONUS = 400  # extra points for an instant answer, falling to 0 at the time limit


class CreateThrottle(AnonRateThrottle):
    rate = "30/hour"
    scope = "live_create"


class JoinThrottle(AnonRateThrottle):
    # A whole class usually shares the school's single public address.
    rate = "300/hour"
    scope = "live_join"


def _int(value, default, low, high):
    try:
        return max(low, min(int(value), high))
    except (TypeError, ValueError):
        return default


def _error(code: str, status: int = 400):
    return Response({"error": code}, status=status)


def _session(code: str) -> Session:
    session = get_object_or_404(Session, code=code.upper())
    session.close_if_due()
    return session


def _host(request, code: str):
    session = _session(code)
    token = request.query_params.get("token") or request.data.get("token")
    return session if token and token == session.host_token else None


def _ranking(session: Session) -> list[Player]:
    """Best score first; ties go to whoever finished (or answered) earlier."""
    far = timezone.now()
    return sorted(
        session.players.all(),
        key=lambda p: (-p.score, p.finished_at or p.last_answer_at or far, p.joined_at),
    )


def _public(question: dict) -> dict:
    return {"text": question["text"], "options": question["options"]}


@api_view(["POST"])
@throttle_classes([CreateThrottle])
def create_session(request):
    lesson = _lesson(_int(request.data.get("lesson"), 0, 0, 10**9))
    mode = request.data.get("mode")
    if mode not in Session.Mode.values:
        return _error("bad_mode")
    scope = "upto" if request.data.get("scope") == "upto" else "lesson"
    pool = list(_pool(lesson, scope))
    if not pool:
        return _error("no_questions")
    count = _int(request.data.get("count"), 10, 1, MAX_QUESTIONS)
    questions = []
    for q in random.sample(pool, min(count, len(pool))):
        order = random.sample(range(4), 4)
        questions.append(
            {
                "text": q.text,
                "options": [q.options[i] for i in order],
                "answer": order.index(q.answer),
                "explanation": q.explanation,
            }
        )
    if mode == Session.Mode.RACE:
        seconds = _int(request.data.get("seconds"), 20, 5, 120)
    else:
        seconds = _int(request.data.get("minutes"), 10, 1, 90) * 60
    for _ in range(5):  # a code clash is very unlikely; retry rather than fail
        try:
            with transaction.atomic():
                session = Session.objects.create(
                    lesson=lesson, mode=mode, title=lesson.title, questions=questions, seconds=seconds
                )
            break
        except IntegrityError:
            continue
    else:
        return _error("busy", 503)
    return Response({"code": session.code, "token": session.host_token}, status=201)


@api_view(["GET"])
def host_state(request, code: str):
    session = _host(request, code)
    if session is None:
        return _error("forbidden", 403)
    players = _ranking(session)
    total = len(session.questions)
    data = {
        "code": session.code,
        "mode": session.mode,
        "title": session.title,
        "status": session.status,
        "seconds": session.seconds,
        "total": total,
        "remaining": session.remaining(),
        "players": [
            {
                "id": p.id,
                "name": p.name,
                "answered": len(p.answers),
                "correct": p.correct,
                "score": p.score,
                "finished": p.finished_at is not None,
            }
            for p in players
        ],
    }
    if session.status == Session.Status.FINISHED:
        # How the class did on each question, so the teacher sees what to revisit.
        data["questions"] = [
            {
                **q,
                "right": sum(1 for p in players if p.answers.get(str(i)) == q["answer"]),
                "answered": sum(1 for p in players if str(i) in p.answers),
            }
            for i, q in enumerate(session.questions)
        ]
    return Response(data)


@api_view(["POST"])
def host_action(request, code: str, action: str):
    session = _host(request, code)
    if session is None:
        return _error("forbidden", 403)
    now = timezone.now()
    if action == "start" and session.status == Session.Status.LOBBY:
        session.status, session.started_at = Session.Status.RUNNING, now
        session.save(update_fields=["status", "started_at"])
    elif action == "finish" and session.status != Session.Status.FINISHED:
        session.status, session.finished_at = Session.Status.FINISHED, now
        session.started_at = session.started_at or now
        session.save(update_fields=["status", "started_at", "finished_at"])
    elif action == "kick" and session.status == Session.Status.LOBBY:
        session.players.filter(id=_int(request.data.get("player"), 0, 0, 10**12)).delete()
    return Response({"status": session.status})


@api_view(["GET"])
def session_info(request, code: str):
    """What a pupil sees before typing a name."""
    session = _session(code)
    return Response(
        {
            "code": session.code,
            "mode": session.mode,
            "title": session.title,
            "status": session.status,
            "subject": session.lesson.plan.subject.name(session.lesson.plan.language),
            "grade": session.lesson.plan.grade,
            "language": session.lesson.plan.language,
        }
    )


@api_view(["POST"])
@throttle_classes([JoinThrottle])
def join(request, code: str):
    session = _session(code)
    if session.status == Session.Status.FINISHED:
        return _error("finished")
    name = " ".join(str(request.data.get("name", "")).split())[:40]
    if len(name) < 2:
        return _error("bad_name")
    if session.players.count() >= MAX_PLAYERS:
        return _error("full")
    if session.players.filter(name__iexact=name).exists():
        return _error("name_taken")
    try:
        player = Player.objects.create(session=session, name=name)
    except IntegrityError:
        return _error("name_taken")
    return Response({"token": player.token, "name": player.name}, status=201)


def _player(code: str, token) -> Player | None:
    session = _session(code)
    if not token:
        return None
    player = Player.objects.filter(session=session, token=token).first()
    if player:
        player.session = session
    return player


@api_view(["GET"])
def play_state(request, code: str):
    player = _player(code, request.query_params.get("token"))
    if player is None:
        return _error("forbidden", 403)
    session = player.session
    done = player.finished_at is not None or session.status == Session.Status.FINISHED
    data = {
        "name": player.name,
        "mode": session.mode,
        "title": session.title,
        "status": session.status,
        "seconds": session.seconds,
        "total": len(session.questions),
        "remaining": session.remaining(),
        "answers": player.answers,
        "done": done,
        "correct": player.correct,
        "score": player.score,
    }
    if session.status == Session.Status.RUNNING and not done:
        data["questions"] = [_public(q) for q in session.questions]
    if done and session.status != Session.Status.LOBBY:
        ranking = _ranking(session)
        data["rank"] = ranking.index(next(p for p in ranking if p.id == player.id)) + 1
        data["players"] = len(ranking)
        # Pupils see their mistakes as soon as they finish; the questions are not reused live.
        data["review"] = [
            {**q, "chosen": player.answers.get(str(i))} for i, q in enumerate(session.questions)
        ]
        if session.status == Session.Status.FINISHED:
            data["top"] = [{"name": p.name, "score": p.score, "correct": p.correct} for p in ranking[:5]]
    return Response(data)


@api_view(["POST"])
def answer(request, code: str):
    with transaction.atomic():
        token = request.data.get("token")
        session = _session(code)
        player = (
            Player.objects.select_for_update().filter(session=session, token=token).first()
            if token
            else None
        )
        if player is None:
            return _error("forbidden", 403)
        if session.status != Session.Status.RUNNING or player.finished_at:
            return _error("closed", 409)
        total = len(session.questions)
        index = _int(request.data.get("index"), -1, -1, total - 1)
        choice = request.data.get("choice")
        if index < 0 or choice not in (0, 1, 2, 3, None):
            return _error("bad_answer")
        key, race = str(index), session.mode == Session.Mode.RACE
        now = timezone.now()
        if race and key in player.answers:
            return _error("answered", 409)
        if choice is None:
            if not race:
                player.answers.pop(key, None)
            else:
                player.answers[key] = None  # time ran out on this question
        else:
            player.answers[key] = choice
        questions = session.questions
        player.correct = sum(
            1 for i, q in enumerate(questions) if player.answers.get(str(i)) == q["answer"]
        )
        result = {}
        if race:
            right = choice == questions[index]["answer"]
            if right:
                # Speed is measured on the server, from the previous answer (or the start).
                since = player.last_answer_at or session.started_at
                spent = min((now - since).total_seconds(), session.seconds)
                player.score += RACE_BASE + round(RACE_BONUS * (1 - spent / session.seconds))
            result = {"right": right, "answer": questions[index]["answer"]}
            if len(player.answers) >= total:
                player.finished_at = now
        else:
            player.score = player.correct
        player.last_answer_at = now
        player.save()
    return Response({**result, "score": player.score, "answered": len(player.answers)})


@api_view(["POST"])
def done(request, code: str):
    player = _player(code, request.data.get("token"))
    if player is None:
        return _error("forbidden", 403)
    if player.session.status == Session.Status.RUNNING and not player.finished_at:
        player.finished_at = timezone.now()
        player.save(update_fields=["finished_at"])
        player.session.close_if_due()
    return Response({"done": True})
