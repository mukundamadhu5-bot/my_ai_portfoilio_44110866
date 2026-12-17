# BUGGY VERSION - commit categoriser for my Release Notes Generator project
import pandas as pd


def categorize_commit(message):
    if "feat" in message:
        return "Feature"
    elif "fix" in message:
        return "Bug Fix"
    elif "doc" in message:
        return "Documentation"
    else:
        return "Other"


data = {
    "message": [
        "feat: add login page",
        "Fix: crash on upload",     # capital F -> not matched
        None,                        # empty commit message -> crashes
        "docs: update README",
    ]
}

df = pd.DataFrame(data)
df["category"] = df["message"].apply(categorize_commit)
print(df)
