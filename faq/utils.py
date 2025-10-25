import faiss
import numpy as np
import google.generativeai as genai
from django.conf import settings

from faq.models import FAQ

genai.configure(api_key=settings.GEMINI_API_KEY)


def generate_faq_embeddings():
    model = genai.embed_content(
        model="models/text-embedding-004", content="test"
    )

    faqs = FAQ.objects.filter(embedding__isnull=True)
    for faq in faqs:
        text = f"Q: {faq.question}\nA: {faq.answer}"
        embedding = genai.embed_content(
            model="models/text-embedding-004", content=text
        )["embedding"]
        faq.embedding = embedding
        faq.save()



def build_faiss_index():
    faqs = FAQ.objects.exclude(embedding=None)
    if not faqs.exists():
        print("⚠️ No FAQs found with embeddings!")
        return None, []

    embeddings = np.array([faq.embedding for faq in faqs]).astype("float32")
    print(f"✅ Loaded {len(embeddings)} FAQ embeddings, dim = {embeddings.shape[1]}")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)
    return index, faqs


_index = None
_faqs = None


def get_similar_faqs(query_embedding, top_k=3):
    global _index, _faqs
    if _index is None:
        _index, _faqs = build_faiss_index()
    if _index is None:
        return []
    query_vector = np.array([query_embedding]).astype("float32")
    distances, indices = _index.search(query_vector, top_k)
    valid_indices = [int(i) for i in indices[0] if i >= 0]
    return [_faqs[i] for i in valid_indices]
