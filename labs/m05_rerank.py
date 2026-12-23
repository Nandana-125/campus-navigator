# The Stacks: RAG engineering lab
# rerank(query, candidates, score_fn, top_n)
#
# Score every candidate with score_fn(query, candidate), sort by score highest first (equal scores keep their original order), and return the top_n candidates.
#
# Run with:  python this_file.py
# Every test must print PASS.


def word_hits(query, text):
    """A stand-in cross-encoder: counts query words found in the text."""
    return sum(w in text.lower().split() for w in query.lower().split())


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Sort candidates by score_fn(query, candidate), highest first.
#   Step 2: Return the first top_n.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def rerank(query, candidates, score_fn, top_n):

    results = sorted(candidates, key=lambda c: -score_fn(query, c))

    return results[:top_n]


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
        "vegan rises",
        lambda: rerank(
            "vegan brownies",
            ["classic brownies", "fudge brownies", "vegan brownies with flax"],
            word_hits,
            1,
        ),
        ["vegan brownies with flax"],
    ),
    check(
        "stable ties", lambda: rerank("x", ["a", "b", "c"], word_hits, 2), ["a", "b"]
    ),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
