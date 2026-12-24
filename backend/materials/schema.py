"""Shape of lesson materials. The same checks run on AI output, demo files and admin edits,
so the frontend can trust what it receives."""

SLIDE_KINDS = ("title", "content", "formula", "example", "question", "summary")
LIMITS = {"slides": (3, 14), "handout": (2, 12), "cards": (4, 16), "questions": (4, 20)}


class MaterialError(ValueError):
    pass


def _text(value, where: str, limit: int = 600, required: bool = True) -> str:
    if value is None and not required:
        return ""
    if not isinstance(value, str):
        raise MaterialError(f"{where}: matn bo‘lishi kerak")
    value = value.strip()
    if required and not value:
        raise MaterialError(f"{where}: bo‘sh")
    if len(value) > limit:
        raise MaterialError(f"{where}: juda uzun ({len(value)} belgi)")
    return value


def _items(data, key: str) -> list:
    items = data.get(key)
    low, high = LIMITS[key]
    if not isinstance(items, list) or not low <= len(items) <= high:
        raise MaterialError(f"{key}: {low} dan {high} gacha element bo‘lishi kerak")
    if not all(isinstance(i, dict) for i in items):
        raise MaterialError(f"{key}: har bir element obyekt bo‘lishi kerak")
    return items


def clean_slides(data) -> list[dict]:
    slides = []
    for n, raw in enumerate(_items(data, "slides"), start=1):
        where = f"slides[{n}]"
        kind = raw.get("kind", "content")
        if kind not in SLIDE_KINDS:
            kind = "content"
        points = raw.get("points") or []
        if not isinstance(points, list) or len(points) > 6:
            raise MaterialError(f"{where}.points: ko‘pi bilan 6 ta band")
        slides.append(
            {
                "kind": kind,
                "title": _text(raw.get("title"), f"{where}.title", 140),
                "points": [_text(p, f"{where}.points", 280) for p in points],
                "formula": _text(raw.get("formula"), f"{where}.formula", 300, required=False),
                "note": _text(raw.get("note"), f"{where}.note", 500, required=False),
            }
        )
    return slides


def clean_pairs(data, key: str, first: str, second: str) -> list[dict]:
    return [
        {
            first: _text(raw.get(first), f"{key}[{n}].{first}", 500),
            second: _text(raw.get(second), f"{key}[{n}].{second}", 500),
        }
        for n, raw in enumerate(_items(data, key), start=1)
    ]


def clean_questions(data) -> list[dict]:
    questions = []
    for n, raw in enumerate(_items(data, "questions"), start=1):
        where = f"questions[{n}]"
        options = raw.get("options")
        if not isinstance(options, list) or len(options) != 4:
            raise MaterialError(f"{where}.options: aynan 4 ta variant kerak")
        options = [_text(o, f"{where}.options", 240) for o in options]
        if len(set(options)) != 4:
            raise MaterialError(f"{where}.options: variantlar takrorlanmasin")
        answer = raw.get("answer")
        if isinstance(answer, bool) or not isinstance(answer, int) or not 0 <= answer <= 3:
            raise MaterialError(f"{where}.answer: 0 dan 3 gacha son kerak")
        questions.append(
            {
                "text": _text(raw.get("text"), f"{where}.text", 500),
                "options": options,
                "answer": answer,
                "explanation": _text(
                    raw.get("explanation"), f"{where}.explanation", 500, required=False
                ),
            }
        )
    return questions


def clean_material(data) -> dict:
    """Validate a full material document; returns a normalised copy or raises MaterialError."""
    if not isinstance(data, dict):
        raise MaterialError("Material JSON obyekt bo‘lishi kerak")
    return {
        "slides": clean_slides(data),
        "handout": clean_pairs(data, "handout", "task", "answer"),
        "cards": clean_pairs(data, "cards", "q", "a"),
        "questions": clean_questions(data),
    }


# JSON Schema sent to the AI provider so that it answers in exactly this shape.
_STR = {"type": "string"}
RESPONSE_SCHEMA = {
    "type": "object",
    "properties": {
        "slides": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "kind": {"type": "string", "enum": list(SLIDE_KINDS)},
                    "title": _STR,
                    "points": {"type": "array", "items": _STR},
                    "formula": _STR,
                    "note": _STR,
                },
                "required": ["kind", "title", "points"],
            },
        },
        "handout": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"task": _STR, "answer": _STR},
                "required": ["task", "answer"],
            },
        },
        "cards": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {"q": _STR, "a": _STR},
                "required": ["q", "a"],
            },
        },
        "questions": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "text": _STR,
                    "options": {"type": "array", "items": _STR},
                    "answer": {"type": "integer"},
                    "explanation": _STR,
                },
                "required": ["text", "options", "answer"],
            },
        },
    },
    "required": ["slides", "handout", "cards", "questions"],
}
