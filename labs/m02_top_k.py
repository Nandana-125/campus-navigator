# The Stacks: RAG engineering lab
# top_k(query, vectors, k)
#
# Return the indices of the k vectors most similar to query by cosine, highest first. Break ties by the lower index. A cosine helper is included in the file.
#
# Run with:  python this_file.py
# Every test must print PASS.


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return 0.0 if na == 0 or nb == 0 else dot / (na * nb)


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Make a list of all positions: 0, 1, 2, ... up to len(vectors) - 1.
#   Step 2: Sort those positions by cosine(query, vectors[i]), highest first.
#   Step 3: For ties, the lower position should come first.
#   Step 4: Return the first k positions.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def top_k(query, vectors, k):

    position = list(range(len(vectors)))
    results = sorted(position, key=lambda i: (-cosine(query, vectors[i]), i))

    return results[:k]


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
        "top 2", lambda: top_k([1, 0.1], [[1, 0], [0, 1], [1, 1], [-1, 0]], 2), [0, 2]
    ),
    check(
        "top 3",
        lambda: top_k([1, 0.1], [[1, 0], [0, 1], [1, 1], [-1, 0]], 3),
        [0, 2, 1],
    ),
    check("tie goes to lower index", lambda: top_k([1, 1], [[1, 0], [0, 1]], 1), [0]),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
