# The Stacks: RAG engineering lab
# split_sections(text)
#
# Split a document into (heading, body) pairs. A heading is any line starting with "## " (store the heading without the "## "). The body is the following lines up to the next heading, joined with "\n" and stripped of surrounding whitespace. Text before the first heading, if any is non-blank, goes under the heading "Intro".
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Split the text into lines.
#   Step 2: Walk through the lines. A line starting with "## " is a new heading.
#   Step 3: Before starting a new heading, save the previous heading and its body.
#   Step 4: Body lines get collected in a list, then joined with "\n" and stripped.
#   Step 5: Text before the first heading is saved under "Intro", but only if it is not blank.
#   Step 6: After the loop, save the last section too.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def split_sections(text):
    lines = text.split("\n")
    body_lines = []
    heading = "Intro"
    sections = []
    for line in lines:
        if line.startswith("## "):
            body = "\n".join(body_lines).strip()
            if heading != "Intro" or body:
                sections.append((heading, body))
            body_lines = []
            heading = line[3:]
        else:
            body_lines.append(line)

    body = "\n".join(body_lines).strip()
    if heading != "Intro" or body:
        sections.append((heading, body))

    return sections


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
        "two sections",
        lambda: split_sections(
            "## Parental Leave\n12 weeks paid.\n## Sick Leave\n10 days.\nCarries over."
        ),
        [
            ("Parental Leave", "12 weeks paid."),
            ("Sick Leave", "10 days.\nCarries over."),
        ],
    ),
    check(
        "intro text",
        lambda: split_sections("Welcome.\n## Hours\n9 to 5."),
        [("Intro", "Welcome."), ("Hours", "9 to 5.")],
    ),
    check("blank intro ignored", lambda: split_sections("\n\n## A\nx"), [("A", "x")]),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
