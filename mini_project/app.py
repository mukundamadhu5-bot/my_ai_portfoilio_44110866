
import streamlit as st
import pandas as pd
import os

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Release Notes Generator",
    page_icon="📝",
    layout="wide"
)

# --------------------------------
# 2. PROJECT TITLE
# --------------------------------

st.title("📝 Release Notes Generator from Commits")

st.write(
    "Upload your software commit history and "
    "generate user-friendly release notes using AI."
)

st.divider()

# --------------------------------
# 3. REQUIRED CSV COLUMNS
# --------------------------------

REQUIRED_COLUMNS = [
    "commit_hash",
    "author",
    "date",
    "message",
    "files_changed",
    "release_tag"
]

# --------------------------------
# 4. CSV UPLOAD
# --------------------------------

st.header("1. Upload Commit Dataset")

use_default = st.checkbox(
    "Load default dataset automatically",
    value=True
)

uploaded_file = st.file_uploader(
    "Upload your commits CSV file",
    type=["csv"]
)

df = None

try:
    if use_default:
        if os.path.exists("data/commits.csv"):
            df = pd.read_csv("data/commits.csv")
        else:
            st.error("Default dataset not found!")

    elif uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

    else:
        st.info("Please upload a CSV file to continue.")

    # --------------------------------
    # 5. DATA VALIDATION
    # --------------------------------

    if df is not None:

        if df.empty:
            st.error("Your CSV file is empty.")
            st.stop()

        missing_columns = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing_columns:
            st.error(
                f"Missing required columns: {missing_columns}"
            )
            st.stop()

        if df[REQUIRED_COLUMNS].isnull().any().any():
            st.error(
                "Some required fields contain missing values."
            )
            st.stop()

        if df["commit_hash"].duplicated().any():
            st.error("Duplicate commit hashes found.")
            st.stop()

        st.success("Dataset uploaded and validated successfully!")

        # --------------------------------
        # 6. DATASET INFORMATION
        # --------------------------------

        st.header("2. Dataset Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Commits", len(df))

        col2.metric(
            "Unique Authors",
            df["author"].nunique()
        )

        col3.metric(
            "Release Versions",
            df["release_tag"].nunique()
        )

        # --------------------------------
        # 7. DATASET PREVIEW
        # --------------------------------

        st.subheader("Commit History")

        st.dataframe(
            df[REQUIRED_COLUMNS],
            use_container_width=True
        )

        # --------------------------------
        # 8. RELEASE SELECTION
        # --------------------------------

        st.divider()

        st.header("3. Select Release Version")

        releases = sorted(
            df["release_tag"].unique().tolist()
        )

        selected_release = st.selectbox(
            "Choose a release",
            releases
        )

        # --------------------------------
        # 9. PANDAS FILTERING
        # --------------------------------

        release_df = df[
            df["release_tag"] == selected_release
        ].copy()

        # Remove merge commits
        merge_mask = (
            release_df["message"]
            .astype(str)
            .str.strip()
            .str.lower()
            .str.startswith("merge ")
        )

        filtered_df = release_df[~merge_mask].copy()

        st.subheader("Filtered Commit Results")

        col1, col2 = st.columns(2)

        col1.metric(
            "Commits in Selected Release",
            len(release_df)
        )

        col2.metric(
            "Commits After Removing Merges",
            len(filtered_df)
        )

        st.dataframe(
            filtered_df[REQUIRED_COLUMNS],
            use_container_width=True
        )

        st.success(
            f"Successfully filtered release {selected_release}!"
        )

except pd.errors.EmptyDataError:
    st.error("The uploaded CSV contains no data.")

except Exception as e:
    st.error(f"Something went wrong: {e}")
