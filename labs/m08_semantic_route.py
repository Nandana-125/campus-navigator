# The Stacks: RAG engineering lab
# semantic_route(q_vec, routes, min_sim)
#
# routes maps a route name to a vector. Score each route by cosine to q_vec. Return "fallback" if the best score is below min_sim, or if the best and second best are within 0.05 of each other (ambiguous: hand it to the receptionist). Otherwise return the best route’s name. A cosine helper is included.
#
# Run with:  python this_file.py
# Every test must print PASS.


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return 0.0 if na == 0 or nb == 0 else dot / (na * nb)


ROUTES = {"baking": [1, 0, 0], "grilling": [0, 1, 0], "cocktails": [0, 0, 1]}


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Score every route: cosine(q_vec, route_vector).
#   Step 2: Sort the (score, name) pairs from highest to lowest.
#   Step 3: If the best score is below min_sim, return "fallback".
#   Step 4: If the best and second best are closer than 0.05, return "fallback".
#   Step 5: Otherwise return the best name.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def semantic_route(q_vec, routes, min_sim):

    scores = []
    for name, vec in routes.items():
        scores.append((cosine(q_vec, vec), name))

    sorted_scores = sorted(scores, reverse=True)[:2]

    if (
        sorted_scores[0][0] - sorted_scores[1][0] < 0.05
        or sorted_scores[0][0] < min_sim
    ):
        return "fallback"

    return sorted_scores[0][1]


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
        "clear winner", lambda: semantic_route([0.1, 0.9, 0.1], ROUTES, 0.5), "grilling"
    ),
    check("too weak", lambda: semantic_route([1, 1, 1], ROUTES, 0.8), "fallback"),
    check("ambiguous", lambda: semantic_route([1, 0.98, 0], ROUTES, 0.3), "fallback"),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
