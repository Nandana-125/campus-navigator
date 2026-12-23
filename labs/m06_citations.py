# The Stacks: RAG engineering lab
# extract_citations(answer)
#
# Return the sorted list of distinct integers that appear in citation markers like [2] in the answer.
#
# Run with:  python this_file.py
# Every test must print PASS.

import re


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Find every number inside [ ] with regex.
#   Step 2: Turn them into ints.
#   Step 3: Remove repeats with a set.
#   Step 4: Return them sorted.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def extract_citations(answer):

    citations = re.findall(r"\[(\d+)\]", answer)
    numbers = []
    for c in citations:
        numbers.append(int(c))
    numbers = set(numbers)

    return sorted(numbers)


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
        "several",
        lambda: extract_citations("Up to 10 days [2]. Expires in March [1][2]."),
        [1, 2],
    ),
    check("none", lambda: extract_citations("No sources here."), []),
    check("multi-digit", lambda: extract_citations("See [12] and [3]."), [3, 12]),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
