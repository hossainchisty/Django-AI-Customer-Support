# Django AI Customer Support — RAG-Powered Q&A Engine

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.0+-092E20?style=flat-square&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Google Gemini](https://img.shields.io/badge/AI-Google_Gemini-4285F4?style=flat-square&logo=google-gemini&logoColor=white)](https://ai.google.dev/)
[![FAISS](https://img.shields.io/badge/Vector_DB-FAISS-blue?style=flat-square)](https://github.com/facebookresearch/faiss)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**Django AI Customer Support** is a sophisticated, production-ready Q&A API designed to automate customer service interactions. By leveraging **Retrieval-Augmented Generation (RAG)**, the system combines the precision of local FAQ data with the creative reasoning of **Google Gemini** to provide accurate, context-aware responses.

---

## 🚀 Key Features

### 🧠 Intelligent Retrieval (RAG)
*   **Semantic Search**: Uses **FAISS (Facebook AI Similarity Search)** for high-speed vector similarity matching, ensuring the most relevant FAQs are retrieved even if keywords don't match exactly.
*   **Vector Embeddings**: Integrated with Google's embedding models to transform text into high-dimensional vectors for deep semantic understanding.

### 🤖 Generative AI Integration
*   **Contextual Answers**: Powered by **Google Gemini**, the system synthesizes retrieved FAQ data into natural, conversational responses.
*   **Fallback Handling**: Intelligent logic to handle "out-of-scope" queries gracefully when no relevant FAQ data is found.

### 🛠️ Developer-First Design
*   **Management Commands**: Includes a custom `populate_faqs` command to automate the generation of sample data and vector embeddings.
*   **RESTful API**: Clean, versioned API endpoints built with **Django REST Framework**.
*   **Scalable Architecture**: Decoupled design allowing for easy swapping of LLM providers or vector databases.

---

## 💻 Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend Framework** | [Django](https://www.djangoproject.com/) & [Django REST Framework](https://www.django-rest-framework.org/) |
| **AI Model** | [Google Gemini Pro](https://ai.google.dev/) (via `google-generativeai` SDK) |
| **Vector Database** | [FAISS](https://github.com/facebookresearch/faiss) |
| **Data Processing** | [NumPy](https://numpy.org/) |
| **Database** | SQLite (Default) / PostgreSQL compatible |

---

## 🛠️ Getting Started

### Prerequisites
*   Python 3.10+
*   Google AI Studio API Key ([Get it here](https://aistudio.google.com/))

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/hossainchisty/Django-AI-Customer-Support.git
   cd Django-AI-Customer-Support
   ```

2. **Set up a virtual environment:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   # Ensure FAISS is installed for your system
   pip install faiss-cpu  # or faiss-gpu
   ```

4. **Environment Configuration:**
   Set your Gemini API key as an environment variable:
   ```bash
   export GEMINI_API_KEY="your_actual_api_key_here"
   ```

5. **Initialize the system:**
   ```bash
   python manage.py migrate
   python manage.py populate_faqs  # Generates 50 sample FAQs and their embeddings
   ```

6. **Run the server:**
   ```bash
   python manage.py runserver
   ```

---

## 📡 API Usage

### Ask a Question
**Endpoint:** `POST /api/v1/ask/`  
**Payload:**
```json
{
  "query": "What are your business hours?"
}
```

**Example Response:**
```json
{
  "answer": "Our customer support team is available Monday through Friday, from 9:00 AM to 6:00 PM EST. We are closed on weekends and major public holidays.",
  "source_faqs": ["Business Hours and Availability"]
}
```

---

## 📂 Project Structure

```text
├── config/             # Project settings and URL routing
├── faq/                # Core logic: Models, API views, and RAG implementation
│   ├── management/     # Custom commands (populate_faqs)
│   ├── services/       # AI and Vector search logic
│   └── serializers.py  # API data formatting
├── manage.py           # Django CLI
└── requirements.txt    # Project dependencies
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

Developed with ❤️ by [hossainchisty](https://github.com/hossainchisty)
