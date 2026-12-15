# The Stacks: RAG engineering lab
# build_prompt(question, chunks)
#
# Return a grounded prompt string in exactly this format. Each chunk is numbered from 1. If chunks is empty, the Sources section contains the single line (none).
#
# Answer using only the sources below. If the sources do not contain the answer, say so.
#
# Sources:
# [1] first chunk
# [2] second chunk
#
# Question: the question
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Build the numbered source lines: "[1] chunk", "[2] chunk", one per chunk.
#   Step 2: Join those lines with a new line between them.
#   Step 3: If there are no chunks, use "(none)" instead.
#   Step 4: Glue all the parts together in the exact order shown, and return it.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def build_prompt(question, chunks):
    lines = []

    for i, chunk in enumerate(chunks, 1):
        lines.append(f"[{i}] {chunk}")

    if chunks:
        sources = "\n".join(lines)

    else:
        sources = "(none)"

    return (
        "Answer using only the sources below. If the sources do not contain the answer, say so."
        + "\n\nSources:\n"
        + sources
        + "\n\nQuestion: "
        + question
    )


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
        "two chunks",
        lambda: build_prompt(
            "How many days carry over?",
            ["Up to 10 days carry over.", "Unused days expire in March."],
        ),
        "Answer using only the sources below. If the sources do not contain the answer, say so.\n\nSources:\n[1] Up to 10 days carry over.\n[2] Unused days expire in March.\n\nQuestion: How many days carry over?",
    ),
    check(
        "no chunks",
        lambda: build_prompt("Is parking free?", []),
        "Answer using only the sources below. If the sources do not contain the answer, say so.\n\nSources:\n(none)\n\nQuestion: Is parking free?",
    ),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
