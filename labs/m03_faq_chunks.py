# The Stacks: RAG engineering lab
# faq_chunks(text)
#
# The text has lines starting with "Q:" and "A:". Return one chunk per question: the Q line and its A line joined with "\n", in order. Ignore blank lines.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Split the text into lines and skip blank ones.
#   Step 2: When a line starts with "Q:", start a new chunk with it.
#   Step 3: When a line starts with "A:", add it to the last chunk with "\n" in between.
#   Step 4: Return the chunks.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def faq_chunks(text):
    lines = text.split("\n")
    results = []
    for line in lines:
        # skip if empty
        line = line.strip()
        if line == "":
            continue
        # if not
        else:
            if line.startswith("Q:"):
                results.append(line)

            if line.startswith("A:") and len(results) > 0:
                results[-1] = results[-1] + "\n" + line

    return results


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
        "two pairs",
        lambda: faq_chunks(
            "Q: Is parking free?\nA: Yes, for employees.\n\nQ: Can I work remotely?\nA: Up to 2 days a week."
        ),
        [
            "Q: Is parking free?\nA: Yes, for employees.",
            "Q: Can I work remotely?\nA: Up to 2 days a week.",
        ],
    ),
    check("empty", lambda: faq_chunks(""), []),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
