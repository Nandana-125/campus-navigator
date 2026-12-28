# The Stacks: RAG engineering lab
# unique_union(lists)
#
# Given several lists of chunk ids from different rewrites, return one list with every id once, in the order each id was first seen.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Make an empty result list.
#   Step 2: Go through each list, then each id inside it.
#   Step 3: If the id is not in the result yet, add it.
#   Step 4: Return the result.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def unique_union(lists):
    result = []

    for list in lists:
        for l in list:
            if l not in result:
                result.append(l)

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
        "overlap",
        lambda: unique_union([["A", "B"], ["B", "C"], ["C", "D"]]),
        ["A", "B", "C", "D"],
    ),
    check("empty lists", lambda: unique_union([[], ["x"], []]), ["x"]),
    check("nothing", lambda: unique_union([]), []),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
