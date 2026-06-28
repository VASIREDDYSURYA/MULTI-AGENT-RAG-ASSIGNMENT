import logging
import pandas as pd

logger = logging.getLogger("multi_agent_rag")


def load_faq_data(csv_path: str) -> pd.DataFrame:
    """
    Load FAQ dataset safely using UTF-8 encoding.
    """

    try:
        df = pd.read_csv(
            csv_path,
            encoding="utf-8"
        )

        required_columns = {"question", "answer"}

        missing_columns = required_columns - set(df.columns)

        if missing_columns:
            raise ValueError(
                f"Missing required columns: {missing_columns}"
            )

        logger.info(
            f"Successfully loaded {len(df)} FAQ records."
        )

        return df

    except UnicodeDecodeError:
        logger.exception(
            "Failed to decode FAQ CSV using UTF-8."
        )
        raise

    except FileNotFoundError:
        logger.exception(
            f"FAQ CSV not found at path: {csv_path}"
        )
        raise

    except Exception as exc:
        logger.exception(
            f"Unexpected error while loading FAQ CSV: {exc}"
        )
        raise