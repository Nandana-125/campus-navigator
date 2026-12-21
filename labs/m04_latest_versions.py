# The Stacks: RAG engineering lab
# latest_versions(records)
#
# records is a list of dicts with keys doc_id, effective (an ISO date string like "2026-03-01") and text. Keep only the record with the latest effective date for each doc_id. Return them sorted by doc_id.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Make an empty dict: doc_id -> best record so far.
#   Step 2: For each record: if its doc_id is new, or its date is later than the saved one, save it.
#   Step 3: Dates in "YYYY-MM-DD" format can be compared as strings: "2026-03-01" > "2025-01-01".
#   Step 4: Return the saved records sorted by doc_id.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def latest_versions(records):
    latest = {}
    for r in records:
        if r["doc_id"] not in latest:
            latest[r["doc_id"]] = r
        else:
            if r["effective"] > latest[r["doc_id"]]["effective"]:
                latest[r["doc_id"]] = r

    return sorted(latest.values(), key=lambda rec: rec["doc_id"])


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
        "keeps newest",
        lambda: latest_versions(
            [
                {"doc_id": "fees", "effective": "2025-01-01", "text": "$15"},
                {"doc_id": "fees", "effective": "2026-03-01", "text": "$12"},
            ]
        ),
        [{"doc_id": "fees", "effective": "2026-03-01", "text": "$12"}],
    ),
    check(
        "several docs, sorted",
        lambda: [
            r["doc_id"]
            for r in latest_versions(
                [
                    {"doc_id": "z", "effective": "2024-01-01", "text": "a"},
                    {"doc_id": "a", "effective": "2024-01-01", "text": "b"},
                    {"doc_id": "a", "effective": "2023-01-01", "text": "c"},
                ]
            )
        ],
        ["a", "z"],
    ),
    check("empty", lambda: latest_versions([]), []),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
