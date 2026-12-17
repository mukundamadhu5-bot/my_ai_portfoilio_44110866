# AI Coding – Bug Found and Fixed

**Date:** 17-12-2026
**Related project:** Release Notes Generator from Commits
**AI tool used:** Claude (to review the code, explain the error and suggest the fix)

## 1. Task
Write a function that reads a Git commit message and sorts it into a category
(Feature, Bug Fix, Documentation, Other) so release notes can be grouped.

## 2. Prompt given to the AI
> "Here is my Python function that categorises commit messages using pandas.
> It crashes on some rows and misses some commits. Find the bugs, explain them
> in simple words and give me the fixed code."

## 3. Bugs found

| # | Bug | Why it happened | Result |
|---|-----|-----------------|--------|
| 1 | Missing commit message (`None` / `NaN`) | pandas stores empty cells as a float `NaN`, and `"feat" in NaN` is not allowed | `TypeError: argument of type 'float' is not iterable` |
| 2 | Case-sensitive matching | `"Fix: crash"` does not contain lowercase `"fix"` | Bug-fix commits wrongly put in "Other" |
| 3 | Loose matching with `in` | `"prefix"` contains `"fix"`, so any word containing it matches | Wrong category (fixed by using `startswith`) |

## 4. Files
- `buggy_code.py` – original code (crashes with the TypeError above)
- `fixed_code.py` – corrected code

## 5. Fix applied
1. Check `isinstance(message, str)` and return "Uncategorized" for empty values.
2. Convert the message to lowercase before checking.
3. Use `startswith()` instead of `in` so only the commit prefix is matched.

## 6. Output after fix
```
                message       category
0  feat: add login page        Feature
1  Fix: crash on upload        Bug Fix
2                   NaN  Uncategorized
3   docs: update README  Documentation
```

## 7. What I learned
AI can find bugs quickly, but I must run the code myself to confirm the fix
works. Real data such as CSV files often has empty values, so code must handle them.
