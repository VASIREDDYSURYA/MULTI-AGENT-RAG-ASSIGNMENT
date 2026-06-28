import re


def clean_text(text: str) -> str:
    """
    Normalize FAQ text before embedding.
    """

    if not isinstance(text, str):
        return ""

    # Remove excessive whitespace
    text = re.sub(r"\s+", " ", text)

    # Strip leading/trailing spaces
    text = text.strip()

    return text


def clean_dataframe(df):
    """
    Apply text cleaning to FAQ dataframe.
    """

    df["question"] = df["question"].apply(clean_text)
    df["answer"] = df["answer"].apply(clean_text)

    return df