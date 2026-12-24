import secrets

from django.db import models
from django.utils import timezone

from catalog.models import Lesson

# No 0/O or 1/I/L: pupils type the code by hand when the QR code is not handy.
CODE_ALPHABET = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"


def new_code() -> str:
    return "".join(secrets.choice(CODE_ALPHABET) for _ in range(6))


def new_token() -> str:
    return secrets.token_urlsafe(24)


class Session(models.Model):
    """One live test or game a teacher runs in class. Pupils join by code, with a name only."""

    class Mode(models.TextChoices):
        TEST = "test", "Test"
        RACE = "race", "Tezkor bellashuv"

    class Status(models.TextChoices):
        LOBBY = "lobby", "Kutish"
        RUNNING = "running", "Boshlangan"
        FINISHED = "finished", "Tugagan"

    code = models.CharField(max_length=6, unique=True, default=new_code)
    host_token = models.CharField(max_length=48, default=new_token)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="live_sessions")
    mode = models.CharField(max_length=8, choices=Mode.choices)
    title = models.CharField(max_length=300)
    # Snapshot of the drawn questions: [{text, options[4], answer, explanation}].
    questions = models.JSONField()
    # Whole-test limit for a test, per-question limit for a race.
    seconds = models.PositiveIntegerField()
    status = models.CharField(max_length=8, choices=Status.choices, default=Status.LOBBY)
    created_at = models.DateTimeField(auto_now_add=True)
    started_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "onlayn sessiya"
        verbose_name_plural = "onlayn sessiyalar"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.code} · {self.title}"

    @property
    def total_seconds(self) -> int:
        if self.mode == self.Mode.RACE:
            return self.seconds * len(self.questions)
        return self.seconds

    def remaining(self, now=None) -> int | None:
        if self.status != self.Status.RUNNING:
            return None
        elapsed = ((now or timezone.now()) - self.started_at).total_seconds()
        return max(0, int(self.total_seconds - elapsed))

    def close_if_due(self) -> None:
        """Finish a running session whose time is up, or which every pupil has completed."""
        if self.status != self.Status.RUNNING:
            return
        everyone_done = (
            self.players.exists() and not self.players.filter(finished_at__isnull=True).exists()
        )
        if self.remaining() == 0 or everyone_done:
            self.status = self.Status.FINISHED
            self.finished_at = timezone.now()
            self.save(update_fields=["status", "finished_at"])


class Player(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name="players")
    name = models.CharField(max_length=40)
    token = models.CharField(max_length=48, default=new_token, unique=True)
    # {"<question index>": chosen option}; an answer cannot be changed once given in a race.
    answers = models.JSONField(default=dict)
    correct = models.PositiveIntegerField(default=0)
    score = models.PositiveIntegerField(default=0)
    joined_at = models.DateTimeField(auto_now_add=True)
    last_answer_at = models.DateTimeField(null=True, blank=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "o‘quvchi"
        verbose_name_plural = "o‘quvchilar"
        constraints = [
            models.UniqueConstraint(fields=["session", "name"], name="unique_player_name"),
        ]

    def __str__(self):
        return self.name
