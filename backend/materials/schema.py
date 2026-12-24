"""Shape of lesson materials. The same checks run on AI output, demo files and admin edits,
so the frontend can trust what it receives."""

SLIDE_KINDS = ("title", "content", "formula", "example", "question", "summary")
LIMITS = {"slides": (3, 14), "handout": (0, 12), "cards": (4, 16), "questions": (4, 20)}

# Animated pictures a slide can show. The frontend draws them; nothing is downloaded.
SCENES = (
    "vectors", "circular", "projectile", "pendulum", "wave", "orbit", "spring", "incline",
    "freefall", "collision", "lens", "circuit", "atom", "molecules", "unitcircle", "triangle",
)
# Worksheet block kinds; each gets its own colour and icon on the printed page.
BLOCK_KINDS = ("calc", "find", "draw", "truefalse", "life", "logic", "create", "match")
FN_CHARS = set("0123456789abcdefghijklmnopqrstuvwxyz+-*/^()., ")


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


def _number(value, where: str, low: float = -1e6, high: float = 1e6) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
        raise MaterialError(f"{where}: son kerak")
    return value


def _fn(value, where: str) -> str:
    """A formula such as "2*sin(x)+1". Only a small safe alphabet is accepted; the frontend
    parses it itself and never evaluates it as code."""
    value = _text(value, where, 80).lower()
    if not set(value) <= FN_CHARS:
        raise MaterialError(f"{where}: formulada ruxsat etilmagan belgi bor")
    return value


def _range(value, where: str, default: list) -> list:
    if value is None:
        return default
    if not isinstance(value, list) or len(value) != 2:
        raise MaterialError(f"{where}: [boshi, oxiri] kerak")
    low, high = _number(value[0], where), _number(value[1], where)
    if low >= high:
        raise MaterialError(f"{where}: boshi oxiridan kichik bo‘lsin")
    return [low, high]


def clean_visual(raw, where: str) -> dict | None:
    """Picture of a slide: a graph, a number line, a 3D surface, a bar chart or a ready
    animated scene. A broken picture is dropped rather than failing the whole lesson."""
    if not isinstance(raw, dict) or not raw.get("type"):
        return None
    kind = raw["type"]
    try:
        caption = _text(raw.get("caption"), f"{where}.caption", 120, required=False)
        if kind == "plot":
            curves = raw.get("curves")
            if not isinstance(curves, list) or not 1 <= len(curves) <= 4:
                raise MaterialError(f"{where}.curves: 1 dan 4 gacha egri chiziq")
            return {
                "type": kind,
                "caption": caption,
                "curves": [
                    {
                        "fn": _fn(c.get("fn") if isinstance(c, dict) else c, f"{where}.fn"),
                        "label": _text(c.get("label"), f"{where}.label", 40, required=False)
                        if isinstance(c, dict)
                        else "",
                    }
                    for c in curves
                ],
                "x": _range(raw.get("x"), f"{where}.x", [-5, 5]),
                "y": _range(raw.get("y"), f"{where}.y", None) if raw.get("y") else None,
                "xlabel": _text(raw.get("xlabel"), f"{where}.xlabel", 20, required=False) or "x",
                "ylabel": _text(raw.get("ylabel"), f"{where}.ylabel", 20, required=False) or "y",
            }
        if kind == "surface":
            return {
                "type": kind,
                "caption": caption,
                "fn": _fn(raw.get("fn"), f"{where}.fn"),
                "range": _range(raw.get("range"), f"{where}.range", [-3, 3]),
            }
        if kind == "numberline":
            marks = raw.get("marks") or []
            intervals = raw.get("intervals") or []
            if not isinstance(marks, list) or not isinstance(intervals, list) or len(marks) > 8:
                raise MaterialError(f"{where}: marks/intervals ro‘yxat bo‘lsin")
            return {
                "type": kind,
                "caption": caption,
                "range": _range(raw.get("range"), f"{where}.range", [-5, 5]),
                "marks": [
                    {
                        "at": _number(m.get("at"), f"{where}.marks"),
                        "label": _text(m.get("label"), f"{where}.marks", 20, required=False),
                    }
                    for m in marks
                ],
                "intervals": [_range(i, f"{where}.intervals", None) for i in intervals[:3]],
            }
        if kind == "chart":
            labels, values = raw.get("labels"), raw.get("values")
            if (
                not isinstance(labels, list)
                or not isinstance(values, list)
                or len(labels) != len(values)
                or not 2 <= len(labels) <= 8
            ):
                raise MaterialError(f"{where}: labels va values 2 dan 8 gacha, teng sonda")
            return {
                "type": kind,
                "caption": caption,
                "labels": [_text(l, f"{where}.labels", 30) for l in labels],
                "values": [_number(v, f"{where}.values", 0) for v in values],
                "unit": _text(raw.get("unit"), f"{where}.unit", 20, required=False),
            }
        if kind == "scene" and raw.get("name") in SCENES:
            return {"type": kind, "caption": caption, "name": raw["name"]}
    except (MaterialError, AttributeError):
        return None
    return None


