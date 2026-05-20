# 🚀 Comprehensive GenAI Resume Analyzer

An intelligent, context-aware Resume Analyzer built with Streamlit and Google's Gemini 2.5 Pro. Unlike standard resume parsers that rely on text extraction, this application uses **multimodal AI vision** to evaluate the formatting, layout, and content of a PDF resume against a candidate's specific career goals.

## ✨ Features

- **👁️ Multimodal PDF Processing:** Converts resumes into image format so the AI can critique visual hierarchy, white space, and ATS-friendliness alongside the text.
- **🧠 Context-Aware Prompting:** Tailors feedback based on your specific metadata (e.g., student vs. working professional, target domain, and transition goals).
- **🎯 Actionable Deliverables:** Doesn't just summarize. It provides a Target Alignment Score, identifies critical skill gaps, rewrites weak bullet points using the STAR method, and suggests high-impact portfolio projects.

## 🛠️ Tech Stack

- **Frontend & UI:** Streamlit
- **AI Engine:** Google Gemini API (Gemini 2.5 Pro)
- **PDF Processing:** pdf2image, Pillow
- **Language:** Python 3.10+

## ⚙️ Prerequisites

1. **Get a Google Gemini API Key:** You can generate one for free at Google AI Studio.
2. **Install Poppler:** The `pdf2image` library requires Poppler to be installed on your system.
    - **Windows:** Download the latest Poppler for Windows and add the `bin` folder to your system PATH.
    - **Mac:** `brew install poppler`
    - **Linux (Debian/Ubuntu):** `sudo apt-get install poppler-utils`

## 🚀 Installation & Setup

**1. Clone the repository**

```
git clone https://github.com/yourusername/genai-resume-analyzer.git
cd genai-resume-analyzer
```

**2. Create a virtual environment**

```
python -m venv venv
```

_Activate on Windows:_

```
venv\Scripts\activate
```

_Activate on Mac/Linux:_

```
 source venv/bin/activate
```

**3. Install dependencies**

```
pip install -r requirements.txt
```

**4. Set up Environment Variables**
Create a `.env` file in the root directory and add your API key:

```
GOOGLE_API_KEY=your_gemini_api_key_here
```

**5. Run the Application**

```
streamlit run app.py
```

## 📦 Requirements (requirements.txt)

streamlit
google-generativeai
python-dotenv
pdf2image
Pillow

## 🗺️ Future Roadmap

- Migrate backend to **FastAPI**.
- Build a sleek, interactive frontend using **React / Next.js**.
- Add a chatbot feature to allow users to ask follow-up questions about their analysis.

---
