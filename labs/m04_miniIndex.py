# The Stacks: RAG engineering lab
# class MiniIndex
#
# Build a tiny vector index. __init__(self, embed_fn, model_name) stores both. add(doc_id, chunks, meta) embeds each chunk string and stores it with the doc_id and a copy of meta. delete(doc_id) removes all chunks of that document. search(query, k, where=None, model_name=None) raises ValueError if model_name is given and differs from the index’s model; otherwise it keeps only chunks whose meta matches every key in where, ranks them by cosine to the embedded query, and returns a list of (doc_id, chunk) pairs, best first. A toy embedding (letter counts) and cosine are included.
#
# Run with:  python this_file.py
# Every test must print PASS.


def toy_embed(text):
    """Letter counts a-z. A stand-in for a real embedding model."""
    v = [0] * 26
    for ch in text.lower():
        if "a" <= ch <= "z":
            v[ord(ch) - 97] += 1
    return v


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = sum(x * x for x in a) ** 0.5
    nb = sum(y * y for y in b) ** 0.5
    return 0.0 if na == 0 or nb == 0 else dot / (na * nb)


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: __init__: save embed_fn and model_name, and make an empty list to hold rows.
#   Step 2: add: for each chunk, save a row: (doc_id, chunk, a copy of meta, embed_fn(chunk)).
#   Step 3: delete: keep only rows whose doc_id is different.
#   Step 4: search, step 1: if model_name was given and it is different, raise ValueError.
#   Step 5: search, step 2: keep rows whose meta matches every key in where.
#   Step 6: search, step 3: embed the query, sort rows by cosine, return the top k as (doc_id, chunk).
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


class MiniIndex:
    def __init__(self, embed_fn, model_name):
        self.embed = embed_fn
        self.model = model_name
        self.rows = []

    def add(self, doc_id, chunks, meta):

        for chunk in chunks:
            self.rows.append((doc_id, chunk, dict(meta), self.embed(chunk)))

    def delete(self, doc_id):

        for row in self.rows[:]:
            if row[0] == doc_id:
                self.rows.remove(row)

    def search(self, query, k, where=None, model_name=None):

        if model_name is not None and model_name != self.model:
            raise ValueError()
        new_row = []
        for row in self.rows:
            if where is None or all(
                row[2].get(key) == value for key, value in where.items()
            ):
                new_row.append(row)

        query_vec = self.embed(query)
        results = sorted(new_row, key=lambda row: -cosine(query_vec, row[3]))

        return [(row[0], row[1]) for row in results[:k]]


# index = MiniIndex(toy_embed, "toy_v1")
# index.add("fruit", ["apple banana", "kiwi plum"], {"lang": "en", "year": 2026})
# index.add("zoo", ["zebra zoo"], {"lang": "en", "year": 2025})
# print(index.rows)
# index.delete("zoo")
# print(index.rows)


def _setup():
    idx = MiniIndex(toy_embed, "toy-v1")
    idx.add("fruit", ["apple banana", "kiwi plum"], {"lang": "en", "year": 2026})
    idx.add("zoo", ["zebra zoo"], {"lang": "en", "year": 2025})
    return idx


def _mismatch_raises():
    try:
        _setup().search("apple", 1, model_name="other-v2")
    except ValueError:
        return True
    return False


def _after_delete():
    idx = _setup()
    idx.delete("fruit")
    return idx.search("apple", 5)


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
        "best match", lambda: _setup().search("apple", 1), [("fruit", "apple banana")]
    ),
    check(
        "filter by metadata",
        lambda: _setup().search("apple", 5, where={"year": 2025}),
        [("zoo", "zebra zoo")],
    ),
    check("model mismatch raises", lambda: _mismatch_raises(), True),
    check("delete removes a document", lambda: _after_delete(), [("zoo", "zebra zoo")]),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
