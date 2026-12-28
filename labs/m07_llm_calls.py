# The Stacks: RAG engineering lab
# llm_calls(technique, n)
#
# Return the number of LLM calls for one question. n is the number of rewrites or sub-questions. "basic" 1, "multi_query" 2, "rag_fusion" 2, "step_back" 2, "hyde" 2, "decomposition_separate" n + 2, "decomposition_stepwise" n + 1. Raise ValueError for anything else.
#
# Run with:  python this_file.py
# Every test must print PASS.

# ---------------- your task ----------------
# The plan (do one step, run the file, then the next):
#   Step 1: Techniques with a fixed number of calls can live in a dict.
#   Step 2: "decomposition_separate" is n + 2 (split + parts + combine).
#   Step 3: "decomposition_stepwise" is n + 1 (split + parts).
#   Step 4: Anything else: raise ValueError.
# Stuck? Use the hints, the coach, or the explained solution on the lab page.


def llm_calls(technique, n):
    calls = {
        "basic": 1,
        "multi_query": 2,
        "rag_fusion": 2,
        "step_back": 2,
        "hyde": 2,
        "decomposition_separate": n + 2,
        "decomposition_stepwise": n + 1,
    }

    t = calls.get(technique)
    if t is None:
        raise ValueError("unknown technique")
    return t


def _bad_raises():
    try:
        llm_calls("magic", 3)
    except ValueError:
        return True
    return False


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
    check("separate, 5 parts", lambda: llm_calls("decomposition_separate", 5), 7),
    check("stepwise, 3 parts", lambda: llm_calls("decomposition_stepwise", 3), 4),
    check("multi-query ignores n", lambda: llm_calls("multi_query", 5), 2),
    check("basic", lambda: llm_calls("basic", 0), 1),
    check("unknown raises", lambda: _bad_raises(), True),
]
print()
print(
    "All tests passed."
    if all(results)
    else "Not done. Fix every FAIL before you move on."
)
