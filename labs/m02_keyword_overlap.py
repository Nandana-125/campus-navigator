# The Stacks: RAG engineering lab
# keyword_overlap(query, doc)
#
# A tiny sparse matcher. Lowercase both strings, find tokens with the regex [a-z0-9-]+ (so part codes stay whole), and return how many distinct tokens they share.
#
# Run with:  python this_file.py
# Every test must print PASS.

import re


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Lowercase the query and find its words with the regex [a-z0-9-]+.
#   Step 2: Do the same for the doc.
#   Step 3: Turn both word lists into sets (removes repeats).
#   Step 4: Count the words they share.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def keyword_overlap(query, doc):

    query_words = set(re.findall(r"[a-z0-9-]+", query.lower()))
    doc_words = set(re.findall(r"[a-z0-9-]+", doc.lower()))

    return len(query_words & doc_words)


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
        "exact code",
        lambda: keyword_overlap("part BX-4471-C", "Spec sheet for part bx-4471-c"),
        2,
    ),
    check(
        "no shared words",
        lambda: keyword_overlap("noisy restaurant", "Music was so loud"),
        0,
    ),
    check(
        "counts distinct",
        lambda: keyword_overlap("snap snap work", "SNAP work rules"),
        2,
    ),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
