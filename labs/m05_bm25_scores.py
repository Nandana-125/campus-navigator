# The Stacks: RAG engineering lab
# bm25_scores(query, docs, k1=1.5, b=0.75)
#
# Tokenize with re.findall(r"[a-z0-9]+", text.lower()). N is the number of docs, avgdl the average doc length in tokens. For each doc, sum over each query token t (repeats count again): idf(t) * f * (k1 + 1) / (f + k1 * (1 - b + b * len(doc) / avgdl)), where f is t’s count in the doc (skip when f is 0), df is how many docs contain t, and idf(t) = math.log((N - df + 0.5) / (df + 0.5) + 1). Return a list of scores rounded to 4 decimals.
#
# Run with:  python this_file.py
# Every test must print PASS.

import math
import re

DOCS = [
    "SNAP work rules for adults",
    "SNAP benefit amounts",
    "Work rules apply to adults age 55 and older",
]


# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Turn every doc into a list of words (tokens) with the regex.
#   Step 2: N = number of docs. avgdl = average number of words per doc.
#   Step 3: For each doc, start its score at 0.0.
#   Step 4: For each word in the query: count it in this doc (f). If f is 0, skip it.
#   Step 5: Count how many docs contain the word (df), compute idf, then add the formula piece to the score.
#   Step 6: Round each score to 4 decimals and collect them.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def bm25_scores(query, docs, k1=1.5, b=0.75):
    # spliting the document into list of words so it looks like
    # docs : ["a b c d "]
    # tokens : ['a','b','c','d']
    def tokenize(text):
        return re.findall(r"[a-z0-9]+", text.lower())

    all_tokens = [tokenize(d) for d in docs]
    N = len(all_tokens)
    avgdl = sum(len(t) for t in all_tokens) / N
    scores = []
    for doc_tokens in all_tokens:
        score = 0.0
        for word in tokenize(query):
            f = doc_tokens.count(
                word
            )  # count how many times the word is there in this particular doc
            if f == 0:
                continue
            df = sum(1 for t in all_tokens if word in t)  # docs containing it
            idf = math.log((N - df + 0.5) / (df + 0.5) + 1)
            top = f * (k1 + 1)
            bottom = f + k1 * (1 - b + b * len(doc_tokens) / avgdl)
            score += idf * top / bottom
        scores.append(round(score, 4))
    return scores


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
        "two-word query", lambda: bm25_scores("work rules", DOCS), [0.9926, 0.0, 0.7433]
    ),
    check("rare word", lambda: bm25_scores("benefit", DOCS), [0.0, 1.2443, 0.0]),
    check("shorter doc wins", lambda: bm25_scores("snap", DOCS), [0.4963, 0.5963, 0.0]),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
