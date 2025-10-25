import google.generativeai as genai
from django.conf import settings
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .utils import build_faiss_index, get_similar_faqs

genai.configure(api_key=settings.GEMINI_API_KEY)

index, faqs = build_faiss_index()


@api_view(["POST"])
def ask_question(request):
    query = request.data.get("query")
    if not query:
        return Response({"error": "No query provided"}, status=400)

    query_embedding = genai.embed_content(
        model="models/text-embedding-004", content=query
    )["embedding"]

    similar_faqs = get_similar_faqs(query_embedding)

    context = "\n\n".join(
        [f"Q: {faq.question}\nA: {faq.answer}" for faq in similar_faqs]
    )


    prompt = f"""
You are a helpful and accurate customer support assistant.

Customer question: {query}

Relevant FAQs:
{context}

Please provide a concise and correct answer using the information above.
If no information is available, politely say "I'm not sure about that yet."
"""

    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content(prompt)
    answer = response.text.strip()

    return Response({"answer": answer})
