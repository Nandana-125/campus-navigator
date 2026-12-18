# The Stacks: RAG engineering lab
# split_with_heading(heading, body, max_words, overlap)
#
# Split body into word windows of at most max_words words, where each new window starts (max_words - overlap) words after the previous one. Stop once a window reaches the last word. Each piece is "[heading] " followed by the window’s words joined with single spaces. If the body fits in one window, return one piece.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Split the body into words.
#   Step 2: Work out the step: max_words - overlap.
#   Step 3: Start at word 0. Take the next max_words words as one window.
#   Step 4: Add "[heading] " + the window joined with spaces to the result.
#   Step 5: If this window reached the last word, stop. Otherwise move forward by step and repeat.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def split_with_heading(heading, body, max_words, overlap):
    words = body.split()
    step = max_words - overlap
    start = 0
    results = []
    for _ in range(len(words)):
        window = words[start : start + max_words]
        results.append("[" + heading + "] " + " ".join(window))
        if start + max_words >= len(words):
            break
        start = start + step

    return results


# ---------------- tests ----------------
def check(name, fn, want):
    try:
        got = fn()
    except Exception as e:
        print("FAIL  " + name + ": raised " + type(e).__name__ + ": " + str(e))
        return False
    ok = got == want
    print(
        ("PASS  " if ok else "FAIL  ")
        + name
        + ": got "
        + repr(got)
        + ", expected "
        + repr(want)
    )
    return ok


results = [
    check(
        "fits in one",
        lambda: split_with_heading(
            "4.2 Parental Leave", "Twelve weeks paid leave.", 10, 2
        ),
        ["[4.2 Parental Leave] Twelve weeks paid leave."],
    ),
    check(
        "three windows",
        lambda: split_with_heading("4.3 Sick Leave", "a b c d e f g h", 4, 1),
        [
            "[4.3 Sick Leave] a b c d",
            "[4.3 Sick Leave] d e f g",
            "[4.3 Sick Leave] g h",
        ],
    ),
    check(
        "no overlap",
        lambda: split_with_heading("H", "a b c d", 2, 0),
        ["[H] a b", "[H] c d"],
    ),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
