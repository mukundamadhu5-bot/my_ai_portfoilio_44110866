# FIXED VERSION - commit categoriser for my Release Notes Generator project
import pandas as pd


def categorize_commit(message):
    # Fix 1: handle missing / non-string messages (pandas gives NaN or None)
    if not isinstance(message, str) or not message.strip():
        return "Uncategorized"

    # Fix 2: make matching case-insensitive
    text = message.lower()

    if text.startswith("feat"):
        return "Feature"
    elif text.startswith("fix"):
        return "Bug Fix"
    elif text.startswith("doc"):
        return "Documentation"
    else:
        return "Other"


data = {
    "message": [
        "feat: add login page",
        "Fix: crash on upload",
        None,
        "docs: update README",
    ]
}

df = pd.DataFrame(data)
df["category"] = df["message"].apply(categorize_commit)
print(df)
