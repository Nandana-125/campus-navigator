# The Stacks: RAG engineering lab
# decide_response(scores, threshold)
#
# scores are relevance scores for the retrieved chunks. Return "answer" if at least one score is at or above threshold, otherwise "not_covered". An empty list is "not_covered".
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: If the list is empty, return "not_covered".
#   Step 2: If the biggest score is at least the threshold, return "answer".
#   Step 3: Otherwise return "not_covered".
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def decide_response(scores, threshold):

    if not scores:
        return "not_covered"

    max_score = max(scores)

    if max_score >= threshold:
        return "answer"
    else:
        return "not_covered"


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
    check("one strong", lambda: decide_response([0.2, 0.71], 0.7), "answer"),
    check("all weak", lambda: decide_response([0.2, 0.3], 0.7), "not_covered"),
    check("empty", lambda: decide_response([], 0.5), "not_covered"),
    check("exactly at threshold", lambda: decide_response([0.5], 0.5), "answer"),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
