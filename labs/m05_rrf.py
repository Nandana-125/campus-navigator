# The Stacks: RAG engineering lab
# rrf(rankings, k=60)
#
# rankings is a list of ranked lists of chunk ids, best first. Each id scores 1 / (k + rank) for every list it appears in, with rank starting at 1. Return all ids sorted by total score, highest first. Break ties by the order in which ids first appear, reading the lists in order.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Make a dict for scores and a list to remember the order ids first appear.
#   Step 2: Go through each ranked list. Use enumerate starting at 1 for the rank.
#   Step 3: For each id: if it is new, give it score 0 and remember it in the order list.
#   Step 4: Add 1 / (k + rank) to its score.
#   Step 5: Sort the ids by score, highest first. Ties keep first-appearance order.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def rrf(rankings, k=60):
    scores = {}
    position = []

    for rank in rankings:
        for i, r in enumerate(rank, 1):
            if r in scores:
                scores[r] = scores[r] + 1 / (k + i)

            else:
                scores[r] = 1 / (k + i)
                position.append(r)

    return sorted(position, key=lambda chunkId: scores[chunkId], reverse=True)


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
        "tie keeps first appearance",
        lambda: rrf([["a", "b", "c"], ["b", "a", "d"]]),
        ["a", "b", "c", "d"],
    ),
    check(
        "found by all lists wins",
        lambda: rrf([["x", "y"], ["y", "z"], ["y"]]),
        ["y", "x", "z"],
    ),
    check("custom k", lambda: rrf([["a", "b"]], k=0), ["a", "b"]),
    check("empty", lambda: rrf([]), []),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
