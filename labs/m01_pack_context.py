# The Stacks: RAG engineering lab
# pack_context(chunks, max_tokens)
#
# chunks is a list of (text, score) pairs. Estimate each chunk’s tokens as math.ceil(len(text) / 4). Go through chunks from highest score to lowest. Include a chunk if it still fits in the remaining budget; if it does not fit, skip it and keep checking the rest. Return the included texts in the order you included them.
#
# Run with:  python this_file.py
# Every test must print PASS.

import math


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Sort the chunks by score, highest first.
#   Step 2: Keep a running total of tokens used, starting at 0.
#   Step 3: For each chunk: work out its tokens with math.ceil(len(text) / 4).
#   Step 4: If used + tokens still fits in max_tokens, keep it and add to the total. If not, skip it.
#   Step 5: Return the list of kept texts.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def pack_context(chunks, max_tokens):
    # sorting highest first
    ranked_chunks = sorted(chunks, key=lambda p: -p[1])
    used_tokens = 0
    result = []
    for text, score in ranked_chunks:
        token = math.ceil(len(text) / 4)
        if used_tokens + token <= max_tokens:
            used_tokens = used_tokens + token
            result.append(text)

    return result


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
        "all fit",
        lambda: pack_context([("aaaa", 0.2), ("bbbbbbbb", 0.9)], 10),
        ["bbbbbbbb", "aaaa"],
    ),
    check(
        "skip big, keep small",
        lambda: pack_context([("x" * 40, 0.9), ("y" * 8, 0.5), ("z" * 4, 0.1)], 4),
        ["yyyyyyyy", "zzzz"],
    ),
    check("nothing fits", lambda: pack_context([("a" * 100, 1.0)], 5), []),
    check("rounds up", lambda: pack_context([("abcde", 0.5)], 1), []),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
