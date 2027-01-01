# Interview Lab · Python

## Task

**[Evaluate RAG Retrieval Quality](rag_retrieval/README.md)** · Junior AI Engineer · Python · 20–30 minutes

Implement `hit_rate_at_k(dataset, k)` for a PDF assistant. The [exercise README](rag_retrieval/README.md) contains the English translation of the learner's prompt, inputs, expected outputs and constraints. The original sandbox commands below still run the starter only.

From the Python repository root, run the exercise and its tests with

```powershell
.\.venv\Scripts\python.exe rag_retrieval\main.py
.\.venv\Scripts\python.exe -m unittest -v rag_retrieval.test_main
```

## Success criteria

Match the sample results and all [specified edge cases](rag_retrieval/README.md#success-criteria), preserve the input and use only the standard library. Explain the time and space costs of your implementation during review.

## Guided preparation

Keep explanations short and focus on one hands-on exercise at a time. Use JavaScript comparisons only on request. Keep small drills in chat, separate from the interview task.

1. Practice variables, types, arithmetic and conditions with a discount calculator.
2. Read and manipulate collections in a product catalog.
3. Use loops to report store statistics and verify the results.
4. Write functions, validate inputs and check that the original data stays intact.
5. Read JSON, write unit tests and debug failures.
6. Practice breaking down problems and explaining time and space costs.
7. Revisit retrieval and generation. Explain the sample Hit Rate@K scores.
8. Propose an approach, implement the metric and run the tests. Review the code, verify fixes and identify any remaining gaps.
9. When ready, retry independently in 20–30 minutes, then discuss follow-up questions and feedback.

**Checkpoint** — Step 1 is complete. Start step 2 with lists and indexing. The interview is paused before implementation. Revisit the sample at `k = 2` in step 7.

### Practice review

The learner's [product card](src/python-basics/variables.py) compiled and ran successfully. All four values and types matched in order. The output includes extra labels and headings, which are acceptable for this drill. Assistance covered IDE setup and identifying an undefined name. The learner corrected it. Next, calculate a total from numeric inputs.

The learner wrote the [order calculator](src/python-basics/arithmetic.py) after requesting the math formulas and corrected the percentage calculation after review. The initial version passed two of five cases. The revision compiled, printed the expected sample output and passed all four amount checks in all five cases, including 0%, 20%, 100% and a change in price and quantity at 10%.

The learner independently implemented [delivery pricing](src/python-basics/conditions.py) after a general branching example. The script compiled, printed all eight expected results and returned the correct cost for every integer from 0 through 10,000. The drill requested an explicit `else`. The final return is equivalent here because every earlier branch returns. Explicit `else` remains to be practiced.

The learner independently implemented [access checks](src/python-basics/logical_operators.py) and added explicit negation after feedback. The revision uses `not`, `and`, `or` and `else` while preserving the ban for all users, including administrators. It compiled, ran and returned the expected Boolean for all eight examples and all 24 flag combinations across ages 17, 18 and 19.

The learner independently combined discounts, blocking and delivery in [checkout](src/python-basics/checkout.py). After a guided truth-table review and an explanation of identity versus equality, the learner simplified the VIP condition and distinguished zero from `False`. The revision compiled, ran and passed all 39 checks. The four previously failing free-item cases now charge 500 for delivery. Blocked users still receive `False`.

## Starter

Practice with a single Python script and standard-library tests. The starter test captures the output of the entry point.

## Start

Use Python 3.14. From the repository root in PowerShell, run

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe main.py
```

On macOS or Linux, use `python3 -m venv .venv` and substitute `.venv/bin/python` for the interpreter below. No package installation is required.

## Verify

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m compileall -q main.py tests
```

Start with [the smoke test](tests/test_main.py). Replace the readiness check when the task changes the behavior it covers.

## Start a task

Check `git status --short`. With a clean working tree, run `git switch -c task/my-exercise main` using a unique name. Keep `main` as the starter and keep each attempt on its own branch.

Add the prompt, success criteria and later the review to this README on the task branch. Preserve the setup commands. Keep confidential prompts and personal feedback local.