def clean_worksheet(data, handout: list[dict]) -> list[dict]:
    """Blocks of the printed worksheet. Old materials have only a flat task list; it becomes
    a single block so that there is one renderer."""
    raw_blocks = data.get("worksheet")
    if not raw_blocks:
        if not handout:
            raise MaterialError("worksheet: kamida bitta blok kerak")
        return [{"kind": "calc", "title": "", "intro": "", "items": handout}]
    if not isinstance(raw_blocks, list) or not 1 <= len(raw_blocks) <= 8:
        raise MaterialError("worksheet: 1 dan 8 gacha blok bo‘lishi kerak")
    blocks = []
    for n, raw in enumerate(raw_blocks, start=1):
        where = f"worksheet[{n}]"
        if not isinstance(raw, dict):
            raise MaterialError(f"{where}: obyekt bo‘lishi kerak")
        kind = raw.get("kind") if raw.get("kind") in BLOCK_KINDS else "calc"
        items = raw.get("items")
        if not isinstance(items, list) or not 1 <= len(items) <= 8:
            raise MaterialError(f"{where}.items: 1 dan 8 gacha topshiriq")
        cleaned = []
        for item in items:
            if not isinstance(item, dict):
                raise MaterialError(f"{where}.items: obyekt bo‘lishi kerak")
            entry = {
                "task": _text(item.get("task"), f"{where}.task", 400),
                "answer": _text(item.get("answer"), f"{where}.answer", 400, required=False),
            }
            if kind == "truefalse":
                if not isinstance(item.get("truth"), bool):
                    raise MaterialError(f"{where}.truth: true yoki false kerak")
                entry["truth"] = item["truth"]
            cleaned.append(entry)
        blocks.append(
            {
                "kind": kind,
                "title": _text(raw.get("title"), f"{where}.title", 80),
                "intro": _text(raw.get("intro"), f"{where}.intro", 240, required=False),
                "items": cleaned,
            }
        )
    return blocks


def clean_terms(raw) -> list[str]:
    """Key single words of the lesson for word puzzles; anything unusable is skipped."""
    terms = []
    for word in raw if isinstance(raw, list) else []:
        if not isinstance(word, str):
            continue
        word = word.strip().replace("‘", "").replace("’", "").replace("ʻ", "").replace("'", "")
        if 3 <= len(word) <= 12 and word.isalpha() and word.upper() not in terms:
            terms.append(word.upper())
    return terms[:12]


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
                "visual": clean_visual(raw.get("visual"), f"{where}.visual"),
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
    handout = clean_pairs(data, "handout", "task", "answer") if data.get("handout") else []
    return {
        "slides": clean_slides(data),
        "handout": handout,
        "worksheet": clean_worksheet(data, handout),
        "terms": clean_terms(data.get("terms")),
        "cards": clean_pairs(data, "cards", "q", "a"),
        "questions": clean_questions(data),
    }


# JSON Schema sent to the AI provider so that it answers in exactly this shape.
_STR = {"type": "string"}
_NUM = {"type": "number"}
_PAIR = {"type": "array", "items": _NUM}
_VISUAL = {
    "type": "object",
    "properties": {
        "type": {"type": "string", "enum": ["plot", "surface", "numberline", "chart", "scene"]},
        "caption": _STR,
        "curves": {
            "type": "array",
            "items": {"type": "object", "properties": {"fn": _STR, "label": _STR}, "required": ["fn"]},
        },
        "fn": _STR,
        "x": _PAIR,
        "y": _PAIR,
        "range": _PAIR,
        "xlabel": _STR,
        "ylabel": _STR,
        "marks": {
            "type": "array",
            "items": {"type": "object", "properties": {"at": _NUM, "label": _STR}, "required": ["at"]},
        },
        "intervals": {"type": "array", "items": _PAIR},
        "labels": {"type": "array", "items": _STR},
        "values": {"type": "array", "items": _NUM},
        "unit": _STR,
        "name": {"type": "string", "enum": list(SCENES)},
    },
    "required": ["type"],
}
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
                    "visual": _VISUAL,
                },
                "required": ["kind", "title", "points"],
            },
        },
        "worksheet": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "kind": {"type": "string", "enum": list(BLOCK_KINDS)},
                    "title": _STR,
                    "intro": _STR,
                    "items": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {"task": _STR, "answer": _STR, "truth": {"type": "boolean"}},
                            "required": ["task"],
                        },
                    },
                },
                "required": ["kind", "title", "items"],
            },
        },
        "terms": {"type": "array", "items": _STR},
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
    "required": ["slides", "worksheet", "cards", "questions", "terms"],
}
