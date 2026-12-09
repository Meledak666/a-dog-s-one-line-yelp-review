import os

ENTRY = "2/5 stars: It keeps the squirrels out and the smells in, but every gap is exactly wide enough for my head and nothing else."
MAX_CHARS = 200
MIN_WORDS = 15
MAX_WORDS = 26


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry outside 1-200 chars"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY.isascii(), "entry must be ASCII"
    assert "stars" in ENTRY, "entry must carry a star rating"
    assert MIN_WORDS <= len(ENTRY.split()) <= MAX_WORDS, "entry outside 15-26 words"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
