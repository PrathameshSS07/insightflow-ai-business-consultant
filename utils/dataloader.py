import pandas as pd
# pyrefly: ignore [missing-import]
import streamlit as st


def load_data(uploaded_file):
    """
    Load CSV data into a Pandas DataFrame.
    """

    encodings = ["utf-8", "utf-8-sig", "cp1252", "latin1"]

    for encoding in encodings:
        try:
            df = pd.read_csv(uploaded_file, encoding=encoding)
            return df

        except UnicodeDecodeError:
            uploaded_file.seek(0)
            continue

    st.error("❌ Unable to read the CSV file. Unsupported encoding.")
    return None