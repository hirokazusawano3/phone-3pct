import os

ENTRY = (
    "At 3% I showed him 214 photos, one bar of signal and his ex's number "
    "— he chose the photos, so I died protecting his priorities."
)


# Construction notes (phone-3pct):
# - Candidates drafted (5): maps abandoned mid-route, flashlight farewell,
#   charger begging, photo gallery last tour, low-power-mode confession.
#   Pairwise against the brief (funny, original, instantly clear; the phone
#   speaks as it dies) the last-tour won: the phone offers its owner a
#   choice with its final percent and is judged by it.
# - Hinge: "protecting" — the phone dies mid-task, and the reframe casts
#   the death as loyalty to the owner's worst priority. Funny word last.
MAX_CHARS = 140


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
