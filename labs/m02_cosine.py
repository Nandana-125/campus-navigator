# The Stacks: RAG engineering lab
# cosine(a, b)
#
# Return the cosine similarity of two equal-length lists of numbers. If either vector is all zeros, return 0.0 instead of dividing by zero.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Multiply matching numbers of a and b, and add them up (the dot product).
#   Step 2: Find the length of a: square each number, add them, take the square root.
#   Step 3: Do the same for b.
#   Step 4: If either length is 0, return 0.0.
#   Step 5: Otherwise return dot / (length_a * length_b).
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def cosine(a, b):

    # finding the dot product
    dot = 0
    for i in range(len(a)):
        dot = dot + a[i] * b[i]

    length_a = 0
    length_b = 0

    for i in range(len(a)):
        asq = a[i] * a[i]
        bsq = b[i] * b[i]
        length_a = length_a + asq
        length_b = length_b + bsq

    length_a = length_a**0.5
    length_b = length_b**0.5

    if length_b == 0 or length_a == 0:
        return 0.0
    else:
        return dot / (length_a * length_b)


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
    check("orthogonal", lambda: round(cosine([1, 0], [0, 1]), 4), 0.0),
    check("same direction", lambda: round(cosine([1, 2, 3], [2, 4, 6]), 4), 1.0),
    check("45 degrees", lambda: round(cosine([1, 0], [1, 1]), 4), 0.7071),
    check("zero vector", lambda: cosine([0, 0], [1, 1]), 0.0),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
