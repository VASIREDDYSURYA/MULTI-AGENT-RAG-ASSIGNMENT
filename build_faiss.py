from app.rag.loader import load_faq_data
from app.rag.cleaner import clean_dataframe
from app.rag.embedding_service import generate_embeddings
from app.rag.faiss_store import (
    build_faiss_index,
    save_faiss_index
)

from app.utils.config import settings


df = load_faq_data(
    settings.FAQ_CSV_PATH
)

df = clean_dataframe(df)

questions = df["question"].tolist()

embeddings = generate_embeddings(
    questions
)

index = build_faiss_index(
    embeddings
)

metadata = df.to_dict(
    orient="records"
)

save_faiss_index(
    index=index,
    metadata=metadata,
    index_path=settings.FAISS_INDEX_PATH
)

print(
    f"Indexed {len(metadata)} FAQ entries."
)