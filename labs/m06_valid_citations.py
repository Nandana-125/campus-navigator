# The Stacks: RAG engineering lab
# validate_citations(answer, n_sources)
#
# Return a dict with keys "uncited" (True if the answer has no citation markers), "bad" (sorted distinct cited numbers outside 1..n_sources) and "valid" (True only if there is at least one citation and none are bad).
#
# Run with:  python this_file.py
# Every test must print PASS.

import re


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Get the sorted, unique cited numbers (same as the last lab).
#   Step 2: "bad" = the numbers smaller than 1 or bigger than n_sources.
#   Step 3: "uncited" = True if there are no numbers at all.
#   Step 4: "valid" = True only if there is at least one number and no bad ones.
#   Step 5: Return a dict with those three keys.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def validate_citations(answer, n_sources):

    citations = re.findall(r"\[(\d+)\]", answer)
    numbers = []
    uncited = False
    bad = []
    valid = False
    for c in citations:
        numbers.append(int(c))

    numbers = sorted(set(numbers))

    if not numbers:
        uncited = True

    for n in numbers:
        if n < 1 or n > n_sources:
            bad.append(n)
    if not bad and numbers:
        valid = True

    return {"uncited": uncited, "bad": bad, "valid": valid}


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
        "all good",
        lambda: validate_citations("Yes [1], and [2].", 2),
        {"uncited": False, "bad": [], "valid": True},
    ),
    check(
        "cites a missing source",
        lambda: validate_citations("Yes [3].", 2),
        {"uncited": False, "bad": [3], "valid": False},
    ),
    check(
        "no citations",
        lambda: validate_citations("Probably yes.", 2),
        {"uncited": True, "bad": [], "valid": False},
    ),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
